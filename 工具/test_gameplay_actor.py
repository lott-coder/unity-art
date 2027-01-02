"""Check the reading list for playable 2D characters and neighbouring requests."""

from unittest import TestCase

import art
import art_search as search


CONCEPT = "规范/2D原画与精灵/人物设计与精绘.md#2d-人物概念图验收"
ORDER = ["概念设计图", "概念图自验", "SVG 精细绘制", "分件回拼", "批量制作前"]
STAGES = "规范/2D原画与精灵/人物设计与精绘.md#2d-实机角色阶段检查"
DEFAULT = "规范/角色动作与绑定/2D动画与Spine.md#2d-实机角色的默认制作方案"
SPINE = "规范/角色动作与绑定/2D动画与Spine.md#spine-分件与播放"
LAYERS = "规范/2D原画与精灵/人物设计与精绘.md#2d-原画精灵和地图"
PICTURE = "规范/通用/画面设计与动态验收.md"


class GameplayActor(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = list(search.task_table(art.ROOT))
        cls.index = search.build_index(art.ROOT, art.context_documents(art.ROOT, None), cache=False)
        # Direct links give a heading line. Fallback search can point inside the same section.
        cls.sections = {
            f"{path}:{line}": path if start == 1 else f"{path}#{search.slug(title)}"
            for path, (_, sections) in cls.index.items()
            for start, title, body in sections
            for line in range(start, start + len(body.splitlines()))
        }

    def reading_list(self, task):
        lines = list(search.context(art.ROOT, self.index, None, None, task, self.table, []))
        targets = [self.sections[row.split(" · ")[1]] for row in lines if row.startswith("专项 · 规范/")]
        return lines, targets

    def assert_actor(self, task):
        lines, targets = self.reading_list(task)
        for role in ("2d", "animation"):
            self.assertIn(f"技能 · .agents/skills/unity-art-{role}/SKILL.md", lines)
        for target in (CONCEPT, STAGES, DEFAULT, SPINE, LAYERS, PICTURE):
            self.assertEqual(targets.count(target), 1, (target, targets))
        self.assertEqual(self.actor_labels(lines), ORDER)

    @staticmethod
    def actor_labels(lines):
        labels = []
        active = False
        for row in lines:
            if row.startswith("阶段 · "):
                active = row == "阶段 · 2D 实机角色阶段检查"
            if active and row.startswith("自检 · "):
                labels.append(row.split(" · ")[1])
        return labels

    def assert_no_actor_default(self, task, role=None):
        lines, targets = self.reading_list(task)
        if role:
            self.assertIn(f"技能 · .agents/skills/unity-art-{role}/SKILL.md", lines)
        self.assertNotIn(STAGES, targets)
        self.assertNotIn(DEFAULT, targets)
        self.assertNotIn(SPINE, targets)
        self.assertFalse(self.actor_labels(lines))

    def test_handoff_is_visible_without_assigning_more_work(self):
        task = "横版平视单线，做角色本体，动作与跟招刀光由后续动作岗接手"
        lines, _ = self.reading_list(task)
        self.assertIn("保留或排除 · 动作与跟招刀光由后续动作岗接手。按原句核对范围。", lines)
        self.assertNotIn("技能 · .agents/skills/unity-art-vfx/SKILL.md", lines)
        self.assert_actor(task)
        self.assert_no_actor_default("只盘点2D实机角色本体，动作另岗")

    def test_visible_prompts_are_from_the_current_guide(self):
        part = self.index[STAGES.split("#")[0]][1]
        guide = next(body for _, title, body in part if title == "2D 实机角色阶段检查")
        lines, _ = self.reading_list("2D实机主角和菜单头像，另做2D实机敌人分件")
        checks = [line for line in lines if line.startswith("自检 · ")]
        self.assertEqual(len(checks), len(ORDER))
        for idx, label in enumerate(("完整概念设计图", "美术自行验收", "完整造型", "回拼", "代表角色")):
            detail = checks[idx].split(" · ", 2)[2]
            self.assertIn(detail, guide)
            self.assertIn(label, detail)
        self.assertIn("未通过先返修复验", checks[1])
        self.assertIn("通过后才可精绘和分件", checks[1])
        self.assertIn("无需用户审稿", checks[1])
        self.assertIn("原会话提供图稿与结论", checks[1])
        self.assertIn("默认优先用 SVG", checks[2])
        self.assertIn("只交本体", checks[4])

    def test_review_requires_real_art_and_reopens_on_design_change(self):
        path, anchor = CONCEPT.split("#")
        guide = next(body for _, title, body in self.index[path][1] if search.slug(title) == anchor)
        for rule in ("每个新造型", "独立查看", "事后从精绘稿导出的整图", "完整性与风格",
                     "游戏镜头辨识度", "后续可动性", "不得开始依赖该造型的 SVG 精绘、正式分件或绑定",
                     "缺证据补验", "先更新概念图并复验"):
            self.assertIn(rule, guide)

    def test_design_only_stops_after_art_review(self):
        for task in ("只做2D主角概念图", "请做2D实机角色设计图", "2D人物概念设计图",
                     "2D项目，先画角色概念图", "横版平视，做主角设定图",
                     "2D实机角色本体，只交概念图，不做SVG和分件", "2D概念图自验",
                     "做一个二维新人物", "2D新人物", "2D角色本体概念图", "2D项目，做一组新人物",
                     "2D项目，负责新角色设计", "2D人设", "用SVG做角色概念图"):
            with self.subTest(task=task):
                lines, targets = self.reading_list(task)
                self.assertEqual(self.actor_labels(lines), ORDER[:2])
                self.assertEqual(targets.count(CONCEPT), 1)
                for guide in (STAGES, DEFAULT, SPINE):
                    self.assertNotIn(guide, targets)
                for role in ("animation", "3d"):
                    self.assertNotIn(f"技能 · .agents/skills/unity-art-{role}/SKILL.md", lines)

    def test_input_design_and_followup_clauses_keep_the_full_order(self):
        for task in ("按这张设定图做2D实机角色本体", "按已有概念图制作2D主角",
                     "2D人物完整制作流程", "2D人物制作流程", "2D人物SVG精绘和分件",
                     "先做2D角色概念图，再画SVG并分件", "从概念图到分件制作2D角色",
                     "做2D主角，先出完整概念图，自验通过后再做SVG精绘和分件",
                     "2D角色概念设计图，做完自验后再精绘和分件",
                     "2D人物概念图和2D实机角色分件", "2D角色分件，动作交给动作岗"):
            with self.subTest(task=task):
                self.assert_actor(task)

    def test_paint_only_does_not_commission_parts_or_animation(self):
        for task in ("2D人物只交SVG精绘", "只画2D实机人物的SVG精细绘制", "SVG 人物绘制",
                     "2D角色概念图已通过自验，本次只做精绘", "按已验收的2D人物概念图继续精绘"):
            with self.subTest(task=task):
                lines, targets = self.reading_list(task)
                self.assertEqual(self.actor_labels(lines), ORDER[:3])
                self.assertIn(CONCEPT, targets)
                self.assertNotIn(SPINE, targets)
                self.assertNotIn("技能 · .agents/skills/unity-art-animation/SKILL.md", lines)

    def test_same_design_local_repairs_and_unrelated_deliverables(self):
        for task, labels in (("只修已有2D实机角色分件的接缝", ORDER[3:4]),
                             ("2D角色全身定稿已验过，本次只修右手分件接缝", ORDER[3:4]),
                             ("只给已有2D主角做跑步动画", ORDER[4:]),
                             ("只盘点2D人物概念图", []), ("只做3D主角概念设计", []),
                             ("2D人物菜单立绘", []), ("给2D角色画静态技能图标", []),
                             ("2D主角头像", []), ("只做2D主角的脚步声", [])):
            with self.subTest(task=task):
                lines, _ = self.reading_list(task)
                self.assertEqual(self.actor_labels(lines), labels)
        self.assert_actor("重做已有2D实机主角的造型和分件")

    def test_follow_up_work_or_another_artists_assignment(self):
        for task in ("制作2D实机女主本体", "2D项目，制作实机男主本体",
                     "新做一组2D角色，含主角、敌人、首领，用于实战",
                     "2D人物的概念图已验收，请做SVG精绘和分件",
                     "2D角色概念图，已自验通过，按该版本制作SVG精绘和分件",
                     "制作2D人物，先画完整概念设计图，美术自验通过后再进行SVG精细绘制和分件"):
            with self.subTest(task=task):
                self.assert_actor(task)
        for part in ("分件另岗", "后续分件由其他岗制作", "分件、动作另岗", "之后交给其他人分件",
                     "SVG 精绘和分件由其他岗接手", "暂时不需要分件和动画"):
            with self.subTest(part=part):
                lines, targets = self.reading_list("我只负责画2D角色概念图，" + part)
                self.assertEqual(self.actor_labels(lines), ORDER[:2])
                self.assertIn("保留或排除 · " + part + "。按原句核对范围。", lines)
                self.assertNotIn(SPINE, targets)
                self.assertNotIn("技能 · .agents/skills/unity-art-animation/SKILL.md", lines)

    def test_unconfirmed_medium_is_not_a_production_decision(self):
        lines, _ = self.reading_list("请制作角色本体，给动作岗接手")
        self.assertTrue(any(line.startswith("用途核对 · ") for line in lines))
        self.assert_no_actor_default("请制作角色本体，给动作岗接手")

    def test_side_view_brief_across_sentences(self):
        self.assert_actor(
            "统一方向是写意重彩武侠绘卷，16:9 横版平视单线，靛青雨夜、宣纸留白、暖灯映水。"
            "实战人物站高约画高 23%，脚底约在距底 22% 处。\n"
            "你统筹角色设计和角色本体，先做成一组可直接用于实战动作制作的主角、刀手、枪手"
            "与第一关首领的统一造型。主角手持短刀与能从收拢到正面撑开的朱伞，奔跑、跳劈、"
            "贴身回刀、借招开伞时身体发力与两件兵器分得清。刀手压低身子拔腰刀，枪手长枪直压正面。"
            "重点是横版实战比例下能看出手脚关节、刀尖朝向、人物性格和衣摆动势。"
            "你定角色动画的美术载体并使原件便于后续动作岗直接承接，动作与跟招刀光由后续动作岗接手。"
        )

    def test_actor_parts_without_requesting_animation(self):
        for task in ("做 2D 实机角色分件", "二维场内人物分件", "做横版持械实战人物",
                     "横版持械角色", "2D人物分件，后续由动作岗接手", "2D角色分件，动作另岗",
                     "游戏是二维，做一组场内角色本体", "做角色本体，横版平视单线，交给动作岗",
                     "给实机主角画 SVG 分件", "2D 游戏，负责战斗人物分件",
                     "横版平视单线。请设计角色本体。",
                     "横版平视单线，负责角色本体，动作另岗", "只做2D战斗角色本体，不做动作",
                     "做 2D 实机主角分件，动作交给动作岗"):
            with self.subTest(task=task):
                self.assert_actor(task)

    def test_other_uses_of_the_character(self):
        for task in ("2D菜单人物待机", "2D剧情近景角色分件", "2D主角头像",
                     "2D实机角色分件，我只要静态立绘", "横版实战人物，只做头像",
                     "3D游戏，横版持械实战人物", "2.5D项目，横版平视，做角色本体",
                     "保留横版实战角色本体，只修改3D关卡", "2D实机角色本体只盘点",
                     "2D 实机角色，只做静态立绘", "只盘点2D实机角色分件",
                     "横版平视单线，只画主角静态设定图", "3D横版持械实战人物",
                     "2.5D横版持械实战人物", "横版平视单线，做3D角色本体",
                     "横版平视单线，做菜单头像和剧情近景角色分件"):
            with self.subTest(task=task):
                self.assert_no_actor_default(task)

    def test_independent_effects_and_audio(self):
        for task, role in (("只做2D战斗角色的刀光特效", "vfx"), ("只做2D战斗角色的脚步音效", "audio"),
                           ("2D实机角色，只改脚步音效", "audio"), ("给2D敌人做脚步声", "audio"),
                           ("2D实机角色本体，只做刀光特效", "vfx"),
                           ("只做2D敌人攻击动作的刀光特效", "vfx"), ("只做2D战斗角色的跑步音效", "audio"),
                           ("横版平视单线，只修主角挥砍特效", "vfx"), ("2D实机角色保持不变，只修刀光", "vfx"),
                           ("只做脚步音效，不改2D实机主角分件", "audio")):
            with self.subTest(task=task):
                self.assert_no_actor_default(task, role)

    def test_other_deliverables_do_not_cancel_the_actor(self):
        for task in ("菜单头像和2D实机主角分件", "2D实机角色分件，菜单立绘保持不变",
                     "横版角色本体和刀光特效", "做2D实机角色和脚步音效",
                     "只画静态头像，另外做2D战斗角色本体", "做2D实机敌人分件，同时做命中特效",
                     "2D敌人攻击动作和命中特效", "2D实机角色分件，另外做3D关卡"):
            with self.subTest(task=task):
                self.assert_actor(task)
