"""Unity 美术工作台的本地文档工具。仅 new 写入在制资料。"""

import argparse
from functools import cache
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = {
    "视觉": "设计/视觉基准.md",
    "2D": "设计/2D原画与精灵.md",
    "UI": "设计/界面与图标.md",
    "转场": "设计/UI动效与转场.md",
    "3D": "设计/3D角色与道具.md",
    "场景": "设计/场景与灯光.md",
    "材质": "设计/材质与贴图.md",
    "动作": "设计/动作与绑定.md",
    "特效": "设计/特效.md",
    "盘点": "资产盘点.md",
    "核对": "交付核对.md",
}
LAYERS = ("spec", "change", "knowledge")
PROJECT_ROW = re.compile(r"^\s*\|\s*\[[^\]]+\]\(([^/\\()]+)/项目卡\.md\)\s*\|([^|]*)\|")


def validate_name(value):
    """Use a single portable directory name, never a path."""
    if (not re.fullmatch(r"[\w -]{1,80}", value) or value.strip() != value
            or re.fullmatch(r"con|prn|aux|nul|(?:com|lpt)[1-9¹²³]", value, re.I)):
        raise ValueError(f"无效目录名 {value!r}，请用中文、字母、数字、下划线或连字符。")


def resolve_project(root, name):
    """Resolve only explicit aliases from the project index, never guess among matches."""
    validate_name(name)
    index = root / "项目/README.md"
    if index.is_symlink() or index.resolve() != index:
        raise ValueError(f"拒绝通过重定向路径读取项目索引 {index}")
    if not index.exists():
        return name
    matches = set()
    for line in index.read_text(encoding="utf-8-sig").splitlines():
        row = PROJECT_ROW.match(line)
        if not row:
            continue
        project, aliases = row.groups()
        names = [project, *re.findall(r"`([^`]+)`", aliases)]
        if any(n.casefold() == name.casefold() for n in names):
            validate_name(project)
            matches.add(project)
    if len(matches) > 1:
        raise ValueError(f"工程名 {name} 对应多个项目，请使用正式代号：{'、'.join(sorted(matches))}")
    if not matches:
        return name
    project = matches.pop()
    if not (root / "项目" / project / "项目卡.md").is_file():
        raise ValueError(f"索引中的 {project} 缺少项目卡，请先核对项目位置")
    return project


def new(root, project, subject, kinds):
    project = resolve_project(root, project)
    validate_name(subject)
    if project == "工作台":
        raise ValueError("工作台是制度档案保留名，请填写实际项目代号。")
    if not kinds or any(k not in TEMPLATES for k in kinds):
        raise ValueError("请选择有效的模板。")
    base = root / "项目" / project
    card = base / "项目卡.md"
    dest = base / "制作" / subject
    # Do not follow an existing junction or symlink into an asset directory.
    for path in (base.parent, base, card, dest.parent, dest):
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"拒绝通过重定向路径创建资料 {path}")
    if dest.exists() or (card.exists() and not card.is_file()):
        raise FileExistsError(f"已有同名资料，未覆盖 {dest if dest.exists() else card}")

    # Read everything before creating any work in progress.
    sources = [TEMPLATES[k] for k in dict.fromkeys(kinds)]
    if not card.exists():
        sources.insert(0, "项目卡.md")
    files = {}
    for source in sources:
        template = root / "模板" / source
        content = template.read_text(encoding="utf-8-sig")
        target = card if source == "项目卡.md" else dest / Path(source).name
        # Preserve links back to workbench references when a draft changes depth.
        for folder in ("规范", "示例"):
            old = Path(os.path.relpath(root / folder, template.parent)).as_posix()
            new_path = Path(os.path.relpath(root / folder, target.parent)).as_posix()
            content = content.replace(f"]({old}/", f"]({new_path}/")
        files[target] = content.replace("【项目】", project).replace("【主题】", subject)
    dest.mkdir(parents=True, exist_ok=False)
    for target, content in files.items():
        with target.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
    return dest


LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
LINES = re.compile(r"L(\d+)(?:-L?(\d+))?")
RULE = re.compile(r"^## (R[1-9]\d*)\b", re.M)
PLACEHOLDER = re.compile("【[^】\n]+】")


def documents(root):
    """Only walk the workbench documents, never the legacy art or production trees."""
    yield root / "README.md"
    yield root / "AGENTS.md"
    yield root / ".agents/skills/unity-art/SKILL.md"
    yield root / "工具/README.md"
    yield root / "项目/README.md"
    yield from (root / "项目").glob("*/项目卡.md")
    for folder in ("规范", "模板", "示例", *LAYERS):
        if folder in (*LAYERS, "模板"):
            yield root / folder / "README.md"
        yield from (root / folder).rglob("*.md")


def local_links(root, document, body, issues, notices=None, resolve=Path.resolve):
    """Inspect ordinary relative Markdown links, including #L12-L15 anchors."""
    fenced = False
    for number, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for ref in LINK.findall(line):
            url, _, fragment = ref.strip().partition("#")
            if re.match(r"^[A-Za-z][\w+.-]*:|^[/\\]", url):
                continue
            target = resolve(document.parent / unquote(url)) if url else document
            if not target.is_relative_to(root):
                continue
            location = f"{document.relative_to(root)}:{number}"
            if not target.exists():
                if target == root / ".codex/config.toml" and (root / ".codex/config.example.toml").is_file():
                    if notices is not None:
                        notices.add("未配置本机 MCP。需要时请参考 .codex/config.example.toml。")
                    continue
                issues.append(f"{location} 缺少链接目标 {ref}")
                continue
            if target.suffix.lower() == ".log":
                issues.append(f"{location} 运行日志不会随仓库交付，请改用可复查的摘录 {ref}")
            match = LINES.fullmatch(fragment)
            if match and target.is_file() and target.suffix.lower() in (".md", ".txt", ".xml", ".py", ".cs"):
                start, end = match.groups()
                with target.open(encoding="utf-8-sig") as source:
                    length = sum(1 for _ in source)
                if not 1 <= int(start) <= int(end or start) <= length:
                    issues.append(f"{location} 行号越界 {ref}")
            yield target


def check(root, notices=None):
    issues, graph = [], {}
    # Shared references recur across documents. Re-resolve them on the next check.
    resolve = cache(Path.resolve)
    pending = sorted(set(documents(root)), reverse=True)
    while pending:
        path = pending.pop()
        if path in graph:
            continue
        if not path.is_file() or not resolve(path).is_relative_to(root):
            issues.append(f"缺少工作台文档或路径越界 {path.relative_to(root)}")
            continue
        body = path.read_text(encoding="utf-8-sig")
        graph[path] = set(local_links(root, path, body, issues, notices, resolve))
        rel = path.relative_to(root)
        if rel.parts[0] == "项目" and path.name == "项目卡.md":
            # Inspect the handoff documents linked by the card without crawling asset trees.
            pending.extend(sorted(t for t in graph[path]
                                  if t.name == "README.md" and t.is_relative_to(path.parent)))
        if rel.parts[0] not in LAYERS or len(rel.parts) < 3:
            continue
        if PLACEHOLDER.search(body):
            issues.append(f"{rel} 正式档案残留模板字段")
        if rel.parts[0] == "spec":
            ids = RULE.findall(body)
            if len(ids) != len(set(ids)):
                issues.append(f"{rel} 规则编号重复")
            if ids and not any(t.is_relative_to(root / "change" / rel.parts[1])
                               and t.suffix == ".md" for t in graph[path]):
                issues.append(f"{rel} 缺少同项目变更链接")

    # A module index may link to its own subpages. Cycles do not hide orphans.
    for layer in LAYERS:
        folder = root / layer
        seen, todo = set(), [folder / "README.md"]
        while todo:
            page = todo.pop()
            if page in seen:
                continue
            seen.add(page)
            todo.extend(t for t in graph.get(page, ()) if t.is_relative_to(folder))
        for page in sorted(graph.keys() - seen):
            if page.is_relative_to(folder):
                issues.append(f"{page.relative_to(root)} 未从本层 README 导航到")
    return len(graph), issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    drafts = commands.add_parser("new", help="建在制资料，保留已有项目卡")
    drafts.add_argument("project", metavar="代号")
    drafts.add_argument("subject", metavar="主题")
    drafts.add_argument("kinds", nargs="+", choices=TEMPLATES, help="可选多个模板")
    commands.add_parser("check", help="只读检查文档和档案导航")
    options = parser.parse_args()
    try:
        if options.command == "new":
            path = new(ROOT, options.project, options.subject, options.kinds)
            print(f"已新建 {path}。新项目填写项目卡后，在项目/README.md 增加入口。")
            return 0
        notices = set()
        count, issues = check(ROOT, notices)
        for notice in sorted(notices):
            print(notice)
        for issue in issues:
            print(issue, file=sys.stderr)
        print(f"已检查 {count} 份文档，发现 {len(issues)} 个结构问题。")
        return int(bool(issues))
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
