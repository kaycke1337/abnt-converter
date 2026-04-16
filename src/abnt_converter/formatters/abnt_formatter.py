from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

from abnt_converter.models import StructuredBlock
from abnt_converter.settings import FormattingSettings


def apply_page_layout(document, settings: FormattingSettings) -> None:
    section = document.sections[0]
    section.top_margin = Cm(settings.top_margin_cm)
    section.left_margin = Cm(settings.left_margin_cm)
    section.right_margin = Cm(settings.right_margin_cm)
    section.bottom_margin = Cm(settings.bottom_margin_cm)
    _add_page_number(section)


def add_title(document, title: str, settings: FormattingSettings) -> None:
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(title)
    run.bold = True
    run.font.name = settings.font_name
    run.font.size = Pt(settings.font_size_pt)


def add_structured_block(document, block: StructuredBlock, settings: FormattingSettings) -> None:
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph.paragraph_format.line_spacing = settings.line_spacing

    if block.role == "heading":
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = paragraph.add_run(block.text)
        run.bold = True
        run.font.name = settings.font_name
        run.font.size = Pt(settings.heading_font_size_pt)
        return

    if block.role == "long_quote":
        paragraph.paragraph_format.left_indent = Cm(4)
        run = paragraph.add_run(block.text)
        run.font.name = settings.font_name
        run.font.size = Pt(settings.quote_font_size_pt)
        return

    paragraph.paragraph_format.first_line_indent = Cm(settings.first_line_indent_cm)
    run = paragraph.add_run(block.text)
    run.font.name = settings.font_name
    run.font.size = Pt(settings.font_size_pt)


def add_references(document, references: list[str], settings: FormattingSettings) -> None:
    if not references:
        return
    heading = document.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
    heading.add_run("REFERÊNCIAS").bold = True
    for item in references:
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = paragraph.add_run(item)
        run.font.name = settings.font_name
        run.font.size = Pt(settings.font_size_pt)


def _add_page_number(section) -> None:
    footer_paragraph = section.footer.paragraphs[0]
    footer_paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer_paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_end)
