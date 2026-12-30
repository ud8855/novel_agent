import typing
import dataclasses
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Any, Dict


@dataclass
class WorldSetting:
    name: str = ""
    era: str = ""
    geography: str = ""
    social_background: str = ""
    power_system: str = ""
    level_system: str = ""
    rule_system: str = ""
    rules: List[str] = field(default_factory=list)
    history: str = ""
    core_limitations: List[str] = field(default_factory=list)
    special_settings: List[str] = field(default_factory=list)
    tone: str = ""
    core_conflict: str = ""
    notes: str = ""


@dataclass
class Faction:
    id: str = ""
    name: str = ""
    type: str = ""
    goal: str = ""
    resources: str = ""
    leader: str = ""
    members: List[str] = field(default_factory=list)
    allies: List[str] = field(default_factory=list)
    enemies: List[str] = field(default_factory=list)
    territory: str = ""
    secrets: str = ""
    story_role: str = ""


@dataclass
class Character:
    id: str = ""
    name: str = ""
    role: str = "配角"
    identity: str = ""
    age: str = ""
    gender: str = ""
    appearance: str = ""
    personality: str = ""
    background: str = ""
    core_desire: str = ""
    motivation: str = ""
    action_goal: str = ""
    flaw: str = ""
    secrets: str = ""
    weakness: str = ""
    abilities: str = ""
    arc: str = ""
    initial_state: str = ""
    final_state: str = ""
    speech_style: str = ""
    behavior_habits: str = ""
    signature_trait: str = ""
    faction: str = ""
    location: str = ""
    fate: str = "active"
    fate_chapter: int = 0
    fate_reason: str = ""
    status: str = "alive"
    tags: List[str] = field(default_factory=list)


@dataclass
class Relationship:
    source: str = ""
    target: str = ""
    type: str = ""
    categories: List[str] = field(default_factory=list)
    hidden: bool = False
    strength: int = 5
    description: str = ""
    change_log: List[str] = field(default_factory=list)


@dataclass
class ChapterPlan:
    index: int = 0
    title: str = ""
    summary: str = ""
    goal: str = ""
    conflict: str = ""
    key_events: List[str] = field(default_factory=list)
    characters: List[str] = field(default_factory=list)
    location: str = ""
    plants: List[str] = field(default_factory=list)
    pays: List[str] = field(default_factory=list)
    scenes_breakdown: List[dict] = field(default_factory=list)
    tension: int = 0
    candidate_titles: List[str] = field(default_factory=list)
    status: str = "planned"


@dataclass
class VolumePlan:
    index: int = 0
    title: str = ""
    theme: str = ""
    chapters: List[ChapterPlan] = field(default_factory=list)


@dataclass
class Foreshadow:
    id: str = ""
    name: str = ""
    description: str = ""
    planted_chapter: Optional[int] = None
    planned_reveal_chapter: Optional[int] = None
    actual_reveal_chapter: Optional[int] = None
    status: str = "planned"
    payoff: str = ""
    importance: str = "中"
    related_characters: List[str] = field(default_factory=list)


@dataclass
class StyleProfile:
    name: str = "default"
    pov: str = "第三人称限制视角"
    tense: str = "过去时"
    tone: str = ""
    pacing: str = ""
    sentence_style: str = ""
    vocabulary: str = ""
    dialogue_ratio: str = ""
    description_density: str = ""
    rules: List[str] = field(default_factory=list)
    banned: List[str] = field(default_factory=list)
    sample: str = ""


@dataclass
class ChapterSummary:
    index: int = 0
    title: str = ""
    summary: str = ""
    word_count: int = 0
    characters: List[str] = field(default_factory=list)
    new_foreshadow: List[str] = field(default_factory=list)
    resolved_foreshadow: List[str] = field(default_factory=list)
    open_threads: List[str] = field(default_factory=list)
    state_changes: List[str] = field(default_factory=list)
    tension: int = 0


@dataclass
class MemoryItem:
    id: str = ""
    chapter: int = 0
    type: str = "event"
    text: str = ""
    characters: List[str] = field(default_factory=list)
    factions: List[str] = field(default_factory=list)
    foreshadows: List[str] = field(default_factory=list)
    importance: float = 0.5
    pinned: bool = False
    keywords: List[str] = field(default_factory=list)


@dataclass
class ChangeLog:
    kind: str = ""
    detail: str = ""


@dataclass
class Revision:
    id: str = ""
    timestamp: str = ""
    chapter: int = 0
    title: str = ""
    changes: List[ChangeLog] = field(default_factory=list)
    snapshot_file: str = ""
    parent: str = ""
    status: str = "active"


@dataclass
class MapNode:
    id: str = ""
    name: str = ""
    type: str = "city"
    terrain: str = ""
    description: str = ""
    region: str = ""
    coordinates: List[float] = field(default_factory=list)
    characters: List[str] = field(default_factory=list)
    factions: List[str] = field(default_factory=list)
    events: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    status: str = "active"


@dataclass
class MapEdge:
    source: str = ""
    target: str = ""
    type: str = "road"
    distance: str = ""
    description: str = ""


@dataclass
class WorldMap:
    regions: List[str] = field(default_factory=list)
    nodes: List[MapNode] = field(default_factory=list)
    edges: List[MapEdge] = field(default_factory=list)
    notes: str = ""


@dataclass
class Scene:
    id: str = ""
    name: str = ""
    location: str = ""
    spatial_structure: str = ""
    architecture_style: str = ""
    environment_features: str = ""
    lighting: str = ""
    main_props: List[str] = field(default_factory=list)
    entrances_exits: List[str] = field(default_factory=list)
    key_props: List[str] = field(default_factory=list)
    chapters_used: List[int] = field(default_factory=list)
    spatial_relations: List[str] = field(default_factory=list)
    description: str = ""
    tags: List[str] = field(default_factory=list)


@dataclass
class Prop:
    id: str = ""
    name: str = ""
    description: str = ""
    owner: str = ""
    origin_scene: str = ""
    current_scene: str = ""
    significance: str = ""
    chapters_used: List[int] = field(default_factory=list)
    status: str = "active"
    tags: List[str] = field(default_factory=list)


@dataclass
class TimelineEvent:
    id: str = ""
    chapter: int = 0
    seq: int = 0
    time_point: str = ""
    duration: str = ""
    description: str = ""
    characters: List[str] = field(default_factory=list)
    location: str = ""
    is_estimated: bool = True


@dataclass
class KnowledgeFact:
    id: str = ""
    fact: str = ""
    related_secret_of: str = ""
    known_by: List[str] = field(default_factory=list)
    suspected_by: List[str] = field(default_factory=list)
    known_since: Dict[str, int] = field(default_factory=dict)
    revealed_to_reader: bool = False


@dataclass
class Term:
    id: str = ""
    term: str = ""
    aliases: List[str] = field(default_factory=list)
    type: str = "term"
    definition: str = ""
    first_chapter: int = 0
    usage_count: int = 0
    canonical: str = ""
    forbidden_variants: List[str] = field(default_factory=list)


@dataclass
class NumberEntry:
    id: str = ""
    entity: str = ""
    metric: str = ""
    value: str = ""
    unit: str = ""
    chapter: int = 0
    delta: str = ""


@dataclass
class EntityMention:
    surface: str = ""
    entity_id: str = ""
    chapter: int = 0
    position: int = 0


def next_id(existing_ids: List[str], prefix: str) -> str:
    nums = []
    for i in existing_ids or []:
        if i and i.startswith(prefix + "-"):
            try:
                nums.append(int(i.split("-", 1)[1]))
            except Exception:
                pass
    return f"{prefix}-{max(nums) + 1 if nums else 1:03d}"


def to_dict(obj: Any) -> Any:
    return asdict(obj)


def from_dict(cls, data: Any):
    if data is None:
        return None
    if not dataclasses.is_dataclass(cls):
        return data
    hints = typing.get_type_hints(cls)
    kwargs = {}
    for f in dataclasses.fields(cls):
        if f.name not in data:
            continue
        kwargs[f.name] = _convert(hints.get(f.name), data[f.name])
    return cls(**kwargs)


def _convert(hint, value):
    if value is None:
        return None
    origin = typing.get_origin(hint)
    args = typing.get_args(hint)
    if origin is typing.Union:
        for a in args:
            if a is not type(None):
                return _convert(a, value)
        return value
    if origin in (list, tuple) and args:
        inner = args[0]
        return [_convert(inner, v) for v in value]
    if dataclasses.is_dataclass(hint):
        return from_dict(hint, value)
    return value