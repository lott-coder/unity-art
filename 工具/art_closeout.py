"""只读盘点指定的美术任务目录，列出占用、最近修改与跳过项。"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
import os
from pathlib import Path
import stat
import sys


INTERNAL_NAMES = {".git", ".codex"}


def redirected(info):
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


@dataclass
class Inventory:
    sizes: Counter = field(default_factory=Counter)
    files: int = 0
    latest: float | None = None
    links: list = field(default_factory=list)
    errors: list = field(default_factory=list)


def inspect(folder):
    """按相对路径统计文件长度，不跟随符号链接或目录联接。"""
    folder = Path(os.path.abspath(folder))
    if folder.parent == folder or any(part.casefold() in INTERNAL_NAMES for part in folder.parts):
        raise ValueError(f"请指定本次美术任务的独立目录，不能使用 {folder}")
    for parent in [*reversed(folder.parents), folder]:
        if redirected(parent.lstat()):
            raise ValueError(f"入口含链接或重解析点 {parent}")
    if not folder.is_dir():
        raise ValueError(f"需要目录 {folder}")
    report = Inventory()
    pending = [folder]
    while pending:
        current = pending.pop()
        try:
            with os.scandir(current) as items:
                for item in items:
                    path = Path(item.path)
                    rel = path.relative_to(folder)
                    try:
                        info = item.stat(follow_symlinks=False)
                    except OSError as exc:
                        report.errors.append(str(exc))
                        continue
                    if redirected(info):
                        report.links.append(rel)
                    elif item.name.casefold() in INTERNAL_NAMES:
                        # Git 工作树的 .git 也可能是指向仓库位置的普通文件。
                        continue
                    elif stat.S_ISDIR(info.st_mode):
                        pending.append(path)
                    elif stat.S_ISREG(info.st_mode):
                        group = rel.parts[0] if len(rel.parts) > 1 else "目录内文件"
                        report.sizes[group] += info.st_size
                        report.files += 1
                        if report.latest is None or info.st_mtime > report.latest:
                            report.latest = info.st_mtime
        except OSError as exc:
            report.errors.append(str(exc))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", type=Path, metavar="任务目录")
    args = parser.parse_args()
    incomplete = False
    for folder in args.folders:
        try:
            report = inspect(folder)
        except (OSError, ValueError) as exc:
            print(exc, file=sys.stderr)
            incomplete = True
            continue
        last = datetime.fromtimestamp(report.latest).isoformat(" ") if report.latest is not None else "无文件"
        print(f"{folder}　{report.files} 个文件，合计 {sum(report.sizes.values()):,} 字节，最近修改 {last}")
        for name, size in report.sizes.most_common(10):
            print(f"  {size / 2**20:12.2f} MiB　{name}")
        for path in report.links:
            print(f"  未进入链接或重解析点 {path}")
        for error in report.errors:
            print(error, file=sys.stderr)
        incomplete |= bool(report.errors or report.links)
    return int(incomplete)


if __name__ == "__main__":
    raise SystemExit(main())
