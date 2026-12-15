"""Regression tests for document scaffolding and archive navigation."""

from pathlib import Path
import hashlib
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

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

    def test_design_links_from_generated_scene(self):
        for name in ("规范/3D关卡空间设计与验收.md", "规范/制作与验收.md",
                     "规范/3D设计图验收.md", "示例/霁翎后摆对照.png", "示例/云腹货场空间推演.md"):
            self.write(name, "# 参考")
        folder = art.new(self.root, "远山", "高架货场", ["场景", "3D", "核对"])
        issues = []
        for name in ("场景与灯光.md", "3D角色与道具.md"):
            page = folder / name
            links = set(art.local_links(self.root, page, page.read_text(encoding="utf-8"), issues))
            self.assertIn(self.root / "规范/制作与验收.md", links)
            self.assertIn(self.root / "规范/3D设计图验收.md", links)
            if name == "3D角色与道具.md":
                self.assertIn(self.root / "示例/霁翎后摆对照.png", links)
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
        self.write("spec/README.md", "[图标](远山/图标.md)")
        self.write("spec/远山/图标.md", "## R1 两态\n[建立](../../change/远山/图标/建立.md)")
        self.write("change/README.md", "[建立](远山/图标/建立.md)")
        self.write("change/远山/图标/建立.md", "[原文](../../../spec/远山/图标.md#L1-L2)")

    def test_valid_archive(self):
        self.assertEqual(art.check(self.root)[1], [])

    def test_only_card_linked_handoffs_checked_for_transient_logs(self):
        self.write("项目/远山/项目卡.md", "[交付](制作/路牌/README.md)")
        self.write("项目/远山/制作/路牌/README.md", "[证据](Editor.log) [动画](Preview.cs#L1-L2)")
        self.write("项目/远山/制作/路牌/Editor.log", "本地文件")
        self.write("项目/远山/制作/路牌/Preview.cs", "// 一行")
        self.write("项目/远山/制作/练习/README.md", "[在制](未交付.md)")
        _, issues = art.check(self.root)
        self.assertEqual(len(issues), 2, issues)
        self.assertTrue(any("运行日志" in issue for issue in issues))
        self.assertTrue(any("行号越界" in issue for issue in issues))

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
        self.write(art_search.SKILL, "---\nname: unity-art\n---\n| 动作 | [旧规范](../../../README.md) |")
        self.write("spec/工作台/美术协作.md", "## R1 规则\n[变更](../../change/README.md)")
        issues = "\n".join(art.check(self.root)[1])
        self.assertIn("任务表", issues)
        self.assertIn("R1 缺少对应执行入口", issues)


class SearchIndex(LocalFixture):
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
        cmd = [sys.executable, "-B", "-X", "utf8", str(art.ROOT / "工具/art.py"), *args, "--no-cache"]
        result = subprocess.run(cmd, capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout + result.stderr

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
                self.assertIn("角色动作设计与验收.md", out)
                self.assertNotIn("spec/驮春记/原声.md", out)
                self.assertNotIn("spec/驮春记/界面.md", out)
                self.assertNotIn("UI动效与转场.md", out)

    def test_cardless_projects_are_scoped_to_the_correct_exception(self):
        out = self.cli("context", "--project", "灰钟挽歌", "--task", "菜单 待机循环 盘点")
        for expected in ("_ricca", "明确同意", "角色动作设计与验收.md", "按类别核实来源"):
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
                self.assertEqual(out.count("UI动效与转场.md"), 1)
        self.assertNotIn("UI动效与转场.md", self.cli("context", "--task", "静态图标"))

    def test_reference_standard_applies_across_art_tasks(self):
        guide = "规范/美术工作.md"
        title = "参考选择标准"
        self.assertIn("### " + title, (art.ROOT / guide).read_text(encoding="utf-8-sig").splitlines())
        for task in ("像素角色", "场景灯光", "UI", "高精度模型", "战斗特效", "声音"):
            with self.subTest(task=task):
                out = self.cli("context", "--task", task)
                self.assertIn(f"{guide}#{title}", out)

    def test_audio_reference_includes_project_and_listening_conditions(self):
        out = self.cli("context", "--task", "水上戏班环境音", "--project", "江湖留痕")
        self.assertIn("spec/江湖留痕/声音.md", out)
        self.assertIn("声音参考与同场试听", out)

    def test_specific_routes_and_combined_topics(self):
        ui = self.cli("context", "--task", "UI 转场")
        self.assertEqual(ui.count("UI动效与转场.md"), 1)
        self.assertIn("画面设计与动态验收.md", ui)
        self.assertNotIn("霁翎", ui)
        model = self.cli("context", "--task", "高精度模型")
        self.assertIn("霁翎", model)
        self.assertIn("3D设计图验收.md", model)
        vfx = self.cli("context", "--task", "战斗特效", "--project", "3dtest1")
        self.assertIn("spec/潮痕放映社/战斗特效.md", vfx)
        self.assertIn("分层选型", vfx)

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
