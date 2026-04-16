from pathlib import Path

from docx import Document

from abnt_converter.pipeline import run_pipeline
from main import main


def test_run_pipeline_generates_docx_from_docx_input(tmp_path: Path):
    input_path = tmp_path / "input.docx"
    output_path = tmp_path / "output.docx"

    document = Document()
    document.add_paragraph("MEU TRABALHO")
    document.add_paragraph("1 INTRODUÇÃO")
    document.add_paragraph("Texto de teste.")
    document.save(input_path)

    run_pipeline(input_path, output_path)

    assert output_path.exists()
    converted = Document(output_path)
    assert any(paragraph.text == "1 INTRODUÇÃO" for paragraph in converted.paragraphs)


def test_main_returns_zero_for_valid_args(tmp_path: Path):
    input_path = tmp_path / "input.docx"
    output_path = tmp_path / "output.docx"

    document = Document()
    document.add_paragraph("MEU TRABALHO")
    document.add_paragraph("Texto de teste.")
    document.save(input_path)

    exit_code = main([str(input_path), str(output_path)])

    assert exit_code == 0
    assert output_path.exists()
