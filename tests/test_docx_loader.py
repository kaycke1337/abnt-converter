from pathlib import Path

from docx import Document

from abnt_converter.loaders.docx_loader import load_docx_blocks


def test_load_docx_blocks_preserves_text_and_basic_style(tmp_path: Path):
    file_path = tmp_path / "input.docx"
    document = Document()

    title = document.add_paragraph()
    title_run = title.add_run("MEU TÍTULO")
    title_run.bold = True

    body = document.add_paragraph()
    body.add_run("Primeiro parágrafo.")

    document.save(file_path)

    blocks = load_docx_blocks(file_path)

    assert [block.text for block in blocks] == ["MEU TÍTULO", "Primeiro parágrafo."]
    assert blocks[0].bold is True
    assert blocks[1].bold is False
