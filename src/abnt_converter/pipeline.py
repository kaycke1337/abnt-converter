from pathlib import Path

from abnt_converter.exporters.docx_exporter import export_docx
from abnt_converter.file_types import detect_input_kind
from abnt_converter.loaders.docx_loader import load_docx_blocks
from abnt_converter.loaders.pdf_loader import load_pdf_blocks
from abnt_converter.normalizers.heuristics import normalize_document
from abnt_converter.parsers.block_parser import parse_raw_blocks
from abnt_converter.settings import FormattingSettings


LOADERS = {
    "docx": load_docx_blocks,
    "pdf": load_pdf_blocks,
}


def run_pipeline(input_path: str | Path, output_path: str | Path) -> None:
    kind = detect_input_kind(input_path)
    raw_blocks = LOADERS[kind](input_path)
    parsed_blocks = parse_raw_blocks(raw_blocks)
    document_model = normalize_document(parsed_blocks)
    export_docx(document_model, output_path, FormattingSettings())
