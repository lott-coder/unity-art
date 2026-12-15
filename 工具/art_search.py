"""Local Markdown section lookup for art.py. No Unity files or external services."""

import hashlib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile
from unicodedata import normalize
from urllib.parse import unquote

SKILL = ".agents/skills/unity-art/SKILL.md"
INDEX = ".vector-index/art-sections-v1.json"
LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\n]+)\)")
SCOPE = {"项目", "spec", "change", "knowledge"}


def headings(body):
    """ATX headings outside Markdown code blocks, with one-based line numbers."""
    fenced = False
    for number, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith(("~~~", "```")):
            fenced = not fenced
        if not fenced:
            match = re.match(r"^#{1,6}\s+(.+)", line)
            if match:
                yield number, match[1].strip()


def slug(title):
    title = LINK.sub(r"\1", title).lower()
    return re.sub(r"[^\w -]", "", title).replace(" ", "-")


def routes(body):
    """The skill's two-column table is also the CLI's task map."""
    for row in body.splitlines():
        if row.startswith("|") and "](" in row:
            cells = row.strip("| ").split("|")
            if len(cells) != 2:
                raise ValueError(f"任务表应为两列 {row}")
            labels = [s.strip() for s in cells[0].split("、")]
            links = LINK.findall(cells[1])
            if not all(labels) or not links:
                raise ValueError(f"任务名或规范入口缺失 {row}")
            yield labels, links


def sections(body):
    lines = body.splitlines()
    starts = dict(headings(body))
    if 1 not in starts:
        starts = {1: "", **starts}
    bounds = [*starts, len(lines) + 1]
    for start, stop in zip(bounds, bounds[1:]):
        # Keep visible link labels. Paths in link targets are not supporting evidence.
        excerpt = "\n".join(lines[start - 1:stop - 1])
        yield (start, starts[start], LINK.sub(r"\1", excerpt))


def save_index(path, data):
    path.parent.mkdir(exist_ok=True)
    temp = None
    try:
        with NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as out:
            temp = Path(out.name)
            json.dump(data, out, ensure_ascii=False, separators=(",", ":"))
        os.replace(temp, path)
    finally:
        if temp:
            temp.unlink(missing_ok=True)


def build_index(root, documents, cache=True):
    """Only reuse sections for byte-identical files. Paths come from live inventory."""
    path = root / INDEX
    cache = cache and path.resolve() == path and not path.is_symlink()
    old = {}
    if cache and path.is_file():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(old, dict):
                old = {}
        except (OSError, ValueError):
            pass
    current = {}
    for doc in sorted(set(documents)):
        if not doc.is_file() or doc.resolve() != doc or not doc.is_relative_to(root):
            continue
        key = doc.relative_to(root).as_posix()
        data = doc.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        record = old.get(key)
        if not (isinstance(record, list) and len(record) == 2 and record[0] == digest
                and isinstance(record[1], list) and record[1]
                and all(isinstance(s, list) and len(s) == 3 and isinstance(s[0], int)
                        and isinstance(s[1], str) and isinstance(s[2], str) for s in record[1])):
            record = [digest, list(sections(data.decode("utf-8-sig")))]
        current[key] = record
    if cache and old != current:
        try:
            save_index(path, current)
        except OSError as error:
            print(f"缓存不可写，本次使用内存检索。{error}", file=sys.stderr)
    return current


# Only expand within a concept. Short UI terms need Latin word boundaries.
RELATED = (
    ("脚滑", "滑步", "滑移", "足滑", "脚下发飘"),
    ("跑步", "走跑", "步态", "跑动", "Run"),
    ("菜单", "界面", "UI"), ("转场", "切换", "过渡"),
    ("动作", "动画"), ("角色", "人物"), ("待机", "Idle"),
    ("模型", "建模"), ("特效", "VFX"), ("场景", "关卡"),
    ("灯光", "打光", "光照"), ("授权", "许可", "权限"),
)


def folded(text):
    return re.sub(r"\s+", "", normalize("NFKC", text).casefold())


def terms(query, labels=()):
    """Keep exact phrases and recognize task words in unspaced Chinese requests."""
    words = re.findall(r"[\w-]+", query)
    candidates = [*labels, *(t for group in RELATED for t in group)]
    compact = folded(query)
    recognized = [word for word in candidates if folded(word) in compact
                  and (not word.isascii() or re.search(r"(?<![a-z])" + re.escape(word.casefold())
                                                        + r"(?![a-z])", compact))]
    # Preserve asset names next to task words, e.g. 青禾跑步脚滑.
    if recognized:
        split = "|".join(re.escape(t) for t in sorted(recognized, key=len, reverse=True))
        pieces = re.split(split, query, flags=re.I)
        words += [p for part in pieces for p in re.findall(r"[\w-]{2,}", part)
                  if p not in {"返工", "制作", "优化", "小改"}]
        words += recognized
    groups = {}
    for word in words:
        key = folded(word)
        aliases = next((g for g in RELATED if key in map(folded, g)), (word,))
        groups.setdefault(aliases, word)
    return [(word, re.compile("|".join(
        r"(?<![a-z])" + re.escape(t) + r"(?![a-z])" if t.isascii() and t.isalpha()
        else re.escape(t) for t in aliases), re.I)) for aliases, word in groups.items()]


def score(key, section, groups):
    start, heading, text = section
    name = Path(key).stem
    if key.startswith("change/"):
        name += " " + Path(key).parent.name
    matches = []
    for word, pattern in groups:
        for field, weight in ((heading, 6), (name, 4), (text, 1)):
            found = pattern.search(field)
            if found:
                matches.append((found[0], weight + 2 * (folded(found[0]) == folded(word))))
                break
    if not matches:
        return None

    def hits(line):
        return sum(bool(p.search(line)) for _, p in groups)

    lines = text.splitlines() or [heading]

    # Prefer the observed problem over a repeated chapter heading.
    def relevance(i):
        literal = sum(word.casefold() in lines[i].casefold() for word, _ in groups)
        return hits(lines[i]), literal, i > 0, len(lines[i]) > 25, i

    pos = max(range(len(lines)), key=relevance)
    if not hits(lines[pos]):
        pos = 0
    line = lines[pos].strip(" #*|")
    focus = min((m.start() for _, p in groups if (m := p.search(line))), default=0)
    offset = max(0, focus - 18)
    snippet = ("…" if offset else "") + line[offset:offset + 70]
    if offset + 70 < len(line):
        snippet += "…"
    if key == "AGENTS.md" and line.startswith("《"):
        snippet = line  # Never clip a project-specific authorization condition.
    rank = (len(matches), sum(w for _, w in matches), hits(line))
    return rank, start + pos, heading or name, "、".join(dict.fromkeys(m for m, _ in matches)), snippet


def ranked(index, groups, project=None):
    """At most one result per file. A project's rules take precedence on ties."""
    results = []
    for key, (_, parts) in index.items():
        if groups:
            matches = list(filter(None, (score(key, section, groups) for section in parts)))
            if not matches:
                continue
            best = max(matches, key=lambda m: m[0])
        else:
            line, title, _ = parts[0]
            best = ((0, 0), line, title or Path(key).stem, "", "")
        results.append((key, *best))

    def priority(result):
        key, rank = result[:2]
        primary = key.startswith(("spec/", "规范/", "knowledge/", "项目/")) or key == "AGENTS.md"
        local = project and (key == "AGENTS.md" or key.split("/")[1:2] == [project])
        # A navigation page listing many topics should not outrank the underlying work.
        navigation = key == SKILL or key in ("README.md", "示例/README.md") or (
            key.count("/") == 1 and key.endswith("/README.md"))
        return not navigation, rank[0], bool(local), primary, rank[1:]

    return sorted(results, key=priority, reverse=True)


def chronological(results, order):
    # The changelog, not local filesystem mtimes, orders same-day publications.
    by_path = {p: i for i, p in enumerate(order)}
    dated = [r for r in results if re.match(r"^change/[^/]+/[^/]+/\d{4}-\d\d-\d\d-", r[0])]
    return sorted(dated, key=lambda r: (Path(r[0]).name[:10], -by_path.get(r[0], len(order))),
                  reverse=True)


def result_text(item, index, show_hash=False, compact=False):
    key, _, line, title, matches, snippet = item
    parts = [f"{key}:{line}", title[:55]]
    if matches:
        parts.append(f"命中 {matches}")
    if snippet and snippet != title and not compact:
        parts.append(snippet)
    if show_hash:
        parts.append("SHA256 " + index[key][0])
    return " · ".join(parts)


def scoped(index, project, shared=False):
    for key, entry in index.items():
        pieces = key.split("/")
        if not project or (len(pieces) >= 3 and pieces[0] in SCOPE and pieces[1] == project):
            yield key, entry
        elif shared and key.startswith(("规范/", "knowledge/工作台/")):
            yield key, entry


def permissions(root, project):
    """Handle project exceptions with no card yet, including the old 2DTest name."""
    for n, line in enumerate((root / "AGENTS.md").read_text(encoding="utf-8-sig").splitlines(), 1):
        match = re.match(r"^- \*\*《(.+?)》\*\*(?:（原工作名 `([^`]+)`）)?", line)
        if match and project and folded(project) in [folded(v) for v in match.groups() if v]:
            return match[1], (n, f"{match[1]}制作权限与授权", line[2:].replace("**", ""))
    return project, None


def route_lines(root, index, table, task):
    seen = set()
    for labels, links in table:
        if not any(folded(label) in folded(task) for label in labels):
            continue
        for label, ref in links:
            if ref in seen:
                continue
            seen.add(ref)
            url, _, fragment = unquote(ref).partition("#")
            key = (root / SKILL).parent.joinpath(url).resolve().relative_to(root).as_posix()
            parts = index.get(key, (None, []))[1]
            line = next((n for n, title, _ in parts if not fragment or slug(title) == fragment), None)
            if not line:
                raise ValueError(f"任务入口失效 {ref}，请运行 check")
            yield f"{key}:{line} · {label}"


def card_links(root, card, specs, index):
    """Follow the handoff and evidence on the same card row as the selected spec."""
    if card not in index or not specs:
        return []
    links = []
    for line in (root / card).read_text(encoding="utf-8-sig").splitlines():
        refs = [unquote(path).split("#")[0] for _, path in LINK.findall(line)]
        if any(ref.endswith("/" + item[0]) for ref in refs for item in specs):
            for ref in refs:
                if ref.endswith(".md") and not re.match(r"^[/\\]|^[\w+.-]+:", ref):
                    key = Path(os.path.normpath(Path(card).parent / ref)).as_posix()
                    if key in index:
                        links.append(key)
    return links


def context(root, index, project, rule, task, groups, table, order):
    related = []
    if project:
        yield f"项目 · {project}"
        if rule:
            yield f"AGENTS.md:{rule[0]} · {rule[2]}"
        card = f"项目/{project}/项目卡.md"
        yield card if card in index else "未找到项目卡，先核对实际工程和权限。"
        local = ranked(dict(scoped(index, project)), groups)
        specs = [r for r in local if r[0].startswith("spec/")][:2]
        if len(specs) > 1 and specs[1][1][:2] < specs[0][1][:2]:
            specs.pop()
        for item in specs:
            yield "现行 · " + result_text(item, index, compact=True)
        if not specs:
            yield "未命中现行规格，回查项目约定和原件。"
        related = card_links(root, card, specs, index)
        linked = [k for k in related if k.startswith(f"项目/{project}/") and k != card]
        handoffs = [r for r in local if r[0].startswith("项目/") and r[0] != card]
        if linked:
            handoffs = [r for r in handoffs if r[0] in linked] or ranked({linked[0]: index[linked[0]]}, [])
        if handoffs:
            yield "原件入口 · " + result_text(handoffs[0], index, compact=True)
        modules = {Path(r[0]).stem for r in specs}
        # A follow-up in a matching module may only mention the asset name.
        history = local
        if modules:
            history = ranked({k: v for k, v in scoped(index, project)
                              if k.startswith("change/") and Path(k).parent.name in modules}, [])
        changes = chronological(history, order)
        for item in changes[:2]:
            yield "相关变更 · " + result_text(item, index, compact=True)

    selected = list(route_lines(root, index, table, task))
    yield "开工 · 核对工程原件和授权，按 规范/美术工作.md#参考选择标准 筛选用途、风格、质量与证据，再按共同条件复验。"
    if not selected:
        selected = [result_text(item, index, compact=True) for item in ranked(
            {k: v for k, v in index.items() if k.startswith("规范/")}, groups)[:2]]
    for target in selected or [f"{SKILL} · 未命中品类，请核对任务表"]:
        yield "专项 · " + target
    knowledge = {k: v for k, v in scoped(index, project or "工作台", shared=True)
                 if k.startswith("knowledge/")}
    evidence = ranked(knowledge, groups)
    evidence.sort(key=lambda item: item[0] not in related)
    for item in evidence[:2]:
        yield "经验 · " + result_text(item, index, compact=True)


def query(root, documents, args):
    project, rule = permissions(root, args.project)
    table = list(routes((root / SKILL).read_text(encoding="utf-8-sig")))
    labels = [word for names, _ in table for word in names]
    phrase = args.query
    if args.command == "context":
        for names, _ in table:
            if names[0] in ("动作", "UI", "特效", "声音") and any(folded(n) in folded(phrase) for n in names):
                phrase += " " + names[0]
    groups = terms(phrase, labels)
    if not groups and (args.command != "recent" or args.query):
        raise ValueError("请输入有效的检索词或任务名")
    if args.command != "context" and args.limit < 1:
        raise ValueError("返回条数必须为正整数")
    index = build_index(root, documents, not args.no_cache)
    order = ["change/" + unquote(path) for _, path in LINK.findall(
        (root / "change/README.md").read_text(encoding="utf-8-sig"))]
    if args.command == "context":
        yield from context(root, index, project, rule, args.query, groups, table, order)
        return
    selected = dict(scoped(index, project, args.command == "find"))
    if args.command == "find" and rule:
        selected["AGENTS.md"] = [index["AGENTS.md"][0], [rule]]
    if args.command == "recent":
        selected = {k: v for k, v in selected.items() if k.startswith("change/")}
    hits = ranked(selected, groups, project)
    if args.command == "recent":
        hits = chronological(hits, order)
    if not hits:
        yield "未命中，请核对项目代号、模块或检索词。"
    for item in hits[:args.limit]:
        yield result_text(item, index, args.sha256)
