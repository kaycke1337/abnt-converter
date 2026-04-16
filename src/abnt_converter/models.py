from dataclasses import dataclass, field


@dataclass(slots=True)
class RawBlock:
    text: str
    index: int
    font_size: float | None
    bold: bool
    italic: bool


@dataclass(slots=True)
class StructuredBlock:
    role: str
    text: str
    level: int = 0


@dataclass(slots=True)
class NormalizedDocument:
    title: str | None = None
    body: list[StructuredBlock] = field(default_factory=list)
    references: list[str] = field(default_factory=list)
