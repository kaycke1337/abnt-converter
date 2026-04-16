from abnt_converter.models import NormalizedDocument, RawBlock, StructuredBlock
from abnt_converter.settings import FormattingSettings


def test_default_formatting_settings_match_abnt_baseline():
    settings = FormattingSettings()

    assert settings.font_name == "Times New Roman"
    assert settings.font_size_pt == 12
    assert settings.line_spacing == 1.5
    assert settings.first_line_indent_cm == 1.25
    assert settings.top_margin_cm == 3.0
    assert settings.left_margin_cm == 3.0
    assert settings.right_margin_cm == 2.0
    assert settings.bottom_margin_cm == 2.0


def test_document_models_hold_normalized_content():
    raw = RawBlock(text="Texto", index=0, font_size=12.0, bold=False, italic=False)
    structured = StructuredBlock(role="paragraph", text=raw.text, level=0)
    document = NormalizedDocument(title=None, body=[structured], references=[])

    assert document.title is None
    assert document.body[0].role == "paragraph"
    assert document.references == []
