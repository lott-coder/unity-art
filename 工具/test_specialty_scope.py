"""制作范围和联查范围分开验证。只读任务表与规范，不写索引或项目资料。"""

from unittest import TestCase

import art
import art_search as search


STAGES = {
    "environment": ("3D 关卡阶段检查", ["空间与灰模", "模块试拼", "沿路复验"]),
    "ui": ("UI 阶段检查", ["完整界面", "往返样件", "扩页与实机"]),
    "audio": ("声音阶段检查", ["设计与来源", "代表片段", "同场混音", "实机复听"]),
    "vfx": ("特效阶段检查", ["主形与时机", "跟随与接触", "并发与中断"]),
    "animation": ("角色动作阶段检查", ["表演与支撑", "代表片段", "实播复验"]),
}


class SpecialtyScope(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = list(search.task_table(art.ROOT))
        cls.index = search.build_index(art.ROOT, art.context_documents(art.ROOT, None), cache=False)
        cls.guides = {title: body for _, parts in cls.index.values() for _, title, body in parts
                      if title.endswith("阶段检查")}

    def assert_stages(self, task, *roles):
        """允许联查其他技能。只给本次制作的岗位列阶段，各列一次，岗位间不指定先后。"""
        rows = list(search.context(art.ROOT, self.index, None, None, task, self.table, [],
                                   experience="off"))
        groups = {}
        current = None
        for row in rows:
            if row.startswith("阶段 · "):
                current = row.split(" · ")[1]
                self.assertNotIn(current, groups, task)
                groups[current] = []
            elif row.startswith("自检 · "):
                self.assertIn(current, groups, (task, row))
                _, label, detail = row.split(" · ", 2)
                self.assertTrue(detail.strip(), row)
                self.assertIn(detail, self.guides[current], (task, row))
                groups[current].append(label)
        self.assertEqual(groups, dict(STAGES[role] for role in roles), task)
        for role in roles:
            self.assertIn(f"技能 · .agents/skills/unity-art-{role}/SKILL.md", rows, task)
        return rows

    def test_whole_route_including_interiors_and_streets(self):
        for task in ("新做整段三维街景，从入口穿过巷道到码头，含分岔和回望",
                     "搭建整段3D室内场景，从门厅上楼梯穿过连廊",
                     "新建3D关卡，从入口走到码头"):
            with self.subTest(task=task):
                self.assert_stages(task, "environment")

    def test_local_environment_and_side_scrolling_background(self):
        for task in ("只修3D场景灯光，布局不改", "只换街景的信号灯", "新做2D横版场景，只拼接走面"):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                role = "2d" if "横版" in task else "environment"
                self.assertIn(f"技能 · .agents/skills/unity-art-{role}/SKILL.md", rows)

    def test_navigation_including_item_details(self):
        for task in ("新做一套可操作的主菜单，进入设置再返回",
                     "新做一套可操作的背包，进入道具详情再返回",
                     "新做背包页，打开装备详情再返回", "新做选人页，进入角色详情再返回"):
            with self.subTest(task=task):
                rows = self.assert_stages(task, "ui")
                self.assertNotIn("技能 · .agents/skills/unity-art-3d/SKILL.md", rows)

    def test_static_art_icon_and_physical_item(self):
        for task in ("主菜单，只做静态稿", "只画刀光图标", "只改主菜单图标，页面切换保持不变"):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                self.assertIn("技能 · .agents/skills/unity-art-ui/SKILL.md", rows)
        rows = self.assert_stages("新做一个独立的背包道具模型")
        self.assertIn("技能 · .agents/skills/unity-art-3d/SKILL.md", rows)
        self.assertNotIn("技能 · .agents/skills/unity-art-ui/SKILL.md", rows)

    def test_single_deliverable_despite_shared_event(self):
        for role, tasks in {
            "audio": ("只做挥砍音效", "只做预警音效", "做刀光音效", "制作一组脚步声和环境声"),
            "vfx": ("只做挥砍特效", "只做刀光", "制作武器拖尾"),
            "animation": ("只做挥砍动作", "制作走跑和连击动作"),
        }.items():
            for task in tasks:
                with self.subTest(task=task):
                    self.assert_stages(task, role)

    def test_handoff_and_unchanged_work(self):
        for task, owner in (("制作挥砍动作，刀光和音效由其他岗接手", "animation"),
                            ("只做刀光，动作另岗，音效保持不变", "vfx"),
                            ("保留动作和刀光，只做命中音效", "audio")):
            with self.subTest(task=task):
                rows = self.assert_stages(task, owner)
                self.assertTrue(any(row.startswith("保留或排除 · ") for row in rows))

    def test_joint_work_keeps_each_guide_once(self):
        # 动作与声音都有“代表片段”，各自要读到本岗规范中的那一句。
        for task, roles in (("制作动作与跟招特效，另做命中音效和脚步声", ("animation", "vfx", "audio")),
                            ("新做主菜单和背包页，另做3D关卡", ("ui", "environment"))):
            with self.subTest(task=task):
                self.assert_stages(task, *roles)

    def test_inventory_is_not_a_production_request(self):
        for task in ("只盘点3D关卡和主菜单", "只盘点现有动作、刀光、音效"):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                self.assertTrue(any(row.startswith("盘点 · ") for row in rows))
        self.assert_stages("只盘点主菜单，另外做命中音效", "audio")
