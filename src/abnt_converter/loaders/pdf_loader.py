from pathlib import Path

from pypdf import PdfReader

from abnt_converter.models import RawBlock


def load_pdf_blocks(path: str | Path) -> list[RawBlock]:
    reader = PdfReader(str(path))
    blocks: list[RawBlock] = []
    index = 0

    for page in reader.pages:
        page_text = page.extract_text() or ""
        for line in page_text.splitlines():
            text = " ".join(line.split())
            if not text:
                continue
            blocks.append(
                RawBlock(
                    text=text,
                    index=index,
                    font_size=None,
                    bold=False,
                    italic=False,
                )
            )
            index += 1

    return blocks
