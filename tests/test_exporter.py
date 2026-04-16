from pathlib import Path

from docx import Document

from abnt_converter.exporters.docx_exporter import export_docx
from abnt_converter.models import NormalizedDocument, StructuredBlock
from abnt_converter.settings import FormattingSettings


def test_export_docx_applies_abnt_layout_and_footer(tmp_path: Path):
    output_path = tmp_path / "output.docx"
    document_model = NormalizedDocument(
        title="MEU TRABALHO",
        body=[
            StructuredBlock(role="heading", text="1 INTRODUÇÃO", level=1),
            StructuredBlock(role="paragraph", text="Texto do corpo.", level=0),
        ],
        references=["SOBRENOME, Nome. Livro."],
    )

    export_docx(document_model, output_path, FormattingSettings())

    document = Document(output_path)
    section = document.sections[0]

    assert round(section.top_margin.cm, 1) == 3.0
    assert round(section.left_margin.cm, 1) == 3.0
    assert round(section.right_margin.cm, 1) == 2.0
    assert round(section.bottom_margin.cm, 1) == 2.0
    assert document.paragraphs[0].text == "MEU TRABALHO"
    assert any(paragraph.text == "REFERÊNCIAS" for paragraph in document.paragraphs)
    assert "PAGE" in section.footer._element.xml
