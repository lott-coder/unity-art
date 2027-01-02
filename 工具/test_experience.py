"""Case notes are optional. Current requirements apply in every mode."""
from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

import art
import art_search


class ExperienceScope(TestCase):
    def context(self, task, *options):
        with patch("sys.argv", ["art.py", "context", "--task", task, *options]), redirect_stdout(StringIO()) as out:
            self.assertEqual(art.main(), 0)
        return out.getvalue()

    def test_new_work_does_not_open_knowledge(self):
        # Suppressing the output after reading the entire archive is insufficient.
        actual = art_search.build_index
        def check_sources(root, docs, cache):
            pages = list(docs)
            self.assertFalse(any(p.is_relative_to(root / "knowledge") for p in pages))
            return actual(root, pages, cache)

        with patch.object(art_search, "build_index", check_sources), \
                patch.object(art_search, "practice_notes", side_effect=AssertionError("打开了经验索引")):
            for task in ("新项目设计水墨风格的战斗 HUD", "新项目 设计一套休闲游戏按钮",
                         "设计太空探索游戏的界面和转场", "制作一个 3D 角色", "画一张静态立绘",
                         "新项目 研究一下海岛游戏主菜单", "新项目要避免跑步脚滑",
                         "新项目，参考外部成熟案例设计主菜单",
                         "旧项目经验不要套用，设计UI", "跑步脚滑返工，不参考历史经验"):
                with self.subTest(task=task):
                    out = self.context(task)
                    self.assertNotIn("方法线索", out)
                    self.assertIn("优先筛选外部成熟作品", out)
                    self.assertIn("专项 · 规范/", out)

    def test_style_choices_keep_review_steps_without_prescribing_effects(self):
        for task, checks in (
            ("无描边三渲二 3D 角色", ("按定稿查用线和受光", "中高复杂度先验设计", "分阶段渲染对照")),
            ("无雾的写实庭院场景", ("拼接与光照", "采用局部雾时")),
            ("制作无标题的菜单转场", ("控件与状态", "UI 往返与中断")),
            ("设计 2D 实机角色", ("2D 实机角色的默认制作方案", "Spine 分件与播放")),
        ):
            with self.subTest(task=task):
                out = self.context("新项目 " + task)
                self.assertNotIn("方法线索", out)
                self.assertIn("优先筛选外部成熟作品", out)
                for check in checks:
                    self.assertIn(check, out)

    def test_no_knowledge_does_not_hide_project_or_permissions(self):
        for task, project, expected in (
            ("新项目 2D 主角", "2DTest", ("原创", "2D 实机角色的默认制作方案", "Spine 分件与播放")),
            ("新项目 角色动画", "灰钟挽歌", ("_ricca", "明确同意", "角色动作与绑定/动作设计与验收")),
            ("界面", "OW", ("现行 · spec/开放世界/界面.md", "原件入口 · ", "相关变更 · ")),
            ("新项目 3D 角色建模", "试验海岸", ("未找到项目卡", "3D模型与材质/设计图验收")),
        ):
            with self.subTest(task=task, project=project):
                out = self.context(task, "--project", project)
                self.assertNotIn("方法线索", out)
                for term in expected:
                    self.assertIn(term, out)

    def test_research_and_repair_can_still_find_evidence(self):
        for task in ("排查跑步脚滑", "新项目，查一下跑步脚滑的经验", "续作 跑步脚滑", "返修跑步脚滑"):
            with self.subTest(task=task):
                out = self.context(task)
                self.assertIn("方法线索 · knowledge/工作台/角色动作复查.md", out)
                self.assertIn("仅供对照", out)
        self.assertIn("knowledge/开放世界/", self.context("男主跑步脚滑返工", "--project", "OW"))
        self.assertIn("三渲二与电影级写实.md", self.context("专项学习三渲二"))

    def test_parallel_design_not_used_as_a_repair_keyword(self):
        out = self.context("设计一个游戏按钮，排查跑步脚滑")
        self.assertIn("unity-art-ui/", out)
        self.assertIn("角色动作复查.md", out)
        self.assertNotIn("三渲二与电影级写实.md", out)
        self.assertNotIn("三渲二与电影级写实.md", self.context("查找按钮案例"))

    def test_history_switch_only_changes_optional_methods(self):
        for task in ("男主跑步脚滑返工", "男主跑步"):
            with self.subTest(task=task):
                args = ["--project", "OW", "--experience"]
                on = self.context(task, *args, "on")
                off = self.context(task, *args, "off")
                self.assertIn("方法线索", on)
                self.assertNotIn("方法线索", off)
                self.assertEqual([line for line in on.splitlines() if not line.startswith("方法线索")],
                                 off.splitlines())

    def test_cases_stay_accessible_outside_production_guides(self):
        examples = art.ROOT / "knowledge/案例与对照.md"
        selected = {path for path in art.local_links(art.ROOT, examples, examples.read_text(encoding="utf8"), [])}
        for example in ("示例/云腹货场空间推演.md", "示例/同速跑步对照.html",
                        "knowledge/反拍街区/从三版到RC5的美术复盘.md", "knowledge/工作台/非规则菜单构图.md"):
            self.assertIn(art.ROOT / example, selected)
        for folder in ("规范", "模板/设计"):
            for path in (art.ROOT / folder).rglob("*.md"):
                with self.subTest(path=path.name):
                    for _, refs in art_search.link_lines(path.read_text(encoding="utf-8-sig")):
                        for _, url in refs:
                            self.assertNotRegex(url, r"/(?:知识|示例|项目/独立练习|knowledge/(?!README\.md))")
        text = (art.ROOT / "规范/通用/美术工作.md").read_text(encoding="utf-8-sig")
        for standard in ("用途与条件可比", "风格相符", "完成度不低于目标", "证据能复核",
                         "未达目标就返修复验", "不得拿练习或技术样例补位"):
            self.assertIn(standard, text)
