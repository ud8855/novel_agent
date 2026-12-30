"""novel_agent/visualize.py

按 novel_agent 项目的独立 JSON 文件结构生成单文件 HTML 可视化：
- 零第三方依赖，CSS/JS 全内联
- 兼容 list / dict / 缺失字段 / 类型异常
"""

from __future__ import annotations

import json
import html
from pathlib import Path
from typing import Any, Dict, List, Optional


# ---------- 通用工具 ----------

def _esc(x: Any) -> str:
    if x is None:
        return ""
    return html.escape(str(x), quote=True)


def _as_list(v: Any) -> List[Any]:
    if isinstance(v, list):
        return v
    if isinstance(v, tuple):
        return list(v)
    return []


def _as_dict(v: Any) -> Dict[str, Any]:
    return v if isinstance(v, dict) else {}


def _dict_values_to_list(v: Any, name_key: str = "name") -> List[Dict[str, Any]]:
    if isinstance(v, list):
        return [x for x in v if isinstance(x, dict)]
    if isinstance(v, dict):
        out: List[Dict[str, Any]] = []
        for k, val in v.items():
            if isinstance(val, dict):
                d = dict(val)
                d.setdefault(name_key, k)
                out.append(d)
            else:
                out.append({name_key: k, "description": val})
        return out
    return []


def _read_json(path: Path) -> Any:
    if not path.exists():
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


# ---------- 数据加载：按项目实际文件结构 ----------

def _load_project_data(project_dir: Path) -> Dict[str, Any]:
    data: Dict[str, Any] = {}

    # 明确按文件名读取，避免 meta 等文件里的同名数值覆盖真正的大纲
    direct_files = [
        "world", "worldmap", "factions", "characters", "relationships",
        "outline", "foreshadows", "timeline", "summaries",
        "scenes", "props", "glossary", "numbers",
        "knowledge", "memory", "style", "mentions", "meta", "revisions",
    ]
    for stem in direct_files:
        val = _read_json(project_dir / f"{stem}.json")
        if val is not None:
            data[stem] = val

    # 兼容可能存在的聚合文件
    for name in ("project.json", "data.json", "store.json", "novel.json"):
        val = _read_json(project_dir / name)
        if isinstance(val, dict):
            for k, v in val.items():
                if k not in data or not data.get(k):
                    data[k] = v
        elif isinstance(val, list) and "project" not in data:
            data["project"] = val

    return data


def _load_chapters(project_dir: Path) -> List[Dict[str, str]]:
    chapters: List[Dict[str, str]] = []
    ch_dir = project_dir / "chapters"
    if not ch_dir.exists():
        return chapters
    for pattern in ("*.md", "*.txt"):
        files = sorted(ch_dir.glob(pattern))
        for p in files:
            try:
                text = p.read_text(encoding="utf-8")
            except Exception:
                continue
            chapters.append({"name": p.name, "text": text})
        if chapters:
            break
    return chapters


# ---------- 通用渲染 ----------

def _render_kv(obj: Any, depth: int = 0) -> str:
    if obj is None or obj == "":
        return '<span class="muted">（无）</span>'
    if isinstance(obj, (str, int, float, bool)):
        return _esc(obj)
    if isinstance(obj, list):
        if not obj:
            return '<span class="muted">（空）</span>'
        items = "".join("<li>" + _render_kv(x, depth + 1) + "</li>" for x in obj)
        return "<ul>" + items + "</ul>"
    if isinstance(obj, dict):
        if not obj:
            return '<span class="muted">（空）</span>'
        parts = []
        for k, v in obj.items():
            parts.append(
                '<div class="kv"><div class="k">' + _esc(k) +
                '</div><div class="v">' + _render_kv(v, depth + 1) + "</div></div>"
            )
        return '<div class="kv-list">' + "".join(parts) + "</div>"
    return _esc(obj)


def _safe_grid(items: List[Dict[str, Any]], render_one, empty_text: str) -> str:
    if not items:
        return '<div class="empty">' + _esc(empty_text) + "</div>"
    cards = [render_one(x) for x in items]
    return '<div class="grid">' + "".join(cards) + "</div>"


# ---------- 各区块渲染 ----------

def _render_world(data: Dict[str, Any]) -> str:
    world = data.get("world") or data.get("world_setting") or data.get("worldview")
    worldmap = data.get("worldmap")
    if not world and not worldmap:
        return '<div class="empty">尚未生成世界观。</div>'

    parts = []
    if isinstance(world, dict):
        title = world.get("name") or world.get("title") or ""
        if title:
            parts.append("<h2>" + _esc(title) + "</h2>")
        parts.append(_render_kv(world))
    elif world:
        parts.append(_render_kv(world))

    if worldmap:
        parts.append('<h3>世界地图</h3>')
        parts.append(_render_kv(worldmap))

    # 术语 / 数值
    if data.get("glossary"):
        parts.append('<h3>术语表</h3>')
        parts.append(_render_kv(data["glossary"]))
    if data.get("numbers"):
        parts.append('<h3>关键数值</h3>')
        parts.append(_render_kv(data["numbers"]))

    return "".join(parts)


def _render_factions(data: Dict[str, Any]) -> str:
    factions = _dict_values_to_list(
        data.get("factions") or data.get("organizations") or [], "name"
    )

    def one(f: Dict[str, Any]) -> str:
        name = _esc(f.get("name") or f.get("title") or "未命名势力")
        leader = _esc(f.get("leader") or f.get("head") or "")
        motto = _esc(f.get("motto") or f.get("slogan") or "")
        desc = _esc(f.get("description") or f.get("summary") or "")
        chips = []
        if leader:
            chips.append('<span class="chip">首领：' + leader + "</span>")
        if motto:
            chips.append('<span class="chip muted">' + motto + "</span>")
        desc_html = desc or '<span class="muted">（无描述）</span>'
        return (
            '<div class="card"><div class="card-head"><div>'
            '<div class="card-name">' + name + "</div>"
            '<div class="card-chips">' + "".join(chips) + "</div>"
            '</div></div><div class="card-body">' + desc_html + "</div></div>"
        )

    return _safe_grid(factions, one, "尚无势力数据。")


def _render_characters(data: Dict[str, Any]) -> str:
    chars = _dict_values_to_list(
        data.get("characters") or data.get("roles") or [], "name"
    )

    def one(c: Dict[str, Any]) -> str:
        name_raw = c.get("name") or "未命名"
        name = _esc(name_raw)
        role = _esc(c.get("role") or c.get("title") or "")
        faction = _esc(c.get("faction") or "")
        summary = _esc(c.get("summary") or c.get("bio") or c.get("description") or "")
        tags = _as_list(c.get("tags") or c.get("traits"))
        tag_html = "".join('<span class="chip">' + _esc(t) + "</span>" for t in tags)

        skip = {"name", "role", "title", "faction", "summary", "bio", "description", "tags", "traits"}
        extras = {k: v for k, v in c.items() if k not in skip}
        extras_html = _render_kv(extras) if extras else ""

        role_chip = '<span class="chip accent">' + role + "</span>" if role else ""
        faction_chip = '<span class="chip">' + faction + "</span>" if faction else ""
        body_html = summary or '<span class="muted">（无简介）</span>'
        extra_block = (
            '<details class="card-extra"><summary>更多信息</summary>' + extras_html + "</details>"
            if extras_html else ""
        )
        avatar = _esc(str(name_raw)[:1])

        return (
            '<div class="card"><div class="card-head">'
            '<div class="avatar">' + avatar + "</div><div>"
            '<div class="card-name">' + name + "</div>"
            '<div class="card-chips">' + role_chip + faction_chip + "</div>"
            '</div></div>'
            '<div class="card-body">' + body_html + "</div>"
            + ('<div class="chips">' + tag_html + "</div>" if tag_html else "")
            + extra_block + "</div>"
        )

    return _safe_grid(chars, one, "尚无人物数据。")


def _extract_volumes(outline_data: Any) -> List[Dict[str, Any]]:
    """把 outline.json 的各种形态统一成卷列表。"""
    if isinstance(outline_data, list):
        return [x for x in outline_data if isinstance(x, dict)]
    if isinstance(outline_data, dict):
        for key in ("volumes", "volume_plans", "outlines"):
            v = outline_data.get(key)
            if isinstance(v, list):
                return [x for x in v if isinstance(x, dict)]
        # 可能是扁平 chapters
        chapters = outline_data.get("chapters")
        if isinstance(chapters, list):
            return [{
                "title": outline_data.get("title") or "全书大纲",
                "summary": outline_data.get("summary") or "",
                "chapters": chapters,
            }]
        # 可能是单卷对象
        if any(k in outline_data for k in ("chapters", "title", "summary", "goal")):
            return [outline_data]
    return []


def _render_outline(data: Dict[str, Any]) -> str:
    # 只使用明确的 outline 文件；兼容 volumes 键
    outline_data = data.get("outline")
    if outline_data is None:
        outline_data = data.get("volumes")
    volumes = _extract_volumes(outline_data)

    if not volumes:
        return '<div class="empty">尚无大纲数据。</div>'

    parts = []
    for v in volumes:
        vtitle = _esc(v.get("title") or v.get("name") or "未命名卷")
        vsum = _esc(v.get("summary") or v.get("description") or "")

        chapters_raw = v.get("chapters")
        if chapters_raw is None:
            chapters_raw = v.get("chapter_plans") or v.get("plans") or []
        chapters = _as_list(chapters_raw)

        # 如果卷本身就是一个章节对象
        if not chapters and any(k in v for k in ("goal", "conflict", "key_events")):
            chapters = [v]

        ch_html = []
        for ch in chapters:
            if not isinstance(ch, dict):
                continue
            idx = _esc(ch.get("index") or ch.get("no") or ch.get("number") or "")
            ctitle = _esc(ch.get("title") or ch.get("name") or "未命名章")
            csum = _esc(ch.get("summary") or ch.get("description") or "")
            goal = _esc(ch.get("goal") or "")
            conflict = _esc(ch.get("conflict") or "")
            key_events = _as_list(ch.get("key_events"))
            ke_html = ""
            if key_events:
                ke_html = (
                    '<ul class="events">'
                    + "".join("<li>" + _render_kv(e) + "</li>" for e in key_events)
                    + "</ul>"
                )
            chars = _as_list(ch.get("characters"))
            char_html = "".join('<span class="chip">' + _esc(x) + "</span>" for x in chars)
            loc = ch.get("location") or ""
            loc_chip = '<span class="chip">' + _esc(loc) + "</span>" if loc else ""

            num_prefix = "#" + idx if idx else ""
            ch_html.append(
                '<details class="chapter-item"><summary>'
                '<span class="ch-num">' + num_prefix + "</span>"
                '<span class="ch-title">' + ctitle + "</span>" + loc_chip +
                '</summary><div class="ch-body">'
                + ("<div><b>简介：</b>" + csum + "</div>" if csum else "")
                + ("<div><b>目标：</b>" + goal + "</div>" if goal else "")
                + ("<div><b>冲突：</b>" + conflict + "</div>" if conflict else "")
                + ke_html
                + ('<div class="chips">' + char_html + "</div>" if char_html else "")
                + "</div></details>"
            )

        parts.append(
            '<div class="volume"><div class="volume-head">'
            '<div class="volume-title">' + vtitle + "</div>"
            + ('<div class="volume-sum">' + vsum + "</div>" if vsum else "")
            + '</div><div class="volume-chapters">' + "".join(ch_html) + "</div></div>"
        )
    return "".join(parts)


def _render_foreshadow(data: Dict[str, Any]) -> str:
    fs = _dict_values_to_list(
        data.get("foreshadows") or data.get("foreshadowing") or data.get("foreshadow") or [],
        "name",
    )
    if not fs:
        return '<div class="empty">尚无伏笔数据。</div>'

    rows = []
    for f in fs:
        status = f.get("status") or ""
        status_class = "chip ok" if status in ("resolved", "paid", "done", "closed") else "chip warn"
        planted = f.get("planted_chapter") or f.get("plant") or f.get("plant_chapter") or ""
        resolved = f.get("resolved_chapter") or f.get("resolve") or f.get("pay_chapter") or ""
        planted_html = "<span>埋于：第 " + _esc(planted) + " 章</span>" if planted else ""
        resolved_html = "<span>回收：第 " + _esc(resolved) + " 章</span>" if resolved else ""
        rows.append(
            '<div class="foreshadow-item"><div class="fs-head">'
            '<div class="fs-name">' + _esc(f.get("name") or f.get("title") or "未命名") + "</div>"
            '<span class="' + status_class + '">' + _esc(status or "未知") + "</span>"
            '</div><div class="fs-meta">' + planted_html + resolved_html + "</div>"
            '<div class="fs-desc">' + _esc(f.get("description") or f.get("summary") or "") + "</div></div>"
        )
    return '<div class="foreshadow-list">' + "".join(rows) + "</div>"


def _render_timeline(data: Dict[str, Any]) -> str:
    tl = _dict_values_to_list(
        data.get("timeline") or data.get("timeline_events") or data.get("events") or [],
        "title",
    )
    if not tl:
        return '<div class="empty">尚无时间线数据。</div>'

    rows = []
    for e in tl:
        chars = _as_list(e.get("characters"))
        char_html = "".join('<span class="chip">' + _esc(c) + "</span>" for c in chars)
        time_txt = _esc(e.get("time") or e.get("when") or e.get("date") or "")
        title_txt = _esc(e.get("title") or e.get("event") or e.get("name") or "事件")
        desc_txt = _esc(e.get("description") or e.get("summary") or "")
        rows.append(
            '<div class="tl-item"><div class="tl-time">' + time_txt + "</div>"
            '<div class="tl-body"><div class="tl-title">' + title_txt + "</div>"
            '<div class="tl-desc">' + desc_txt + "</div>"
            + ('<div class="chips">' + char_html + "</div>" if char_html else "")
            + "</div></div>"
        )
    return '<div class="timeline">' + "".join(rows) + "</div>"


def _render_chapters(data: Dict[str, Any], chapters: List[Dict[str, str]]) -> str:
    parts = []

    # 章节摘要
    summaries = data.get("summaries")
    if summaries:
        parts.append('<h3>章节摘要</h3>')
        parts.append(_render_kv(summaries))

    if not chapters:
        parts.append('<div class="empty">尚无已写章节。</div>')
        return "".join(parts)

    for ch in chapters:
        parts.append(
            '<details class="chapter-text"><summary>' + _esc(ch["name"]) +
            '</summary><div class="ch-content">' + _esc(ch["text"]) + "</div></details>"
        )
    return "".join(parts)


def _render_extras(data: Dict[str, Any]) -> str:
    """场景 / 道具 / 记忆 / 知识等。"""
    sections = [
        ("场景", data.get("scenes")),
        ("道具", data.get("props")),
        ("长期记忆", data.get("memory")),
        ("知识边界", data.get("knowledge")),
        ("文风", data.get("style")),
        ("提及记录", data.get("mentions")),
        ("元信息", data.get("meta")),
    ]
    parts = []
    for title, val in sections:
        if not val:
            continue
        parts.append("<h3>" + _esc(title) + "</h3>")
        parts.append(_render_kv(val))
    return "".join(parts) if parts else '<div class="empty">暂无扩展设定数据。</div>'


# ---------- 关系图数据 ----------

def _build_graph_data(data: Dict[str, Any]) -> Dict[str, Any]:
    chars = _dict_values_to_list(
        data.get("characters") or data.get("roles") or [], "name"
    )

    nodes = []
    seen = set()
    for c in chars:
        name = c.get("name") or c.get("title") or ""
        if not name or name in seen:
            continue
        seen.add(name)
        nodes.append({
            "id": name,
            "label": name,
            "role": c.get("role") or c.get("title") or "",
            "faction": c.get("faction") or "",
        })

    name_set = {n["id"] for n in nodes}
    edges = []
    seen_e = set()

    def add_edge(src: Any, tgt: Any, rtype: Any) -> None:
        if not isinstance(src, str) or not isinstance(tgt, str):
            return
        if src not in name_set or tgt not in name_set or src == tgt:
            return
        rtype_s = rtype if isinstance(rtype, str) else ""
        key = (src, tgt, rtype_s)
        if key in seen_e:
            return
        seen_e.add(key)
        edges.append({"source": src, "target": tgt, "type": rtype_s})

    # 1) 优先读取独立的 relationships.json
    rels_raw = data.get("relationships")
    if isinstance(rels_raw, list):
        for r in rels_raw:
            if not isinstance(r, dict):
                continue
            src = (
                r.get("source") or r.get("from") or r.get("a") or
                r.get("character1") or r.get("name1") or r.get("actor")
            )
            tgt = (
                r.get("target") or r.get("to") or r.get("b") or
                r.get("character2") or r.get("name2") or r.get("receiver")
            )
            rtype = (
                r.get("type") or r.get("relation") or r.get("kind") or
                r.get("label") or r.get("description") or ""
            )
            add_edge(src, tgt, rtype)
    elif isinstance(rels_raw, dict):
        # 可能是 {source: {target: type}} 或 {"relationships": [...]}
        nested = rels_raw.get("relationships")
        if isinstance(nested, list):
            for r in nested:
                if isinstance(r, dict):
                    add_edge(
                        r.get("source") or r.get("from") or r.get("a"),
                        r.get("target") or r.get("to") or r.get("b"),
                        r.get("type") or r.get("relation") or r.get("kind") or "",
                    )
        else:
            for src, val in rels_raw.items():
                if isinstance(val, dict):
                    for tgt, rtype in val.items():
                        add_edge(src, tgt, rtype if isinstance(rtype, str) else "")
                elif isinstance(val, list):
                    for r in val:
                        if isinstance(r, dict):
                            add_edge(
                                src,
                                r.get("target") or r.get("name") or r.get("to"),
                                r.get("type") or r.get("relation") or "",
                            )
                        elif isinstance(r, str):
                            add_edge(src, r, "")

    # 2) 回退读取 characters.json 内嵌 relationships
    if not edges:
        for c in chars:
            src = c.get("name") or ""
            if src not in name_set:
                continue
            rels = c.get("relationships") or c.get("relations") or []
            if isinstance(rels, dict):
                for tgt, rtype in rels.items():
                    add_edge(src, tgt, rtype if isinstance(rtype, str) else "")
            elif isinstance(rels, list):
                for r in rels:
                    if isinstance(r, dict):
                        add_edge(
                            src,
                            r.get("target") or r.get("name") or r.get("to"),
                            r.get("type") or r.get("relation") or r.get("kind") or "",
                        )
                    elif isinstance(r, str):
                        add_edge(src, r, "")

    return {"nodes": nodes, "edges": edges}


# ---------- 主入口 ----------

def _find_project_dir(root_path: Path, title: str) -> Path:
    candidates = [
        root_path / "projects" / title,
        root_path / title,
        root_path,
    ]
    for c in candidates:
        if c.exists():
            return c
    return root_path / "projects" / title


def generate_html(title: str, root: str = ".", out_path: Optional[str] = None) -> str:
    root_path = Path(root).expanduser().resolve()
    project_dir = _find_project_dir(root_path, title)
    if not project_dir.exists():
        raise FileNotFoundError("找不到项目目录：" + str(project_dir))

    data = _load_project_data(project_dir)
    chapters = _load_chapters(project_dir)

    world = data.get("world") or {}
    brief = ""
    if isinstance(world, dict):
        brief = world.get("brief") or world.get("summary") or world.get("description") or ""
    if not brief:
        brief = data.get("brief") or ""
    if not isinstance(brief, str):
        brief = str(brief)

    chars = _dict_values_to_list(data.get("characters") or [], "name")
    factions = _dict_values_to_list(data.get("factions") or [], "name")
    graph_data = _build_graph_data(data)

    doc = _TEMPLATE
    doc = doc.replace("__TITLE__", _esc(title))
    doc = doc.replace("__BRIEF__", _esc(brief[:120]) if brief else "")
    doc = doc.replace("__CH_COUNT__", str(len(chapters)))
    doc = doc.replace("__CHAR_COUNT__", str(len(chars)))
    doc = doc.replace("__FACTION_COUNT__", str(len(factions)))
    doc = doc.replace("__WORLD__", _render_world(data))
    doc = doc.replace("__FACTIONS__", _render_factions(data))
    doc = doc.replace("__CHARACTERS__", _render_characters(data))
    doc = doc.replace("__OUTLINE__", _render_outline(data))
    doc = doc.replace("__FORESHADOW__", _render_foreshadow(data))
    doc = doc.replace("__TIMELINE__", _render_timeline(data))
    doc = doc.replace("__CHAPTERS__", _render_chapters(data, chapters))
    doc = doc.replace("__EXTRAS__", _render_extras(data))
    doc = doc.replace("/*__CSS__*/", _CSS)
    doc = doc.replace("/*__JS__*/", _JS)

    graph_json = json.dumps(graph_data, ensure_ascii=False).replace("</", "<\\/")
    doc = doc.replace("window.__NOVEL_DATA__ = null;",
                      "window.__NOVEL_DATA__ = " + graph_json + ";")

    out = Path(out_path) if out_path else project_dir / "viz.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    return str(out)


# ---------- 模板 / CSS / JS ----------

_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__ · 小说可视化</title>
<style>/*__CSS__*/</style>
</head>
<body>
<header class="topbar">
  <div class="brand">
    <div class="logo">📖</div>
    <div class="brand-text">
      <div class="title">__TITLE__</div>
      <div class="subtitle">__BRIEF__</div>
    </div>
  </div>
  <div class="meta">
    <span class="badge">章节 __CH_COUNT__</span>
    <span class="badge">人物 __CHAR_COUNT__</span>
    <span class="badge">势力 __FACTION_COUNT__</span>
  </div>
</header>
<nav class="tabs" id="tabs">
  <button class="tab active" data-target="panel-world">世界观</button>
  <button class="tab" data-target="panel-factions">势力</button>
  <button class="tab" data-target="panel-characters">人物</button>
  <button class="tab" data-target="panel-graph">关系图</button>
  <button class="tab" data-target="panel-outline">大纲</button>
  <button class="tab" data-target="panel-foreshadow">伏笔</button>
  <button class="tab" data-target="panel-timeline">时间线</button>
  <button class="tab" data-target="panel-chapters">正文</button>
  <button class="tab" data-target="panel-extras">扩展设定</button>
</nav>
<main>
  <section class="panel active" id="panel-world">__WORLD__</section>
  <section class="panel" id="panel-factions">__FACTIONS__</section>
  <section class="panel" id="panel-characters">__CHARACTERS__</section>
  <section class="panel" id="panel-graph">
    <div class="graph-wrap">
      <svg id="graph-svg" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid meet"></svg>
      <div class="graph-legend muted" id="graph-legend"></div>
    </div>
  </section>
  <section class="panel" id="panel-outline">__OUTLINE__</section>
  <section class="panel" id="panel-foreshadow">__FORESHADOW__</section>
  <section class="panel" id="panel-timeline">__TIMELINE__</section>
  <section class="panel" id="panel-chapters">__CHAPTERS__</section>
  <section class="panel" id="panel-extras">__EXTRAS__</section>
</main>
<script>
window.__NOVEL_DATA__ = null;
/*__JS__*/
</script>
</body>
</html>
"""

_CSS = """
:root {
  --bg: #0f1115; --panel: #171a21; --panel2: #1e222b;
  --border: #262b36; --text: #e6e9ef; --muted: #8b93a7;
  --accent: #6ea8fe; --ok: #4ade80; --warn: #f59e0b;
  --radius: 12px;
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  background: var(--bg); color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Helvetica Neue", Arial, sans-serif;
  font-size: 15px; line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}
.topbar { padding: 14px 16px 8px; display: flex; flex-direction: column; gap: 8px; }
.brand { display: flex; gap: 12px; align-items: center; }
.logo {
  width: 44px; height: 44px; display: flex; align-items: center; justify-content: center;
  background: linear-gradient(135deg, #1f2937, #111827);
  border: 1px solid var(--border); border-radius: 12px; font-size: 22px;
}
.title { font-size: 20px; font-weight: 700; }
.subtitle { font-size: 12px; color: var(--muted); margin-top: 2px; }
.meta { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.badge {
  font-size: 12px; padding: 2px 8px;
  background: var(--panel2); border: 1px solid var(--border);
  border-radius: 999px; color: var(--muted);
}
.tabs {
  display: flex; gap: 4px; overflow-x: auto;
  padding: 8px 12px; position: sticky; top: 0; z-index: 10;
  background: rgba(15, 17, 21, 0.92);
  -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border);
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
}
.tabs::-webkit-scrollbar { display: none; }
.tab {
  flex: 0 0 auto; padding: 6px 12px; background: transparent;
  border: 1px solid transparent; border-radius: 999px;
  color: var(--muted); font-size: 14px; cursor: pointer; white-space: nowrap;
}
.tab.active { background: var(--panel2); border-color: var(--border); color: var(--text); }
main { padding: 14px 14px 60px; }
.panel { display: none; }
.panel.active { display: block; }
h2 { font-size: 18px; margin: 6px 0 12px; }
h3 { font-size: 15px; margin: 18px 0 8px; color: var(--accent); }
.empty {
  padding: 40px 20px; text-align: center; color: var(--muted);
  border: 1px dashed var(--border); border-radius: var(--radius);
}
.kv-list { display: flex; flex-direction: column; gap: 8px; }
.kv {
  display: flex; flex-direction: column; gap: 2px;
  padding: 10px 12px; background: var(--panel);
  border: 1px solid var(--border); border-radius: var(--radius);
}
.k { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: 0.04em; }
.v { font-size: 14px; word-break: break-word; }
.v ul { margin: 4px 0 0; padding-left: 18px; }
.v li { margin: 2px 0; }
.muted { color: var(--muted); }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 12px; }
.card {
  background: var(--panel); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 12px;
}
.card-head { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
.card-name { font-weight: 600; font-size: 15px; }
.avatar {
  width: 40px; height: 40px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  background: linear-gradient(135deg, #1d4ed8, #6d28d9);
  font-weight: 700; font-size: 16px;
}
.card-chips { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px; }
.chip {
  font-size: 11px; padding: 2px 8px;
  background: var(--panel2); border: 1px solid var(--border);
  border-radius: 999px; color: var(--muted);
}
.chip.accent { color: var(--accent); border-color: var(--accent); }
.chip.ok { color: var(--ok); border-color: var(--ok); }
.chip.warn { color: var(--warn); border-color: var(--warn); }
.card-body { font-size: 14px; margin-bottom: 6px; word-break: break-word; }
.chips { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 6px; }
.card-extra { margin-top: 8px; }
.card-extra summary { cursor: pointer; color: var(--muted); font-size: 12px; }
.card-extra .kv-list { margin-top: 8px; }
.graph-wrap {
  background: var(--panel); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 8px;
}
#graph-svg { width: 100%; height: 60vh; min-height: 360px; display: block; }
.graph-legend { font-size: 12px; margin-top: 6px; text-align: center; }
.volume {
  margin-bottom: 16px; background: var(--panel);
  border: 1px solid var(--border); border-radius: var(--radius); padding: 12px;
}
.volume-head { margin-bottom: 8px; }
.volume-title { font-size: 16px; font-weight: 700; }
.volume-sum { font-size: 13px; color: var(--muted); margin-top: 4px; }
.chapter-item {
  margin: 6px 0; background: var(--panel2);
  border: 1px solid var(--border); border-radius: 10px; padding: 8px 10px;
}
.chapter-item summary {
  cursor: pointer; display: flex; align-items: center; gap: 8px; list-style: none;
}
.chapter-item summary::-webkit-details-marker { display: none; }
.ch-num { color: var(--accent); font-weight: 700; font-size: 13px; }
.ch-title { font-weight: 600; }
.ch-body { margin-top: 8px; font-size: 13px; display: flex; flex-direction: column; gap: 4px; }
.events { margin: 4px 0 0; padding-left: 18px; }
.foreshadow-list { display: flex; flex-direction: column; gap: 10px; }
.foreshadow-item {
  background: var(--panel); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 10px 12px;
}
.fs-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.fs-name { font-weight: 600; }
.fs-meta { font-size: 12px; color: var(--muted); margin: 4px 0; display: flex; gap: 12px; flex-wrap: wrap; }
.fs-desc { font-size: 14px; }
.timeline { position: relative; padding-left: 18px; }
.timeline::before {
  content: ""; position: absolute; left: 6px; top: 0; bottom: 0;
  width: 2px; background: var(--border);
}
.tl-item { position: relative; margin-bottom: 12px; }
.tl-item::before {
  content: ""; position: absolute; left: -16px; top: 6px;
  width: 10px; height: 10px; border-radius: 50%;
  background: var(--accent); border: 2px solid var(--bg);
}
.tl-time { font-size: 12px; color: var(--accent); font-weight: 600; }
.tl-title { font-weight: 600; margin-top: 2px; }
.tl-desc { font-size: 13px; color: var(--muted); margin-top: 2px; }
.chapter-text {
  background: var(--panel); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 10px 12px; margin-bottom: 8px;
}
.chapter-text summary { cursor: pointer; font-weight: 600; }
.ch-content {
  margin-top: 10px; font-size: 14px; white-space: pre-wrap;
  word-break: break-word;
}
@media (max-width: 480px) {
  .title { font-size: 18px; }
  .grid { grid-template-columns: 1fr; }
  main { padding: 12px 10px 60px; }
}
"""

_JS = """
(function() {
  document.querySelectorAll('.tab').forEach(function(btn) {
    btn.addEventListener('click', function() {
      document.querySelectorAll('.tab').forEach(function(b) { b.classList.remove('active'); });
      document.querySelectorAll('.panel').forEach(function(p) { p.classList.remove('active'); });
      btn.classList.add('active');
      var t = document.getElementById(btn.dataset.target);
      if (t) t.classList.add('active');
    });
  });

  var data = window.__NOVEL_DATA__;
  var svg = document.getElementById('graph-svg');
  var legend = document.getElementById('graph-legend');
  if (!svg || !data) return;
  var nodes = data.nodes || [];
  var edges = data.edges || [];
  if (nodes.length === 0) {
    legend.textContent = '暂无人物关系数据';
    return;
  }
  var W = 800, H = 600;
  var cx = W / 2, cy = H / 2;
  var R = Math.min(W, H) * 0.36;
  var N = nodes.length;
  nodes.forEach(function(n, i) {
    var angle = (2 * Math.PI * i) / N - Math.PI / 2;
    n.x = cx + R * Math.cos(angle);
    n.y = cy + R * Math.sin(angle);
  });
  var SVG_NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs) {
    var e = document.createElementNS(SVG_NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }
  function findNode(id) {
    for (var i = 0; i < nodes.length; i++) {
      if (nodes[i].id === id) return nodes[i];
    }
    return null;
  }
  edges.forEach(function(ed) {
    var s = findNode(ed.source);
    var t = findNode(ed.target);
    if (!s || !t) return;
    svg.appendChild(el('line', {
      x1: s.x, y1: s.y, x2: t.x, y2: t.y,
      stroke: '#3b4254', 'stroke-width': 1.2, 'stroke-opacity': 0.9
    }));
    if (ed.type) {
      var mx = (s.x + t.x) / 2;
      var my = (s.y + t.y) / 2;
      var label = el('text', {
        x: mx, y: my, fill: '#8b93a7', 'font-size': 10, 'text-anchor': 'middle',
        'font-family': '-apple-system, PingFang SC, sans-serif'
      });
      label.textContent = ed.type;
      svg.appendChild(label);
    }
  });
  nodes.forEach(function(n) {
    var g = el('g', {});
    g.appendChild(el('circle', {
      cx: n.x, cy: n.y, r: 22, fill: '#1e222b',
      stroke: '#6ea8fe', 'stroke-width': 2
    }));
    var initial = el('text', {
      x: n.x, y: n.y + 5, fill: '#e6e9ef', 'font-size': 14,
      'font-weight': 700, 'text-anchor': 'middle',
      'font-family': '-apple-system, PingFang SC, sans-serif'
    });
    initial.textContent = (n.label || '?').slice(0, 1);
    g.appendChild(initial);
    var nameLabel = el('text', {
      x: n.x, y: n.y + 38, fill: '#e6e9ef', 'font-size': 12,
      'text-anchor': 'middle',
      'font-family': '-apple-system, PingFang SC, sans-serif'
    });
    nameLabel.textContent = n.label;
    g.appendChild(nameLabel);
    svg.appendChild(g);
  });
  legend.textContent = '共 ' + nodes.length + ' 个人物 · ' + edges.length + ' 条关系';
})();
"""