"""Match the requested deliverable before combining neighboring art specialties.

This module deals in the workbench's vocabulary and stage labels. The instructions
themselves are read from the registered guides, never generated here.
"""

import re
from pathlib import Path


D3 = re.compile(r"3d|三维|三渲二|3渲2|blender|fbx|humanoid|avatar")
D2 = re.compile(r"2d|二维|spine|svg分件")
PERSON = re.compile(r"主角|男主|女主|人物|角色|敌人|敌方|首领|英雄|精英|怪物|小怪|小兵|队友|战士|玩家|路人|生物|boss|npc")
DESIGN = re.compile(r"概念(?:[图稿]|设计)|设定[图稿]|正交|三视图|正侧背|设计图|a-?pose|t-?pose")
RIG = re.compile(r"绑定|骨架|骨骼|蒙皮|权重|重定向|humanoid|avatar|形态键|表情变形|脚底悬空|眼睑闭不紧")
MATERIAL = re.compile(r"材质|贴图|uv|法线|拓扑|布线|减面|纹样|烘焙|lod")
IMPORT = re.compile(r"导入|回导|导回|重导|接入|预制体|装配|prefab|导出")
MOTION = re.compile(r"动作(?!岗|范围|幅度)|动画(?!岗|化)|跑步|走跑|走路|摆臂|脚滑|步态|待机|连击|出招|起手")
AUDIO = re.compile(r"配音|语音|音效|音频|脚步声|环境声|环境音|配乐|音乐|混音|声音|sfx|bgm")
EFFECT = re.compile(r"特效|刀光|剑光|拖尾|粒子|vfx")
PAGE = re.compile(r"背包页|背包界面|道具详情|角色详情|装备详情|选人页|选角页|装备栏|可操作的?背包")
LANDSCAPE = re.compile(r"关卡|室内|场景|街景|街道|街区|场地|庭院|走廊|整段路线")
ROUTE = re.compile(r"整段|整关|路线|入口|沿路|分岔|回望|灰模|关卡|3d场景|三维场景")
EDIT = re.compile(r"只[修改调]|仅[改修]|局部|沿用|已有|返[修工]|调整|修复|换装|错位|塌陷|悬空|不跟|穿[插模]|脱离")
ONLY = re.compile(r"只[做修改画交要]|只负责|仅[做修改画交]|仅负责")
ACCESSORY = re.compile(r"肩甲|护腕|衣袖|盔甲|换装")
MODEL_BUILD = re.compile(
    r"建模(?!岗|参考)|模型制作|(?:完成|创建|新做|制作)(?:人物|角色)?模型|本体|全流程|全套|从.+到"
    r"|(?:主角|人物|角色|模型|敌人)(?:、|和|与|及)(?:绑定|蒙皮|动作)"
    r"|(?:新做|制作|设计|做)一?[个批组名].*(?:人物|角色|主角|敌人|首领)"
)
REFERENCE_ART = re.compile(
    r"(?:按|用|基于|依据|根据|照着|参考|已有|现有).*(?:概念图|设定图|三视图|正交设定|原画).*"
    r"(?:建模|制作|创建|建一个|做成|还原|做.+模型)"
)
UNBOUND = re.compile(r"未绑定|未绑骨|未蒙皮|待绑定|不带骨架|不含绑定|不绑骨")
SKILL_PREFIX = "unity-art-"


def specialty(key):
    return Path(key).parent.name.removeprefix(SKILL_PREFIX)


def output_only(text):
    """An actor or effect can be the subject of a sound, icon or menu request."""
    if re.search(r"(?:动作|动画|角色|人物|本体|主角|特效|音效|分件|建模|模型|配音|刀光|界面)(?:与|和|及|以及|加上|[+、])", text):
        return ""
    if re.search(r"图标|头像|肖像", text) and not re.search(r"图标音效|头像音效", text):
        return "ui" if "图标" in text or "菜单" in text else "2d"
    if re.search(r"(?:动作|动画|特效|刀光|命中|攻击|挥剑|预警|受击|脚步|走路|界面|按钮|菜单|角色|主角|敌人)", text) or ONLY.search(text):
        if AUDIO.search(text) and not re.search(r"(?:音效|声音|音乐|语音)(?:与|和|及|[+、])|(?:音效|声音)的?图标", text):
            return "audio"
        if EFFECT.search(text) and not re.search(r"动作特效不|跟不上动作|和动作|与动作|动作跟|动画和|同时|ui|菜单|界面", text):
            return "vfx"
    return ""


class Delivery:
    """Scope one active object. Handoff recipients and inventory are never production orders."""

    def __init__(self, text, view, excluded, inventory):
        self.text = t = text
        self.inventory = inventory
        self.only = output_only(t)
        self.illustration = "立绘" in t
        self.two = self.illustration or bool(not D3.search(t) and (
            D2.search(t) or (view == "2d" and PERSON.search(t) and DESIGN.search(t))))
        self.av_pair = bool(AUDIO.search(t) and EFFECT.search(t) and not self.only
                            and not re.search(r"模型|建模|本体|角色和|角色与|动作|动画|绑定|造型", t))
        self.page = bool(PAGE.search(t))
        self.static = "静态" in t or "仅展示" in t or (self.illustration and not re.search(r"动态|待机|动效|动画", t))
        self.scene = bool(LANDSCAPE.search(t) and not self.two)
        self.route = self.scene and bool(ROUTE.search(t) or D3.search(t) or view == "3d")
        self.local_scene = self.scene and bool(
            re.search(r"[只仅](?:修|调|改|换)|[只仅](?:做|负责).*?(?:灯光|光照|打光|照明|颜色|材质)", t)
            or re.search(r"(?:场景|街景|关卡)(?:的)?(?:灯光|光照|照明|道具|单件|构件|模块)$", t)
            or re.search(r"(?:布局|路线|空间)(?:保持)?不[动改变]|[不别]动布局", excluded))
        self.character = bool(PERSON.search(t) and not self.page and not self.two and
                              (D3.search(t) or view == "3d" or "建模" in t or "模型" in t))
        self.rig = bool(RIG.search(UNBOUND.sub("", t)) and not self.two and not self.page)
        self.motion = bool(MOTION.search(re.sub(r"(?:用于|供|方便)(?:后续)?(?:动作|动画)", "", t)))
        self.no_rig = self.static or bool(re.search(r"绑定|绑骨|骨架|蒙皮", excluded) or UNBOUND.search(t))
        self.offline = bool(re.search(r"离线|只交文件|只交源稿", t) or re.search(r"接入|进工程", excluded))
        self.model = self.model_work(excluded)
        self.drawing_only = False

    def model_work(self, excluded):
        t = self.text
        if self.only or self.av_pair or self.two or self.page or self.inventory:
            return ""
        # A concept drawing can be an input or the entire requested output.
        if self.character and REFERENCE_ART.search(t) and "建模" not in excluded and not ONLY.search(t):
            return "full"
        if DESIGN.search(t) and (self.character or D3.search(t) or "建模" in excluded):
            if "建模" in excluded or not re.search(r"建模(?!岗|参考)|做成模型|模型制作|全流程|从.+到", t):
                return "concept" if "概念" in t and not re.search(r"正交|视图|正侧背|设定", t) else "design"
        if not self.character:
            if self.rig and (D3.search(t) or re.search(r"骨架错位|骨架映射|权重|脚底悬空|表情变形", t)):
                return "rig"
            if "模型" in t and MATERIAL.search(t) and not MODEL_BUILD.search(t):
                return "surface"
            return ""
        if re.search(r"(?:只|仅|先)(?:交|做|要|出).*?(?:白模|粗模|灰模)", t):
            return "blockout"
        if re.search(r"[只仅](?:改|修|换|调)|局部(?:修改|调整|返修)", t):
            return "rig" if self.rig else "repair"
        if MODEL_BUILD.search(t):
            return "full"
        if self.motion and (not self.rig or re.search(r"(沿用|使用|现有|已有).*?骨[架骼]", t)):
            return "motion"
        if self.rig:
            return "rig"
        if IMPORT.search(t):
            return "import"
        if EDIT.search(t) or MATERIAL.search(t) or "建模" in excluded:
            return "repair"
        return "full"

    def enrich(self, words):
        """Use ordinary task-table entries so the same anchors serve manual and CLI lookups."""
        t = self.text
        self.drawing_only = bool(words & {"2d人物概念图", "2d人物精绘"} and
                                 "2d实机角色本体" not in words and
                                 (DESIGN.search(t) or "2d人物精绘" in words))
        if self.page and not self.only:
            words.add("界面")
        if self.route and not self.local_scene:
            words.update({"关卡", "场景"})
        if self.model in {"concept", "design"}:
            words.update({"3d人物", "正交设定"})
        elif self.model in {"full", "repair", "blockout"}:
            words.add("3d人物")
        elif self.model in {"rig", "motion"}:
            words.add("3d绑定交接")
        elif self.model == "import":
            words.add("3d人物回导")
        if self.rig and (self.character or self.model == "rig"):
            words.add("3d绑定交接")
        if (self.character or "模型" in t or D3.search(t)) and "贴图" in t:
            words.discard("贴图")
        if self.page and "道具详情" in t:
            words.discard("道具")
        if self.model == "full" and not self.static:
            # Include the handoff as a reference, without assigning a performance.
            words.add("3d人物交接")
        if self.model == "repair" and ACCESSORY.search(t):
            # Verify the attachment on the existing rig, without requesting animation work.
            words.add("3d人物交接")
        if not self.motion and ("动作岗" in t or "动画岗" in t):
            words.difference_update({"动作", "动画"})
        if self.only == "2d":
            words.add("原画")
        if self.only == "audio" and not any(AUDIO.search(w) for w in words):
            words.add("音效")

    def narrow(self, rows):
        for key, names, links in rows:
            role = specialty(key)
            if role != "unity-art":
                if self.only and role != self.only:
                    continue
                if self.av_pair and role not in {"audio", "vfx"}:
                    continue
                if role == "3d" and (self.drawing_only or self.two or self.page or self.model == "motion"):
                    continue
                if role == "animation" and (self.drawing_only or self.model in {"concept", "design", "blockout"}
                                             or (self.no_rig and not self.motion and self.model in {"full", "repair"})):
                    continue
                if role == "vfx" and self.motion and not EFFECT.search(self.text) and "受击动作" in self.text:
                    continue
                if role == "2d" and (self.character or self.model == "rig") and not self.two:
                    continue
            keep = [(name, ref) for name, ref in links if self.keep(ref)]
            if keep:
                yield key, names, keep

    def keep(self, ref):
        if (self.local_scene or self.inventory) and "3D关卡空间设计与验收.md" in ref:
            return False
        if (self.only == "ui" or self.static) and "UI动效与转场.md" in ref:
            return False
        if self.model == "concept" and "再校对能指导建模的设定图" in ref:
            return False
        if self.model in {"concept", "design"}:
            return ("3D设计图验收.md" in ref or ref.endswith(("#成品是否忠实于设计稿", "#三渲二的影形与线条",
                                                          "#决定素材来源", "#谁决定什么", "#从实玩反馈选对照")))
        if self.inventory or self.model in {"repair", "surface", "rig", "import", "motion"}:
            if "3D设计图验收.md" in ref or "#原创-3d-资产的多视角建模流程" in ref:
                return False
        if self.inventory or self.model in {"rig", "motion"}:
            if ref.endswith(("#整件面数与材质开销", "#成品是否忠实于设计稿")):
                return False
        return True

    def stages(self, role, words):
        """Yield full guides or a named subset for a scoped deliverable."""
        if self.inventory:
            return ()
        if role == "2d":
            if "2d实机角色本体" in words:
                # Local fixes and performances reuse the approved art of the same version.
                if not re.search(r"重做|重新设计|改造型|改轮廓|换装|重画", self.text):
                    if re.search(r"接缝|缝隙|补面|错层|分件错位", self.text) and EDIT.search(self.text):
                        return ("分件回拼",)
                    if self.motion and re.search(r"已有|现有|沿用|已通过|[只仅][改修做]", self.text):
                        if not re.search(r"本体|拆件|分件", self.text):
                            return ("批量制作前",)
                return ("*",)
            if "2d人物精绘" in words:
                return ("概念设计图", "概念图自验", "SVG 精细绘制")
            if "2d人物概念图" in words:
                return ("概念设计图", "概念图自验")
            return ()
        if role == "3d":
            if self.model == "full":
                if self.no_rig:
                    return ("概念设计", "建模前", "粗模后", "批量精修前", "导出后", "正式交付前")
                return ("*",)
            return {"concept": ("概念设计",), "design": ("概念设计", "建模前"),
                    "blockout": ("概念设计", "建模前", "粗模后"),
                    "repair": ("批量精修前", "导出后", "正式交付前"),
                    "rig": ("绑定交接前", "导出后", "正式交付前"),
                    "import": ("导出后", "正式交付前")}.get(self.model, ())
        if role == "animation":
            if not self.motion or self.static:
                return ()
            if "2d实机角色本体" in words and not re.search(r"跑步|走跑|连击|动画|走路|做动作|战斗动作", self.text):
                return ()
        elif role == "environment":
            if not self.route or self.local_scene or self.static:
                return ()
        elif role == "ui":
            if (self.static or self.only == "ui" or
                    not (self.page or re.search(r"界面|菜单|ui|hud|控件|按钮|翻页|转场|选人|选角", self.text))):
                return ()
        elif role == "audio" and self.offline:
            return ("设计与来源", "代表片段", "同场混音")
        return ("*",)
