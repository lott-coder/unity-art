"""Project selection and handoff tests, using the same in-memory reader as context."""

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase

import art
import art_search as search


class ProjectRoutes(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = list(search.task_table(art.ROOT))
        cls.indices = {}

    def context(self, project, phrase):
        if project not in self.indices:
            pages = art.context_documents(art.ROOT, project)
            self.indices[project] = search.build_index(
                art.ROOT, art.search_documents(art.ROOT, pages), cache=False)
        return list(search.context(art.ROOT, self.indices[project], project, None,
                                   phrase, self.table, []))

    def test_module_name_in_unspaced_request(self):
        for page in sorted((art.ROOT / "spec").glob("*/*.md")):
            project = page.parent.name
            if not (art.ROOT / "项目" / project / "项目卡.md").is_file():
                continue
            key = page.relative_to(art.ROOT).as_posix()
            for phrase in ("{}", "{}返工", "帮我看看{}", "帮我看看 {}", "只改{}"):
                with self.subTest(name=key, pattern=phrase):
                    out = self.context(project, phrase.format(page.stem))
                    hits = [line for line in out if line.startswith("现行 · ")]
                    self.assertTrue(hits and key + ":" in hits[0], hits)
                    self.assertTrue(any(row.startswith("原件入口 · 项目/" + project + "/") for row in out))
                    self.assertTrue(any(row.startswith("相关变更 · change/" + project + "/") for row in out))

    def test_rule_links_beat_generic_card_even_when_folders_differ(self):
        with TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            sources = {
                "项目/小镇/项目卡.md": "[告示牌](../../spec/小镇/标识.md#r2-旧站牌) [通用](通用.md)",
                "项目/小镇/通用.md": "告示牌",
                "项目/小镇/灯箱.md": "站前发光字",
                "spec/小镇/标识.md": (
                    "# 标识\n## R2 旧站牌\n`[示例](../../项目/小镇/通用.md)`\n"
                    "[铭牌](../../项目/小镇/灯箱.md) [原交付](../../change/小镇/车站/2026-01-01-灯箱.md)"),
                "change/小镇/车站/2026-01-01-灯箱.md": "# 更新",
                "change/小镇/标识/2026-01-01-其他.md": "# 其他",
            }
            for name, body in sources.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
            docs = art.search_documents(root, art.context_documents(root, "小镇"))
            index = search.build_index(root, docs, cache=False)
            out = "\n".join(search.project_context(root, index, "小镇", None,
                             search.terms("告示牌"), [], [], "帮我看看告示牌"))
            self.assertIn("项目/小镇/灯箱.md", out)
            self.assertIn("车站/2026-01-01-灯箱.md", out)
            self.assertNotIn("通用.md", out)
            self.assertNotIn("其他.md", out)

    def test_same_spec_different_handoffs(self):
        for task, source, title, change in (
            ("片头与标题", "界面/片头/接入", "R9", "标题与片头"),
            ("帮我看看标题与片头", "界面/片头/接入", "R9", "标题与片头"),
            ("调整司机离车动作", "街巷行人/接入", "R4", "让出驾驶座"),
            ("车辆动力音效返工", "声音/车辆动力/接入", "R6", "车辆动力"),
            ("驾乘信息", "界面/子页接入", "R8", "四个子页与驾乘"),
            ("标题选项与交接", "界面/片头/接入", "R10", "标题与片头"),
            ("公共室内", "五处室内/接入", "公共室内", "五处室内与回街"),
        ):
            with self.subTest(task=task):
                out = self.context("开放世界", task)
                for prefix, value in (("现行", title), ("原件入口", source + ".md"),
                                      ("相关变更", "-" + change + ".md")):
                    hits = [line for line in out if line.startswith(prefix + " · ")]
                    self.assertTrue(hits and value in hits[0], hits)

    def test_dedicated_module_and_anchored_handoff(self):
        for task in ("UI", "界面", "菜单", "标题与片头", "驾乘信息"):
            out = "\n".join(self.context("开放世界", task))
            self.assertIn("spec/开放世界/界面.md", out)
            self.assertIn("unity-art-ui/SKILL.md", out)
            self.assertNotIn("spec/开放世界/声音.md", out)
        for project, task, source in (("王都送葬", "王陵界面", "界面/王陵/接入.md"),
                                      ("鸣轨", "格挡音效", "交锋声画/接入.md"),
                                      ("鸣轨", "出招轨迹", "出招轨迹/接入.md"),
                                      ("反拍街区", "界面", "界面/母带进阶/接入.md")):
            with self.subTest(project=project, task=task):
                self.assertIn(source, "\n".join(self.context(project, task)))
        out = self.context("王都送葬", "帮我看看现行规格里的角色与动作")
        self.assertEqual(sum(r.startswith("现行 · ") for r in out), 1)

    def test_mixed_modules_do_not_hide_the_followup(self):
        out = "\n".join(self.context("开放世界", "街巷行人 近景触地"))
        self.assertIn("-让出驾驶座.md", out)
        self.assertIn("-街口雨歇.md", out)
        self.assertNotIn("-放学人群与司机离车.md", out)

    def test_preservation_does_not_promote_an_unrelated_module(self):
        out = "\n".join(self.context("开放世界", "只改男主动作，界面保持不变"))
        self.assertIn("spec/开放世界/男主动作.md", out)
        self.assertNotIn("spec/开放世界/界面.md", out)
        self.assertNotIn("unity-art-ui/", out)
        out = "\n".join(self.context("开放世界", "不要改界面"))
        self.assertIn("项目/开放世界/项目卡.md", out)
        self.assertNotIn("现行 ·", out)
        self.assertNotIn("技能 ·", out)

    def test_find_and_recent_project_phrases(self):
        for command, task, expected in (("find", "帮我看看主角", "spec/反拍街区/主角.md"),
                                        ("recent", "街巷行人", "让出驾驶座.md")):
            project = "反拍街区" if command == "find" else "开放世界"
            args = SimpleNamespace(project=project, command=command, query=task,
                                   no_cache=True, limit=1, sha256=False)
            out = list(search.query(art.ROOT, art.search_documents(art.ROOT), args, None))
            self.assertIn(expected, out[0])
