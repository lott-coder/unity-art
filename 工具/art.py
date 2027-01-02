"""Unity 美术工作台的本地工具。检索只更新可重建缓存，new 写入在制资料，SVG 预检只读。"""

import argparse
from dataclasses import dataclass
from functools import cache
import os
from pathlib import Path
import re
import subprocess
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
    "声音": "设计/声音.md",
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
LINE_SOURCES = {".md", ".txt", ".xml", ".py", ".cs", ".sha256", ".tsv", ".csv",
                ".json", ".html", ".shader", ".prefab", ".anim"}
CACHE_DIRS = {".git", ".vector-index", ".task-index", "__pycache__", ".pytest_cache"}
RULE = re.compile(r"^## (R[1-9]\d*)\b", re.M)
PLACEHOLDER = re.compile("【[^】\n]+】")


@dataclass
class CheckStats:
    workbench: int = 0
    links: int = 0
    local_only: int = 0


def repository_markdown(root, notices=None):
    """Inventory existing Markdown in this checkout, independent of the search index."""
    if (root / ".git").exists():
        try:
            listing = subprocess.run(
                ["git", "--no-optional-locks", "ls-files", "--cached", "--others",
                 "--exclude-standard", "-z", "--", ":(icase)*.md"],
                cwd=root, capture_output=True, check=True,
            )
        except FileNotFoundError:
            if notices is not None:
                notices.add("找不到 Git，改用目录扫描，可能包括被 Git 忽略的资料。")
        except subprocess.CalledProcessError as error:
            reason = error.stderr.decode("utf-8", errors="replace").strip()
            raise ValueError(f"无法读取仓库文档清单，{reason}") from error
        else:
            # Deleted paths can still be in the Git index. Validate the live worktree.
            for name in listing.stdout.decode("utf-8").split("\0"):
                if not name:
                    continue
                rel = Path(name)
                if rel.is_absolute() or ".." in rel.parts or CACHE_DIRS.intersection(rel.parts):
                    continue
                path = root / rel
                if path.is_file() and not path.is_symlink() and path.resolve() == path:
                    yield path
            return

    # Exported workspaces and test fixtures can lack Git metadata.
    def fail(error):
        raise error

    for folder, dirs, files in os.walk(root, onerror=fail, followlinks=False):
        parent = Path(folder)
        dirs[:] = [name for name in dirs if name not in CACHE_DIRS
                   and not (parent / name).is_symlink() and (parent / name).resolve() == parent / name]
        for name in files:
            if name.lower().endswith(".md") and not name.startswith("~$"):
                path = parent / name
                if path.is_file() and not path.is_symlink() and path.resolve() == path:
                    yield path


def documents(root):
    """Only walk the workbench documents, never the legacy art or production trees."""
    from art_search import skill_paths

    yield root / "README.md"
    yield root / "AGENTS.md"
    for skill in skill_paths(root):
        yield skill
        yield skill.with_name("tasks.md")
    yield root / "工具/README.md"
    yield root / "项目/README.md"
    yield from (root / "项目").glob("*/项目卡.md")
    for folder in ("规范", "模板", "示例", *LAYERS):
        if folder in (*LAYERS, "模板"):
            yield root / folder / "README.md"
        yield from (root / folder).rglob("*.md")


def local_links(root, document, body, issues, notices=None, resolve=Path.resolve, anchors=None,
                markdown_only=False, stats=None, catalog=()):
    """Inspect ordinary relative Markdown links, including #L12-L15 anchors."""
    from art_search import link_lines

    for number, refs in link_lines(body):
        for _, ref in refs:
            url, _, fragment = ref.strip().partition("#")
            url = unquote(url.partition("?")[0])
            fragment = unquote(fragment)
            if re.match(r"^[A-Za-z][\w+.-]*:|^[/\\]", url):
                continue
            if markdown_only and not url.lower().endswith(".md"):
                continue
            target = resolve(document.parent / url) if url else document
            if not target.is_relative_to(root):
                continue
            if stats is not None:
                stats.links += 1
            location = f"{document.relative_to(root)}:{number}"
            if not target.exists():
                if target in catalog:
                    if stats is not None:
                        stats.local_only += 1
                    continue
                if target == root / ".codex/config.toml" and (root / ".codex/config.example.toml").is_file():
                    if notices is not None:
                        notices.add("未配置本机 MCP。需要时请参考 .codex/config.example.toml。")
                    continue
                issues.append(f"{location} 缺少链接目标 {ref}")
                continue
            if target.suffix.lower() == ".log":
                issues.append(f"{location} 运行日志不会随仓库交付，请改用可复查的摘录 {ref}")
            match = LINES.fullmatch(fragment)
            if match and target.is_file() and target.suffix.lower() in LINE_SOURCES:
                start, end = match.groups()
                with target.open("rb") as source:
                    length = sum(1 for _ in source)
                if not 1 <= int(start) <= int(end or start) <= length:
                    issues.append(f"{location} 行号越界 {ref}")
            elif (anchors and fragment and not match and target.suffix.lower() == ".md"
                  and target.is_file() and fragment not in anchors(target)):
                issues.append(f"{location} 缺少 Markdown 章节 {ref}")
            yield target


def context_documents(root, project, include_experience=False):
    """Limit context to sources that can appear on its reading list."""
    yield from (root / "规范").rglob("*.md")
    if include_experience:
        yield from (root / "knowledge/工作台").rglob("*.md")
    if project:
        yield root / "项目" / project / "项目卡.md"
        for folder in LAYERS:
            if folder == "knowledge" and not include_experience:
                continue
            yield from (root / folder / project).rglob("*.md")


def handoff_root(root, page):
    parts = page.relative_to(root).parts
    if len(parts) == 3 and (parts[0] == "spec" or (parts[0] == "项目" and parts[2] == "项目卡.md")):
        return root / "项目" / parts[1]


def handoffs(folder, targets):
    """Keep structural checks and lookup scoped to direct handoffs of the same project."""
    return (t for t in targets if t.suffix.lower() == ".md" and t.is_relative_to(folder))


def search_documents(root, pages=None):
    """Follow direct handoffs without crawling production or asset directories."""
    resolve = cache(Path.resolve)
    if pages is None:
        pages = documents(root)
    for path in pages:
        yield path
        folder = handoff_root(root, path)
        if folder and path.is_file() and resolve(path) == path:
            body = path.read_text(encoding="utf-8-sig")
            yield from handoffs(folder, local_links(root, path, body, [], resolve=resolve, markdown_only=True))


def check(root, notices=None, *, stats=None, docs_only=False):
    """Check workbench structure and all repository links. Leave search scope unchanged."""
    from art_search import SKILL, headings, routes, sections, skill_paths, slug
    from art_stages import check_declarations

    issues, graph = [], {}
    if stats is None:
        stats = CheckStats()
    stats.links = 0
    stats.local_only = 0
    local_assets = set()
    if docs_only:
        from art_archive import read_catalog
        local_assets = read_catalog(root)

    @cache
    def read_page(path):
        try:
            return path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            issues.append(f"{path.relative_to(root)} 无法读取 UTF-8 文档，{error}")
            return ""

    @cache
    def anchor_set(path):
        return {slug(title) for _, title in headings(read_page(path))}

    # Shared references recur across documents. Re-resolve them on the next check.
    resolve = cache(Path.resolve)

    def check_links(path):
        return set(local_links(root, path, read_page(path), issues, notices, resolve, anchor_set,
                               stats=stats, catalog=local_assets))

    pending = sorted(set(documents(root)), reverse=True)
    guides = {p for p in pending if p.is_relative_to(root / "规范")}
    guide_sections = {}
    while pending:
        path = pending.pop()
        if path in graph:
            continue
        if not path.is_file() or not resolve(path).is_relative_to(root):
            issues.append(f"缺少工作台文档或路径越界 {path.relative_to(root)}")
            continue
        body = read_page(path)
        graph[path] = check_links(path)
        rel = path.relative_to(root)
        if path in guides:
            guide_sections[rel.as_posix()] = list(sections(body))
        if rel.parts[:2] == (".agents", "skills") and path.name == "SKILL.md":
            if f"name: {path.parent.name}" not in body.splitlines():
                issues.append(f"{rel} 技能名与目录不符")
            if path.with_name("tasks.md") not in graph[path]:
                issues.append(f"{rel} 缺少同目录任务表入口")
        if rel.parts[:2] == (".agents", "skills") and path.name == "tasks.md":
            try:
                table = list(routes(body))
                targets = (resolve(path.parent / unquote(ref.split("#")[0]))
                           for _, links in table for _, ref in links)
                if not table or any(target not in guides for target in targets):
                    issues.append(f"{rel} 任务表缺失或未指向执行规范")
            except ValueError as error:
                issues.append(f"{rel} {error}")
        if rel.as_posix() == "spec/工作台/美术协作.md":
            for number, section in zip(RULE.findall(body), re.split(r"^## R\d+\b", body, flags=re.M)[1:]):
                if not any(ref.startswith(("../../规范/", "../../工具/", "../../AGENTS.md"))
                           for ref in LINK.findall(section)):
                    issues.append(f"{rel} {number} 缺少对应执行入口")
        folder = handoff_root(root, path)
        if folder:
            pending.extend(sorted(handoffs(folder, graph[path])))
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

    issues.extend(check_declarations(root, skill_paths(root), guide_sections))
    home = root / SKILL
    for path in skill_paths(root):
        if path == home:
            continue
        if path not in graph.get(home, ()):
            issues.append(f"{path.relative_to(root)} 未从总入口导航到")
        if home not in graph.get(path, ()):
            issues.append(f"{path.relative_to(root)} 缺少共用流程入口")

    # The catalogue is a direct map of all guides, including cross-specialty topics.
    catalog = root / "规范/README.md"
    if catalog in guides or any(p.parent != catalog.parent for p in guides):
        if catalog not in graph:
            issues.append("缺少规范目录 规范/README.md")
        else:
            for page in sorted(guides - {catalog} - graph[catalog]):
                issues.append(f"{page.relative_to(root)} 未从规范目录直接导航到")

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
    # Check every other document once, without treating drafts as formal archive entries.
    stats.workbench = len(graph)
    extra = set(repository_markdown(root, notices)) - graph.keys()
    for path in sorted(extra):
        check_links(path)
    return stats.workbench + len(extra), issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    drafts = commands.add_parser("new", help="建在制资料，保留已有项目卡")
    drafts.add_argument("project", metavar="代号")
    drafts.add_argument("subject", metavar="主题")
    drafts.add_argument("kinds", nargs="+", choices=TEMPLATES, help="可选多个模板")
    checks = commands.add_parser("check", help="只读检查工作台结构与全仓库 Markdown 本地链接")
    checks.add_argument("--docs-only", action="store_true", help="仅核对文档，缺失的本地原件须列入清单")
    inspect_svg_cmd = commands.add_parser("inspect-svg", help="只读预检指定 SVG 源稿的矢量与图像结构")
    inspect_svg_cmd.add_argument("files", metavar="源稿.svg", nargs="+", type=Path)
    for command, help_text in (("find", "按关键词找章节"), ("context", "列出任务阅读路径"),
                               ("recent", "按日期查变更")):
        lookup = commands.add_parser(command, help=help_text)
        lookup.add_argument("--project", help="正式代号或唯一旧名")
        lookup.add_argument("--no-cache", action="store_true", help="不读写缓存")
        if command == "context":
            lookup.add_argument("--task", dest="query", required=True, help="任务名，可组合")
            lookup.add_argument("--experience", choices=("auto", "on", "off"), default="auto",
                                help="经验线索：自动按任务判断、主动查阅或关闭。保留本项目依据。")
        else:
            if command == "find":
                lookup.add_argument("query", metavar="关键词")
            else:
                lookup.add_argument("query", metavar="关键词", nargs="?", default="")
            lookup.add_argument("--limit", type=int, default=5, help="最多返回几份，默认 5")
            lookup.add_argument("--sha256", action="store_true", help="附文件原始字节的 SHA256")
    options = parser.parse_args()
    try:
        if options.command == "inspect-svg":
            from art_svg import inspect_svg

            failed = False
            for path in options.files:
                try:
                    print(inspect_svg(path))
                except (ValueError, OSError) as error:
                    print(f"{path} 预检失败，{error}", file=sys.stderr)
                    failed = True
            print("仅核查结构。重开源稿试改关键轮廓，用实际导出件回拼并复查极限姿势。")
            return int(failed)
        if options.command == "new":
            path = new(ROOT, options.project, options.subject, options.kinds)
            print(f"已新建 {path}。新项目填写项目卡后，在项目/README.md 增加入口。")
            return 0
        if options.command != "check":
            from art_search import experience_request, permissions, query

            if options.project is not None:
                options.project = resolve_project(ROOT, options.project)
            options.project, rule = permissions(ROOT, options.project)
            pages = None
            if options.command == "context":
                pages = context_documents(ROOT, options.project, bool(
                    experience_request(options.query, options.experience)))
            for line in query(ROOT, search_documents(ROOT, pages), options, rule):
                print(line)
            return 0
        notices = set()
        stats = CheckStats()
        count, issues = check(ROOT, notices, stats=stats, docs_only=options.docs_only)
        if options.docs_only:
            print(f"仅检查文档。{stats.local_only} 处引用仅核对清单，未验证对应本地原件及行号。")
        for notice in sorted(notices):
            print(notice)
        for issue in issues:
            print(issue, file=sys.stderr)
        print(f"全仓库已检查 {count} 份 Markdown、{stats.links} 个本地引用，"
              f"其中 {stats.workbench} 份纳入工作台结构检查。共发现 {len(issues)} 个问题。")
        return int(bool(issues))
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
