from dataclasses import replace

from abnt_converter.models import RawBlock


TERMINATORS = (".", "!", "?", ":", ";")


def parse_raw_blocks(raw_blocks: list[RawBlock]) -> list[RawBlock]:
    parsed_blocks: list[RawBlock] = []
    buffer: RawBlock | None = None

    for block in raw_blocks:
        text = " ".join(block.text.split())
        if not text:
            continue

        current = replace(block, text=text)
        if buffer and _should_merge(buffer.text, current.text):
            buffer = replace(buffer, text=f"{buffer.text} {current.text}")
            continue

        if buffer is not None:
            parsed_blocks.append(buffer)
        buffer = current

    if buffer is not None:
        parsed_blocks.append(buffer)

    return parsed_blocks


def _should_merge(previous_text: str, current_text: str) -> bool:
    return not previous_text.endswith(TERMINATORS) and current_text[:1].islower()
