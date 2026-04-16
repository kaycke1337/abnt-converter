from pathlib import Path

from docx import Document

from abnt_converter.formatters.abnt_formatter import add_references, add_structured_block, add_title, apply_page_layout
from abnt_converter.models import NormalizedDocument
from abnt_converter.settings import FormattingSettings


def export_docx(document_model: NormalizedDocument, output_path: str | Path, settings: FormattingSettings) -> None:
    document = Document()
    apply_page_layout(document, settings)

    if document_model.title:
        add_title(document, document_model.title, settings)

    for block in document_model.body:
        add_structured_block(document, block, settings)

    add_references(document, document_model.references, settings)
    document.save(str(output_path))
