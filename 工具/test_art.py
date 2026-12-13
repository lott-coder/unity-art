"""Regression tests for document scaffolding and archive navigation."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import art


class LocalFixture(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def write(self, name, text):
        page = self.root / name
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(text, encoding="utf-8")
        return page


class NewDrafts(LocalFixture):
    def setUp(self):
        super().setUp()
        shutil.copytree(art.ROOT / "模板", self.root / "模板")

    def test_all_templates_and_continuation(self):
        folder = art.new(self.root, "远山", "路牌", [*art.TEMPLATES, "3D"])
        self.assertEqual(folder, self.root / "项目/远山/制作/路牌")
        self.assertEqual({p.name for p in folder.iterdir()},
                         {Path(n).name for n in art.TEMPLATES.values()})
        for page in folder.iterdir():
            body = page.read_text(encoding="utf-8")
            self.assertIn("远山", body)
            self.assertIn("路牌", body)
            self.assertNotIn("【主题】", body)
        card = self.write("项目/远山/项目卡.md", "保留人工修改")
        art.new(self.root, "远山", "角色", ["动作"])
        self.assertEqual(card.read_text(encoding="utf-8"), "保留人工修改")
        self.assertFalse((self.root / "change").exists())

    def test_design_links_from_generated_scene(self):
        for name in ("规范/3D关卡空间设计与验收.md", "规范/制作与验收.md",
                     "示例/云腹货场空间推演.md"):
            self.write(name, "# 参考")
        folder = art.new(self.root, "远山", "高架货场", ["场景", "3D", "核对"])
        issues = []
        for name in ("场景与灯光.md", "3D角色与道具.md"):
            page = folder / name
            links = set(art.local_links(self.root, page, page.read_text(encoding="utf-8"), issues))
            self.assertIn(self.root / "规范/制作与验收.md", links)
            if name == "场景与灯光.md":
                self.assertIn(self.root / "规范/3D关卡空间设计与验收.md", links)
                self.assertIn(self.root / "示例/云腹货场空间推演.md", links)
        self.assertFalse(issues, issues)

    def test_motion_draft_links_to_workflow_and_playable_example(self):
        references = {self.write(name, "reference") for name in
                      ("规范/角色动作设计与验收.md", "示例/同速跑步对照.html")}
        folder = art.new(self.root, "远山", "信使跑步", ["动作", "核对"])
        page = folder / "动作与绑定.md"
        issues = []
        links = set(art.local_links(self.root, page, page.read_text(encoding="utf-8"), issues))
        self.assertFalse(issues, issues)
        self.assertTrue(references.issubset(links))

    def test_previous_project_name_reuses_current_card(self):
        card = self.write("项目/逆晓列车/项目卡.md", "已有交接资料")
        folder = art.new(self.root, "3DTest", "角色", ["3D"])
        self.assertEqual(folder, card.parent / "制作/角色")
        self.assertIn("逆晓列车", next(folder.iterdir()).read_text(encoding="utf-8"))
        self.assertEqual(card.read_text(encoding="utf-8"), "已有交接资料")
        self.assertFalse((self.root / "项目/3DTest").exists())
        for name in ("逆晓列车", "3dtest"):
            with self.assertRaises(FileExistsError):
                art.new(self.root, name, "角色", ["3D"])

    def test_duplicate_task_retains_original(self):
        folder = art.new(self.root, "远山", "灯", ["3D"])
        first = next(folder.iterdir())
        first.write_text("已完成的稿件", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            art.new(self.root, "远山", "灯", ["3D", "核对"])
        self.assertEqual(list(folder.iterdir()), [first])
        self.assertEqual(first.read_text(encoding="utf-8"), "已完成的稿件")

    def test_bad_paths_and_unknown_type_write_nothing(self):
        for bad in ("..", "C:/Temp", r"..\目录", "A:1", "NUL", "com1", "a/b", "x.", " "):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                art.new(self.root, "远山", bad, ["2D"])
        with self.assertRaises(ValueError):
            art.new(self.root, "工作台", "灯", ["2D"])
        with self.assertRaises(ValueError):
            art.new(self.root, "远山", "灯", ["未知"])
        self.assertFalse((self.root / "项目").exists())

    def test_missing_input_no_partial_draft(self):
        (self.root / "模板/设计/特效.md").unlink()
        with self.assertRaises(FileNotFoundError):
            art.new(self.root, "远山", "霓虹", ["3D", "特效"])
        self.assertFalse((self.root / "项目").exists())

    def test_new_cli_uses_its_own_workspace(self):
        script = self.root / "工具/art.py"
        script.parent.mkdir()
        shutil.copyfile(art.ROOT / "工具/art.py", script)
        args = [sys.executable, "-B", "-X", "utf8", str(script), "new", "远山", "样件", "UI"]
        result = subprocess.run(args, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.root / "项目/远山/制作/样件/界面与图标.md").is_file())
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)


class ArchiveCheck(LocalFixture):
    def setUp(self):
        super().setUp()
        for page in list(art.documents(self.root)):
            self.write(page, "# 入口\n")
        self.write("spec/README.md", "[图标](远山/图标.md)")
        self.write("spec/远山/图标.md", "## R1 两态\n[建立](../../change/远山/图标/建立.md)")
        self.write("change/README.md", "[建立](远山/图标/建立.md)")
        self.write("change/远山/图标/建立.md", "[原文](../../../spec/远山/图标.md#L1-L2)")

    def test_valid_archive(self):
        self.assertEqual(art.check(self.root)[1], [])

    def test_orphans_placeholders_wrong_project_and_duplicate_rule(self):
        self.write("knowledge/远山/问题.md", "【待填】")
        self.write("spec/远山/图标.md", "## R1 两态\n## R1 三态\n[误链](../../change/README.md)")
        issues = "\n".join(art.check(self.root)[1])
        for term in ("未从本层", "残留模板", "同项目变更", "编号重复"):
            self.assertIn(term, issues)

    def test_line_numbers_links_and_ignored_code(self):
        self.write("README.md", "[缺失](失效.md)\n[越界](AGENTS.md#L2)\n"
                                "```\n[示例](假资料.md)\n```\n`[示例](假资料.md)`")
        _, issues = art.check(self.root)
        self.assertEqual(len(issues), 2, issues)
        self.assertTrue(any("越界" in item for item in issues))
        self.assertTrue(any("失效.md" in item for item in issues))


if __name__ == "__main__":
    unittest.main()
