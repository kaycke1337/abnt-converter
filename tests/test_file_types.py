from pathlib import Path

import pytest

from abnt_converter.file_types import detect_input_kind


def test_detect_input_kind_supports_docx_and_pdf():
    assert detect_input_kind("trabalho.docx") == "docx"
    assert detect_input_kind(Path("artigo.PDF")) == "pdf"


def test_detect_input_kind_rejects_other_suffixes():
    with pytest.raises(ValueError, match="Unsupported input format: .txt"):
        detect_input_kind("notas.txt")
