from pathlib import Path

from reportlab.pdfgen import canvas

from abnt_converter.loaders.pdf_loader import load_pdf_blocks


def test_load_pdf_blocks_extracts_non_empty_lines(tmp_path: Path):
    file_path = tmp_path / "input.pdf"
    pdf = canvas.Canvas(str(file_path))
    pdf.drawString(72, 760, "MEU TITULO")
    pdf.drawString(72, 740, "Primeiro paragrafo.")
    pdf.save()

    blocks = load_pdf_blocks(file_path)

    assert [block.text for block in blocks] == ["MEU TITULO", "Primeiro paragrafo."]
    assert all(block.bold is False for block in blocks)
