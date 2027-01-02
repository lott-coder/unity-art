"""Regression tests for document scaffolding and archive navigation."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import hashlib
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import art
import art_search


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

    def test_drafts_keep_review_steps_and_scoped_methods(self):
        shutil.copytree(art.ROOT / "规范", self.root / "规范")
        folder = art.new(self.root, "远山", "首个场景", list(art.TEMPLATES))
        issues = []

        def anchors(path):
            return {art_search.slug(h) for _, h in art_search.headings(path.read_text(encoding="utf-8-sig"))}

        drafts = {}
        for kind, template in art.TEMPLATES.items():
            page = folder / Path(template).name
            body = drafts[kind] = page.read_text(encoding="utf-8")
            list(art.local_links(self.root, page, body, issues, anchors=anchors))
        self.assertFalse(issues, issues)
        for kind, terms in (
            ("视觉", ("品质要求", "制作流程", "制作方法", "表现手法", "谁决定什么")),
            ("3D", ("概念图验收", "正交设定", "粗模", "精模")),
            ("动作", ("Spine Studio C#", "SpineCLI", ".spineproj", "原速")),
            ("特效", ("分层粒子", "动作与特效按同一招制作")),
        ):
            for term in terms:
                with self.subTest(kind=kind, term=term):
                    self.assertIn(term, drafts[kind])
        for kind in ("2D", "动作"):
            default = next(line for line in drafts[kind].splitlines() if "[2D 实机角色]" in line)
            for term in ("默认优先", "SVG", "Spine", "局部逐帧重绘"):
                self.assertIn(term, default)
        for kind in ("2D", "动作", "核对"):
            self.assertIn("人物设计与精绘.md#2d-实机角色阶段检查", drafts[kind])
            self.assertIn("人物设计与精绘.md#2d-人物概念图验收", drafts[kind])
            for evidence in ("概念图", "自验", "版本", "精绘"):
                self.assertIn(evidence, drafts[kind])
            self.assertIn("回拼", drafts[kind])
            self.assertIn("极限试姿", drafts[kind])
        for term in ("独立查看", "目标尺寸缩图", "通过或未通过", "同条件复验", "完整造型",
                     "结构预检", "可编辑路径", "混用位图", "批量制作前"):
            self.assertIn(term, drafts["2D"])
        stages = ["概念设计图", "概念图自验", "SVG 精细绘制", "分件回拼", "批量制作前"]
        positions = [drafts["2D"].index("- " + stage) for stage in stages]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("复现试姿", drafts["动作"])

    def test_design_links_from_generated_scene(self):
        shutil.copytree(art.ROOT / "规范", self.root / "规范")
        self.write("示例/云腹货场空间推演.md", "# 参考")
        folder = art.new(self.root, "远山", "高架货场", ["场景", "3D", "核对"])
        issues = []
        for name in ("场景与灯光.md", "3D角色与道具.md"):
            page = folder / name
            links = set(art.local_links(self.root, page, page.read_text(encoding="utf-8"), issues))
            self.assertIn(self.root / "规范/3D模型与材质/设计图验收.md", links)
            if name == "场景与灯光.md":
                self.assertIn(self.root / "规范/场景与灯光/关卡空间设计与验收.md", links)
                self.assertIn(self.root / "规范/场景与灯光/环境与灯光.md", links)
                self.assertNotIn(self.root / "示例/云腹货场空间推演.md", links)
            else:
                self.assertIn(self.root / "规范/通用/制作与验收.md", links)
                self.assertIn(self.root / "规范/3D模型与材质/道具与硬表面建模.md", links)
                for ref in ("拓扑优化与导出.md#建模取舍与复查", "制作与验收.md#成品是否忠实于设计稿",
                            "拓扑优化与导出.md#整件面数与材质开销"):
                    self.assertIn(ref, page.read_text(encoding="utf-8"))
        self.assertFalse(issues, issues)

    def test_new_drafts_separate_production_targets_from_experiments(self):
        folder = art.new(self.root, "远山", "装备展示", ["3D", "转场", "视觉", "核对"])
        for name in ("3D角色与道具.md", "UI动效与转场.md"):
            body = (folder / name).read_text(encoding="utf-8")
            self.assertIn("同类成熟作品", body)
            self.assertNotIn("霁翎", body)
            self.assertNotIn("夜巡电台", body)
        for name in ("视觉基准.md", "交付核对.md"):
            body = (folder / name).read_text(encoding="utf-8")
            for term in ("项目要求", "质量标杆", "技术实验", "缺口"):
                self.assertIn(term, body)

    def test_motion_draft_links_to_workflow_without_a_prescribed_example(self):
        shutil.copytree(art.ROOT / "规范", self.root / "规范")
        references = {self.root / "规范/角色动作与绑定" / name for name in
                      ("动作设计与验收.md", "2D动画与Spine.md", "3D绑定与重定向.md")}
        references.add(self.root / "规范/2D原画与精灵/人物设计与精绘.md")
        folder = art.new(self.root, "远山", "信使跑步", ["动作", "核对"])
        page = folder / "动作与绑定.md"
        issues = []
        links = set(art.local_links(self.root, page, page.read_text(encoding="utf-8"), issues))
        self.assertFalse(issues, issues)
        self.assertTrue(references.issubset(links))
        self.assertNotIn("同速跑步对照", page.read_text(encoding="utf-8"))

    def test_pair_and_solo_strike_drafts_share_the_workbench_review(self):
        shutil.copytree(art.ROOT / "规范", self.root / "规范")
        guide = self.root / "规范/特效/战斗特效.md"
        self.write("示例/同速跑步对照.html", "example")
        for kinds in (["特效"], ["动作", "特效"]):
            folder = art.new(self.root, "远山", "与".join(kinds), kinds)
            for page in folder.glob("*.md"):
                body = page.read_text(encoding="utf-8")
                issues = []
                self.assertIn(guide, set(art.local_links(self.root, page, body, issues)))
                self.assertFalse(issues, issues)
                self.assertIn("战斗特效.md#动作与特效按同一招制作", body)

    def test_previous_project_name_reuses_current_card(self):
        self.write("项目/README.md", "| [远山](远山/项目卡.md) | 原 `Old`、`Hill` | 说明 |")
        card = self.write("项目/远山/项目卡.md", "已有交接资料")
        folder = art.new(self.root, "HILL", "角色", ["3D"])
        self.assertEqual(folder, card.parent / "制作/角色")
        self.assertIn("远山", next(folder.iterdir()).read_text(encoding="utf-8"))
        self.assertEqual(card.read_text(encoding="utf-8"), "已有交接资料")
        self.assertFalse((self.root / "项目/HILL").exists())
        for name in ("远山", "old"):
            with self.assertRaises(FileExistsError):
                art.new(self.root, name, "角色", ["3D"])

    def test_shared_alias_lists_both_projects_before_writing(self):
        self.write("项目/README.md", "| [驮春记](驮春记/项目卡.md) | 原 `3DTest` | 新 |\n"
                                   "| [逆晓列车](逆晓列车/项目卡.md) | 原 `3dtest` | 旧 |")
        for name in ("逆晓列车", "驮春记"):
            self.write(f"项目/{name}/项目卡.md", "原件")
        before = set(self.root.rglob("*"))
        for name in ("3DTest", "3dtest"):
            with self.assertRaisesRegex(ValueError, "逆晓列车.*驮春记"):
                art.new(self.root, name, "角色", ["3D"])
        self.assertEqual(set(self.root.rglob("*")), before)
        for name in ("逆晓列车", "驮春记"):
            folder = art.new(self.root, name, "角色", ["3D"])
            self.assertEqual(folder, self.root / "项目" / name / "制作/角色")

    def test_stale_index_never_creates_missing_project(self):
        self.write("项目/README.md", "| [远山](远山/项目卡.md) | 原 `Hill` | 说明 |")
        with self.assertRaisesRegex(ValueError, "缺少项目卡"):
            art.new(self.root, "Hill", "路牌", ["3D"])
        self.assertFalse((self.root / "项目/远山").exists())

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
        self.write("规范/通用.md", "# 共用流程")
        self.write(art_search.SKILL, "---\nname: unity-art\n---\n[任务表](tasks.md)")
        self.write(Path(art_search.SKILL).with_name("tasks.md"),
                   "项目主题：共用\n| 任务 | 规范 |\n| --- | --- |\n| 盘点 | [通用](../../../规范/通用.md) |")
        self.write("spec/README.md", "[图标](远山/图标.md)")
        self.write("spec/远山/图标.md", "## R1 两态\n[建立](../../change/远山/图标/建立.md)")
        self.write("change/README.md", "[建立](远山/图标/建立.md)")
        self.write("change/远山/图标/建立.md", "[原文](../../../spec/远山/图标.md#L1-L2)")

    def test_valid_archive(self):
        self.assertEqual(art.check(self.root)[1], [])

    def test_catalog_covers_each_specialty_directly(self):
        self.write("规范/专项/独立页.md", "# 独立页")
        self.assertIn("缺少规范目录 规范/README.md", art.check(self.root)[1])
        self.write("规范/README.md", "[通用](通用.md)")
        self.assertTrue(any("独立页.md 未从规范目录" in issue for issue in art.check(self.root)[1]))
        self.write("规范/README.md", "[通用](通用.md) [独立页](专项/独立页.md)")
        self.assertFalse(art.check(self.root)[1])

    def test_missing_or_reordered_actor_stage_is_reported(self):
        guide, heading = "规范/2D原画与精灵/人物设计与精绘.md", "2D 实机角色阶段检查"
        self.write("规范/README.md", "[通用](通用.md) [人物](2D原画与精灵/人物设计与精绘.md)")
        title = "### " + heading
        skill = Path(art_search.SKILL)
        link = f"[{heading}](../../../{guide}#2d-实机角色阶段检查)"
        for filename, text in ((skill, link), (skill.with_name("tasks.md"),
                                              f"阶段检查：{link} · 概念设计图、概念图自验、SVG 精细绘制、分件回拼、批量制作前")):
            path = self.root / filename
            self.write(filename, text + "\n" + path.read_text(encoding="utf-8"))
        steps = ["1. **概念设计图** 看全身", "2. **概念图自验** 美术通过后精绘",
                 "3. **SVG 精细绘制** 对照概念图", "4. **分件回拼** 试姿", "5. **批量制作前** 验代表角色"]
        for rows in (steps, steps[:2], steps[::-1], steps + steps, [], [steps[0], *steps[2:]]):
            with self.subTest(rows=rows):
                self.write(guide, "\n".join([title, *rows]))
                issues = art.check(self.root)[1]
                if rows == steps:
                    self.assertEqual(issues, [])
                else:
                    self.assertTrue(any(heading in issue for issue in issues))

    def test_actor_stages_linked_from_entrypoints(self):
        for path in ("AGENTS.md", art_search.SKILL, ".agents/skills/unity-art-2d/SKILL.md",
                     ".agents/skills/unity-art-animation/SKILL.md", "规范/角色动作与绑定/2D动画与Spine.md",
                     "规范/通用/美术工作.md", ".agents/skills/unity-art-2d/tasks.md"):
            with self.subTest(path=path):
                body = (art.ROOT / path).read_text(encoding="utf-8")
                self.assertIn("人物设计与精绘.md#2d-实机角色阶段检查", body)
                self.assertIn("人物设计与精绘.md#2d-人物概念图验收", body)

    def test_check_covers_unlisted_documents_but_search_stays_scoped(self):
        self.write("项目/远山/项目卡.md", "[交付](制作/路牌/接入.md)")
        self.write("spec/远山/路牌.md", "[新件](../../项目/远山/制作/新件.md) [他岗](../../项目/海岸/其他.md)")
        self.write("spec/README.md", "[路牌](远山/路牌.md) [图标](远山/图标.md)")
        self.write("项目/海岸/其他.md", "[未交付](未入库.md)")
        self.write("项目/远山/制作/草稿.md", "[草稿](未入库.md)")
        card = self.write("项目/远山/制作/路牌/接入.md", "[证据](缺失.log)")
        spec = self.write("项目/远山/制作/新件.md", "[在制](草稿.md) [材料](缺失.txt)")
        problems = art.check(self.root)[1]
        self.assertEqual(len(problems), 4, problems)
        for page, target in (("路牌/接入.md", "缺失.log"), ("新件.md", "缺失.txt"),
                             ("远山/制作/草稿.md", "未入库.md"), ("海岸/其他.md", "未入库.md")):
            self.assertTrue(any(f"{page}:1" in line.replace("\\", "/") and target in line
                                for line in problems), problems)
        pages = art.context_documents(self.root, "远山")
        handoffs = {p for p in art.search_documents(self.root, pages) if p.name != "项目卡.md"
                    and p.is_relative_to(self.root / "项目")}
        self.assertEqual(handoffs, {card, spec})

    def test_handoffs_and_nested_drafts_checked_for_transient_logs(self):
        self.write("项目/远山/项目卡.md", "[交付](制作/路牌/README.md)")
        self.write("项目/远山/制作/路牌/README.md", "[证据](Editor.log) [动画](Preview.cs#L1-L2)")
        self.write("项目/远山/制作/路牌/Editor.log", "本地文件")
        self.write("项目/远山/制作/路牌/Preview.cs", "// 一行")
        self.write("项目/远山/制作/练习/README.md", "[在制](未交付.md)")
        _, issues = art.check(self.root)
        self.assertEqual(len(issues), 3, issues)
        self.assertTrue(any("未交付.md" in issue for issue in issues))
        self.assertTrue(any("运行日志" in issue for issue in issues))
        self.assertTrue(any("行号越界" in issue for issue in issues))

    def test_history_move_and_repair_reruns_cli_without_cache(self):
        self.write("项目/远山/制作/菜单/报告.sha256", "abc  导出.png\n")
        self.write("项目/远山/制作/菜单/说明.md", "## 界面与图标\n")
        old = self.write("项目/远山/制作/菜单/接入.md",
                         "# 交接\n[画面](说明.md#界面与图标) [证据](报告.sha256#L1)\n")
        self.assertFalse(art.check(self.root)[1])
        moved = old.parent / "历史/01站前/接入.md"
        moved.parent.mkdir(parents=True)
        old.rename(moved)

        def cli():
            stdout, stderr = StringIO(), StringIO()
            with patch.object(art, "ROOT", self.root), patch.object(sys, "argv", ["art.py", "check"]), \
                    redirect_stdout(stdout), redirect_stderr(stderr):
                result = art.main()
            return result, stdout.getvalue(), stderr.getvalue().replace("\\", "/")

        code, output, errors = cli()
        self.assertEqual(code, 1)
        self.assertEqual(errors.count("历史/01站前/接入.md:2"), 2)
        self.assertIn("说明.md#界面与图标", errors)
        self.assertIn("报告.sha256#L1", errors)
        moved.write_text("[画面](../../说明.md#未定义) [证据](../../报告.sha256#L2)", encoding="utf8")
        code, _, errors = cli()
        self.assertEqual(code, 1)
        self.assertIn("缺少 Markdown 章节", errors)
        self.assertIn("行号越界", errors)
        moved.write_text("[画面](../../说明.md#界面与图标) [证据](../../报告.sha256#L1)", encoding="utf8")
        code, output, errors = cli()
        self.assertEqual((code, errors), (0, ""))
        self.assertIn("全仓库", output)
        self.assertIn("本地引用", output)
        self.assertFalse((self.root / ".vector-index").exists())

    def test_unlinked_documents_skip_examples_and_do_not_become_archive_pages(self):
        self.write("未归档/样例.MD", "【待填】\n```\n[示例](假资料.md)\n```\n"
                   "`[示例](假资料.md)` [站外](https://example.org/a)\n"
                   "![截图](图%20片.png) [章节](#标题)\n# 标题")
        self.write("未归档/图 片.png", "preview")
        for folder in (".vector-index", ".task-index", "__pycache__"):
            self.write(f"{folder}/缓存.md", "[不检查](404.md)")
        start, issues = art.check(self.root)
        self.assertFalse(issues, issues)
        self.write("未归档/另一个目录/草图.md", "[遗漏](缺图.png)")
        end, issues = art.check(self.root)
        self.assertEqual(end - start, 1)
        self.assertEqual(len(issues), 1)
        self.assertIn("缺图.png", issues[0])

    @unittest.skipUnless(shutil.which("git"), "需要 Git 创建隔离仓库")
    def test_git_inventory_untracked_ignored_removed_and_temporary_files(self):
        def git(*args):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

        git("init", "-q")
        removed = self.write("历史/已移走.md", "[旧](旧.png)")
        self.write("历史/已登记.md", "[引用](登记.png)")
        git("add", "-f", "--", "历史/已移走.md", "历史/已登记.md")
        removed.unlink()
        self.write(".gitignore", "临时/\n历史/已登记.md\n")
        self.write("临时/略过.md", "[忽略](忽略.png)")
        self.write("历史/新 建.MD", "[新](新增.png)")
        _, issues = art.check(self.root)
        self.assertEqual(len(issues), 2, issues)
        self.assertTrue(any("登记.png" in line for line in issues))
        self.assertTrue(any("新增.png" in line for line in issues))

    def test_extra_pages_count_link_occurrences_once_per_source(self):
        self.write("项目/远山/项目卡.md", "[交接](制作/接入.md)")
        self.write("项目/远山/制作/接入.md", "[引用](图.png)")
        self.write("项目/远山/制作/图.png", "preview")
        stats = art.CheckStats()
        base, issues = art.check(self.root, stats=stats)
        self.assertFalse(issues)
        self.assertEqual(stats.workbench, base)
        initial = stats.links
        self.write("项目/远山/制作/历史/旧版.md", "[A](../图.png) [B](../图.png) [C](../图.png)")
        now, issues = art.check(self.root, stats=stats)
        self.assertFalse(issues)
        self.assertEqual((stats.workbench, now, stats.links), (base, base + 1, initial + 3))

    def test_invalid_utf8_and_malformed_links_do_not_hide_other_problems(self):
        self.write("快照/损坏.md", "").write_bytes(b"\xff")
        self.write("快照/完好.md", "[表格](测量.tsv#L1-L3) [丢失](目录/路径.md)\n")
        self.write("快照/测量.tsv", "原文\n数据\n")
        _, issues = art.check(self.root)
        self.assertEqual(len(issues), 3, issues)
        self.assertTrue(any("损坏.md" in i and "UTF-8" in i for i in issues))
        self.assertTrue(any("行号越界" in i for i in issues))
        self.assertTrue(any("目录/路径.md" in i for i in issues))

    def test_git_missing_falls_back_but_git_error_cannot_silently_pass(self):
        (self.root / ".git").mkdir()
        self.write("资料/历史.md", "[缺失](找不到.png)")
        notices = set()
        with patch.object(art.subprocess, "run", side_effect=FileNotFoundError):
            _, issues = art.check(self.root, notices)
        self.assertTrue(any("目录扫描" in n for n in notices))
        self.assertTrue(any("找不到.png" in i for i in issues))
        error = subprocess.CalledProcessError(1, "git", stderr=b"listing failed")
        with patch.object(art.subprocess, "run", side_effect=error):
            with self.assertRaisesRegex(ValueError, "listing failed"):
                art.check(self.root)

    def test_local_config_optional_only_when_example_exists(self):
        self.write("README.md", "[本机](.codex/config.toml) [其他](私有/.codex/config.toml)")
        self.assertEqual(len(art.check(self.root)[1]), 2)
        self.write(".codex/config.example.toml", "# 示例")
        notices = set()
        _, issues = art.check(self.root, notices)
        self.assertEqual(len(notices), 1)
        self.assertEqual(len(issues), 1)
        self.assertIn("私有", issues[0])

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


    def test_heading_links_ignore_fences_and_accept_url_escapes(self):
        self.write("README.md", "[a](AGENTS.md#ui-控件与文字) [b](AGENTS.md#%E5%8A%A8%E4%BD%9C)\n"
                   "[c](AGENTS.md#示例)")
        self.write("AGENTS.md", "## UI 控件、与文字\n### 动作\n~~~\n## 示例\n~~~")
        issues = art.check(self.root)[1]
        self.assertEqual(len(issues), 1, issues)
        self.assertIn("#示例", issues[0])

    def test_broken_task_table_and_rule_having_only_history(self):
        self.write(Path(art_search.SKILL).with_name("tasks.md"),
                   "项目主题：共用\n| 任务 | 规范 |\n| --- | --- |\n| 动作 | [旧规范](../../../README.md) |")
        self.write("spec/工作台/美术协作.md", "## R1 规则\n[变更](../../change/README.md)")
        issues = "\n".join(art.check(self.root)[1])
        self.assertIn("任务表", issues)
        self.assertIn("R1 缺少对应执行入口", issues)

    def test_specialty_must_be_reachable_and_link_back_to_the_shared_workflow(self):
        path = ".agents/skills/unity-art-demo/SKILL.md"
        self.write(path, "---\nname: unity-art-wrong\n---\n[任务表](tasks.md)")
        self.write(Path(path).with_name("tasks.md"),
                   "项目主题：测试\n| 任务 | 规范 |\n| --- | --- |\n| 测试 | 无链接 |")
        issues = "\n".join(art.check(self.root)[1])
        for problem in ("未从总入口导航到", "缺少共用流程入口", "技能名与目录不符", "规范入口缺失"):
            self.assertIn(problem, issues)
        self.write(path, "---\nname: unity-art-demo\n---\n[共用](../unity-art/SKILL.md)\n"
                         "[任务表](tasks.md)\n| 仅供人读 | 值 | 另一个值 |")
        self.write(Path(path).with_name("tasks.md"),
                   "项目主题：测试\n| 任务 | 规范 |\n| --- | --- |\n| 实验、测试 | [执行](../../../规范/通用.md) |")
        home = self.root / art_search.SKILL
        self.write(home, home.read_text(encoding="utf-8") + "\n[专项](../unity-art-demo/SKILL.md)")
        self.assertEqual(art.check(self.root)[1], [])
        table = list(art_search.task_table(self.root))
        selected = list(art_search.select_routes(table, art_search.matched_words(table, "测试")))
        self.assertEqual([key for key, _, _ in selected], [path])
        tasks = Path(path).with_name("tasks.md")
        self.assertEqual(art_search.task_subject((self.root / tasks).read_text(encoding="utf8")), "测试")
        self.write(tasks, "| 任务 | 规范 |\n| --- | --- |\n| 实验 | [执行](../../../规范/通用.md) |")
        self.assertIn("项目主题", "\n".join(art.check(self.root)[1]))


class SearchIndex(LocalFixture):
    def test_context_reads_only_requested_project_and_shared_sources(self):
        common = [self.write("规范/工作.md", "# 规范"), self.write("knowledge/工作台/共用.md", "# 方法")]
        for project in ("远山", "海岸"):
            self.write(f"项目/{project}/项目卡.md", "[入口](制作/原件.md)")
            self.write(f"项目/{project}/制作/原件.md", "已交付")
            self.write(f"项目/{project}/制作/草稿.md", "在制")
            for layer in art.LAYERS:
                self.write(f"{layer}/{project}/模块.md", "本项目")
        def sources(project, include_experience=False):
            pages = art.context_documents(self.root, project, include_experience)
            return {p for p in art.search_documents(self.root, pages) if p.is_file()}

        self.assertEqual(sources(None), {common[0]})
        self.assertEqual(sources(None, True), set(common))
        self.assertEqual(sources("远山"), {common[0], self.root / "项目/远山/项目卡.md",
                                           self.root / "项目/远山/制作/原件.md",
                                           self.root / "spec/远山/模块.md", self.root / "change/远山/模块.md"})
        self.assertEqual(sources("远山", True), {*common, self.root / "项目/远山/项目卡.md",
                                           self.root / "项目/远山/制作/原件.md",
                                           *(self.root / folder / "远山/模块.md" for folder in art.LAYERS)})

    def test_failed_decoding_identifies_source_and_preserves_cache(self):
        page = self.write("规范/入口.md", "# 原件")
        art_search.build_index(self.root, [page])
        cache = self.root / art_search.INDEX
        before = cache.read_bytes()
        page.write_bytes(b"\x88")
        with self.assertRaisesRegex(ValueError, "规范/入口.md.*UTF-8"):
            art_search.build_index(self.root, [page])
        self.assertEqual(cache.read_bytes(), before)

    def test_practice_tag_applies_only_to_its_topic_and_breaks_ties(self):
        self.write("knowledge/README.md", "| 练习 · [甲](工作台/甲.md) | [原件](工作台/乙.md) |\n"
                   "| [乙](工作台/乙.md) | 练习 · [样例](工作台/甲.md) |")
        notes = art_search.practice_notes(self.root)
        self.assertEqual(notes, {"knowledge/工作台/甲.md"})
        pages = [self.write(f"knowledge/工作台/{n}.md", "# 遮罩") for n in "甲乙"]
        index = art_search.build_index(self.root, pages, cache=False)
        hits = art_search.ranked(index, art_search.terms("遮罩"), practices=notes)
        self.assertEqual([Path(r[0]).stem for r in hits], ["乙", "甲"])

    def test_incremental_refresh_uses_bytes_not_timestamps(self):
        source = self.write("规范/场景.md", "# 场景\n## 屋顶\n烟囱")
        kept = self.write("规范/灯光.md", "# 点光")
        paths = [source, kept]
        initial = art_search.build_index(self.root, paths)
        cache = self.root / art_search.INDEX
        before = cache.stat().st_mtime_ns
        again = art_search.build_index(self.root, paths)
        self.assertEqual(cache.stat().st_mtime_ns, before)
        stamp = source.stat().st_mtime_ns
        self.write(source, "# 场景\n## 墙面\n窗格")
        os.utime(source, ns=(stamp, stamp))
        updated = art_search.build_index(self.root, paths)
        self.assertEqual(again["规范/灯光.md"], updated["规范/灯光.md"])
        self.assertNotEqual(initial["规范/场景.md"][0], updated["规范/场景.md"][0])
        self.assertEqual(updated["规范/场景.md"][1][1][1], "墙面")
        source.unlink()
        added = self.write("规范/地板.md", "# 地板")
        last = art_search.build_index(self.root, [*paths, added])
        self.assertEqual(set(last), {"规范/地板.md", "规范/灯光.md"})

    def test_invalid_cache_no_cache_and_only_direct_handoffs(self):
        card = self.write("项目/远山/项目卡.md", "[链接](在制/工序.md)")
        doc = self.write("项目/远山/在制/工序.md", "# 工序\n[未交付](草稿.md)")
        self.write("项目/远山/在制/草稿.md", "不应出现")
        self.write("项目/远山/在制/脚本.py", "不应出现")
        broken = self.write(art_search.INDEX, "{")
        read = art_search.build_index(self.root, art.search_documents(self.root), cache=False)
        self.assertEqual(broken.read_text(encoding="utf-8"), "{")
        self.assertEqual(set(read), {p.relative_to(self.root).as_posix() for p in (doc, card)})
        rebuilt = art_search.build_index(self.root, art.search_documents(self.root))
        self.assertEqual(read, rebuilt)
        self.assertNotEqual(broken.read_text(encoding="utf-8"), "{")

    def test_dates_before_index_order_and_no_filesystem_order(self):
        names = ["2026-11-01-早.md", "2026-12-13-首交.md", "2026-12-13-返工.md", "未定.md"]
        paths = [self.write("change/远山/角色/" + name, "# 动作") for name in names]
        index = art_search.build_index(self.root, paths, cache=False)
        ordered = [p.relative_to(self.root).as_posix() for p in paths]
        results = art_search.chronological(art_search.ranked(index, []), [ordered[0], ordered[2], ordered[1]])
        self.assertEqual([r[0] for r in results], ordered[2::-1])


class SearchCommands(unittest.TestCase):
    """Read-only exercises of the real routing table and archive."""

    def cli(self, *args, code=0):
        # Exercise the actual parser and reading list for every wording, but avoid
        # starting a new Python process for hundreds of successful context queries.
        if args[0] != "context" or code:
            return self.process(*args, code=code)
        argv = ["art.py", *args, "--no-cache"]
        with patch.object(sys, "argv", argv), redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            self.assertEqual(art.main(), code, err.getvalue())
        return out.getvalue() + err.getvalue()

    def process(self, *args, code=0):
        cmd = [sys.executable, "-B", "-X", "utf8", str(art.ROOT / "工具/art.py"), *args, "--no-cache"]
        result = subprocess.run(cmd, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout + result.stderr

    def test_context_process_matches_in_memory_entrypoint(self):
        for options in (("--task", "三维游戏里的主角，正式动作另岗"),
                        ("--task", "只做背包页和配音", "--experience", "off"),
                        ("--project", "驮春记", "--task", "青禾跑步脚滑返工")):
            with self.subTest(options=options):
                self.assertEqual(self.cli("context", *options), self.process("context", *options))

    def test_project_before_general_and_no_other_projects(self):
        out = self.cli("find", "菜单 转场", "--project", "逆晓列车")
        self.assertIn("项目/逆晓列车/行车册/", out.splitlines()[0])
        self.assertNotIn("驮春记/", out)
        self.assertNotIn("潮痕放映社/", out)

    def test_find_matches_original_content_line_and_digest(self):
        out = self.cli("find", "跑步 脚滑", "--limit", "1", "--sha256").strip()
        self.assertEqual(len(out.splitlines()), 1)
        name, line = out.split(" · ")[0].split(":")
        doc = art.ROOT / name
        self.assertIn("脚滑", doc.read_text(encoding="utf-8").splitlines()[int(line) - 1])
        self.assertIn(hashlib.sha256(doc.read_bytes()).hexdigest(), out)
        self.assertNotIn("SKILL.md", out)

    def test_action_edit_uses_the_character_module_and_its_follow_up(self):
        for query in ("青禾跑步脚滑返工", "跑步 脚滑", "角色动作"):
            with self.subTest(query=query):
                out = self.cli("context", "--project", "驮春记", "--task", query)
                self.assertIn("spec/驮春记/人物与信物.md", out)
                self.assertIn("青禾倒地贴合.md", out)
                self.assertIn("角色动作与绑定/动作设计与验收.md", out)
                self.assertNotIn("spec/驮春记/原声.md", out)
                self.assertNotIn("spec/驮春记/界面.md", out)
                self.assertNotIn("UI与动效/动效与转场.md", out)

    def test_cardless_projects_are_scoped_to_the_correct_exception(self):
        out = self.cli("context", "--project", "灰钟挽歌", "--task", "菜单 待机循环 盘点")
        for expected in ("_ricca", "明确同意", "角色动作与绑定/动作设计与验收.md", "按类别核实来源"):
            self.assertIn(expected, out)
        other = self.cli("context", "--project", "2dtest", "--task", "UI按钮小改")
        self.assertIn("折影邮差", other)
        self.assertIn("原创", other)
        self.assertNotIn("_ricca", other)

    def test_spec_card_row_wins_over_an_unrelated_use_of_transition(self):
        out = self.cli("context", "--task", "UI 转场", "--project", "驮春记")
        self.assertIn("项目/驮春记/制作/杏花旅记/README.md", out)
        self.assertNotIn("人物与信物/README.md", out)
        restricted = self.cli("find", "角色 自制", "--project", "灰钟挽歌", "--limit", "1")
        self.assertIn("AGENTS.md:", restricted)
        self.assertIn("明确同意", restricted)
        self.assertNotIn("折影邮差", restricted)

    def test_ui_interaction_routes_without_explicit_motion_request(self):
        for task in ("制作游戏UI", "武学界面", "菜单翻页和返回直接利落", "按钮反馈"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("UI与动效/动效与转场.md"), 1)
        self.assertNotIn("UI与动效/动效与转场.md", self.cli("context", "--task", "静态图标"))

    def test_reference_standard_applies_across_art_tasks(self):
        guide = "规范/通用/美术工作.md"
        title = "参考选择标准"
        self.assertIn("### " + title, (art.ROOT / guide).read_text(encoding="utf-8-sig").splitlines())
        practices = art_search.practice_notes(art.ROOT)
        for task in ("像素角色", "场景灯光", "UI", "高精度模型", "角色动作", "战斗特效", "声音"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn(f"{guide}#{title}", out)
                self.assertIn("优先筛选外部成熟作品", out)
                self.assertIn("缺少合格标杆时注明缺口", out)
                for path in practices:
                    self.assertNotIn(path, out)

    def test_named_practice_notes_remain_searchable_with_scope(self):
        for name, note in (("霁翎", "霁翎建模复盘"), ("夜巡电台", "UI转场复查")):
            with self.subTest(name=name):
                hits = self.cli("find", name, "--limit", "30").splitlines()
                self.assertTrue(any(f"工作台/{note}.md:" in hit and "练习复盘，仅供查方法" in hit
                                    for hit in hits))
                self.assertTrue(any(hit.startswith("change/工作台/") and "历史记录" in hit
                                    for hit in hits))

    def test_audio_reference_includes_project_and_listening_conditions(self):
        out = self.cli("context", "--task", "水上戏班环境音", "--project", "江湖留痕")
        self.assertIn("spec/江湖留痕/声音.md", out)
        self.assertIn("声音参考与同场试听", out)

    def test_specific_routes_and_combined_topics(self):
        ui = self.cli("context", "--task", "UI 转场")
        self.assertEqual(ui.count("UI与动效/动效与转场.md"), 1)
        self.assertIn("画面设计与动态验收.md", ui)
        self.assertNotIn("霁翎", ui)
        self.assertNotIn("夜巡电台", ui)
        self.assertNotIn("UI转场复查.md", ui)
        model = self.cli("context", "--task", "高精度模型")
        self.assertNotIn("霁翎", model)
        self.assertIn("高精度模型验收", model)
        self.assertIn("3D模型与材质/设计图验收.md", model)
        vfx = self.cli("context", "--task", "战斗特效", "--project", "3dtest1")
        self.assertIn("spec/潮痕放映社/战斗特效.md", vfx)
        self.assertIn("分层选型", vfx)

    def test_spoken_requests_route_to_relevant_specialties_only(self):
        cases = {
            "静态 UI 图标": {"ui"}, "按钮动画": {"ui"}, "动态立绘": {"2d", "animation"},
            "静态 2D 角色立绘": {"2d"}, "静态立绘和 Spine 分件": {"2d", "animation"},
            "SVG 精细矢量绘制＋Spine": {"2d", "animation"}, "静态 SVG 角色": {"2d"},
            "静态 SVG 图标": {"ui"}, "静态位图角色": {"2d"},
            "原画拆件做立绘待机": {"2d", "animation"},
            "分层位图＋Spine": {"2d", "animation"},
            "动态立绘图集重帧": {"2d", "animation"},
            "修复 2D 关卡的横移接缝": {"2d"}, "3D角色绑定": {"3d", "animation"},
            "灰模光照": {"environment"}, "只做受击音效": {"audio"},
            "卡肉弱": {"animation", "vfx"}, "技能不流畅": {"vfx"},
            "UI VFX": {"ui", "vfx"}, "GUID 引用": set(),
            "三渲二角色": {"3d"}, "脸部 SDF": {"3d"}, "三渲二场景": {"environment"},
            "电影级布光": {"environment"}, "电影级写实": {"3d", "environment"},
            "三渲二风格和电影级写实风格": {"3d", "environment"},
            "静态日式街景": {"environment"}, "场景动画": {"environment"},
            "街道场景建模": {"environment", "3d"}, "角色动画化": {"animation"},
            "形态键回导": {"animation", "3d"}, "布旗动画": {"animation", "3d"},
        }
        for task, expected in cases.items():
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                skills = [line.split(" · ")[1] for line in out.splitlines() if line.startswith("技能 · ")]
                self.assertCountEqual(skills, [f".agents/skills/unity-art-{k}/SKILL.md" for k in expected])
                targets = [line.split(" · ")[1] for line in out.splitlines() if line.startswith("专项 · ")]
                self.assertEqual(len(targets), len(set(targets)))
                if task == "静态 UI 图标":
                    self.assertNotIn("UI与动效/动效与转场.md", out)
                if "2D 关卡" in task:
                    self.assertNotIn("场景与灯光/关卡空间设计与验收.md", out)

    def test_render_style_guides(self):
        for task in ("深入研究一下PBR和NPR", "pbr 材质", "NPR", "卡通分色", "混合渲染"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("· 分开检查影形、底材与表层反射"), 1)
                self.assertNotIn("青釉", out)
        self.assertNotIn("底材与表层反射", self.cli("context", "--task", "UI 按钮动画"))
        both = self.cli("context", "--task", "三渲二风格和电影级写实风格")
        self.assertEqual(both.count("· 三渲二造型与明暗，按定稿查用线和受光"), 1)
        self.assertEqual(both.count("· 分查材质、灯面和显示变换"), 1)
        self.assertNotIn("方法线索", both)
        study = self.cli("context", "--task", "学习三渲二风格和电影级写实风格")
        self.assertIn("knowledge/工作台/三渲二与电影级写实.md", study)
        for task in ("3渲2", "赛璐璐渲染", "脸影", "Unity Toon Shader", "ToonShader"):
            with self.subTest(task=task):
                self.assertIn("三渲二造型与明暗", self.cli("context", "--task", task))
        for task in ("静态2D立绘", "UI 描边", "角色挥手动画"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertNotIn("三渲二造型与明暗", out)
                self.assertNotIn("分查材质、灯面", out)

    def test_street_visibility_and_animation_round_trip(self):
        out = self.cli("context", "--task", "完成一个动画化日式街道场景建模（不需要大规模，这只是测试）")
        for label in ("区分美术风格和实际运动", "街景视线与分时遮挡", "拼接与光照", "网格与材质"):
            self.assertEqual(out.count("· " + label), 1)
        self.assertNotIn("方法线索", out)
        study = self.cli("context", "--task", "完成一个动画化日式街道场景建模（不需要大规模，这只是测试）",
                         "--experience", "on")
        self.assertIn("日式三渲二街景的色块与投影", study)
        self.assertNotIn("角色动作与绑定/动作设计与验收.md", out)
        self.assertNotIn("汐见坂", out)
        for task in ("街景", "道口动画", "信号灯被挡", "场景循环"):
            self.assertIn("街景视线与分时遮挡", self.cli("context", "--task", task))
        for task in ("GLB 回导后只向一侧摆", "GLB 动画", "形态键回导", "布旗动画", "帧间串亮"):
            out = self.cli("context", "--task", task)
            self.assertEqual(out.count("帧间复查") + out.count("回导看极值与帧间切换"), 1)
        for task in ("三渲二场景", "角色挥手动画", "UI 按钮动画", "横版场景", "静态 2D 立绘"):
            self.assertNotIn("街景视线与分时遮挡", self.cli("context", "--task", task))

    def test_environment_style_scope(self):
        fog = "远近层次，采用局部雾时固定曝光对照"
        garden = self.cli("context", "--task", "中式写实竹林庭院场景建模")
        self.assertIn(fog, garden)
        self.assertNotIn("日式三渲二街景", garden)
        self.assertNotIn("道口交替信号", garden)
        toon = self.cli("context", "--task", "三渲二场景")
        self.assertIn("三渲二合景与角色辨识", toon)
        self.assertNotIn(fog, toon)

    def test_model_review_for_new_assets_and_repairs(self):
        for task in ("后续的建模", "做一个静态三维人物", "用 Blender 做一把匕首",
                     "角色布线和减面", "护甲重拓扑", "侧脸嘴线悬空", "低模道具换材质",
                     "换花纹后侧面拉伸", "抬臂时护腕不跟手", "屈肘时衣袖穿模"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn("unity-art-3d/SKILL.md", out)
                self.assertEqual(out.count("· 建模取舍与复查"), 1)
                self.assertNotIn("unity-art-animation/", out)
                self.assertNotIn("冬季校服模型复查", out)
        rig = self.cli("context", "--task", "3D 角色绑定")
        self.assertIn("建模取舍与复查", rig)
        self.assertIn("片段与挂点", rig)
        for task in ("静态 2D 角色立绘", "只做角色挥手动画", "关卡布点",
                     "给 2D 立绘的袖子换花纹", "做一段抬臂动画"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertNotIn("unity-art-3d/", out)
                self.assertNotIn("建模取舍与复查", out)

    def test_model_fidelity_and_cost_are_independent_of_round_trip(self):
        fidelity = "· 成品是否忠实于设计稿"
        cost = "· 整件面数与材质开销"
        for task in ("短发眼镜少女建模", "模型是否忠实于设计稿", "你的三角面就过多了", "角色布线和减面", "护甲重拓扑"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count(fidelity), 1)
                self.assertEqual(out.count(cost), 1)
                self.assertNotIn("杏音建模复盘", out)
        for task in ("还有人脸似乎也和一开始的设计图有较大差别", "静态 2D 立绘是否忠实于设计稿"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count(fidelity), 1)
                self.assertNotIn(cost, out)
                self.assertNotIn("unity-art-3d/", out)

    def test_model_feedback_pose_and_surface_checks(self):
        for task in ("模型质感还是和设定图查很多，你反思一下问题在哪里", "发束像硬块，镜框遮眼", "兜帽像圆管"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("· 成品是否忠实于设计稿"), 1)
                self.assertEqual(out.count("· 建模取舍与复查"), 1)
                self.assertNotIn("星野凛", out)
        for task in ("检查掌指连接", "虎口网格自交", "拇指根部扭折"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn("unity-art-3d/SKILL.md", out)
                self.assertEqual(out.count("· 建模取舍与复查"), 1)
                self.assertNotIn("unity-art-animation/", out)
        for task in ("画一张戴眼镜的角色立绘", "挥手动画的手指姿势", "背包界面的质感"):
            with self.subTest(task=task):
                self.assertNotIn("unity-art-3d/", self.cli("context", "--task", task))

    def test_gait_and_weapon_feedback_select_different_checks(self):
        general = self.cli("context", "--task", "还是缺少力量感")
        self.assertIn("按动作选检查点", general)
        self.assertNotIn("持械动作的握点", general)
        gait = "走跑时分开看身体和地面"
        weapon = "持械动作的握点、刃向和重量感"
        cases = {
            "摆臂和手部动作有点奇怪，你有整体查看协调性吗？": [gait],
            "再做一个走路动画": [gait],
            "持剑跑时后手脱柄": [gait, weapon],
            "再做一个大幅度劈砍的动作": [weapon],
            "剑的刃口没有对着砍下去的方向，当前更像拍击": [weapon],
            "还是缺少力量感，没有势大力沉的感觉，你可以参考一下怪物猎人的大剑攻击模组": [weapon],
        }
        for task, expected in cases.items():
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("unity-art-animation/SKILL.md"), 1)
                for section in (gait, weapon):
                    self.assertEqual(out.count("· " + section), int(section in expected))
                self.assertNotIn("冬季校服模型复查", out)

    def test_single_hand_and_combo_feedback_reaches_the_right_checks(self):
        cases = {
            "动作不符合直觉，姿势单看都对": "先判视觉直觉",
            "关于直觉上的连贯感和流畅感你有明确吗？": "先判视觉直觉",
            "不拿剑的那只手很奇怪": "单手持械与挥幅",
            "你可能挥的幅度和身体摆动的幅度不够大？": "单手持械与挥幅",
            "当前最大的问题是你的动作并没有直觉上的连贯感和流畅感，说白了就是手感不好。": "连击衔接",
            "两段连招动作之间会回站姿": "连击衔接",
            "原画分件做动态立绘": "2D 角色动作选型",
            "Spine 连击动作转身时换错图": "Spine 分件与播放",
        }
        for task, section in cases.items():
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("unity-art-animation/SKILL.md"), 1)
                self.assertEqual(out.count("· " + section), 1)
                self.assertNotIn("左乐", out)
        for task, specialty in (("一张 2D 角色三视图", "2d"), ("斜俯视八方向站姿", "2d"),
                                ("用 Blender 建模一把单手剑", "3d"),
                                ("单手剑挥砍音效", "audio"), ("连续挥剑拖尾", "vfx")):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn(f"unity-art-{specialty}/", out)
                self.assertNotIn("unity-art-animation/", out)
        both = self.cli("context", "--task", "斜俯视八方向站姿加挥剑动作")
        self.assertIn("unity-art-2d/", both)
        self.assertIn("unity-art-animation/", both)

    def test_weapon_prop_sound_and_effect_do_not_imply_an_animation(self):
        for task, skill in (("用 Blender 做一把双手剑", "3d"), ("只做挥砍音效", "audio"),
                            ("走路音效", "audio"), ("只做重劈特效", "vfx"), ("挥剑拖尾", "vfx")):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn(f"unity-art-{skill}/", out)
                self.assertNotIn("unity-art-animation/", out)
        both = self.cli("context", "--task", "重劈动作和命中音效")
        self.assertIn("unity-art-animation/", both)
        self.assertIn("unity-art-audio/", both)

    def test_grip_and_ground_contact_feedback(self):
        for task in ("你的握剑手没有正握（手不对），剑的握持也不对（反手了）",
                     "另做一个重挥，重挥完全可以砸进地里，体现力量感",
                     "剑刃入地后拔剑动作有点滑"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("· 持械动作的握点、刃向和重量感"), 1)
                self.assertNotIn("走跑时分开看身体和地面", out)
                self.assertNotIn("江行舟持剑动作复盘", out)
        mixed = self.cli("context", "--task", "握剑手没有正握，跑步动作整体还行")
        self.assertIn("走跑时分开看身体和地面", mixed)
        self.assertIn("持械动作的握点、刃向和重量感", mixed)

    def test_blade_effects_selection_and_adjacent_tasks(self):
        section = "· 武器附魔与挥砍拖尾"
        for task in ("剑火焰附魔", "刀光没跟上剑", "挥砍拖尾", "剑火焰附魔特效和一个挥砍特效",
                     "挥砍特效要顺着剑的挥砍出现，特效并没有正确触发"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("unity-art-vfx/SKILL.md"), 1)
                self.assertEqual(out.count(section), 1)
                self.assertEqual(out.count("· 分层选型与实景复验"), 1)
                self.assertNotIn("焰锋", out)
        for task in ("只做挥砍音效", "武器附魔音效", "武器附魔图标", "只做挥剑动作", "火星粒子拖尾"):
            with self.subTest(task=task):
                self.assertNotIn(section, self.cli("context", "--task", task))
        mixed = self.cli("context", "--task", "挥砍动作和挥砍拖尾")
        self.assertIn(section, mixed)
        self.assertIn("持械动作的握点、刃向和重量感", mixed)

    def test_strike_motion_and_effect_share_one_review(self):
        review = "· 动作与特效按同一招制作"
        task = "2D游戏特效练习，先尝试一下拳风和刀光特效（刀光特效要跟随刀尖的方向）"
        out = self.cli("context", "--task", task)
        self.assertEqual(out.count(review), 1)
        self.assertEqual(out.count("· 武器附魔与挥砍拖尾"), 1)
        self.assertNotIn("unity-art-animation/", out)
        for task in ("特效都和动作不太匹配，是因为动作和特效分开制作的原因吗？",
                     "特效跟不上动作", "动作特效不同步", "挥砍动作和挥砍拖尾"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn("unity-art-animation/", out)
                self.assertIn("unity-art-vfx/", out)
                self.assertEqual(out.count(review), 1)

    def test_strike_effect_only_and_neighbours(self):
        review = "· 动作与特效按同一招制作"
        out = self.cli("context", "--task", "只做拳风")
        self.assertIn(review, out)
        self.assertNotIn("unity-art-animation/", out)
        self.assertNotIn("· 武器附魔与挥砍拖尾", out)
        for task, skill in (("只做拳风音效", "audio"), ("刀光图标", "ui"), ("剑光音效", "audio"),
                            ("只做挥砍动作", "animation"), ("环境特效", "vfx"), ("武器附魔特效", "vfx")):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertNotIn(review, out)
                self.assertEqual([s for s in out.splitlines() if s.startswith("技能 · ")],
                                 [f"技能 · .agents/skills/unity-art-{skill}/SKILL.md"])

    def test_heavy_swing_effect_or_sound_only(self):
        for task, skill in (("只做重挥音效", "audio"), ("剑刃入地音效", "audio"),
                            ("只做重挥特效", "vfx"), ("重挥拖尾", "vfx"), ("剑刃入地特效", "vfx")):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn(f"unity-art-{skill}/", out)
                self.assertNotIn("unity-art-animation/", out)
        out = self.cli("context", "--task", "重挥动作和剑刃入地音效")
        self.assertIn("unity-art-animation/", out)
        self.assertIn("unity-art-audio/", out)

    def test_2d_gameplay_actors_share_a_production_default(self):
        for task in ("可控制的 2D 角色（包括敌人，其实就是 2D 游戏中的实机人物）",
                     "2D游戏中的实机人物", "做一个可操控的2D角色", "做一批 2D 敌人",
                     "做一个 2D 实机角色，四足动物", "2D 怪物", "2D 实机角色用 SVG 绘制并做跑步动画",
                     "剧情近景后进入战斗的 2D 实机角色",
                     "给 2D 游戏的敌人做攻击和受击动作", "2D 精英怪", "2D 首领",
                     "2D BOSS", "2D 队友和场内 NPC", "二维游戏里的小怪", "2D 游戏中的角色",
                     "制作一个 2D 游戏里的路人", "2D 敌方单位", "2D 游戏里的小兵",
                     "2D 玩家", "2D 角色的走路和待机", "2D 角色的八向移动", "2D 战斗动画",
                     "2D 角色动作", "2D 角色的走跑和持剑连击", "2D 战斗动作要接上下一击"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                for item in ("unity-art-2d/SKILL.md", "unity-art-animation/SKILL.md",
                             "· 2D 实机角色的默认制作方案", "· 2D 角色动作选型",
                             "· Spine 分件与播放", "· 2D 混合动画与 Unity 原生播放"):
                    self.assertEqual(out.count(item), 1)
                self.assertNotIn("江行舟持剑动作复盘", out)

    def test_character_artwork_is_independent_of_animation_tools(self):
        for task in ("2D 人物绘制", "SVG 人物", "SVG 角色绘制", "只做 SVG 分件",
                     "仅绘制 2D 敌人", "只画 2D 角色", "2D 实机人物静态立绘"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn("unity-art-2d/SKILL.md", out)
                self.assertNotIn("unity-art-animation/SKILL.md", out)
        for task in ("2D 人物制作规范改进", "2D 角色", "2D 角色制作"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn("unity-art-2d/SKILL.md", out)
                self.assertIn("· 2D 角色动作选型", out)
                self.assertNotIn("· 2D 实机角色的默认制作方案", out)
                self.assertNotIn("Spine 分件与播放", out)

    def test_2d_actor_mentions_can_have_other_deliverables(self):
        for task in ("2D 敌人静态立绘", "2D 主角菜单待机", "2D 游戏中的首领血条",
                     "2D 敌人受击音效", "只做 2D 首领的出招特效", "2D 角色三视图",
                     "2D NPC 对话头像", "2D 敌人只盘点", "2D 首领舞台", "3D 玩家角色跑步"):
            with self.subTest(task=task):
                self.assertNotIn("· 2D 实机角色的默认制作方案", self.cli("context", "--task", task))
        out = self.cli("context", "--task", "2D 敌人攻击动作和命中特效")
        self.assertIn("· 2D 实机角色的默认制作方案", out)
        self.assertIn("unity-art-vfx/SKILL.md", out)

    def test_2d_hybrid_animation_routes_follow_the_artwork_and_playback(self):
        guide = "· 2D 混合动画与 Unity 原生播放"
        for task in ("我现在让你做2D动作，你会怎么做？",
                     "原画分件＋局部形变＋离线骨骼动画烘焙＋Unity 原生动画",
                     "立绘用离线骨骼烘焙", "原画拆件用 Unity 原生动画", "2D 骨骼烘焙",
                     "2D 混合动作", "原画分件＋局部形变", "原画拆件局部形变做待机",
                     "SVG 人物菜单待机", "2D 主角菜单待机", "2D 剧情近景的角色动画", "动态立绘图集重帧"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("unity-art-animation/SKILL.md"), 1)
                self.assertEqual(out.count("unity-art-2d/SKILL.md"), 1)
                self.assertEqual(out.count("· 2D 角色动作选型"), 1)
                self.assertEqual(out.count(guide), 1)
                self.assertNotIn("· 2D 实机角色的默认制作方案", out)
                self.assertNotIn("Spine 分件与播放", out)
        menu = self.cli("context", "--project", "开放都市", "--task", "菜单人物待机，切换时继续走")
        self.assertIn("UI 往返与中断", menu)
        self.assertIn(guide, menu)
        self.assertIn("原件入口 · 项目/开放都市/制作/菜单/接入.md", menu)
        for task in ("静态 2D 角色立绘", "只做原画分件", "静态立绘局部形变修正", "3D 角色离线骨骼动画烘焙",
                     "2D 游戏的按钮用 Unity 原生动画", "Spine 换装", "2D 关卡横移"):
            with self.subTest(task=task):
                self.assertNotIn(guide, self.cli("context", "--task", task))

    def test_smear_frames_and_spine_can_share_one_action(self):
        for task in ("手绘逐帧和速度变形帧", "Spine 挥刀加拖影帧", "局部逐帧 Smear Frames"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertEqual(out.count("unity-art-animation/SKILL.md"), 1)
                self.assertIn("Spine 分件与播放", out)
                self.assertIn("用逐帧表现速度和冲击", out)
        self.assertNotIn("unity-art-animation/", self.cli("context", "--task", "用拖尾特效表现速度感"))

    def test_inventory_and_static_requests_keep_project_limits(self):
        inventory = self.cli("context", "--project", "灰钟挽歌", "--task", "只盘点菜单中角色待机和出现特效")
        for item in ("_ricca", "模板/资产盘点.md", "unity-art-animation/", "unity-art-vfx/", "unity-art-ui/"):
            self.assertIn(item, inventory)
        self.assertNotIn("UI与动效/动效与转场.md", inventory)
        static = self.cli("context", "--project", "2DTest", "--task", "只要静态背包 UI 图标和精灵小样")
        for item in ("原创", "unity-art-2d/", "unity-art-ui/"):
            self.assertIn(item, static)
        self.assertNotIn("UI与动效/动效与转场.md", static)
        self.assertIn("UI与动效/动效与转场.md", self.cli("context", "--task", "静态图标和菜单翻页"))

    def test_combat_readability_follows_each_module_back_to_its_own_sources(self):
        out = self.cli("context", "--project", "反拍街区", "--task", "多人同拍时来不及读招，想知道从哪里排查")
        for subject in ("animation", "audio", "ui", "vfx"):
            self.assertIn(f"unity-art-{subject}/SKILL.md", out)
        for module in ("声音", "战斗特效", "界面"):
            for folder in ("spec/反拍街区/", "项目/反拍街区/制作/", "change/反拍街区/"):
                self.assertIn(folder + module, out)
        self.assertIn("从反馈选对照", out)
        self.assertIn("危险与成功同屏", out)
        self.assertIn("混战读招要回看还能决定的那一刻", out)
        self.assertNotIn("读招牌", self.cli("find", "读招", "--project", "反拍街区"))

    def test_every_declared_task_can_reach_its_guides(self):
        table = list(art_search.task_table(art.ROOT))
        index = art_search.build_index(art.ROOT, art.context_documents(art.ROOT, None), cache=False)
        for skill, names, links in table:
            for name in names:
                with self.subTest(skill=skill, task=name):
                    selected = list(art_search.select_routes(table, art_search.matched_words(table, name)))
                    self.assertIn((skill, names, links), selected)
                    self.assertIn((skill, names, links), art_search.task_scope(table, name)[2])
                    self.assertTrue(list(art_search.route_lines(art.ROOT, index, selected)))

    def test_recent_filter_ambiguous_alias_and_empty_search(self):
        recent = self.cli("recent", "青禾", "--project", "驮春记", "--limit", "1")
        self.assertIn("青禾倒地贴合", recent)
        for command in (("find", "角色"), ("context", "--task", "角色"), ("recent",)):
            error = self.cli(*command, "--project", "3DTest", code=1)
            self.assertIn("逆晓列车", error)
            self.assertIn("驮春记", error)
        self.assertIn("检索词", self.cli("find", "  ", code=1))
        self.assertIn("正整数", self.cli("recent", "--limit", "0", code=1))


if __name__ == "__main__":
    unittest.main()
