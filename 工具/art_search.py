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


def skill_paths(root):
    """Only the workbench's own family of skills participates in routing."""
    yield root / SKILL
    yield from sorted((root / SKILL).parents[1].glob("unity-art-*/SKILL.md"))


def routes(body):
    """Each skill owns its task words and the links that implement them."""
    for row in body.splitlines():
        if row.startswith("|") and not row.startswith(("| 任务 |", "| ---")):
            cells = row.strip("| ").split("|")
            if len(cells) != 2:
                raise ValueError(f"任务表应为两列 {row}")
            labels = [s.strip() for s in cells[0].split("、")]
            links = LINK.findall(cells[1])
            if not all(labels) or not links:
                raise ValueError(f"任务名或规范入口缺失 {row}")
            yield labels, links


def task_table(root):
    for path in skill_paths(root):
        if path.resolve() != path:
            raise ValueError(f"技能路径重定向 {path}")
        key = path.relative_to(root).as_posix()
        for names, links in routes(path.read_text(encoding="utf-8-sig")):
            yield key, names, links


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
            try:
                record = [digest, list(sections(data.decode("utf-8-sig")))]
            except UnicodeDecodeError as error:
                raise ValueError(f"{key} 无法读取为 UTF-8，字节位置 {error.start}") from error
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
    ("灯光", "打光", "光照"), ("授权", "许可", "权限"), ("声音", "原声"),
)


def folded(text):
    return re.sub(r"\s+", "", normalize("NFKC", text).casefold())


def word_pattern(word):
    if word.isascii() and word.isalpha():
        return r"(?<![a-z])" + re.escape(word) + r"(?![a-z])"
    if word == "读招":
        return r"读招(?!牌)"
    return re.escape(word)


def task_words(task, labels):
    """Prefer the specific phrase at each position, e.g. 2D关卡 over 关卡."""
    # Ignore spaces inside 2D 角色 but keep the break between UI and VFX.
    source = normalize("NFKC", task).casefold()
    compact = folded(re.sub(r"(?<=[a-z])\s+(?=[a-z])", "·", source))
    names = sorted(set(map(folded, labels)), key=lambda s: (-len(s), s))
    pattern = "|".join(map(word_pattern, names))
    return set(re.findall(pattern, compact)) if pattern else set()


def gameplay_actor_2d(compact, words):
    """A request for a game actor can imply movement even without the word 动画."""
    if not re.search(r"2d|二维", compact):
        return False
    # Showing a character on a menu or depicting one in an icon is a different job.
    if re.search(r"静态|盘点|菜单|立绘|头像|图标|三视图|设定图|肖像|首领舞台|血条|界面|hud|ui", compact):
        return False
    action = words & {"动作", "动画", "走跑", "跑步", "走路", "连击动作", "2d动作", "2d动画"}
    if not action and re.search(r"音效|特效|拖尾|配音|原画|分件|贴图|背景|场景画", compact):
        return False
    if re.search(r"主角|玩家角色|2d玩家|敌人|敌方|小怪|小兵|怪物|精英怪|首领|boss|队友|友军|npc|路人", compact):
        return True
    return bool(re.search(r"人物|角色", compact) and
                (action or re.search(r"游戏|实机|场内|可控|可操控|可操作|可操纵|可玩|移动|战斗|攻击|受击", compact)))


def matched_words(table, task):
    common = [n for key, names, _ in table if key == SKILL for n in names]
    labels = [n for key, names, _ in table if key != SKILL for n in names]
    # A specific topic like 地图返工 must still pick up the common 返工 workflow.
    words = task_words(task, common) | task_words(task, labels)
    # Combine separate character and motion cues. "2D 游戏" alone also covers UI or scenery.
    artwork = words & {"原画分件", "原画拆件", "分层位图", "立绘", "2d角色", "2d人物",
                       "位图角色", "svg角色", "2d骨骼"}
    motion = words & {"动作", "动画", "待机", "走跑", "跑步", "连击动作"}
    compact = folded(task)
    bake = re.search(r"骨骼(?:动画)?烘焙|局部烘焙", compact)
    deform = "静态" not in compact and re.search(r"局部形变|局部变形", compact)
    if (artwork and (motion or deform)) or (bake and (artwork or "2d" in words)):
        words.add("2d混合动画")
    if gameplay_actor_2d(compact, words):
        words.update({"2d实机角色动作", "2d混合动画"})
    return words


def select_routes(table, words, limited=False):
    for key, names, links in table:
        hits = words.intersection(map(folded, names))
        if not hits:
            continue
        if limited:
            links = [(label, ref) for label, ref in links
                     if not ref.startswith("../../../规范/UI动效与转场.md")]
            # A static character alone doesn't imply a request for skeletal animation.
            if hits <= {"2d角色", "2d人物"}:
                links = [(label, ref) for label, ref in links if not ref.endswith("#2d-角色动作选型")]
        if links:
            yield key, names, links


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
    return [(word, re.compile("|".join(map(word_pattern, aliases)), re.I))
            for aliases, word in groups.items()]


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


def practice_notes(root):
    """Use the topic column only. A research note can also link to a local experiment."""
    notes = set()
    for row in (root / "knowledge/README.md").read_text(encoding="utf-8-sig").splitlines():
        topic = row.split("|", 2)
        if len(topic) == 3 and topic[1].strip().startswith("练习 ·"):
            link = LINK.search(topic[1])
            if link:
                notes.add("knowledge/" + unquote(link[2].split("#")[0]))
    return notes


def ranked(index, groups, project=None, practices=()):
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
        navigation = key.startswith(".agents/skills/") or key in ("README.md", "示例/README.md") or (
            key.count("/") == 1 and key.endswith("/README.md"))
        return not navigation, rank[0], bool(local), primary, rank[1:], key not in practices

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


def route_lines(root, index, selected):
    seen = set()
    for skill, _, links in selected:
        for label, ref in links:
            if ref in seen:
                continue
            seen.add(ref)
            url, _, fragment = unquote(ref).partition("#")
            key = (root / skill).parent.joinpath(url).resolve().relative_to(root).as_posix()
            parts = index.get(key, (None, []))[1]
            line = next((n for n, title, _ in parts if not fragment or slug(title) == fragment), None)
            if not line:
                raise ValueError(f"任务入口失效 {ref}，请运行 check")
            yield f"{key}:{line} · {label}"


def card_links(root, card, specs, index):
    """Follow the handoff and evidence on the same card row as the selected spec."""
    links = {item[0]: [] for item in specs}
    if card not in index or not specs:
        return links
    for line in (root / card).read_text(encoding="utf-8-sig").splitlines():
        refs = [unquote(path).split("#")[0] for _, path in LINK.findall(line)]
        for spec in links:
            if not any(ref.endswith("/" + spec) for ref in refs):
                continue
            for ref in refs:
                if ref.endswith(".md") and not re.match(r"^[/\\]|^[\w+.-]+:", ref):
                    key = Path(os.path.normpath(Path(card).parent / ref)).as_posix()
                    if key in index:
                        links[spec].append(key)
    return links


def project_specs(candidates, topics):
    """Preserve the best asset match, then cover explicitly named disciplines."""
    if not candidates:
        return []
    specs = candidates[:1]
    if len(topics) <= 1:
        if len(candidates) > 1 and candidates[1][1][:2] == specs[0][1][:2]:
            specs.append(candidates[1])
        return specs
    for topic in topics:
        patterns = terms(topic)
        named = next((item for item in candidates
                      if any(p.search(Path(item[0]).stem) for _, p in patterns)), None)
        if named and named not in specs:
            specs.append(named)
    return specs


def project_context(root, index, project, rule, groups, topics, order):
    """List the most relevant spec, source and follow-up for each module."""
    related = set()
    yield f"项目 · {project}"
    if rule:
        yield f"AGENTS.md:{rule[0]} · {rule[2]}"
    card = f"项目/{project}/项目卡.md"
    yield card if card in index else "未找到项目卡，先核对实际工程和权限。"
    local = dict(scoped(index, project))
    rules = {k: v for k, v in local.items() if k.startswith("spec/")}
    specs = project_specs(ranked(rules, groups), topics)
    for item in specs:
        yield "现行 · " + result_text(item, index, compact=True)
    if not specs:
        yield "未命中现行规格，回查项目约定和原件。"
    links = card_links(root, card, specs, index)
    sources = {k: v for k, v in local.items() if k.startswith("项目/") and k != card}
    requested = {k for row in links.values() for k in row if k in sources}
    handoffs = ranked({k: sources[k] for k in sorted(requested)} if requested else sources, groups)
    shown = set()
    for row in links.values():
        related.update(row)
        linked = [k for k in row if k.startswith(f"项目/{project}/") and k != card]
        if linked:
            item = next((r for r in handoffs if r[0] in linked), None)
            item = item or ranked({linked[0]: index[linked[0]]}, [])[0]
            if item[0] not in shown:
                yield "原件入口 · " + result_text(item, index, compact=True)
                shown.add(item[0])
    if not shown and handoffs:
        yield "原件入口 · " + result_text(handoffs[0], index, compact=True)
    modules = {Path(r[0]).stem for r in specs}
    # A follow-up in a matching module may only mention the asset name.
    history = {k: v for k, v in local.items() if k.startswith("change/")
               and (not modules or Path(k).parent.name in modules)}
    changes = chronological(ranked(history, [] if modules else groups), order)
    if len(modules) > 1:
        # Each module gets its latest change, even on a busy publication day.
        latest = {}
        for item in changes:
            latest.setdefault(Path(item[0]).parent.name, item)
        changes = list(latest.values())
    else:
        changes = changes[:2]
    for item in changes:
        yield "相关变更 · " + result_text(item, index, compact=True)

    return related


def context(root, index, project, rule, phrase, table, order):
    words = matched_words(table, phrase)
    limited = bool(re.search(r"静态|[只仅](?:做)?盘点", phrase) and not
                   re.search(r"动效|转场|翻页|切换|(?:UI|菜单|界面|按钮)动画", phrase, re.I))
    selected = list(select_routes(table, words, limited))
    # The first word in each specialty's table names its subject for project lookup.
    subjects = {}
    for key, names, _ in table:
        subjects.setdefault(key, names[0])
    topics = list(dict.fromkeys(subjects[k] for k, _, _ in selected if k != SKILL))
    labels = list(dict.fromkeys(n for _, names, _ in table for n in names if folded(n) in words))
    groups = terms(" ".join([phrase, *topics]), labels)
    related = set()
    if project:
        related = yield from project_context(root, index, project, rule, groups, topics, order)

    yield "开工 · 核对项目要求、工程原件和授权。按 规范/美术工作.md#参考选择标准 选质量标杆。"
    yield "对标 · 优先筛选外部成熟作品，核对用途、风格、完成度、原件与多人反馈。练习只供排错，缺少合格标杆时注明缺口。"
    if "盘点" in words:
        yield "盘点 · 模板/资产盘点.md · 分列候选、依赖、许可、差距和待试装项，按委托范围止步。"
    for skill in dict.fromkeys(k for k, _, _ in selected if k != SKILL):
        yield "技能 · " + skill
    targets = list(route_lines(root, index, selected))
    if not targets:
        targets = [result_text(item, index, compact=True) for item in ranked(
            {k: v for k, v in index.items() if k.startswith("规范/")}, groups)[:2]]
    for target in targets or [f"{SKILL} · 未命中品类，请核对任务表"]:
        yield "专项 · " + target
    # Do not let implicit subject names drown out the reported symptom.
    if limited:
        method_groups = terms(" ".join(sorted(words - {"ui", "2d", "界面", "菜单", "盘点"})))
    else:
        method_groups = terms(phrase, labels)
    practices = practice_notes(root)
    knowledge = {k: v for k, v in scoped(index, project or "工作台", shared=True)
                 if k.startswith("knowledge/") and k not in practices}
    methods = ranked(knowledge, method_groups, project) if method_groups else []
    methods.sort(key=lambda item: item[0] not in related)
    for item in methods[:2]:
        yield "方法线索 · " + result_text(item, index, compact=True)


def query(root, documents, args, rule):
    project = args.project
    if not re.search(r"[\w-]", args.query) and (args.command != "recent" or args.query):
        raise ValueError("请输入有效的检索词或任务名")
    if args.command != "context" and args.limit < 1:
        raise ValueError("返回条数必须为正整数")
    table = list(task_table(root))
    # Never replace the shared full-text cache with a partial project index.
    index = build_index(root, documents, args.command != "context" and not args.no_cache)
    order = ["change/" + unquote(path) for _, path in LINK.findall(
        (root / "change/README.md").read_text(encoding="utf-8-sig"))]
    if args.command == "context":
        yield from context(root, index, project, rule, args.query, table, order)
        return
    labels = list(dict.fromkeys(word for _, names, _ in table for word in names))
    groups = terms(args.query, labels)
    practices = practice_notes(root) if args.command == "find" else set()
    selected = dict(scoped(index, project, args.command == "find"))
    if args.command == "find" and rule:
        selected["AGENTS.md"] = [index["AGENTS.md"][0], [rule]]
    if args.command == "recent":
        selected = {k: v for k, v in selected.items() if k.startswith("change/")}
    hits = ranked(selected, groups, project, practices)
    if args.command == "recent":
        hits = chronological(hits, order)
    if not hits:
        yield "未命中，请核对项目代号、模块或检索词。"
    for item in hits[:args.limit]:
        result = result_text(item, index, args.sha256)
        if args.command == "find":
            if item[0] in practices or item[0].startswith("change/独立练习/"):
                result += " · 练习复盘，仅供查方法"
            elif item[0].startswith("示例/"):
                result += " · 示例，仅供查方法"
            elif item[0].startswith("change/"):
                result += " · 历史记录，现行要求查 spec"
        yield result
