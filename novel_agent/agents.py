import re
import json
from typing import List

from .models import (
    WorldSetting, Faction, Character, Relationship,
    VolumePlan, ChapterPlan, Foreshadow, StyleProfile, ChapterSummary,
    MemoryItem, WorldMap, MapNode, MapEdge, Scene, Prop,
    next_id,
)


def _extract_json(text: str):
    if not text:
        return None
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?", "", text).strip()
        text = re.sub(r"```$", "", text).strip()
    try:
        return json.loads(text)
    except Exception:
        pass
    s, e = text.find("{"), text.rfind("}")
    if s != -1 and e > s:
        try:
            return json.loads(text[s:e + 1])
        except Exception:
            return None
    return None


def _call_json(llm, system: str, user: str, fallback):
    if llm.mock:
        return fallback
    try:
        raw = llm.chat(system, user)
        data = _extract_json(raw)
        if data is None:
            raw = llm.chat(system, user + "\n\n必须只输出一个合法 JSON，不要任何解释。")
            data = _extract_json(raw)
        return data if data is not None else fallback
    except Exception as e:
        print(f"[warn] LLM 调用失败，使用占位数据：{e}")
        return fallback


def _mk(cls, data, defaults: dict):
    merged = dict(defaults)
    if isinstance(data, dict):
        for k in defaults:
            v = data.get(k)
            if v is not None:
                merged[k] = v
    return cls(**merged)


# ================= 世界观 =================
def design_world(llm, title: str, brief: str) -> WorldSetting:
    fallback = {
        "name": title, "era": "架空时代", "geography": "待补充",
        "social_background": "待补充",
        "power_system": "待补充",
        "level_system": "待补充",
        "rule_system": "待补充",
        "rules": ["力量必有代价", "信息不对称驱动冲突", "任何承诺都会兑现"],
        "history": "待补充",
        "core_limitations": ["任何超自然力量都必须有明确代价", "关键信息不能凭空获得"],
        "special_settings": [],
        "tone": "冷峻克制", "core_conflict": brief, "notes": "",
    }
    prompt = f"""小说名：{title}
一句话简介：{brief}

设计完整世界观档案，输出 JSON：
{{"name","era","geography","social_background","power_system","level_system",
  "rule_system","rules":[],"history","core_limitations":[],"special_settings":[],
  "tone","core_conflict","notes"}}

要求：每条规则都能验证；core_limitations 必须是硬约束。只输出 JSON"""
    data = _call_json(llm, "你是资深小说世界观架构师。", prompt, fallback)
    return _mk(WorldSetting, data, fallback)


# ================= 势力 =================
def design_factions(llm, world: WorldSetting, brief: str, count: int = 4) -> List[Faction]:
    fallback = {"factions": [
        {"name": "秩序方", "type": "官方组织", "goal": "维持现有秩序", "resources": "制度与武力",
         "leader": "待定", "members": [], "allies": [], "enemies": ["变革方"],
         "territory": "核心城邦", "secrets": "内部已腐败", "story_role": "施压者"},
        {"name": "变革方", "type": "地下组织", "goal": "推翻旧秩序", "resources": "情报与人心",
         "leader": "待定", "members": [], "allies": [], "enemies": ["秩序方"],
         "territory": "边缘城区", "secrets": "领袖身份成谜", "story_role": "推动者"},
        {"name": "灰色势力", "type": "商会", "goal": "利润最大化", "resources": "资本",
         "leader": "待定", "members": [], "allies": ["秩序方"], "enemies": [],
         "territory": "港口", "secrets": "与双方都有交易", "story_role": "变量"},
    ]}
    prompt = f"""世界：{world.name}
时代：{world.era}
力量体系：{world.power_system}
核心矛盾：{world.core_conflict}
简介：{brief}

设计 {count} 个互相牵制的组织势力，输出 JSON：
{{"factions": [{{"name","type","goal","resources","leader","members":[],"allies":[],"enemies":[],"territory","secrets","story_role"}}]}}

要求：
1. 每个势力有明确目标、可被主角触碰的资源和不能公开的秘密
2. 势力之间形成至少一组三角牵制
3. id 留空由系统统一编号
4. 只输出 JSON"""
    data = _call_json(llm, "你是小说势力架构师。", prompt, fallback)
    items = data.get("factions", fallback["factions"]) if isinstance(data, dict) else fallback["factions"]
    defaults = {"id": "", "name": "", "type": "", "goal": "", "resources": "",
                "leader": "", "members": [], "allies": [], "enemies": [],
                "territory": "", "secrets": "", "story_role": ""}
    factions: List[Faction] = []
    seen: List[str] = []
    for it in items:
        f = _mk(Faction, it, defaults)
        if not f.id or f.id in seen:
            f.id = next_id(seen, "FC")
        seen.append(f.id)
        factions.append(f)
    return factions


# ================= 人物 =================
def design_characters(llm, world: WorldSetting, factions: List[Faction],
                      brief: str, count: int = 6) -> List[Character]:
    faction_brief = [{"id": f.id, "name": f.name, "type": f.type} for f in factions]
    fallback = {"characters": [
        {"name": "主角", "role": "主角", "identity": "底层职员",
         "age": "20", "gender": "男", "appearance": "待补充",
         "personality": "隐忍、执拗", "background": "出身底层",
         "core_desire": "查明真相", "motivation": "查明真相",
         "action_goal": "查清真相", "flaw": "不信任他人",
         "secrets": "身世另有隐情", "weakness": "无法信任别人",
         "abilities": "观察力极强", "arc": "从独行到学会托付",
         "initial_state": "孤立无援", "final_state": "有了可托付的人",
         "speech_style": "话少，句子短", "behavior_habits": "总站在门边",
         "signature_trait": "左手无名指的旧伤",
         "faction": faction_brief[0]["name"] if faction_brief else "",
         "status": "alive", "tags": ["成长"]},
        {"name": "对手", "role": "反派", "identity": "系统内高管",
         "age": "35", "gender": "男", "appearance": "待补充",
         "personality": "冷静、控制欲强", "background": "体系内既得利益者",
         "core_desire": "维持秩序", "motivation": "维持秩序",
         "action_goal": "阻止主角", "flaw": "无法接受失控",
         "secrets": "曾做过不可回头的事", "weakness": "不能接受失败",
         "abilities": "资源调度", "arc": "从自信到崩塌",
         "initial_state": "掌控全局", "final_state": "失去一切",
         "speech_style": "礼貌而压迫", "behavior_habits": "永远在整理袖口",
         "signature_trait": "永远戴手套",
         "faction": faction_brief[0]["name"] if faction_brief else "",
         "status": "alive", "tags": ["压迫"]},
        {"name": "同盟", "role": "配角", "identity": "情报贩子",
         "age": "22", "gender": "女", "appearance": "待补充",
         "personality": "外冷内热", "background": "被两边抛弃的人",
         "core_desire": "找到归属", "motivation": "找到归属",
         "action_goal": "协助主角", "flaw": "过度自我牺牲",
         "secrets": "她其实是对方的人", "weakness": "无法拒绝旧主",
         "abilities": "情报搜集", "arc": "从依附到独立",
         "initial_state": "谁的人都不是", "final_state": "自成一派",
         "speech_style": "带刺", "behavior_habits": "说话时摸耳朵",
         "signature_trait": "耳朵上有一道旧疤",
         "faction": faction_brief[1]["name"] if len(faction_brief) > 1 else "",
         "status": "alive", "tags": ["情感线"]},
    ]}
    prompt = f"""世界：{world.name}｜力量体系：{world.power_system}｜核心矛盾：{world.core_conflict}
势力：{json.dumps(faction_brief, ensure_ascii=False)}
简介：{brief}

设计 {count} 个核心人物档案，输出 JSON：
{{"characters":[{{
  "name","role","identity","age","gender",
  "appearance","personality","background",
  "core_desire","motivation","action_goal",
  "flaw","secrets","weakness","abilities","arc",
  "initial_state","final_state",
  "speech_style","behavior_habits","signature_trait",
  "faction","status","tags":[]
}}]}}

要求：
1. role 用 主角/配角/反派/龙套
2. identity 写成可检验的身份（如"港口押运员"）
3. initial_state / final_state 必须体现 arc
4. behavior_habits 与 speech_style 要具体到能用来写对白和动作
5. weakness 必须具体到"能被谁利用"
6. faction 填上面势力的 name；没有归属留空
7. 只输出 JSON"""
    data = _call_json(llm, "你是小说人物设计师。", prompt, fallback)
    items = data.get("characters", fallback["characters"]) if isinstance(data, dict) else fallback["characters"]
    defaults = {"id": "", "name": "", "role": "配角", "identity": "", "age": "",
                "gender": "", "appearance": "", "personality": "", "background": "",
                "core_desire": "", "motivation": "", "action_goal": "",
                "flaw": "", "secrets": "", "weakness": "", "abilities": "",
                "arc": "", "initial_state": "", "final_state": "",
                "speech_style": "", "behavior_habits": "", "signature_trait": "",
                "faction": "", "status": "alive", "tags": [], "location": ""}
    chars: List[Character] = []
    seen: List[str] = []
    for it in items:
        c = _mk(Character, it, defaults)
        if not c.id or c.id in seen:
            c.id = next_id(seen, "CH")
        seen.append(c.id)
        chars.append(c)
    return chars


# ================= 关系 =================
def build_relationships(llm, characters: List[Character],
                        factions: List[Faction]) -> List[Relationship]:
    roster = [{"id": c.id, "name": c.name, "role": c.role,
               "identity": c.identity, "faction": c.faction} for c in characters]
    fallback = {"relationships": []}
    prompt = f"""人物列表（JSON）：
{json.dumps(roster, ensure_ascii=False)}

输出关系图谱 JSON：
{{"relationships":[{{
  "source","target","type","categories":[],"hidden","strength","description"
}}]}}

要求：
1. source/target 用人物编号（CH-xxx）
2. categories 从这些值里选（可多选）：
   主角与配角 / 盟友 / 对立 / 利益 / 情感 / 隐藏
3. hidden=true 表示暂时不公开
4. strength 为 0-10 整数
5. 必须至少覆盖：主角与配角、一对盟友、一对对立、一对利益、一对情感、一对隐藏
6. 只输出 JSON"""
    data = _call_json(llm, "你是关系网络设计师。", prompt, fallback)
    items = data.get("relationships", []) if isinstance(data, dict) else []
    defaults = {"source": "", "target": "", "type": "",
                "categories": [], "hidden": False, "strength": 5,
                "description": "", "change_log": []}
    return [_mk(Relationship, it, defaults)
            for it in items if it.get("source") and it.get("target")]


# ================= 大纲 =================
def build_outline(llm, world: WorldSetting, characters: List[Character],
                  factions: List[Faction], chapter_count: int = 30,
                  volume_count: int = 3) -> List[VolumePlan]:
    roster = [{"id": c.id, "name": c.name, "role": c.role, "arc": c.arc}
              for c in characters]
    per_vol = max(1, chapter_count // max(1, volume_count))
    fallback = {"volumes": [{
        "index": 1, "title": "第一卷 起", "theme": "被卷入",
        "chapters": [{"index": i + 1, "title": f"第{i + 1}章", "summary": "待补充",
                      "goal": "推进主线", "conflict": "待补充", "key_events": [],
                      "characters": [], "location": "", "plants": [], "pays": []}
                     for i in range(per_vol)]
    }]}
    prompt = f"""世界：{world.name}｜力量体系：{world.power_system}｜核心矛盾：{world.core_conflict}
势力：{[f.name for f in factions]}
人物：{json.dumps(roster, ensure_ascii=False)}

请编排全书大纲，共 {volume_count} 卷、约 {chapter_count} 章。
输出 JSON：
{{"volumes": [{{"index","title","theme","chapters":[
  {{"index","title","summary","goal","conflict","key_events":[],"characters":[],"location","plants":[],"pays":[]}}
]}}]}}

要求：
1. chapters 的 index 必须从 1 连续递增到 {chapter_count}
2. 每章必须有明确的 goal 和 conflict
3. characters 填人物编号或姓名
4. 每卷结尾必须有一次不可逆的转折
5. 只输出 JSON"""
    data = _call_json(llm, "你是小说大纲编排师。", prompt, fallback)
    volumes = []
    if isinstance(data, dict) and data.get("volumes"):
        for vi, v in enumerate(data["volumes"]):
            chs = []
            for ci, c in enumerate(v.get("chapters", [])):
                chs.append(_mk(ChapterPlan, c, {
                    "index": ci + 1, "title": "", "summary": "", "goal": "",
                    "conflict": "", "key_events": [], "characters": [],
                    "location": "", "plants": [], "pays": [], "status": "planned",
                    "scenes_breakdown": [], "tension": 0, "candidate_titles": [],
                }))
            volumes.append(_mk(VolumePlan, v, {
                "index": vi + 1, "title": "", "theme": "", "chapters": chs,
            }))
    else:
        for v in fallback["volumes"]:
            chs = [_mk(ChapterPlan, c, {"index": 0, "title": "", "summary": "",
                                        "goal": "", "conflict": "", "key_events": [],
                                        "characters": [], "location": "", "plants": [],
                                        "pays": [], "status": "planned",
                                        "scenes_breakdown": [], "tension": 0,
                                        "candidate_titles": []})
                   for c in v["chapters"]]
            volumes.append(VolumePlan(index=v["index"], title=v["title"],
                                      theme=v["theme"], chapters=chs))
    n = 0
    for v in volumes:
        for i, c in enumerate(v.chapters):
            if isinstance(c, dict):
            # 如果意外拿到的是字典，当场转换成 ChapterPlan
                c = _mk(ChapterPlan, c, {
                    "index": i + 1, "title": "", "summary": "", "goal": "",
                    "conflict": "", "key_events": [], "characters": [], 
                    "location": "", "plants": [], "pays": [], "status": "planned",
                    "scenes_breakdown": [], "tension": 0, "candidate_titles": [],
                })
                v.chapters[i] = c
            n += 1
            c.index = n
    return volumes


# ================= 风格 =================
def design_style(llm, brief: str, world: WorldSetting, sample: str = "") -> StyleProfile:
    fallback = {
        "name": "default", "pov": "第三人称限制视角", "tense": "过去时",
        "tone": "冷峻、克制、留白", "pacing": "前紧后松，每章至少一次反转",
        "sentence_style": "短句为主，关键处用长句压迫",
        "vocabulary": "克制，少形容词，多用动词与名词",
        "dialogue_ratio": "约 40%", "description_density": "环境描写每段不超过三行",
        "rules": [
            "不写心理活动，只用动作和对话暗示情绪",
            "每章结尾必须留一个钩子",
            "禁止直接解释设定，设定必须通过冲突暴露",
        ],
        "banned": ["仿佛", "似乎", "不禁", "微微一笑", "一股莫名的"],
        "sample": sample or "他把杯子放回桌上，声音很轻。对面的人没有抬头。\n“你想清楚了？”\n“没有。”他说，“但我不打算再等。”",
    }
    prompt = f"""简介：{brief}
世界基调：{world.tone}
力量体系：{world.power_system}

设计写作风格档案，输出 JSON：
{{"name","pov","tense","tone","pacing","sentence_style","vocabulary",
  "dialogue_ratio","description_density","rules":[],"banned":[],"sample"}}

要求：
1. rules 3-6 条，每条都能用来检查正文
2. banned 10 个以上，包含常见 AI 味词汇
3. sample 100 字以内样例
4. 只输出 JSON"""
    data = _call_json(llm, "你是小说文体指导。", prompt, fallback)
    return _mk(StyleProfile, data, fallback)


# ================= 写章节 =================
def write_chapter(llm, plan: ChapterPlan, style: StyleProfile, context: str,
                  word_target: int = 2500) -> str:
    if llm.mock:
        return (f"# 第 {plan.index} 章 {plan.title}\n\n"
                f"（mock 模式，未调用 LLM）\n\n"
                f"本章目标：{plan.goal}\n冲突：{plan.conflict}\n\n"
                f"他推开门。屋里没有开灯。\n"
                f"“你迟到了。”\n"
                f"“路上有点事。”他说。\n\n"
                f"这一章结束时，有些东西再也回不去了。\n")

    style_block = (
        f"视角：{style.pov}｜时态：{style.tense}｜基调：{style.tone}\n"
        f"节奏：{style.pacing}\n句式：{style.sentence_style}\n用词：{style.vocabulary}\n"
        f"对白比例：{style.dialogue_ratio}｜描写密度：{style.description_density}\n"
        f"铁律：{style.rules}\n禁用词：{style.banned}\n"
        f"风格样例：\n{style.sample}"
    )
    prompt = f"""你是小说作者，写第 {plan.index} 章《{plan.title}》。

【本章计划】
目标：{plan.goal}
冲突：{plan.conflict}
关键事件：{plan.key_events}
登场人物：{plan.characters}
地点：{plan.location}
本章需埋设伏笔：{plan.plants}
本章需回收伏笔：{plan.pays}

【PBR 场景拆解（如无则自行拆解）】
{plan.scenes_breakdown}

【风格要求】
{style_block}

【上下文】
{context}

要求：
1. 字数约 {word_target} 字
2. 严格遵循风格铁律，禁用词一个都不许出现
3. 必须完成本章 goal，且结尾状态与开头不同
4. 不要写章节总结、不要写"下一章预告"，只写正文
5. 结尾留钩子
6. 直接输出正文，不要任何解释性文字"""
    return llm.chat("你是严格遵循风格铁律的小说作者。", prompt, temperature=0.9)


# ================= 摘要 =================
def summarize_chapter(llm, index: int, title: str, text: str) -> ChapterSummary:
    fallback = {
        "index": index, "title": title,
        "summary": "（mock 摘要）本章推进了主线冲突，主角做出了一个不可逆的选择。",
        "word_count": len(text.replace("\n", "").replace(" ", "")),
        "characters": [], "new_foreshadow": [], "resolved_foreshadow": [],
        "open_threads": ["待补充"], "state_changes": ["待补充"], "tension": 5,
    }
    prompt = f"""章节正文：
{text[:6000]}

请生成章节摘要 JSON：
{{"index","title","summary","word_count","characters":[],"new_foreshadow":[],"resolved_foreshadow":[],"open_threads":[],"state_changes":[]}}

要求：
1. summary 80-150 字，写清"发生了什么变化"
2. characters 列出本章实际出场的人物 id 或名字
3. new_foreshadow / resolved_foreshadow 列出伏笔名称
4. open_threads 列出本章留下的悬念
5. state_changes 写成"X 从 A 变成 B"
6. word_count 填正文字数
7. 只输出 JSON"""
    data = _call_json(llm, "你是小说编辑，擅长提炼章节的状态变化。", prompt, fallback)
    return _mk(ChapterSummary, data, fallback)


# ================= 伏笔更新 =================
def update_foreshadow(llm, text: str, chapter_index: int, foreshadows: List[Foreshadow]):
    if not foreshadows:
        return []
    brief = [{"id": f.id, "name": f.name, "status": f.status,
              "planted_chapter": f.planted_chapter,
              "planned_reveal_chapter": f.planned_reveal_chapter}
             for f in foreshadows]
    fallback = {"updates": []}
    prompt = f"""章节正文：
{text[:6000]}

现有伏笔（JSON）：
{json.dumps(brief, ensure_ascii=False)}

判断本章对伏笔的动作，输出 JSON：
{{"updates": [{{"id","status","actual_reveal_chapter"}}]}}

status 取值：planted / hinted / revealed
只输出有变化的，没有变化返回 {{"updates": []}}
只输出 JSON"""
    data = _call_json(llm, "你是伏笔管理员。", prompt, fallback)
    return data.get("updates", []) if isinstance(data, dict) else []


# ================= 一致性检查 =================
def consistency_check(llm, text: str, world: WorldSetting,
                      characters: List[Character], foreshadows: List[Foreshadow],
                      recent_summaries: List[ChapterSummary]) -> List[str]:
    fallback = []
    prompt = f"""世界铁律：{world.rules}
力量体系：{world.power_system}
人物（JSON）：{json.dumps([{"id": c.id, "name": c.name, "identity": c.identity,
                          "faction": c.faction, "status": c.status, "fate": c.fate,
                          "abilities": c.abilities, "secrets": c.secrets,
                          "signature_trait": c.signature_trait} for c in characters],
                         ensure_ascii=False)}
伏笔（JSON）：{json.dumps([{"id": f.id, "name": f.name, "status": f.status,
                          "planted_chapter": f.planted_chapter} for f in foreshadows],
                         ensure_ascii=False)}
前情摘要：{json.dumps([{"index": s.index, "summary": s.summary}
                     for s in recent_summaries], ensure_ascii=False)}

章节正文：
{text[:6000]}

检查以下问题，输出 JSON：
{{"issues": ["问题描述（注明违反了什么）"]}}

检查项：
1. 是否违反世界铁律
2. 人物能力是否超出设定
3. 已死亡人物是否出现
4. 同一人物身份、势力、能力边界是否与档案一致（不得身份漂移）
5. 是否与已知前情矛盾
6. 伏笔状态是否前后不一致
没有问题时返回 {{"issues": []}}
只输出 JSON"""
    data = _call_json(llm, "你是严格的小说连续性审校，只报告可验证的硬伤。", prompt, fallback)
    return data.get("issues", []) if isinstance(data, dict) else []


# ================= 记忆 =================
def extract_memories(llm, chapter_index: int, title: str,
                     text: str, summary: ChapterSummary) -> List[MemoryItem]:
    if llm.mock:
        return []
    prompt = f"""第 {chapter_index} 章《{title}》正文：
{text[:6000]}

章节摘要：{summary.summary}
状态变化：{summary.state_changes}
未决悬念：{summary.open_threads}

抽取值得长期记忆的条目，输出 JSON：
{{"memories": [{{"type","text","characters":[],"factions":[],"foreshadows":[],"importance","keywords":[]}}]}}

type 取值：event / state_change / relationship / foreshadow / character_fact / setting / scene / call_back

要求：
1. 只抽值得长期记住的
2. text 独立可读
3. importance 0.0-1.0；全书级别秘密、世界硬规则给 0.9+
4. 最多 12 条
5. 只输出 JSON"""
    data = _call_json(llm, "你是小说记忆管理员。", prompt, {"memories": []})
    items: List[MemoryItem] = []
    raw = data.get("memories", []) if isinstance(data, dict) else []
    defaults = {"type": "event", "text": "", "characters": [], "factions": [],
                "foreshadows": [], "importance": 0.5, "keywords": []}
    for i, it in enumerate(raw):
        m = _mk(MemoryItem, it, defaults)
        if not m.text:
            continue
        m.id = f"m{chapter_index}-{i}"
        m.chapter = chapter_index
        try:
            m.importance = float(m.importance)
        except Exception:
            m.importance = 0.5
        m.importance = max(0.0, min(1.0, m.importance))
        if m.importance >= 0.9:
            m.pinned = True
        items.append(m)
    return items


# ================= 地图 =================
def design_map(llm, world: WorldSetting, factions: List[Faction],
               characters: List[Character], outline: List[VolumePlan]) -> WorldMap:
    first_location = ""
    if outline and outline[0].chapters:
        first_location = outline[0].chapters[0].location or ""

    char_brief = [{"id": c.id, "name": c.name, "role": c.role,
                   "faction": c.faction} for c in characters]
    faction_names = [f.name for f in factions]

    fallback = {
        "regions": ["核心城邦", "边缘城区", "边境"],
        "nodes": [
            {"name": first_location or "起点城", "type": "city",
             "terrain": "平原", "description": "主角出发的城市", "region": "核心城邦",
             "coordinates": [0, 0], "factions": faction_names[:1],
             "tags": ["起点"]},
            {"name": "权力中心", "type": "city", "terrain": "平原",
             "description": "官方势力核心", "region": "核心城邦",
             "coordinates": [10, 5], "factions": faction_names[:1],
             "tags": ["权力"]},
            {"name": "边缘城区", "type": "village", "terrain": "丘陵",
             "description": "被遗忘的穷人区", "region": "边缘城区",
             "coordinates": [-8, -3], "factions": faction_names[1:2],
             "tags": ["边缘"]},
        ],
        "edges": [
            {"source": "起点城", "target": "权力中心", "type": "road",
             "distance": "半日", "description": "主道"},
            {"source": "起点城", "target": "边缘城区", "type": "road",
             "distance": "一日", "description": "支路"},
        ],
        "notes": "",
    }

    prompt = f"""世界：{world.name}｜时代：{world.era}｜地理格局：{world.geography}
力量体系：{world.power_system}
核心矛盾：{world.core_conflict}
势力：{json.dumps([{"name": f.name, "type": f.type, "goal": f.goal,
                    "territory": f.territory} for f in factions], ensure_ascii=False)}
人物：{json.dumps(char_brief, ensure_ascii=False)}
第一章节地点：{first_location or "未指定"}

请设计初始地图图谱，输出 JSON：
{{"regions":["大区域名"],
  "nodes":[{{"name","type","terrain","description","region","coordinates":[x,y],
            "factions":[],"tags":[]}}],
  "edges":[{{"source","target","type","distance","description"}}],
  "notes":""}}

要求：
1. 至少 6 个节点，覆盖城市、村庄、地形/地貌
2. type 用 city / village / terrain / landmark / region / building
3. terrain 描述地貌：山地、平原、海岸、沼泽、森林、沙漠、丘陵、河谷等
4. coordinates 用逻辑坐标 [x, y]
5. edges 至少 4 条，type 用 road / river / sea_route / mountain_pass / portal
6. factions 填上面势力名
7. 第一个节点的 name 尽量等于第一章节地点
8. id 留空由系统统一编号
9. 只输出 JSON"""

    data = _call_json(llm, "你是地图设计师。", prompt, fallback)
    if not isinstance(data, dict):
        data = fallback

    nodes: List[MapNode] = []
    seen: List[str] = []
    for n in data.get("nodes", []) or []:
        node = _mk(MapNode, n, {
            "id": "", "name": "", "type": "city", "terrain": "",
            "description": "", "region": "", "coordinates": [],
            "characters": [], "factions": [], "events": [], "tags": [],
            "status": "active",
        })
        if not node.id or node.id in seen:
            node.id = next_id(seen, "MP")
        seen.append(node.id)
        nodes.append(node)

    name_to_id = {n.name: n.id for n in nodes}
    edges: List[MapEdge] = []
    for e in data.get("edges", []) or []:
        src = e.get("source", "")
        tgt = e.get("target", "")
        src = name_to_id.get(src, src)
        tgt = name_to_id.get(tgt, tgt)
        edges.append(MapEdge(
            source=src, target=tgt,
            type=e.get("type", "road"),
            distance=e.get("distance", ""),
            description=e.get("description", ""),
        ))

    # 初始人物位置分配
    faction_home = {}
    for n in nodes:
        for fname in n.factions:
            faction_home.setdefault(fname, n.name)
    fallback_home = nodes[0].name if nodes else ""
    for c in characters:
        home = faction_home.get(c.faction, fallback_home)
        if c.role == "主角" and nodes:
            home = nodes[0].name
        target = next((n for n in nodes if n.name == home), nodes[0] if nodes else None)
        if target:
            if c.id not in target.characters:
                target.characters.append(c.id)
            c.location = target.name

    return WorldMap(
        regions=data.get("regions", []) or [],
        nodes=nodes, edges=edges,
        notes=data.get("notes", "") or "",
    )


def extract_map_updates(llm, chapter_text: str, plan: ChapterPlan,
                        worldmap, characters: List[Character]) -> dict:
    if llm.mock:
        return {"new_nodes": [], "character_locations": [], "events": []}
    existing_nodes = [{"id": n.id, "name": n.name, "type": n.type,
                       "terrain": n.terrain} for n in worldmap.nodes]
    char_brief = [{"id": c.id, "name": c.name, "location": c.location}
                  for c in characters]
    prompt = f"""章节正文：
{chapter_text[:6000]}

章节计划：
- 地点：{plan.location}
- 人物：{plan.characters}
- 关键事件：{plan.key_events}

现有地图节点（JSON）：
{json.dumps(existing_nodes, ensure_ascii=False)}

人物当前所在（JSON）：
{json.dumps(char_brief, ensure_ascii=False)}

抽取地图更新，输出 JSON：
{{"new_nodes":[{{"name","type","terrain","description","region","tags":[]}}],
  "character_locations":[{{"character","location"}}],
  "events":[{{"location","description"}}]}}

规则：
1. new_nodes 只列正文出现但现有地图没有的
2. character_locations 只列变化，用节点 name 或 id
3. events 用节点 name 或 id
4. 没变化返回空数组
5. 只输出 JSON"""
    data = _call_json(llm, "你是地图管理员。", prompt,
                      {"new_nodes": [], "character_locations": [], "events": []})
    if not isinstance(data, dict):
        return {"new_nodes": [], "character_locations": [], "events": []}
    return {k: data.get(k, []) or [] for k in
            ("new_nodes", "character_locations", "events")}


# ================= 场景/道具 =================
def design_scenes(llm, world: WorldSetting, worldmap,
                  characters: List[Character],
                  outline: List[VolumePlan], count: int = 8) -> List[Scene]:
    node_brief = [{"id": n.id, "name": n.name, "type": n.type,
                   "terrain": n.terrain} for n in worldmap.nodes]
    first_locations = []
    for v in outline[:1]:
        for c in v.chapters[:3]:
            if c.location:
                first_locations.append(c.location)
    fallback = {"scenes": []}
    prompt = f"""世界：{world.name}｜时代：{world.era}
地图节点（JSON）：{json.dumps(node_brief, ensure_ascii=False)}
前几章地点：{first_locations}

设计 {count} 个重要场景资产，输出 JSON：
{{"scenes":[{{
  "name","location","spatial_structure","architecture_style",
  "environment_features","lighting","main_props":[],"entrances_exits":[],
  "key_props":[],"spatial_relations":[],"description","tags":[]
}}]}}

要求：
1. location 填地图节点名称或编号
2. spatial_structure 描述空间结构
3. lighting 描述光线特征
4. main_props / key_props 放道具编号（PR-xxx），可留空
5. spatial_relations 写清与其它场景的空间关系
6. 至少 2 个场景要出现在前几章地点中
7. 只输出 JSON"""
    data = _call_json(llm, "你是场景设计师。", prompt, fallback)
    items = data.get("scenes", []) if isinstance(data, dict) else []
    defaults = {"id": "", "name": "", "location": "", "spatial_structure": "",
                "architecture_style": "", "environment_features": "",
                "lighting": "", "main_props": [], "entrances_exits": [],
                "key_props": [], "chapters_used": [], "spatial_relations": [],
                "description": "", "tags": []}
    scenes: List[Scene] = []
    seen: List[str] = []
    for it in items:
        s = _mk(Scene, it, defaults)
        if not s.id or s.id in seen:
            s.id = next_id(seen, "SC")
        seen.append(s.id)
        scenes.append(s)
    return scenes


def design_props(llm, world: WorldSetting, characters: List[Character],
                 scenes: List[Scene], count: int = 6) -> List[Prop]:
    char_brief = [{"id": c.id, "name": c.name, "identity": c.identity}
                  for c in characters]
    scene_brief = [{"id": s.id, "name": s.name} for s in scenes]
    fallback = {"props": []}
    prompt = f"""人物（JSON）：{json.dumps(char_brief, ensure_ascii=False)}
场景（JSON）：{json.dumps(scene_brief, ensure_ascii=False)}

设计 {count} 个剧情道具，输出 JSON：
{{"props":[{{
  "name","description","owner","origin_scene","current_scene",
  "significance","status","tags":[]
}}]}}

要求：
1. owner 填人物编号；origin_scene / current_scene 填场景编号
2. significance 写清"它在故事里干什么"
3. status 用 active / lost / destroyed / hidden
4. 只输出 JSON"""
    data = _call_json(llm, "你是道具设计师。", prompt, fallback)
    items = data.get("props", []) if isinstance(data, dict) else []
    defaults = {"id": "", "name": "", "description": "", "owner": "",
                "origin_scene": "", "current_scene": "", "significance": "",
                "chapters_used": [], "status": "active", "tags": []}
    props: List[Prop] = []
    seen: List[str] = []
    for it in items:
        p = _mk(Prop, it, defaults)
        if not p.id or p.id in seen:
            p.id = next_id(seen, "PR")
        seen.append(p.id)
        props.append(p)
    return props


def extract_scene_prop_updates(llm, chapter_text: str, plan: ChapterPlan,
                               scenes: List[Scene], props: List[Prop]) -> dict:
    if llm.mock:
        return {"new_scenes": [], "new_props": [], "scene_usage": [], "prop_moves": []}
    scene_brief = [{"id": s.id, "name": s.name} for s in scenes]
    prop_brief = [{"id": p.id, "name": p.name, "owner": p.owner,
                   "current_scene": p.current_scene, "status": p.status} for p in props]
    prompt = f"""章节正文：
{chapter_text[:6000]}

现有场景：{json.dumps(scene_brief, ensure_ascii=False)}
现有道具：{json.dumps(prop_brief, ensure_ascii=False)}

抽取地图/场景/道具更新，输出 JSON：
{{"new_scenes":[{{"name","location","description"}}],
  "new_props":[{{"name","description","owner","current_scene"}}],
  "scene_usage":[{{"scene"}}],
  "prop_moves":[{{"prop","current_scene","owner","status"}}]}}

规则：
1. new_scenes/new_props 只列正文出现但现有档案没有的
2. scene_usage 列本章出现的场景 id
3. prop_moves 只列持有者或位置发生变化的道具
4. 引用用编号（SC-xxx / PR-xxx / CH-xxx）
5. 没变化返回空数组
6. 只输出 JSON"""
    data = _call_json(llm, "你是资产管理员。", prompt,
                      {"new_scenes": [], "new_props": [],
                       "scene_usage": [], "prop_moves": []})
    if not isinstance(data, dict):
        return {"new_scenes": [], "new_props": [], "scene_usage": [], "prop_moves": []}
    return {k: data.get(k, []) or [] for k in
            ("new_scenes", "new_props", "scene_usage", "prop_moves")}


# ================= 时间线 =================
def extract_timeline(llm, text: str, chapter: int, plan: ChapterPlan,
                     prev_time_point: str = "") -> dict:
    if llm.mock:
        return {"time_point": "", "duration": "", "events": []}
    prompt = f"""上一章结束时间：{prev_time_point or '未知'}
本章正文：
{text[:5000]}

抽取本章时间线，输出 JSON：
{{"time_point":"本章开始的时间点",
  "duration":"本章跨度",
  "events":[{{"time_point","duration","description","characters":[],"location"}}]}}

要求：
1. time_point 用相对描述（"第3日清晨"、"三个月后"）
2. characters 用人物编号或姓名
3. location 用地图节点或场景名
4. 只输出 JSON"""
    data = _call_json(llm, "你是时间线管理员。", prompt,
                      {"time_point": "", "duration": "", "events": []})
    return data if isinstance(data, dict) else {"time_point": "", "duration": "", "events": []}


# ================= 知识边界 =================
def extract_knowledge(llm, text: str, chapter: int,
                      characters: List[Character],
                      existing_facts: List) -> dict:
    if llm.mock:
        return {"new_facts": [], "learned": []}
    char_brief = [{"id": c.id, "name": c.name, "secrets": c.secrets}
                  for c in characters]
    fact_brief = [{"id": f.id, "fact": f.fact, "known_by": f.known_by,
                   "suspected_by": f.suspected_by} for f in existing_facts]
    prompt = f"""章节正文：
{text[:5000]}

人物档案（JSON）：{json.dumps(char_brief, ensure_ascii=False)}
现有知识事实（JSON）：{json.dumps(fact_brief, ensure_ascii=False)}

抽取知识变化，输出 JSON：
{{"new_facts":[{{"fact","known_by":[],"suspected_by":[],"revealed_to_reader"}}],
  "learned":[{{"fact_id","character","status"}}]}}

规则：
1. new_facts 是本章新产生的"某人知道了某件事"
2. known_by 填人物编号；suspected_by 填怀疑者
3. learned 只填对已有 fact 的变化：status 用 known / suspected
4. 只记录关于身份、阵营、秘密、动机的关键事实
5. 没有变化返回空数组
6. 只输出 JSON"""
    data = _call_json(llm, "你是信息流向管理员。", prompt,
                      {"new_facts": [], "learned": []})
    return data if isinstance(data, dict) else {"new_facts": [], "learned": []}


# ================= 存活状态 =================
def extract_fate_changes(llm, text: str, chapter: int,
                         characters: List[Character]) -> dict:
    if llm.mock:
        return {"changes": []}
    char_brief = [{"id": c.id, "name": c.name, "fate": c.fate}
                  for c in characters]
    prompt = f"""章节正文：
{text[:5000]}
人物状态（JSON）：{json.dumps(char_brief, ensure_ascii=False)}

判断本章是否有人物状态变化，输出 JSON：
{{"changes":[{{"character","fate","reason"}}]}}

fate 取值：active / injured / missing / dead / resurrected / unknown
只记录有实际变化的人物。
没有变化返回 {{"changes":[]}}
只输出 JSON"""
    data = _call_json(llm, "你是存活状态管理员。", prompt, {"changes": []})
    return data if isinstance(data, dict) else {"changes": []}


# ================= 术语 =================
def extract_glossary(llm, text: str, chapter: int,
                     existing_terms: List) -> dict:
    if llm.mock:
        return {"new_terms": [], "variants": []}
    term_brief = [{"id": t.id, "term": t.term, "aliases": t.aliases}
                  for t in existing_terms]
    prompt = f"""章节正文：
{text[:5000]}
现有术语（JSON）：{json.dumps(term_brief, ensure_ascii=False)}

抽取本章新出现的专有名词，输出 JSON：
{{"new_terms":[{{"term","type","definition","aliases":[]}}],
  "variants":[{{"term_id","variant","canonical"}}]}}

规则：
1. new_terms 只列现有术语表没有的专有名词（人名除外）
2. type 用 term/place/power/org/jargon/item
3. variants 记录正文里与已登记术语不一致的写法
4. 没有变化返回空数组
5. 只输出 JSON"""
    data = _call_json(llm, "你是术语管理员。", prompt,
                      {"new_terms": [], "variants": []})
    return data if isinstance(data, dict) else {"new_terms": [], "variants": []}


# ================= 数字账本 =================
def extract_numbers(llm, text: str, chapter: int,
                    characters: List[Character]) -> dict:
    if llm.mock:
        return {"entries": []}
    char_brief = [{"id": c.id, "name": c.name} for c in characters]
    prompt = f"""章节正文：
{text[:5000]}
人物（JSON）：{json.dumps(char_brief, ensure_ascii=False)}

抽取本章关键数字状态变化，输出 JSON：
{{"entries":[{{"entity","metric","value","unit","delta"}}]}}

规则：
1. entity 填人物编号/势力编号/世界资源名
2. metric 用英文：money / distance / member_count / level / injury_count / time_spent
3. value 填本章结束时的最新值
4. delta 填本次变化，如 "+50" / "-200"
5. 只记录对后续剧情有约束意义的数值
6. 没有变化返回空数组
7. 只输出 JSON"""
    data = _call_json(llm, "你是数字账本管理员。", prompt, {"entries": []})
    return data if isinstance(data, dict) else {"entries": []}


# ================= 实体指代 =================
def extract_mentions(llm, text: str, chapter: int,
                     characters: List[Character]) -> dict:
    if llm.mock:
        return {"mentions": []}
    char_brief = [{"id": c.id, "name": c.name} for c in characters]
    prompt = f"""章节正文：
{text[:5000]}
人物（JSON）：{json.dumps(char_brief, ensure_ascii=False)}

找出正文中未出现姓名但通过指代指向已知人物的表达，输出 JSON：
{{"mentions":[{{"surface","entity_id","position"}}]}}

规则：
1. surface 填原文指代词
2. entity_id 填人物编号
3. position 填字符位置（可选）
4. 没有就返回空数组
5. 只输出 JSON"""
    data = _call_json(llm, "你是实体解析员。", prompt, {"mentions": []})
    return data if isinstance(data, dict) else {"mentions": []}


# ================= 张力 =================
def estimate_tension(llm, text: str) -> int:
    if llm.mock:
        score = 5
        for w in ("对抗", "反击", "危机", "崩塌", "决裂", "死亡", "追杀"):
            score += text.count(w) * 0.5
        for w in ("安静", "平静", "休息", "日常"):
            score -= text.count(w) * 0.3
        return max(0, min(10, int(round(score))))
    prompt = f"""章节正文：
{text[:5000]}

评估本章的张力强度，输出一个 0-10 的整数。
只看这一章本身的冲突强度、悬念密度、情绪压迫。
只输出整数。"""
    try:
        raw = llm.chat("你是编辑，评估文本张力。", prompt, temperature=0.3)
        digits = "".join(ch for ch in raw if ch.isdigit())[:2]
        n = int(digits) if digits else 5
        return max(0, min(10, n))
    except Exception:
        return 5


# ================= 候选标题 =================
def generate_candidate_titles(llm, text: str, chapter: int,
                              current_title: str) -> List[str]:
    if llm.mock:
        return []
    prompt = f"""当前章节标题：{current_title}
章节正文：
{text[:3000]}

生成 3 个候选标题，输出 JSON：
{{"titles":["候选1","候选2","候选3"]}}

要求：每个标题 4-10 字，不用"第N章"前缀。
只输出 JSON"""
    data = _call_json(llm, "你是标题编辑。", prompt, {"titles": []})
    if isinstance(data, dict):
        return [t for t in data.get("titles", []) if isinstance(t, str)][:3]
    return []


# ================= PBR 拆解 =================
def breakdown_chapter_scenes(llm, plan: ChapterPlan,
                             scenes: List[Scene],
                             characters: List[Character]) -> List[dict]:
    if llm.mock:
        return []
    scene_brief = [{"id": s.id, "name": s.name} for s in scenes]
    char_brief = [{"id": c.id, "name": c.name} for c in characters]
    prompt = f"""章节计划：
标题：{plan.title}
目标：{plan.goal}
冲突：{plan.conflict}
关键事件：{plan.key_events}
地点：{plan.location}

可用场景：{json.dumps(scene_brief, ensure_ascii=False)}
可用人物：{json.dumps(char_brief, ensure_ascii=False)}

把本章拆成 2-4 个场景，每个都要有 目的-阻碍-结果，输出 JSON：
{{"scenes":[{{"scene_id","purpose","obstacle","outcome","characters":[]}}]}}

要求：
1. 每个场景必须有"谁想要什么—遇到什么阻碍—结果如何"
2. outcome 必须是具体状态变化
3. 只输出 JSON"""
    data = _call_json(llm, "你是场景拆解师。", prompt, {"scenes": []})
    if isinstance(data, dict):
        return data.get("scenes", []) or []
    return []


# ================= AI 味检测 =================
def style_audit(text: str, style: StyleProfile) -> List[str]:
    issues: List[str] = []
    if not text:
        return issues

    for w in style.banned or []:
        c = text.count(w)
        if c > 0:
            issues.append(f"命中禁用词「{w}」× {c}")

    sents = [s.strip() for s in
             re.split(r"(?<=[。？！])", text) if s.strip()]
    if sents:
        avg = sum(len(s) for s in sents) / len(sents)
        if avg > 30:
            issues.append(f"平均句长 {avg:.0f} 字，偏长")
        long_ratio = sum(1 for s in sents if len(s) > 40) / len(sents)
        if long_ratio > 0.3:
            issues.append(f"长句占比 {long_ratio:.0%}")

    total = len(text)
    dialogue = sum(len(seg) for seg in re.findall(r"“[^”]*”", text))
    if total > 0:
        ratio = dialogue / total
        if ratio < 0.10:
            issues.append(f"对话占比 {ratio:.0%}，偏低")
        elif ratio > 0.75:
            issues.append(f"对话占比 {ratio:.0%}，偏高")

    psych_words = ["心想", "感到", "觉得", "意识到", "明白", "暗自", "心里"]
    hits = sum(text.count(w) for w in psych_words)
    if hits >= 3:
        issues.append(f"心理描写词出现 {hits} 次")
    return issues