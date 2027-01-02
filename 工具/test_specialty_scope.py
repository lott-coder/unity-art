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

    def test_surface_review_by_symptom_and_scope(self):
        for task, section in (
            ("系统学习材质，每个阶段实际动手制作、对标和复盘", "材质辨识与换光复查"),
            ("新做手绘材质，换光后手绘亮边和倒影冲突", "材质辨识与换光复查"),
            ("玻璃折射异常", "透射与散射"),
            ("发束亮带太宽，只查纵向粗糙度", "透射与散射"),
            ("Unity材质金属发黑，确认光滑度通道", "Unity 通道与反射排查"),
        ):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                self.assertIn("技能 · .agents/skills/unity-art-3d/SKILL.md", rows)
                self.assertEqual(sum(row.endswith(" · " + section) for row in rows), 1)
        rows = self.assert_stages("只修音效，材质保持不变", "audio")
        self.assertNotIn("技能 · .agents/skills/unity-art-3d/SKILL.md", rows)

    def test_render_quality_is_shared_and_respects_scope(self):
        guide = " · 分阶段渲染与画质验收"
        for task in ("区分不同阶段的渲染要求，以后不要为了追求速度而牺牲画质",
                     "Cycles 粗模预览", "只修3D场景灯光，布局不改，正式出图"):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                self.assertEqual(sum(row.endswith(guide) for row in rows), 1)
        rows = self.assert_stages("只做脚步音效，渲染设置保持不变", "audio")
        self.assertFalse(any(row.endswith(guide) for row in rows))

    def test_render_settings_follow_the_requested_pipeline(self):
        specific = {"Cycles 渲染参数", "EEVEE 与其他渲染器", "Unity 实机画质"}
        for task, expected in (
            ("检查正式展示图的画质", set()),
            ("只做 Cycles 静帧，Unity 画质档保持不变", {"Cycles 渲染参数"}),
            ("EEVEE 渲染", {"EEVEE 与其他渲染器"}),
            ("检查 Unity 实机画质和渲染比例", {"Unity 实机画质"}),
            ("Cycles 渲染与 Unity 实机画质", {"Cycles 渲染参数", "Unity 实机画质"}),
        ):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                topics = [r.rsplit(" · ", 1)[-1] for r in rows if r.startswith("专项 · ")]
                self.assertEqual(topics.count("分阶段渲染与画质验收"), 1)
                self.assertEqual(specific.intersection(topics), expected)
        rows = self.assert_stages("渲染参数")
        self.assertTrue(any(r.endswith(" · 按渲染管线选读") for r in rows))
        rows = self.assert_stages("动画采样数", "animation")
        self.assertFalse(any("离线渲染.md" in r for r in rows))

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

    def test_role_specific_methods_reach_their_actual_section(self):
        # Resolve each printed line back to the intended heading, independently of the link label.
        for task, role, title in (
            ("只画静态像素精灵", "2d", "多方向、精灵与场景"),
            ("做一把可折叠的道具", "3d", "道具结构与接合"),
            ("只改3D场景里的植被散布", "environment", "按场所组织地形与陈设"),
            ("调整室内外明暗过渡", "environment", "室内外明暗过渡"),
            ("只改3D主角的血条", "ui", "图标与战斗 HUD"),
            ("只改3D主角的血条和护盾条", "ui", "图标与战斗 HUD"),
            ("给3D角色做武器模型", "3d", "道具结构与接合"),
            ("做一张3D场景用的地形贴图", "environment", "按画面问题动手"),
            ("画一套道具图标", "ui", "图标与战斗 HUD"),
            ("制作四足奔跑", "animation", "按运动方式与表演任务排动作"),
            ("四足怪物的跑步动画", "animation", "按运动方式与表演任务排动作"),
            ("飞鸟扇翅动画", "animation", "按运动方式与表演任务排动作"),
            ("制作面部表演和口型同步", "animation", "按运动方式与表演任务排动作"),
            ("只做范围预警", "vfx", "按事件设计特效"),
            ("只做雨雪特效", "vfx", "持续状态与环境循环"),
            ("状态特效", "vfx", "持续状态与环境循环"),
            ("3D贴图", "3d", "材质与纹样复查"),
            ("只做离线接触模拟", "vfx", "离线接触模拟"),
            ("只做横版场景", "2d", "多方向、精灵与场景"),
            ("换花纹后侧面拉伸", "3d", "材质与纹样复查"),
            ("制作预警音效", "audio", "按声音用途制作"),
            ("只做3D角色的脚步拟音", "audio", "按声音用途制作"),
        ):
            with self.subTest(task=task):
                stages = [role] if role in {"animation", "vfx", "audio"} else []
                rows = self.assert_stages(task, *stages)
                self.assertEqual([r for r in rows if r.startswith("技能 · ")],
                                 [f"技能 · .agents/skills/unity-art-{role}/SKILL.md"])
                locations = {r.split(" · ")[1] for r in rows if r.startswith("专项 · ")}
                self.assertTrue(any(f"{path}:{line}" in locations
                                    for path, (_, parts) in self.index.items()
                                    for line, heading, _ in parts if heading == title))

    def test_props_use_their_own_modelling_guide(self):
        for task in ("硬表面建模", "武器模型", "给3D角色做武器模型", "道具建模", "3D建筑模型"):
            with self.subTest(task=task):
                rows = self.assert_stages(task)
                sections = [r for r in rows if r.startswith("专项 · ")]
                self.assertTrue(any("道具与硬表面建模.md" in r for r in sections))
                self.assertFalse(any("人物与生物建模.md" in r for r in sections))

    def test_subject_and_handoff_do_not_assign_extra_work(self):
        for task, owner in (
            ("只做一套武器图标，3D角色建模另岗", "ui"),
            ("制作2D静态立绘，角色动作另岗", "2d"),
            ("制作2D静态立绘，表情动画另岗", "2d"),
            ("制作雨雪特效，环境声交给音频岗", "vfx"),
        ):
            with self.subTest(task=task):
                rows = self.assert_stages(task, *(["vfx"] if owner == "vfx" else []))
                self.assertTrue(any(r.startswith("保留或排除 · ") for r in rows))
                self.assertEqual([r for r in rows if r.startswith("技能 · ")],
                                 [f"技能 · .agents/skills/unity-art-{owner}/SKILL.md"])
        for task in ("只画2D森林地形背景", "制作像素风2D场景地形", "2D横版地形贴图", "画一张森林地形的横版背景"):
            rows = self.assert_stages(task)
            self.assertNotIn("技能 · .agents/skills/unity-art-environment/SKILL.md", rows)
            self.assertIn("技能 · .agents/skills/unity-art-2d/SKILL.md", rows)
        self.assert_stages("新做战斗HUD，另外做预警音效", "ui", "audio")
        self.assert_stages("制作四足动画和脚步音效", "animation", "audio")
        rows = self.assert_stages("制作HUD和一组场景模块", "ui")
        self.assertIn("技能 · .agents/skills/unity-art-environment/SKILL.md", rows)
        rows = self.assert_stages("做一组刀光图标和音效", "audio")
        self.assertIn("技能 · .agents/skills/unity-art-ui/SKILL.md", rows)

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
