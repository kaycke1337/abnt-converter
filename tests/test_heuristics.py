from abnt_converter.models import RawBlock
from abnt_converter.normalizers.heuristics import normalize_document
from abnt_converter.parsers.block_parser import parse_raw_blocks


def test_parse_raw_blocks_merges_lowercase_continuations():
    raw_blocks = [
        RawBlock(text="Linha sem ponto", index=0, font_size=12.0, bold=False, italic=False),
        RawBlock(text="continua aqui.", index=1, font_size=12.0, bold=False, italic=False),
    ]

    parsed_blocks = parse_raw_blocks(raw_blocks)

    assert [block.text for block in parsed_blocks] == ["Linha sem ponto continua aqui."]


def test_normalize_document_extracts_title_heading_and_references():
    raw_blocks = [
        RawBlock(text="MEU TRABALHO", index=0, font_size=16.0, bold=True, italic=False),
        RawBlock(text="1 INTRODUÇÃO", index=1, font_size=12.0, bold=True, italic=False),
        RawBlock(text="Texto normal do corpo.", index=2, font_size=12.0, bold=False, italic=False),
        RawBlock(text="REFERÊNCIAS", index=3, font_size=12.0, bold=True, italic=False),
        RawBlock(text="SOBRENOME, Nome. Livro.", index=4, font_size=12.0, bold=False, italic=False),
    ]

    document = normalize_document(parse_raw_blocks(raw_blocks))

    assert document.title == "MEU TRABALHO"
    assert document.body[0].role == "heading"
    assert document.body[0].level == 1
    assert document.references == ["SOBRENOME, Nome. Livro."]


def test_normalize_document_marks_long_quote_blocks():
    quote = '"' + ("texto " * 40).strip() + '"'
    raw_blocks = [
        RawBlock(text=quote, index=0, font_size=12.0, bold=False, italic=False),
    ]

    document = normalize_document(parse_raw_blocks(raw_blocks))

    assert document.body[0].role == "long_quote"
