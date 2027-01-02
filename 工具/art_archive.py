"""Record only local production files and directories referenced by Markdown."""
import argparse
from functools import cache
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

CATALOG = Path("项目/本地原件.tsv")
HEADER = "项目相对路径\t字节数\tSHA-256"


def read_catalog(root):
    lines = (root / CATALOG).read_text(encoding="utf-8-sig").splitlines()
    return parse_catalog(root, lines)


def parse_catalog(root, lines):
    if not lines or lines[0] != HEADER:
        raise ValueError(f"{CATALOG} 表头错误")
    targets = set()
    base = root / "项目"
    for number, line in enumerate(lines[1:], 2):
        name, size, digest = line.split("\t")
        path = base / name
        folder = name.endswith("/")
        valid = (size == digest == "-") if folder else (
            size.isdecimal() and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest))
        if (not valid or not path.is_relative_to(base) or len(path.relative_to(base).parts) < 2
                or ".." in path.parts or path.suffix.lower() in {".md", ".log"}
                or path in targets or path.relative_to(base).as_posix() + ("/" if folder else "") != name):
            raise ValueError(f"{CATALOG}:{number} 原件条目无效或重复")
        targets.add(path)
    return targets


def entries(root):
    from art import local_links, repository_markdown

    # Exclude tracked files and all directories present in a fresh checkout.
    listing = subprocess.check_output(["git", "ls-files", "-z", "--", "项目"], cwd=root)
    tracked = {root / name for name in listing.decode().split("\0") if name}
    tracked.update({parent for path in tracked for parent in path.parents})
    issues, targets = [], set()
    resolve = cache(Path.resolve)
    for page in repository_markdown(root):
        links = local_links(root, page, page.read_text(encoding="utf-8-sig"), issues, resolve=resolve)
        targets.update(p for p in links if p.is_relative_to(root / "项目") and p not in tracked
                       and p.suffix.lower() != ".md" and p != root / CATALOG)
    if issues:
        raise ValueError(f"发现 {len(issues)} 个问题，请先运行 art.py check。\n" + "\n".join(issues[:5]))
    yield HEADER
    for path in sorted(targets, key=lambda p: p.as_posix()):
        name = path.relative_to(root / "项目").as_posix()
        if path.is_dir():
            yield f"{name}/\t-\t-"
            continue
        before = path.stat()
        digest = sha256()
        with path.open("rb") as src:
            for chunk in iter(lambda: src.read(1024 * 1024), b""):
                digest.update(chunk)
        after = path.stat()
        if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise ValueError(f"读取中发生变化，请重试 {path}")
        yield f"{name}\t{before.st_size}\t{digest.hexdigest()}"


def main():
    parser = argparse.ArgumentParser(description="核对 Markdown 直接引用的本地原件")
    parser.add_argument("--write", action="store_true", help="按当前原件更新清单")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    path = root / CATALOG
    rows = list(entries(root))
    targets = parse_catalog(root, rows)
    if args.write:
        path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    elif path.read_text(encoding="utf-8-sig").splitlines() != rows:
        raise ValueError("原件、引用或清单已变化，请复查后再更新清单")
    print(f"{CATALOG} 共 {len(targets)} 个本地文件和目录")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
