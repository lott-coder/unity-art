"""Check what gets routed, independently of project-specific search scores."""

import unittest
from pathlib import Path

import art
import art_search


class TaskScope(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = list(art_search.task_table(art.ROOT))

    def route(self, task):
        active, words, selected, limited, kept = art_search.task_scope(self.table, task)
        skills = {Path(k).parent.name for k, _, _ in selected if k != art_search.SKILL}
        guides = {label for _, _, links in selected for label, _ in links}
        return active, words, skills, guides, limited, kept

    def test_separate_deliverables_keep_their_own_defaults(self):
        for task in ("做一个2D实机主角，再做一个菜单头像", "2D 实机主角和菜单头像", "2D 实机主角 + UI 图标",
                     "画一张静态菜单立绘，同时做一个 2D 战斗角色"):
            with self.subTest(task=task):
                _, _, skills, guides, limited, kept = self.route(task)
                self.assertEqual(skills, {"unity-art-2d", "unity-art-animation", "unity-art-ui"})
                self.assertIn("2D 实机角色的默认制作方案", guides)
                self.assertIn("Spine 分件与播放", guides)
                self.assertFalse(limited)
                self.assertFalse(kept)

    def test_preserving_a_menu_must_not_cancel_actor_animation(self):
        core = "2D主角在场内跑步时脚滑"
        for task in (core + "，菜单立绘保持不变", "不要改菜单立绘，" + core,
                     core + "，禁止修改音效和菜单", "保留原有菜单，" + core,
                     "图标和界面保持不变，" + core, core + "（菜单立绘保持不变）",
                     core + "，不需要UI"):
            with self.subTest(task=task):
                active, words, skills, guides, limited, kept = self.route(task)
                self.assertEqual(active, core)
                self.assertEqual(skills, {"unity-art-2d", "unity-art-animation"})
                self.assertIn("脚滑", words)
                self.assertIn("走跑时分开看身体和地面", guides)
                self.assertIn("2D 实机角色的默认制作方案", guides)
                self.assertIn("Spine 分件与播放", guides)
                self.assertFalse(limited)
                self.assertEqual(len(kept), 1)

    def test_preserve_only_and_reversed_order(self):
        active, words, skills, guides, _, kept = self.route("别动菜单，动作保持原样")
        self.assertFalse(active or words or skills or guides)
        self.assertEqual(kept, ["别动菜单", "动作保持原样"])
        for task in ("不改动作，只修刀光", "只修刀光，不改动作", "只修刀光不要改动作",
                     "只修刀光，不要动画"):
            with self.subTest(task=task):
                active, _, skills, _, _, kept = self.route(task)
                self.assertEqual(active, "只修刀光")
                self.assertEqual(skills, {"unity-art-vfx"})
                self.assertEqual(len(kept), 1)

    def test_static_inventory_and_dynamic_neighbours(self):
        for task in ("只盘点2D主角和菜单，不要新建动作", "只盘点菜单、2D敌人、音效", "只盘点不制作",
                     "2D敌人和菜单，只做盘点"):
            with self.subTest(task=task):
                _, words, _, guides, limited, _ = self.route(task)
                self.assertIn("盘点", words)
                self.assertNotIn("2D 实机角色的默认制作方案", guides)
                self.assertNotIn("UI 往返与中断", guides)
                self.assertTrue(limited)
        _, _, _, guides, limited, _ = self.route("只画静态2D人物，另外做菜单翻页")
        self.assertIn("UI 往返与中断", guides)
        self.assertNotIn("2D 角色动作选型", guides)
        self.assertFalse(limited)
        for task in ("2D 主角，只做静态立绘", "2D 主角只画头像", "菜单，只要静态稿"):
            with self.subTest(task=task):
                _, _, _, guides, limited, _ = self.route(task)
                self.assertNotIn("2D 实机角色的默认制作方案", guides)
                self.assertNotIn("UI 往返与中断", guides)
                self.assertTrue(limited)

    def test_negative_feedback_and_joint_checks_remain_active(self):
        for task, guide in (("动作不流畅", "先判视觉直觉"), ("全身不协调", "按动作选检查点"),
                            ("动作和特效不同步", "动作与特效按同一招制作"),
                            ("不拿剑的那只手很奇怪", "单手持械与挥幅"),
                            ("刀光不跟手", "武器附魔与挥砍拖尾")):
            with self.subTest(task=task):
                active, _, _, guides, _, kept = self.route(task)
                self.assertEqual(active, task)
                self.assertIn(guide, guides)
                self.assertFalse(kept)
