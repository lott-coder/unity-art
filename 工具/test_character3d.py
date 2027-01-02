"""Exercise the 3D handoff in the same in-memory context used at the start of production."""

from unittest import TestCase

import art
import art_search as search


BODY = "3D 人物阶段检查"
MOTION = "角色动作阶段检查"
ORDER = ["概念设计", "建模前", "粗模后", "批量精修前", "绑定交接前", "导出后", "正式交付前"]


class CharacterScope(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = list(search.task_table(art.ROOT))
        cls.index = search.build_index(art.ROOT, art.context_documents(art.ROOT, None), cache=False)

    def context(self, task, expected):
        lines = list(search.context(art.ROOT, self.index, None, None, task, self.table, [], "off"))
        groups = {}
        for line in lines:
            if line.startswith("阶段 · "):
                title = line.split(" · ")[1]
                self.assertNotIn(title, groups)
                groups[title] = []
            if line.startswith("自检 · "):
                groups[title].append(line.split(" · ")[1])
        self.assertEqual(groups.get(BODY, []), expected, task)
        if expected:
            self.assertIn("技能 · .agents/skills/unity-art-3d/SKILL.md", lines)
        if "概念设计" not in expected:
            self.assertNotIn("中高复杂度先验设计", "\n".join(lines), task)
        return "\n".join(lines)

    def test_full_actors_even_when_handed_to_another_artist(self):
        for task in ("做一个3D人物", "做一个3D主角", "3D敌人", "三维游戏里的首领",
                     "做个三维女主角，第三人称可操控，动作另岗", "3D 实机角色本体，交动作岗",
                     "做一名高精度3D实机角色，交动作岗接手", "3D人物本体，动作另岗做",
                     "做第三人称3D项目，要一组可直接交给动作岗的主角、精英和首领，统一造型",
                     "3D角色制作，动作由动画岗负责", "只做3D敌人本体，动作另岗做",
                     "三维角色只交模型，动作交给动作岗", "做一个原创3D实机主角，后续动作由动作岗接手"):
            with self.subTest(task=task):
                out = self.context(task, ORDER)
                for check in ("中高复杂度先验设计", "分阶段渲染对照", "整件面数与材质开销",
                              "3D 绑定交接复验", "成品是否忠实于设计稿"):
                    self.assertIn(check, out)
                self.assertNotIn(MOTION, out)
                self.assertNotIn("2D 实机角色阶段检查", out)

    def test_partial_deliverables_end_at_the_requested_stage(self):
        for task, depth in (("只做3D主角的概念设计", 1), ("只画3D角色概念图", 1),
                            ("3D人物，先只做概念设计", 1), ("三渲二主角正交三视图", 2),
                            ("只画3D角色正侧背三视图，不建模", 2),
                            ("只做三维角色概念和正交设定，不建模", 2),
                            ("3D人物只做正交设定图给建模岗", 2),
                            ("给3D主角画三视图和A-Pose，先不要建模", 2),
                            ("3D人物，先交白模", 3)):
            with self.subTest(task=task):
                out = self.context(task, ORDER[:depth])
                if depth < 3:
                    for label in ("整件面数与材质开销", "分阶段渲染对照", "网格与材质"):
                        self.assertNotIn(label, out)
                self.assertNotIn(MOTION, out)

    def test_outfit_sheet_is_a_design_deliverable_or_a_model_reference(self):
        sheet = "换装角色的装备拆分图"
        for task in ("只画3D主角的装备拆分图", "给三维角色补装备分件设计图，建模另岗",
                     "3D角色概念图和装备拆分图", "给可换装的3D角色做全套设计图"):
            with self.subTest(task=task):
                out = self.context(task, ORDER[:2])
                self.assertIn("· " + sheet, out)
                self.assertNotIn("网格与材质", out)
                self.assertNotIn("3D 绑定交接复验", out)
        for task in ("按装备拆分图制作3D角色模型", "新建支持换装的3D人形角色模型"):
            with self.subTest(task=task):
                out = self.context(task, ORDER)
                self.assertIn("· " + sheet, out)
                self.assertIn("3D 绑定交接复验", out)

    def test_outfit_sheet_respects_scope(self):
        for task, stages in (("只画可换装3D角色概念图", ORDER[:1]),
                             ("给可换装的3D人物只画三视图", ORDER[:2]),
                             ("固定造型3D角色设计图", ORDER[:2]),
                             ("可换装3D主角设计图，不需要装备拆分图", ORDER[:2]),
                             ("3D主角换装穿模返修", [ORDER[3], *ORDER[5:]]),
                             ("只画2D角色的装备分件图", []), ("保留装备拆分图，只做声音", [])):
            with self.subTest(task=task):
                self.assertNotIn("· 换装角色的装备拆分图", self.context(task, stages))

    def test_playable_3d_humanoids_plan_for_equipment_by_default(self):
        for task in ("做一个可操控的3D人形角色", "新项目，制作三维人形队友，玩家可切换操控",
                     "可操控的3D人形角色首版只有一套外观", "可操控的3D人形角色暂未提出换装需求"):
            with self.subTest(task=task):
                out = self.context(task, ORDER)
                self.assertIn("· 换装角色的装备拆分图", out)
                self.assertIn("· 换装角色的装备拆分\n", out + "\n")
        for task in ("给玩家控制的三维人形角色画设计图", "给需要分部位换装的3D人形NPC画设计图"):
            with self.subTest(task=task):
                self.assertIn("· 换装角色的装备拆分图", self.context(task, ORDER[:2]))

    def test_playable_default_does_not_expand_other_deliverables(self):
        for task, stages in (("不可操控的3D人形角色设计图", ORDER[:2]),
                             ("画一个可操控的3D非人形角色设计图", ORDER[:2]),
                             ("做一名可操控的3D人形角色，固定造型", ORDER),
                             ("可操控的3D人形角色设计图，仅换武器", ORDER[:2]),
                             ("可操控的3D人形角色设计图，只换配色", ORDER[:2]),
                             ("只画可操控3D人形角色概念图", ORDER[:1]),
                             ("给可操控的3D人形角色只画三视图", ORDER[:2]),
                             ("可操控的3D人形角色只改权重", ORDER[4:]),
                             ("做一个可操控的2D人形角色", [])):
            with self.subTest(task=task):
                self.assertNotIn("· 换装角色的装备拆分", self.context(task, stages))

    def test_pose_follows_the_requested_deliverable(self):
        for task, stages in (("新建人形角色，先画 T-Pose 三视图", ORDER[:2]),
                             ("3D主角，按已有A-Pose骨架只画三视图", ORDER[:2]),
                             ("按绑定姿势画人形角色三视图", ORDER[:2]),
                             ("新建人形角色，先按T姿势建模", ORDER),
                             ("用 TPose 做一个 3D 主角", ORDER),
                             ("按A-Pose骨架做3D人形模型", ORDER)):
            with self.subTest(task=task):
                out = self.context(task, stages)
                prompt = next(x for x in out.splitlines() if x.startswith("自检 · 建模前 · "))
                for term in ("人形", "默认", "T-Pose", "目标骨架", "绑定姿势", "正、侧、背"):
                    self.assertIn(term, prompt)
                self.assertIn("建模前校图", out)
                self.assertNotIn(MOTION, out)
        for task in ("只修3D角色T-Pose下的肩膀权重", "Unity Humanoid Avatar 的 T-Pose 校正"):
            with self.subTest(task=task):
                out = self.context(task, ORDER[4:])
                self.assertIn("3D 绑定交接复验", out)
                self.assertNotIn("建模前校图", out)
        self.assertNotIn("unity-art-3d/", self.context("只画2D角色T姿势三视图", []))

    def test_static_and_unbound_still_have_modelling_checks(self):
        for task in ("3D静态人物模型", "3D角色只交未绑定的模型，绑定和动作另岗",
                     "做一批3D实机人物，绑定和动作另岗", "3D人物只交模型，不绑骨"):
            with self.subTest(task=task):
                out = self.context(task, ORDER[:4] + ORDER[5:])
                self.assertNotIn(MOTION, out)
                self.assertIn("分阶段渲染对照", out)

    def test_character_form_including_stylized_static_and_repair(self):
        for task, stages in (("人物建模，肩膀不要像拼装玩具", ORDER),
                             ("先交3D生物粗模", ORDER[:3]),
                             ("制作一组3D四足动物模型", ORDER),
                             ("做一个Q版低模3D主角，静态展示", ORDER[:4] + ORDER[5:]),
                             ("3D主角，只补肩颈", [ORDER[3], *ORDER[5:]]),
                             ("只修3D角色的肩颈造型", [ORDER[3], *ORDER[5:]])):
            with self.subTest(task=task):
                out = self.context(task, stages)
                self.assertIn("按结构塑形", out)
                self.assertNotIn(MOTION, out)
        for task, stages in (("3D人物只交概念图", ORDER[:1]), ("3D角色只修蒙皮权重", ORDER[4:])):
            self.assertNotIn("按结构塑形", self.context(task, stages))

    def test_rig_is_not_a_request_for_animation_or_redesign(self):
        for task in ("3D人物蒙皮", "只修肩膀权重", "主角FBX导入后骨架错位", "3D骨架映射",
                     "给主角做蒙皮和肩膀权重", "Humanoid 导入后脚底悬空", "Humanoid Avatar 重定向",
                     "角色眼睑闭不紧，表情变形穿插", "3D实机主角绑定，模型已定不改",
                     "只做3D人物的绑定，不要做动作", "给主角做3D骨骼绑定，动作交给别人做"):
            with self.subTest(task=task):
                out = self.context(task, ORDER[4:])
                self.assertIn("3D 绑定交接复验", out)
                self.assertNotIn(MOTION, out)
                self.assertNotIn("分阶段渲染对照", out)

    def test_realistic_head_selection_before_fitting_and_projection(self):
        guide = "写实人物的基础头模"
        request = ("把这个做法也沉淀一下，以后制作写实人物时优先找合适的高质量基础头模，"
                   "再根据原画调整骨相和五官")
        self.assertIn(guide, self.context(request, []))
        for task, stages in (("写实人物建模", ORDER), ("做一组3D写实人形敌人", ORDER),
                             ("写实3D主角只交灰模", ORDER[:3]),
                             ("3D写实角色只修脸型", [ORDER[3], *ORDER[5:]])):
            with self.subTest(task=task):
                out = self.context(task, stages)
                self.assertIn(guide, out)
                self.assertIn("人物无贴图还原度检查", out)
                self.assertNotIn(MOTION, out)

    def test_realistic_head_scope_does_not_expand_other_tasks(self):
        for task, stages in (("只画2D写实人物立绘", []), ("3D写实人物只做概念设计", ORDER[:1]),
                             ("写实3D人物只修眼睑权重", ORDER[4:]),
                             ("写实3D角色只改头模贴图", [ORDER[3], *ORDER[5:]]),
                             ("写实3D角色只修肩甲", [ORDER[3], *ORDER[5:]]),
                             ("3D写实动物建模", ORDER), ("做一个3D卡通人物", ORDER)):
            with self.subTest(task=task):
                self.assertNotIn("写实人物的基础头模", self.context(task, stages))

    def test_check_untextured_likeness_before_projecting_the_portrait(self):
        guide = "人物无贴图还原度检查"
        request = ("把这点也沉淀一下，以后人物建模要保证去掉贴图后依然神似原画，"
                   "再通过原画投影进一步提高还原度，不能靠贴图掩盖建模上的不足")
        for task in (request, "新项目做3D敌人", "人物建模"):
            with self.subTest(task=task):
                out = self.context(task, ORDER)
                self.assertIn(guide, out)
                self.assertIn("无贴图粗模", out)
                self.assertIn("面部表情与原画投影", out)
                self.assertNotIn(MOTION, out)
                self.assertNotIn("unity-art-2d/", out)
        for task, stages in (("3D人物，先交白模", ORDER[:3]),
                             ("3D静态人物模型", ORDER[:4] + ORDER[5:]),
                             ("3D角色只修脸型", [ORDER[3], *ORDER[5:]]),
                             ("去掉贴图后不像原画", [])):
            self.assertIn(guide, self.context(task, stages))
        for task, stages in (("只画2D角色原画", []), ("3D人物只交概念图", ORDER[:1]),
                             ("3D人物只修肩膀权重", ORDER[4:]),
                             ("只修一把3D长剑的贴图", [])):
            self.assertNotIn(guide, self.context(task, stages))

    def test_preserve_portrait_and_plan_expressions_before_detailing(self):
        guide = "面部表情与原画投影"
        self.assertIn(guide, self.context("把这点也沉淀一下，以后做人物时要考虑表情变化，同时保留原画投影的还原度", []))
        for task in ("做一个3D人物", "新项目做3D敌人，按原画投影，动画另岗", "三维主角建模"):
            with self.subTest(task=task):
                out = self.context(task, ORDER)
                self.assertIn(guide, out)
                self.assertIn("从设计时就考虑表情变化", out)
                self.assertNotIn(MOTION, out)
        for task, stages in (("3D静态人物模型", ORDER[:4] + ORDER[5:]),
                             ("3D角色只修面部贴图", [ORDER[3], *ORDER[5:]]),
                             ("3D人物只修面部绑定", ORDER[4:])):
            with self.subTest(task=task):
                out = self.context(task, stages)
                self.assertIn(guide, out)
                self.assertNotIn(MOTION, out)

    def test_expression_guidance_respects_other_deliverables(self):
        for task, stages in (("做一个2D实机角色，表情变化", []), ("2D立绘，表情变化", []),
                             ("3D角色只修肩甲", [ORDER[3], *ORDER[5:]]),
                             ("3D角色只修蒙皮权重", ORDER[4:])):
            self.assertNotIn("面部表情与原画投影", self.context(task, stages))
        for task in ("3D主角，口型同步，模型和绑定不动", "三维角色，面部表演"):
            out = self.context(task, [])
            self.assertIn(MOTION, out)
            self.assertNotIn("面部表情与原画投影", out)

    def test_binding_and_animation_can_be_requested_separately_or_together(self):
        for task, stages in (("沿用现有骨架做3D主角跑步动画", []),
                             ("只做3D角色的攻击动作", []),
                             ("给3D主角绑定并做走跑动作", ORDER[4:]),
                             ("制作3D主角、绑定和一套走跑动作", ORDER)):
            with self.subTest(task=task):
                out = self.context(task, stages)
                self.assertIn(MOTION, out)
                self.assertIn("3D 绑定交接复验", out)

    def test_source_drawing_is_not_a_design_only_request(self):
        for task in ("按这张概念图制作一个3D人物", "按已有三视图制作3D主角模型",
                     "现有角色定稿，请为3D角色完成模型、材质、骨架与动画"):
            with self.subTest(task=task):
                self.assertIn("分阶段渲染对照", self.context(task, ORDER))
        self.context("给三维主角做正面、侧面、背面的正交设定，别开始建模", ORDER[:2])
        self.context("只画3D人物概念图，不建模", ORDER[:1])
        self.context("只画3D人物概念图不建模", ORDER[:1])
        out = self.context("局部修改3D主角护腕，沿用已有绑定和动作", [ORDER[3], *ORDER[5:]])
        self.assertNotIn(MOTION, out)

    def test_local_repairs_and_import(self):
        part = self.context("只修已交付 3D 主角的护腕，动作和骨架不改", [ORDER[3], *ORDER[5:]])
        self.assertIn("先复现原件", part)
        self.assertIn("3D 绑定交接复验", part)
        self.assertNotIn("unity-art-animation/", part)
        self.assertNotIn("从原片到实际播放", part)
        for task in ("3D角色只改 UV，不动模型和动作", "3D角色只改材质，不改模型和绑定",
                     "3D人物贴图和重拓扑", "做三维主角的低模UV并烘焙法线", "3D角色的贴图"):
            with self.subTest(task=task):
                out = self.context(task, [ORDER[3], *ORDER[5:]])
                self.assertNotIn("unity-art-2d/", out)
                self.assertNotIn("分阶段渲染对照", out)
        for task in ("3D 人物预制体接入", "3D 人物 Prefab 装配"):
            with self.subTest(task=task):
                self.assertIn("装配与引用", self.context(task, ORDER[5:]))
        self.assertIn("网格与材质", self.context("角色FBX导入Unity后法线翻了", ORDER[5:]))
        for task in ("高模细节没传到低模", "模型法线烘焙"):
            self.assertIn("试投、变形与局部对照", self.context(task, []))
        self.assertIn("建模取舍与复查", self.context("抬臂时肩甲脱离", []))

    def test_heavy_and_light_scopes_can_share_an_actor(self):
        phrase = ("PC 三维游戏。做一批能跑跳和挥刀的实机角色，含服装和武器，"
                  "模型和绑定交到 Unity，正式动作另岗。先用现有主角设定开工。")
        body = self.context(phrase, ORDER)
        self.assertIn("正式动作另岗", body)
        self.assertIn("3D 绑定交接复验", body)
        self.assertNotIn(MOTION, body)
        pair = self.context("做3D主角配音和受击特效", [])
        self.assertIn("特效阶段检查", pair)
        self.assertIn("声音阶段检查", pair)
        self.assertNotIn("unity-art-3d/", pair)

    def test_not_every_mention_is_a_model_commission(self):
        for task, role in (("只做 3D 角色的刀光特效", "vfx"), ("只做3D角色的受击音效", "audio"),
                           ("只修 3D 角色的受击音效，模型不要动", "audio"),
                           ("只做 3D 人物的菜单头像", "ui"), ("3D RPG 只做角色的装备栏图标", "ui"),
                           ("2D 角色绑定", "animation"), ("2D实机主角做骨骼绑定", "animation")):
            with self.subTest(task=task):
                out = self.context(task, [])
                self.assertIn(f"unity-art-{role}/", out)
                self.assertNotIn("unity-art-3d/", out)
        for task in ("只盘点3D角色，先不建模", "3D 角色只盘点，不制作", "3D角色，先只盘点，不新建"):
            with self.subTest(task=task):
                out = self.context(task, [])
                self.assertIn("盘点 ·", out)
                self.assertNotIn("自检 ·", out)
                self.assertNotIn("分阶段渲染对照", out)
