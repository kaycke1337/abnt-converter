from dataclasses import dataclass


@dataclass(slots=True)
class FormattingSettings:
    font_name: str = "Times New Roman"
    font_size_pt: int = 12
    heading_font_size_pt: int = 12
    quote_font_size_pt: int = 10
    line_spacing: float = 1.5
    first_line_indent_cm: float = 1.25
    top_margin_cm: float = 3.0
    left_margin_cm: float = 3.0
    right_margin_cm: float = 2.0
    bottom_margin_cm: float = 2.0
