"""只读 SVG 结构提示。只统计元素，不渲染、不解析样式或展开引用。"""

from pathlib import Path
from xml.parsers import expat


SVG = "http://www.w3.org/2000/svg}"
XLINK_HREF = "http://www.w3.org/1999/xlink}href"
SHAPES = {"rect", "circle", "ellipse", "line", "polygon", "polyline"}
CONTAINERS = {"svg", "g", "a", "switch"}


def inspect_svg(path: Path) -> str:
    """正文按独立元素计数。图像和 use 同时查定义区，避免漏掉引用的图像。"""
    label = " ".join(str(path).splitlines())
    if str(path).startswith(("\\\\", "//")):
        raise ValueError("请指定本地 SVG 文件。")
    paths = shapes = embedded = linked = uses = skipped = 0
    root_seen = False

    def start(name, attrs):
        nonlocal paths, shapes, embedded, linked, uses, skipped, root_seen
        tag = name.removeprefix(SVG)
        if not root_seen:
            if tag != "svg":
                raise ValueError("根元素不是 SVG。")
            root_seen = True
        if tag in {"image", "feImage"}:
            href = attrs.get("href", attrs.get(XLINK_HREF, "")).strip()
            if href[:5].lower() == "data:":
                embedded += 1
            elif href and not href.startswith("#"):
                linked += 1
        elif tag == "use":
            uses += 1

        # 仅沿正文容器向下计数，排除 defs、symbol、clipPath、mask 等整棵子树。
        if not skipped:
            if tag == "path" and attrs.get("d", "").strip().lower() not in {"", "none"}:
                paths += 1
            elif tag in SHAPES:
                shapes += 1
        if skipped or tag not in CONTAINERS:
            skipped += 1

    def end(name):
        nonlocal skipped
        if skipped:
            skipped -= 1

    def reject_entity(*args):
        raise ValueError("不支持自定义 XML 实体。")

    parser = expat.ParserCreate(namespace_separator="}")
    parser.StartElementHandler, parser.EndElementHandler = start, end
    parser.EntityDeclHandler = parser.ExternalEntityRefHandler = reject_entity
    with path.open("rb") as stream:
        try:
            parser.ParseFile(stream)
        except (expat.ExpatError, LookupError, UnicodeError):
            raise ValueError(f"SVG 解析失败，第 {parser.ErrorLineNumber} 行。") from None

    if paths:
        tip = "请试改关键路径并复查导出"
    elif (embedded or linked) and not (shapes or uses):
        tip = "无独立路径，需检查是否仅包裹图像"
    else:
        tip = "无独立路径，需检查源稿与引用"
    return (f"{label} · 正文独立路径 {paths}，其他矢量图元 {shapes} · "
            f"全文嵌入图像 {embedded}，外链图像 {linked}，use {uses}（未展开） · {tip}。")
