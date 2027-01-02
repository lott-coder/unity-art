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

from art_scope import (DESIGN, FIXED_OUTFIT, HUMAN_FORM, MODEL_POSE, MOTION,
                       PERSON, PLAYER_CONTROL, Delivery, specialty)
from art_stages import stage_lines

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


def link_lines(body):
    """Use the same Markdown links in lookups and in structural checks."""
    fenced = False
    for number, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced and "](" in line:
            yield number, LINK.findall(re.sub(r"`[^`]*`", "", line))


def document_links(root, key, allowed):
    """Only follow indexed, relative paths. Never open a destination from Markdown."""
    parent = Path(key).parent
    body = (root / key).read_text(encoding="utf-8-sig")
    for line, refs in link_lines(body):
        row = []
        for label, ref in refs:
            path, _, anchor = unquote(ref.strip()).partition("#")
            if not path or re.match(r"^[/\\]|^[\w+.-]+:", path):
                continue
            target = Path(os.path.normpath(parent / path)).as_posix()
            if target in allowed:
                row.append((label, target, anchor))
        if row:
            yield line, row


def slug(title):
    title = LINK.sub(r"\1", title).lower()
    return re.sub(r"[^\w -]", "", title).replace(" ", "-")


def skill_paths(root):
    """Only the workbench's own family of skills participates in routing."""
    yield root / SKILL
    yield from sorted((root / SKILL).parents[1].glob("unity-art-*/SKILL.md"))


def task_subject(body):
    subjects = re.findall(r"^项目主题[：:][ \t]*(\S+)[ \t]*$", body, re.M)
    if len(subjects) != 1:
        raise ValueError("任务表须有唯一的项目主题")
    return subjects[0]


def routes(body):
    """Only parse the dedicated two-column table, never the skill's prose."""
    task_subject(body)
    rows = iter(body.splitlines())
    header = next((row for row in rows if row.startswith("| 任务 |")), None)
    if not header or not re.fullmatch(r"\|\s*-{3,}\s*\|\s*-{3,}\s*\|", next(rows, "")):
        raise ValueError("任务表缺少两列表头")
    for row in rows:
        if not row.strip():
            continue
        cells = row.strip("| ").split("|")
        if not row.startswith("|") or len(cells) != 2:
            raise ValueError(f"任务表应为两列 {row}")
        labels = [s.strip() for s in cells[0].split("、")]
        links = LINK.findall(cells[1])
        if not all(labels) or not links:
            raise ValueError(f"任务名或规范入口缺失 {row}")
        yield labels, links


def task_table(root):
    for path in skill_paths(root):
        tasks = path.with_name("tasks.md")
        if path.resolve() != path or tasks.resolve() != tasks:
            raise ValueError(f"技能或任务表路径重定向 {path}")
        key = path.relative_to(root).as_posix()
        for names, links in routes(tasks.read_text(encoding="utf-8-sig")):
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
    ("脚滑", "滑步", "滑移", "足滑", "脚下发飘", "脚底打滑", "脚底发滑", "脚打滑"),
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


GAME_ROLES = re.compile(r"主角|男主|女主|英雄|战士|弓手|剑士|玩家角色|2d玩家|敌人|敌方|小怪|小兵|怪物|精英怪|首领|boss|队友|友军|npc|路人")
ACTOR_TASKS = {"2d实机角色本体", "2d实机角色分件", "2d实机角色动作", "2d战斗动作", "2d战斗动画"}
SIDE_VIEW = re.compile(r"横版|横板|侧视|横向卷轴")
OTHER_DIMENSION = re.compile(r"3d|三维|2[.·]5d|三渲二|建模|blender")
PLAYABLE = re.compile(r"实机|场内|实战|战斗|可控|可操控|可操作|可操纵|可玩|移动|攻击|受击")
ACTOR_BODY = re.compile(r"本体|分件|拆件|交给?动作岗|动作岗.{0,6}(?:接|用)")
OTHER_OUTPUT = re.compile(r"音效|声效|脚步声|配音|拟音|对白录音|特效|刀光|剑光|拖尾|背景|场景画")
JOINT_OUTPUT = re.compile(r"(?:动作|动画|跑步|走跑|本体|分件|角色|人物|主角|敌人)(?:以及|和|与|加上|[+、])")
ROLE_NOUN = re.compile("人设|" + PERSON.pattern + "|" + GAME_ROLES.pattern)
ONLY_RELATED = re.compile(
    r"[只仅](?:需|要|负责)?(?:做|交|修|改|画|绘制)?(?:立绘|头像|设定图|三视图|肖像|图标|"
    r"[^，。]{0,10}(?:音效|刀光|特效|配音|拖尾))"
)


DRAW_ACTOR = re.compile(r"概念设计图?|概念[图稿]|设计图|设定[图稿]|人设")
DESIGN_INPUT = re.compile(r"(?:用|照|按|根据|参考|沿用|已有|现有|基于).*?(?:图|稿).*?(?:做|制作|还原|绘制)")
DESIGN_ONLY = re.compile(r"[只仅](?:需|要|负责)?(?:画|做|交付?|绘制|验收|出)?(?:一张|完整的?)?(?:概念|设计图|设定[图稿])")
ART_FOLLOWUP = re.compile(r"概念|设定图|设计图|定稿|自验|验收|svg|精绘|精细绘制|分件|拆件|回拼|补面|接缝")
ART_RECIPIENT = re.compile(r"(?:用于|方便|供|交给?|给|是为)(?:后续|之后的?)?(?:svg|精绘|分件|拆件|动作岗)")


def continues_actor(subject, part):
    """Join omitted subjects such as '自验通过后，再做 SVG 和分件' to this actor only."""
    if not ROLE_NOUN.search(subject):
        return False
    # A bare "3D主角，口型同步" names the actor of the performance, not a second modelling job.
    if (re.fullmatch(r"(?:3d|三维)(?:实机)?(?:" + PERSON.pattern + r")", subject)
            and re.fullmatch(r"(?:口[型形]同步|表情动画|面部表演)", part)):
        return True
    # Keep short control and wardrobe qualifiers local to the preceding character.
    if (HUMAN_FORM.search(subject) and not re.search(r"2d|二维|spine", subject)
            and (PLAYER_CONTROL.fullmatch(part) or FIXED_OUTFIT.fullmatch(part))):
        return True
    # Keep “先画 T-Pose 三视图” with its subject, including when it already specifies 3D.
    if (MODEL_POSE.search(part) and not ROLE_NOUN.search(part)
            and (DESIGN.search(part) or re.search(r"建模|模型", part))
            and not re.search(r"另|同时|道具|武器|场景|界面|图标|2d|二维", part)):
        return True
    if OTHER_DIMENSION.search(subject):
        return False
    if re.match(r"^(?:含|包含|包括)", part) and GAME_ROLES.search(part):
        return True
    if re.match(r"^(?:用在|用于|参加|参与)?(?:实战|实机|战斗)$", part):
        return True
    if not ART_FOLLOWUP.search(part):
        return False
    return not (OTHER_DIMENSION.search(part) or ROLE_NOUN.search(part) or OTHER_OUTPUT.search(part)
                or re.search(r"^(?:另|同时|不|暂不|保留)|图标|菜单|场景|立绘|头像|道具", part))


def actor_art_2d(t, view):
    """Distinguish a design-only job from art supplied for subsequent production."""
    explicit = re.search(r"2d|二维|svg", t)
    if OTHER_DIMENSION.search(t) or not (explicit or view == "2d" or SIDE_VIEW.search(t)):
        return ""
    if not (ROLE_NOUN.search(t) or "2d概念图自验" in t):
        return ""
    if (re.search(r"盘点|静态|立绘|头像|肖像|菜单|图标|血条|界面|剧情近景|首领舞台|三视图", t)
            or OTHER_OUTPUT.search(t) and not JOINT_OUTPUT.search(t)):
        return ""
    design = DRAW_ACTOR.search(t)
    if design and (DESIGN_ONLY.search(t) or ART_RECIPIENT.match(t[design.end():].lstrip(","))):
        return "concept"
    if re.search(r"分件|拆件|(?:完整|全|制作)流程|完整制作|全套|接缝|补面", t):
        return "body"
    if re.search(r"精绘|精细(?:矢量)?绘制|转绘|绘制svg", t) or ("svg" in t and not design):
        if not (MOTION.search(t) or "本体" in t):
            return "paint"
    if design:
        return "body" if DESIGN_INPUT.search(t) or "本体" in t[design.end():] else "concept"
    new_art = explicit or view == "2d" and re.search(r"新|原创|设计|画|制作|做一", t)
    if new_art and not re.search(r"场景|舞台|绑定|动作|动画|贴图|特效|配音|音效", t):
        return "character"
    return ""


def gameplay_actor_2d(compact, words, view_hint="", delegated=False):
    """Infer the use of the artwork, without assigning animation production to its artist."""
    if OTHER_DIMENSION.search(compact):
        return False
    explicit = re.search(r"2d|二维|svg(?:矢量)?分件", compact)
    if not explicit and (view_hint in {"3d", "mixed"} or not (view_hint or SIDE_VIEW.search(compact))):
        return False
    if re.search(r"静态|盘点|菜单|立绘|头像|图标|三视图|设定图|肖像|首领舞台|血条|界面|hud|ui", compact):
        return False
    playable = PLAYABLE.search(compact)
    if "剧情近景" in compact and not playable:
        return False

    # “攻击动作的刀光特效” describes the effect. “攻击动作和命中特效” asks for both.
    action = words & {"动作", "动画", "走跑", "跑步", "走路", "连击动作", "2d动作", "2d动画"}
    if OTHER_OUTPUT.search(compact) and not JOINT_OUTPUT.search(compact):
        return False
    if words & ACTOR_TASKS:
        return True

    if not ROLE_NOUN.search(compact):
        return False
    body = ACTOR_BODY.search(compact)
    if not explicit:
        # A side view alone is not enough to decide the character pipeline.
        return bool(body or playable or "持械" in compact)
    if body and (delegated or GAME_ROLES.search(compact) or playable or "本体" in compact or "动作岗" in compact):
        return True
    if not action and re.search(r"原画|[只仅](?:画|绘制)|分件|贴图", compact):
        return False
    return bool(GAME_ROLES.search(compact) or action or playable or "游戏" in compact)


def matched_words(table, task, view_hint="", delegated=False):
    common = [n for key, names, _ in table if key == SKILL for n in names]
    labels = [n for key, names, _ in table if key != SKILL for n in names]
    # A specific topic like 地图返工 must still pick up the common 返工 workflow.
    words = task_words(task, common) | task_words(task, labels)
    # Combine separate character and motion cues. "2D 游戏" alone also covers UI or scenery.
    compact = folded(task)
    portrait = (re.search(r"2d|二维", compact) and re.search(r"菜单|剧情近景", compact)
                and ROLE_NOUN.search(compact))
    artwork = words & {"原画分件", "原画拆件", "分层位图", "立绘", "2d角色", "2d人物",
                       "位图角色", "svg角色", "svg人物", "svg分件", "2d骨骼"}
    motion = words & {"动作", "动画", "待机", "走跑", "跑步", "连击动作"}
    bake = re.search(r"骨骼(?:动画)?烘焙|局部烘焙", compact)
    deform = "静态" not in compact and re.search(r"局部形变|局部变形", compact)
    if ((artwork or portrait) and (motion or deform)) or (bake and (artwork or "2d" in words)):
        words.add("2d混合动画")
    art = actor_art_2d(compact, view_hint)
    # A supplied design still needs to match the intended character before production.
    if art == "body" or (art not in {"concept", "paint"} and
                         gameplay_actor_2d(compact, words, view_hint, delegated)):
        words.update({"2d实机角色本体", "2d混合动画"})
    else:
        # A literal table label can itself be inside a static or inventory-only clause.
        if words & ACTOR_TASKS:
            words.add("2d")
        words.difference_update(ACTOR_TASKS)
        if art:
            words.add("2d人物精绘" if art == "paint" else "2d人物概念图")
            if art in {"concept", "paint"}:
                words.difference_update({"2d角色", "2d人物", "2d混合动画"})
        if (ROLE_NOUN.search(compact) and ONLY_RELATED.search(compact)
                and OTHER_OUTPUT.search(compact) and not JOINT_OUTPUT.search(compact)):
            # Running or swinging can describe the requested sound/effect only.
            words.difference_update({"跑步", "走跑", "走路", "动作", "动画", "2d角色", "2d人物", "2d混合动画"})
    return words


def select_routes(table, words, limited=False):
    for key, names, links in table:
        hits = words.intersection(map(folded, names))
        if not hits:
            continue
        if limited:
            links = [(label, ref) for label, ref in links
                     if not ref.startswith("../../../规范/UI与动效/动效与转场.md")]
            # A static character alone doesn't imply a request for skeletal animation.
            if hits <= {"2d角色", "2d人物"}:
                links = [(label, ref) for label, ref in links if not ref.endswith("#2d-角色动作选型")]
        if links:
            yield key, names, links


# Match an explicit instruction, not every occurrence of 不 in player feedback.
NO_EDIT = re.compile(
    r"(?:请|暂时|暂|先)?(?:别|不要|不用|无需|不需要|禁止|不得|勿|不)\s*(?:再)?"
    r"(?:修改|调整|更改|改动?|变更|制作|新建|新增|重做|(?:开始)?建模|做|动(?!作|画|效|态|了))"
)
KEEP = re.compile(r"^(?:请|先)?保留|(?:保持原样|维持原样|沿用原版|照旧|不变|原样保留)$")
EXCLUDE = re.compile(r"^(?:不要|无需|不需要|不含|不包含)(.+)$")
INVENTORY = re.compile(r"[只仅](?:需|要)?(?:做|进行)?盘点")
ART_JOB = (r"(?:完整)?(?:(?:2d|3d|二维|三维)?(?:人物|角色|生物))?"
           r"(?:概念设计图|概念图|(?:svg)?(?:精细绘制|精绘|分件)|拆件|动作|(?:表情|对话)?动画|刀光|特效|音效|配音|拟音|声音|"
           r"环境声|环境音|配乐|绑定|蒙皮|建模|模型|场景|界面|ui)")
JOB_LIST = ART_JOB + r"(?:(?:和|与|及|、)(?:跟招|随招)?" + ART_JOB + r")*"
DELEGATED = re.compile(
    r"^(?:后续|正式|跟招|随招)*" + JOB_LIST +
    r"(?:也)?(?:另岗|外包|(?:交给?|由|给)(?:后续)?(?:其他人|他人|别人|另一个人|别岗|其他岗|另一个岗|[\w]{1,6}岗)|岗另做)", re.I
)
NO_JOB = re.compile(r"(?:先|暂时|暂)?(?:不需要|无需|不含|不用|不要|不)" + JOB_LIST)
RECIPIENT = re.compile(r"^(?:给|交给?|供|后续由)(?:后续)?(?:动作|动画|模型|绑定|精绘|分件)岗(?:接手|承接|接收|使用)?$")
OUTSOURCED_ART = re.compile(
    r"^(?:之后|后续|再)?(?:交给?|由|给)(?:后续)?(?:其他人|他人|别人|[\w]{1,6}岗)(?:负责|做|制作)?"
    r"(?:svg|精绘|分件|拆件)"
)
NEW_REQUEST = r"(?:再|另(?:外)?|同时|还|并且)(?:做|制作|修|改|调整|补|画|绘制)"
TASK_BREAK = re.compile(r"[，,。；;！!？?\n)）]+|[(（](?!保持|维持|不变)|(?=" +
                        NEW_REQUEST + r"|(?<!本次)(?<!这次)(?<!我)[只仅](?:修|改))")
OBJECT_BREAK = re.compile(
    r"(?:以及|和|与|加上|[+＋、])\s*(?=菜单|界面|静态|立绘|头像|图标|精灵|2D|二维|3D|三维|2[.．]5D|横版|(?:HUD|UI)(?![a-z]))"
    r"|(?<=图标)\s*(?:以及|和|与|加上|[+＋、])\s*(?=音效|特效|配音|声音)", re.I
)


def task_scope(table, phrase, requests=None):
    """Apply static/production limits to each request before merging its routes."""
    active, preserved = [], []
    for part in TASK_BREAK.split(phrase):
        part = part.strip()
        if not part:
            continue
        stop = NO_EDIT.search(part)
        exclusion = EXCLUDE.match(part)
        if stop:
            # Both “菜单不要改” and “只修动作不要改菜单” are common.
            if stop.start() and (part[stop.end():].strip() or "盘点" in part[:stop.start()]
                                 or stop.group().endswith("建模")):
                active.append(part[:stop.start()].strip())
                part = part[stop.start():]
            preserved.append(part)
        elif (KEEP.search(part) or DELEGATED.match(folded(part)) or RECIPIENT.fullmatch(part)
              or NO_JOB.fullmatch(folded(part)) or OUTSOURCED_ART.match(folded(part))
              or re.fullmatch(r"(?:沿用|保留)(?:原有|已有|现有|原来的)?(?:绑定|骨架|模型|动作|材质)(?:[、与和](?:绑定|骨架|模型|动作|材质))*", part)
              or re.fullmatch(r"(?:模型|骨架|绑定|动作)(?:已经有了|已完成|已有)", part)
              or re.fullmatch(r"(?:先)?(?:暂时)?不(?:要|用|需要)?(?:绑定|绑骨|接入|进工程)", part)
              or (exclusion and folded(exclusion[1]) in
                  {"动效", *(folded(n) for _, names, _ in table for n in names)})):
            preserved.append(part)
        elif active and continues_actor(folded(active[-1]), folded(part)):
            active[-1] += "，" + part
        elif active and (re.match(r"(?:我|本次|这次)?[只仅](?:做|要|交)?(?:静态|画|绘制)", part)
                         or (re.search(r"人物|角色|主角|敌人|首领|模型|场景|关卡|街景", active[-1])
                             and (ONLY_RELATED.match(part) or part in {"静态展示", "仅展示"}
                                  or re.match(r"^(?:后续)?(?:交给?|由)?动作岗|先交(?:白模|粗模|灰模)"
                                              r"|(?:本次|这次|我|先)?[只仅](?:需|新增|修|改|换|调|补|做|交|要|盘点)", part)))):
            # Keep a narrowing qualifier or a handoff next to its subject.
            active[-1] += "，" + part
        else:
            active.extend(p.strip() for p in OBJECT_BREAK.split(part) if p.strip())

    words, selected = set(), []
    limits = []
    inventory = any(INVENTORY.fullmatch(p) for p in active)
    # The view and the character can be in different sentences, in either order.
    # Only share an unambiguous project view. Specific objects keep their own medium.
    brief = "，".join(folded(p) for p in active
                     if not re.search(r"静态|菜单|头像|立绘|音效|配音|图标|盘点", p))
    view_hint = ""
    if re.search(r"2[.·]5d", brief):
        view_hint = "mixed"
    elif re.search(r"(?:3d|三维)(?:实机|项目|游戏|横版|平视|，|$)", brief):
        view_hint = "3d"
    elif not OTHER_DIMENSION.search(brief) and (
            SIDE_VIEW.search(brief) or re.search(r"(?:2d|二维)(?:游戏|项目|横版|平视|，|$)", brief)):
        view_hint = "2d"
    excluded = folded("，".join(preserved))
    delegated = any(DELEGATED.match(folded(p)) or RECIPIENT.fullmatch(p) for p in preserved)
    for part in active:
        if INVENTORY.search(part):
            inventory = True
        elif re.match(NEW_REQUEST, part):
            inventory = False
        static = bool(re.search(r"静态|头像|[只仅](?:画|绘制)", part) and not
                      re.search(r"动效|转场|翻页|切换|(?:UI|菜单|界面|按钮)动画", part, re.I))
        scoped = part + (" 盘点" if inventory else "")
        delivery = Delivery(folded(scoped), view_hint, excluded, "盘点" in scoped)
        local = matched_words(table, scoped, view_hint, delegated)
        delivery.enrich(local)
        words.update(local)
        if local:
            limits.append(inventory or static)
        rows = list(delivery.narrow(select_routes(table, local, inventory or static)))
        for row in rows:
            if row not in selected:
                selected.append(row)
        if requests is not None:
            for skill in dict.fromkeys(k for k, _, _ in rows if k != SKILL):
                stages = delivery.stages(specialty(skill), local)
                if stages:
                    requests.setdefault(skill, set()).update(stages)
    limited = bool(limits) and all(limits)
    return ("，".join(active) if preserved else phrase), words, selected, limited, preserved


def terms(query, labels=()):
    """Keep exact phrases and recognize task words in unspaced Chinese requests."""
    words = re.findall(r"[\w-]+", query)
    # Keep original wording for quoted material and supplement it with the object.
    for original in words.copy():
        core = re.sub(r"^(?:麻烦|请|能否)?(?:帮我)?(?:看看|看一下|查查|查一下|调整|优化|只改|只修)", "", original)
        if core != original and core:
            words.append(core)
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
        navigation = key.startswith(".agents/skills/") or key in ("README.md", "示例/README.md", "knowledge/案例与对照.md") or (
            key.count("/") == 1 and key.endswith("/README.md"))
        return not navigation, rank[0], bool(local), primary, rank[1:], key not in practices

    return sorted(results, key=priority, reverse=True)


def chronological(results, order, root=None):
    """Date first. Break ties using explicit prior versions, then publication order."""
    by_path = {p: i for i, p in enumerate(order)}
    dated = [r for r in results if re.match(r"^change/[^/]+/[^/]+/\d{4}-\d\d-\d\d-", r[0])]
    dated.sort(key=lambda r: (Path(r[0]).name[:10], -by_path.get(r[0], len(order))), reverse=True)
    if not root:
        return dated
    # Preserve order across unrelated modules. Within a tie, emit revisions before
    # their predecessors. A stray circular reference must not suppress any record.
    ties = {}
    for i, item in enumerate(dated):
        path = Path(item[0])
        ties.setdefault((path.parent, path.name[:10]), []).append(i)
    for positions in ties.values():
        if len(positions) < 2:
            continue
        pending = {dated[i][0]: dated[i] for i in positions}
        previous = {name: {key for _, row in document_links(root, name, pending)
                           for label, key, _ in row
                           if re.match(r"前次|上一?轮|上版|前版|首版|初版|首次交付|原交付|上次", label)}
                    for name in pending}
        for i in positions:
            older = set().union(*(previous[k] for k in pending))
            first = next((k for k in pending if k not in older), next(iter(pending)))
            dated[i] = pending.pop(first)
    return dated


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


def project_routes(root, local, card, rules, phrase):
    """Recognize full module names, named rules and the card's own section aliases."""
    rows, names = {}, {}
    for spec, (_, sections_) in rules.items():
        names.setdefault(Path(spec).stem, []).append((spec, ""))
        for _, title, _ in sections_:
            rule = re.fullmatch(r"R\d+\s+(.{3,})", title)
            if rule:
                names.setdefault(rule[1], []).append((spec, slug(title)))
    if card in local:
        for _, refs in document_links(root, card, local):
            specs = [(label, ref, part) for label, ref, part in refs if ref in rules]
            if len({key for _, key, _ in specs}) != 1:
                continue  # A directory of several specs does not establish ownership.
            for label, key, anchor in specs:
                rows.setdefault((key, anchor), []).extend(ref for _, ref, _ in refs if ref != key)
                if len(label) >= 2 and not re.search(r"规格|资料|入口|^规则$", label):
                    names.setdefault(label, []).append((key, anchor))

    # Match complete project-specific names inside a sentence, longest first.
    # A named chapter takes precedence over its module's generic handoff.
    matches = task_words(phrase, names)
    direct = {}
    for name in sorted(names, key=len, reverse=True):
        if folded(name) not in matches:
            continue
        # A character design module and a chapter of the action guide can share a name.
        # List the module first, preserving the other handoff and the order of distinct names.
        for spec, anchor in sorted(names[name], key=lambda entry: Path(entry[0]).stem != name):
            if not anchor and any(key == spec for key, _ in direct):
                continue
            if anchor:
                direct.pop((spec, ""), None)
            direct.setdefault((spec, anchor), name)
    return rows, direct


def section_links(root, local, item):
    """Return direct links from the selected section and the module introduction."""
    key, _, line = item[:3]
    parts = local[key][1]
    start, title, _ = next(s for s in reversed(parts) if s[0] <= line)
    stop = next((n for n, _, _ in parts if n > start), float("inf"))
    focus, intro = [], []
    for number, refs in document_links(root, key, local):
        if (start <= number < stop and start != parts[0][0]) or (len(parts) == 1 and number == line):
            focus.extend(ref for _, ref, _ in refs)
        elif len(parts) == 1 or number < parts[1][0]:
            intro.extend(ref for _, ref, _ in refs)
    return slug(title), focus, intro


def choose_specs(rules, groups, topics, direct):
    """Resolve explicit requests before text ranking and cross-discipline coverage."""
    candidates = ranked(rules, groups)
    by_key = {item[0]: item for item in candidates}
    specs = []
    for (key, anchor), name in direct.items():
        if not anchor and key in by_key:
            specs.append(by_key[key])
            continue
        parts = rules[key][1]
        line, title, _ = next((s for s in parts if slug(s[1]) == anchor), parts[0])
        specs.append((key, (), line, title, name, ""))
    if not specs and candidates:
        if len(topics) == 1:
            # With equal keyword coverage prefer a dedicated module (UI / 界面)
            # over another discipline's passing mention of a menu.
            patterns = terms(topics[0])
            dedicated = [r for r in candidates if r[1][0] == candidates[0][1][0]
                         and any(p.fullmatch(Path(r[0]).stem) for _, p in patterns)]
            if dedicated:
                return dedicated
        specs = candidates[:1]
        if len(topics) <= 1:
            if len(candidates) > 1 and candidates[1][1][:2] == specs[0][1][:2]:
                specs.append(candidates[1])
            return specs
    if len(topics) > 1:
        for topic in topics:
            patterns = terms(topic)
            named = next((item for item in candidates
                          if any(p.search(Path(item[0]).stem) for _, p in patterns)), None)
            if named and all(r[0] != named[0] for r in specs):
                specs.append(named)
    return specs


def project_context(root, index, project, rule, groups, topics, order, phrase):
    """Trace the requested section to its handoff and relevant changes."""
    related = set()
    yield f"项目 · {project}"
    if rule:
        yield f"AGENTS.md:{rule[0]} · {rule[2]}"
    card = f"项目/{project}/项目卡.md"
    yield card if card in index else "未找到项目卡，先核对实际工程和权限。"
    if not phrase:
        return related, []
    local = dict(scoped(index, project))
    rules = {k: v for k, v in local.items() if k.startswith("spec/")}
    rows, direct = project_routes(root, local, card, rules, phrase)
    specs = choose_specs(rules, groups, topics, direct)
    for item in specs:
        yield "现行 · " + result_text(item, index, compact=True)
    if not specs:
        yield "未命中现行规格，回查项目约定和原件。"

    sources = {k: v for k, v in local.items() if k.startswith("项目/") and k != card}
    history = {k: v for k, v in local.items() if k.startswith("change/")}
    shown, changes = set(), {}
    for item in specs:
        key = item[0]
        anchor, focus, intro = section_links(root, local, item)
        focused = focus + rows.get((key, anchor), [])
        card_row = rows.get((key, ""), [])
        general = card_row + intro
        related.update(focused + general)
        # An explicit rule link wins. Without one, distinguish e.g. a module's
        # audio table and its independent animation sheet using the actual request.
        for links in (focus, rows.get((key, anchor), []), card_row, intro):
            choices = {k: sources[k] for k in links if k in sources}
            if not choices:
                continue
            hits = ranked(choices, groups) or ranked(choices, [])
            hit = hits[0]
            if hit[0] not in shown:
                yield "原件入口 · " + result_text(hit, index, compact=True)
                shown.add(hit[0])
            break

        # A rule can be published under a different module directory. Include
        # explicit links as well as newer follow-ups filed under the same name.
        module = Path(key).stem
        linked = set(focused + general)
        candidates = {k: v for k, v in history.items()
                      if k in linked or Path(k).parent.name == module}
        recent = chronological(ranked(candidates, []), order, root)
        specific = [r for r in recent if r[0] in focused]
        for row in (specific or recent)[:1 if len(specs) > 1 else 2]:
            changes[row[0]] = row

    if not shown and (hits := ranked(sources, groups)):
        yield "原件入口 · " + result_text(hits[0], index, compact=True)
    if not specs:
        changes = {r[0]: r for r in chronological(ranked(history, groups), order, root)[:2]}
    for item in changes.values():
        yield "相关变更 · " + result_text(item, index, compact=True)
    return related, [Path(item[0]).stem for item in specs if (item[0], slug(item[3])) in direct]


# Look up past methods for a reason, not just because the task mentions a medium.
EXPERIENCE_CUE = re.compile(
    r"排查|排错|诊断|查因|定位问题|复现问题|复盘|专项学习|学习(?:一下)?(?:如何|怎么|制作|绘制)"
    r"|续作|续做|续单|接着做|返工|返修|修复|修正|补验|故障排除"
    r"|(?:查|看|借鉴|参考|找|回顾|结合|对照|学习).{0,10}(?:经验|旧案|旧项目|历史做法|知识库)"
    r"|(?:历史|过往|已有|旧|以前的|工作台)案例"
)
SYMPTOM = re.compile(r"脚滑|脚底打滑|脚下发飘|来不及读招|动作不流畅|走面漂|换景跳|打着轻|刀光不跟手")


def experience_request(phrase, mode="auto"):
    """Return the portion of the brief that warrants checking earlier work."""
    if mode == "off":
        return ""
    if mode == "on":
        return phrase
    text = folded(phrase)
    if re.search(r"(?:不要|不用|不需要|不再|别|无需|禁止|勿|不(?=查|看|参考|沿用|套用|调取|使用|推荐|借鉴|学习|复盘))[^，,。；;]{0,7}"
                 r"(?:经验|旧案|案例|复盘|旧项目|历史做法|知识库|排查|学习)"
                 r"|(?:经验|旧案|案例|旧项目).{0,5}(?:不要|不用|不查|别|不参考)", text):
        return ""
    # A new brief can mention a known failure just to avoid it.
    new = re.search(r"新项目|新作|全新|从零|新设计|新立项|初稿|概念探索", text)
    parts = [p for p in re.split(r"[，,。；;！!？?\n]+", phrase) if p.strip()]
    wanted = []
    for part in parts:
        clause = folded(part)
        if re.search(r"避免|预防|防止|以免|不要返工|不用返修", clause):
            continue
        if EXPERIENCE_CUE.search(clause) or (not new and (
                re.search(r"接手|学习|研究|(?:查|找|看).{0,8}案例", clause) or SYMPTOM.search(clause))):
            wanted.append(part)
    if not wanted:
        return ""
    # Keep the subject for "跑步脚滑，帮我排查", but never use a parallel new
    # design as a keyword source for a different object's repair.
    if any(re.search(r"新项目|设计|制作|新建|画一|做一", p) for p in parts if p not in wanted):
        return "，".join(wanted)
    return phrase


def context(root, index, project, rule, phrase, table, order, experience="auto"):
    consult = experience_request(phrase, experience)
    requests = {}
    phrase, words, selected, limited, preserved = task_scope(table, phrase, requests)
    skills = list(dict.fromkeys(k for k, _, _ in selected if k != SKILL))
    topics = [task_subject((root / skill).with_name("tasks.md").read_text(encoding="utf-8-sig"))
              for skill in skills]
    labels = list(dict.fromkeys(n for _, names, _ in table for n in names if folded(n) in words))
    groups = terms(" ".join([phrase, *topics]), labels)
    related = set()
    if project:
        related, modules = yield from project_context(root, index, project, rule, groups, topics, order, phrase)
        # A named chapter such as “驾乘信息” may be the only reference to UI.
        # Do not infer additional production work for a scoped or static request.
        if not skills and not limited and not words:
            for module in modules:
                selected.extend(select_routes(table, matched_words(table, module)))
            skills = list(dict.fromkeys(k for k, _, _ in selected if k != SKILL))
    if preserved:
        yield "保留或排除 · " + "，".join(preserved) + "。按原句核对范围。"
    if not phrase:
        yield "未识别到需要制作的部分，请按原委托核对。"
        return

    yield "开工 · 核对项目要求、工程原件和授权。按 规范/通用/美术工作.md#参考选择标准 选质量标杆。"
    yield "对标 · 优先筛选外部成熟作品，核对用途、风格、完成度、原件与多人反馈。练习只供排错，缺少合格标杆时注明缺口。"
    if "盘点" in words:
        yield "盘点 · 模板/资产盘点.md · 分列候选、依赖、许可、差距和待试装项，按委托范围止步。"
    for skill in skills:
        yield "技能 · " + skill
    yield from stage_lines(root, index, requests)
    if (not requests and re.search(r"(?:实机|实战)(?:人物|角色)|(?:人物|角色)本体", phrase)
            and not (limited or OTHER_DIMENSION.search(folded(phrase)) or OTHER_OUTPUT.search(phrase))
            and not re.search(r"静态|头像|立绘|菜单|近景|盘点", phrase)):
        yield "用途核对 · 回查工程的实际角色载体，按所用的二维或三维管线查对应阶段。"
    targets = list(route_lines(root, index, selected))
    if not targets:
        # Weak text matches must not reintroduce a pipeline excluded by task_scope.
        guarded = {"2D 人物概念图验收", "2D 实机角色的默认制作方案", "Spine 分件与播放", "3D 绑定交接复验"}
        guides = {key: (digest, [s for s in parts if s[1] not in guarded and not s[1].endswith("阶段检查")])
                  for key, (digest, parts) in index.items() if key.startswith("规范/")}
        targets = [result_text(item, index, compact=True)
                   for item in ranked(guides, groups)[:2]]
    for target in targets or [f"{SKILL} · 未命中品类，请核对任务表"]:
        yield "专项 · " + target
    if preserved and consult:
        consult = experience_request(phrase, experience)
    if not consult:
        return
    # Do not let implicit subject names drown out the reported symptom.
    if limited and consult == phrase:
        method_groups = terms(" ".join(sorted(words - {"ui", "2d", "界面", "菜单", "盘点"})))
    else:
        subject = re.sub(r"排查|排错|诊断|复盘|续作|返工|返修|经验|案例|学习|研究", " ", consult)
        method_groups = terms(subject, labels)
    practices = practice_notes(root)
    knowledge = {k: v for k, v in scoped(index, project or "工作台", shared=True)
                 if k.startswith("knowledge/") and k not in practices}
    methods = ranked(knowledge, method_groups, project) if method_groups else []
    # A single incidental mention of a button or a HUD is insufficient.
    generic = {"ui", "hud", "按钮", "界面", "菜单", "风格", "设计", "制作", "2d", "3d"}
    methods = [item for item in methods if item[0] in related or
               any(folded(word) not in generic or folded(word) in folded(item[3])
                   for word in item[4].split("、"))]
    methods.sort(key=lambda item: item[0] not in related)
    for item in methods[:2]:
        yield "方法线索 · " + result_text(item, index, compact=True) + " · 仅供对照，按当前条件复验"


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
        yield from context(root, index, project, rule, args.query, table, order,
                           getattr(args, "experience", "auto"))
        return
    labels = list(dict.fromkeys(word for _, names, _ in table for word in names))
    if project:
        labels.extend(Path(k).stem for k in index if k.startswith(f"spec/{project}/"))
    groups = terms(args.query, labels)
    practices = practice_notes(root) if args.command == "find" else set()
    selected = dict(scoped(index, project, args.command == "find"))
    if args.command == "find" and rule:
        selected["AGENTS.md"] = [index["AGENTS.md"][0], [rule]]
    if args.command == "recent":
        selected = {k: v for k, v in selected.items() if k.startswith("change/")}
    hits = ranked(selected, groups, project, practices)
    if args.command == "recent":
        hits = chronological(hits, order, root)
    elif project:
        names = [k for k in selected if k.startswith("spec/")]
        explicit = task_words(args.query, [Path(k).stem for k in names])
        hits.sort(key=lambda r: not (r[0] in names and folded(Path(r[0]).stem) in explicit))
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
