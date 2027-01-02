"""The same declarations drive both live reading lists and offline integrity checks."""

from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from unittest import TestCase

import art
import art_search as search
from art_stages import check_declarations, declaration, stage_lines


class StageGuides(TestCase):
    def test_seven_registered_workflows_and_generated_templates(self):
        templates = {"2d": ["2D"], "3d": ["3D", "材质"], "animation": ["动作"],
                     "environment": ["场景"], "ui": ["UI", "转场"], "vfx": ["特效"], "audio": ["声音"]}
        with TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            shutil.copytree(art.ROOT / "模板", root / "模板")
            shutil.copytree(art.ROOT / "规范", root / "规范")
            folder = art.new(root, "验收场", "整组交接", list(art.TEMPLATES))
            found = set()
            for path in search.skill_paths(art.ROOT):
                if path.name != "SKILL.md" or path.parent.name == "unity-art":
                    continue
                role = path.parent.name.removeprefix("unity-art-")
                found.add(role)
                spec = declaration(path.with_name("tasks.md").read_text(encoding="utf-8-sig"))
                self.assertIsNotNone(spec)
                ref = f"{spec.guide}#{search.slug(spec.title)}"
                for key in [*templates[role], "核对"]:
                    page = folder / Path(art.TEMPLATES[key]).name
                    body = page.read_text(encoding="utf-8")
                    self.assertIn("../../../../" + ref, body, key)
                    if key in {"2D", "3D"}:
                        offsets = [body.index("- " + label) for label in spec.labels]
                        self.assertEqual(offsets, sorted(offsets))
                    if key == "声音":
                        for term in ("分发权限", "同场混音", "真人试听", "离线"):
                            self.assertIn(term, body)
                self.assertIn(ref.removeprefix("规范/"),
                              (art.ROOT / "规范/通用/美术工作.md").read_text(encoding="utf-8-sig"))
            self.assertEqual(found, templates.keys())

    def test_skills_and_task_tables_both_reach_their_specialty_guides(self):
        folders = {"2d": "2D原画与精灵", "3d": "3D模型与材质", "animation": "角色动作与绑定",
                   "environment": "场景与灯光", "ui": "UI与动效", "vfx": "特效", "audio": "声音"}
        for role, folder in folders.items():
            guides = set((art.ROOT / "规范" / folder).glob("*.md"))
            self.assertTrue(guides, folder)
            for name in ("SKILL.md", "tasks.md"):
                with self.subTest(role=role, page=name):
                    page = art.ROOT / ".agents/skills" / f"unity-art-{role}" / name
                    issues = []
                    linked = set(art.local_links(art.ROOT, page, page.read_text(encoding="utf-8"), issues))
                    self.assertFalse(issues)
                    self.assertFalse(guides - linked, guides - linked)

    def test_nested_guides_stay_within_the_registered_directory(self):
        marker = "阶段检查：[样件阶段检查](../../../规范/角色动作与绑定/样件.md#样件阶段检查) · 试装"
        self.assertEqual(declaration(marker).guide, "规范/角色动作与绑定/样件.md")
        for bad in ("../其他", "岗位/../../其他", "岗位//其他", r"岗位\..\其他", "岗位/./其他", "%2e%2e"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                declaration(marker.replace("角色动作与绑定", bad))

    def test_every_stage_rejects_corrupt_order_and_headings(self):
        for path in search.skill_paths(art.ROOT):
            spec = declaration(path.with_name("tasks.md").read_text(encoding="utf-8-sig"))
            if not spec:
                continue
            parts = list(search.sections((art.ROOT / spec.guide).read_text(encoding="utf-8-sig")))
            lines = list(spec.prompts(parts).items())
            self.assertEqual(tuple(k for k, _ in lines), spec.labels)
            rows = [f"{i}. **{key}** {sentence}" for i, (key, sentence) in enumerate(lines, 1)]
            for case in (rows[:-1], rows[::-1], rows + rows, [rows[0], *rows], [rows[0], "2. **坏项** ", *rows[2:]]):
                with self.subTest(guide=spec.title, count=len(case)), self.assertRaises(ValueError):
                    spec.prompts([(1, spec.title, "\n".join(case))])
            with self.assertRaises(ValueError):
                spec.prompts(parts + parts)

    def test_generic_registration_and_subset_merge_follow_the_source(self):
        with TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            key = ".agents/skills/unity-art-demo/SKILL.md"
            skill = root / key
            skill.parent.mkdir(parents=True)
            ref = "[样件阶段检查](../../../规范/样件.md#样件阶段检查)"
            marker = f"阶段检查：{ref} · 看稿、试装、复验"
            skill.write_text(ref, encoding="utf-8")
            task = skill.with_name("tasks.md")
            task.write_text(marker, encoding="utf-8")
            body = "### 样件阶段检查\n1. **看稿** 保留剪影\n2. **试装** 复现试姿\n3. **复验** 重放一遍"
            guides = {"规范/样件.md": list(search.sections(body))}
            self.assertFalse(list(check_declarations(root, [skill], guides)))
            index = {"规范/样件.md": [None, guides["规范/样件.md"]]}
            self.assertEqual(list(stage_lines(root, index, {key: {"复验", "看稿"}})),
                             ["阶段 · 样件阶段检查", "自检 · 看稿 · 保留剪影", "自检 · 复验 · 重放一遍"])
            with self.assertRaises(ValueError):
                list(stage_lines(root, index, {key: {"旧名"}}))
            for text in ("", marker + "\n" + marker, marker.replace("试装", "看稿"),
                         marker.replace("规范/", "项目/"), marker.replace("试装", "新名字")):
                task.write_text(text, encoding="utf-8")
                self.assertTrue(list(check_declarations(root, [skill], guides)), text)
            task.write_text(marker, encoding="utf-8")
            skill.write_text("没有链接", encoding="utf-8")
            self.assertTrue(list(check_declarations(root, [skill], guides)))

    def test_scope_is_applied_before_merging_and_keeps_handoffs_separate(self):
        table = list(search.task_table(art.ROOT))
        index = search.build_index(art.ROOT, art.context_documents(art.ROOT, None), cache=False)
        for task, expected in (
            ("只做3D主角的概念设计，同时做3D敌人绑定", ["概念设计", "绑定交接前", "导出后", "正式交付前"]),
            ("只做3D敌人绑定，同时做3D主角的概念设计", ["概念设计", "绑定交接前", "导出后", "正式交付前"]),
            ("只盘点3D角色，另做环境声", ["设计与来源", "代表片段", "同场混音", "实机复听"]),
            ("只交离线音频，不进工程", ["设计与来源", "代表片段", "同场混音"]),
            ("保留模型和绑定，动作与音效另岗", []),
        ):
            with self.subTest(task=task):
                lines = list(search.context(art.ROOT, index, None, None, task, table, [], "off"))
                self.assertEqual([s.split(" · ")[1] for s in lines if s.startswith("自检 · ")], expected)
