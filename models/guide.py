from dataclasses import dataclass, field


@dataclass
class Guide:
    id: str
    title: str
    content: str
    tags: list[str] = field(default_factory=list)
    category: str = "general"
