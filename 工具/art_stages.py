"""Read the stage declaration from each specialty and the actual prompts from its guide."""

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Stages:
    guide: str
    title: str
    labels: tuple

    def prompts(self, parts):
        """Reject missing, duplicate or reordered instructions before applying a scope."""
        bodies = [text for _, title, text in parts if title == self.title]
        if len(bodies) != 1:
            raise ValueError(f"{self.guide} 须有唯一的「{self.title}」")
        rows = re.findall(r"^(\d+)\. \*\*([^*\n]+)\*\*[ \t　]+(\S.*)$", bodies[0], re.M)
        if [(n, label) for n, label, _ in rows] != [
                (str(i), label) for i, label in enumerate(self.labels, 1)]:
            raise ValueError(f"{self.guide} 请核对「{self.title}」的阶段名称、编号和顺序")
        return {label: text for _, label, text in rows}


def declaration(body):
    """Parse metadata before the task table. Never read a file supplied by a Markdown link."""
    lines = [s for s in body.splitlines() if s.startswith("阶段检查：")]
    if not lines:
        return None
    # Only ordinary guide names below 规范 are valid. Never accept path traversal.
    row = re.fullmatch(r"阶段检查：\[([^\]]+)\]\(\.\./\.\./\.\./"
                       r"(规范/(?:[\w-][\w -]*/)*[\w-][\w -]*\.md)#([^)]+)\) · (.+)", lines[0])
    if len(lines) != 1 or not row:
        raise ValueError("阶段检查声明重复或格式错误")
    title, guide, anchor, order = row.groups()
    labels = tuple(s.strip() for s in order.split("、"))
    if (not all(labels) or len(set(labels)) != len(labels) or not title.endswith("阶段检查")
            or anchor != title.lower().replace(" ", "-")):
        raise ValueError(f"请核对「{title}」的锚点和阶段名")
    return Stages(guide, title, labels)


def stage_lines(root, index, requests):
    """Merge separately requested stages in guide order, including mixed or repeated work."""
    for skill, requested in requests.items():
        path = (root / skill).with_name("tasks.md")
        spec = declaration(path.read_text(encoding="utf-8-sig"))
        if spec is None:
            raise ValueError(f"{skill} 缺少阶段检查声明")
        prompts = spec.prompts(index.get(spec.guide, (None, []))[1])
        unknown = requested - set(prompts) - {"*"}
        if unknown:
            raise ValueError(f"{skill} 阶段名称已变化，请核对 {sorted(unknown)}")
        yield f"阶段 · {spec.title}"
        for label, text in prompts.items():
            if "*" in requested or label in requested:
                yield f"自检 · {label} · {text}"


def check_declarations(root, skills, guides):
    """Cross-check declared order, local anchors and independent skill entry points."""
    owners = {}
    known = {(key, title) for key, parts in guides.items()
             for _, title, _ in parts if title.endswith("阶段检查")}
    for path in skills:
        tasks = path.with_name("tasks.md")
        if not tasks.is_file() or tasks.resolve() != tasks:
            continue
        try:
            spec = declaration(tasks.read_text(encoding="utf-8-sig"))
            if not spec:
                continue
            spec.prompts(guides.get(spec.guide, []))
            key = (spec.guide, spec.title)
            if key in owners:
                raise ValueError(f"{spec.title} 重复登记于 {owners[key]}")
            owners[key] = tasks.relative_to(root)
            anchor = spec.guide + "#" + spec.title.lower().replace(" ", "-")
            if not path.is_file() or path.resolve() != path or anchor not in path.read_text(encoding="utf-8-sig"):
                raise ValueError(f"{path.name} 缺少 {spec.title} 直接入口")
        except ValueError as exc:
            yield f"{tasks.relative_to(root)} {exc}"
    for guide, title in sorted(known - owners.keys()):
        yield f"{guide} 「{title}」没有对应的专项任务表声明"
