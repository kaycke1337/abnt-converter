import re

from abnt_converter.models import NormalizedDocument, RawBlock, StructuredBlock


SECTION_PATTERN = re.compile(r"^\d+(\.\d+)*\s+")


def normalize_document(blocks: list[RawBlock]) -> NormalizedDocument:
    document = NormalizedDocument()
    in_references = False

    for index, block in enumerate(blocks):
        text = block.text.strip()
        if not text:
            continue

        if _is_references_heading(text):
            in_references = True
            continue

        if in_references:
            document.references.append(text)
            continue

        if document.title is None and _looks_like_title(block, index):
            document.title = text
            continue

        if _looks_like_heading(text):
            document.body.append(StructuredBlock(role="heading", text=text, level=_heading_level(text)))
            continue

        if _looks_like_long_quote(text):
            document.body.append(StructuredBlock(role="long_quote", text=text, level=0))
            continue

        document.body.append(StructuredBlock(role="paragraph", text=text, level=0))

    return document


def _looks_like_title(block: RawBlock, index: int) -> bool:
    text = block.text.strip()
    return index == 0 and len(text) > 5 and (block.bold or text.isupper() or (block.font_size or 0) >= 14)


def _looks_like_heading(text: str) -> bool:
    return bool(SECTION_PATTERN.match(text)) or text.isupper()


def _heading_level(text: str) -> int:
    match = SECTION_PATTERN.match(text)
    if not match:
        return 1
    prefix = match.group(0).strip().split()[0]
    return prefix.count(".") + 1


def _looks_like_long_quote(text: str) -> bool:
    return len(text) >= 180 or (text.startswith('"') and text.endswith('"') and len(text) >= 80)


def _is_references_heading(text: str) -> bool:
    normalized = text.upper()
    return normalized in {"REFERÊNCIAS", "REFERENCIAS"}
