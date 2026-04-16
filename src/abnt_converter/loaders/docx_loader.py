from pathlib import Path

from docx import Document

from abnt_converter.models import RawBlock


def load_docx_blocks(path: str | Path) -> list[RawBlock]:
    document = Document(path)
    blocks: list[RawBlock] = []

    for index, paragraph in enumerate(document.paragraphs):
        text = paragraph.text.strip()
        if not text:
            continue

        font_sizes = [run.font.size.pt for run in paragraph.runs if run.font.size]
        average_size = sum(font_sizes) / len(font_sizes) if font_sizes else None
        bold = any(bool(run.bold) for run in paragraph.runs)
        italic = any(bool(run.italic) for run in paragraph.runs)

        blocks.append(
            RawBlock(
                text=text,
                index=index,
                font_size=average_size,
                bold=bold,
                italic=italic,
            )
        )

    return blocks
