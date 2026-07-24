from __future__ import annotations

from rich._wrap import words, divide_line


def test_words_nbsp_is_not_split():
    # NBSP should not be treated as a word boundary
    kaomoji = "( ´・ω・` )".replace(" ", "\u00a0")
    result = list(words(kaomoji))
    # It should yield exactly one word (the whole string) + the whitespace (none here)
    assert len(result) == 1
    assert result[0][2] == kaomoji

def test_words_nbsp_boundary_cases():
    nbsp = "\u00a0"
    
    # 1. NBSP at word edges + internal NBSPs
    # The whole string is bounded and connected by NBSP, so it's a single word with length 13.
    result = list(words(f"{nbsp}hello{nbsp}world{nbsp}"))
    assert len(result) == 1
    assert result[0][2] == f"{nbsp}hello{nbsp}world{nbsp}"

    # 2. Consecutive NBSPs
    result = list(words(f"a{nbsp}{nbsp}b"))
    assert len(result) == 1
    assert result[0][2] == f"a{nbsp}{nbsp}b"

def test_words_ordinary_spaces_break():
    # Regression guard: regular spaces still split
    result = list(words("hello world "))
    assert len(result) == 2
    assert result[0][2] == "hello "
    assert result[1][2] == "world "

def test_divide_line_nbsp_long_word_must_fold():
    nbsp = "\u00a0"
    # A word with NBSP longer than the wrap width must still fold
    text = f"hello{nbsp}beautiful{nbsp}world" # length 21
    # If width is 10, it must be severed because fold=True
    breaks = divide_line(text, 10, fold=True)
    assert breaks != []
    
    # Asserting the resulting pieces actually fit within the width
    start = 0
    pieces = []
    for bk in breaks:
        pieces.append(text[start:bk])
        start = bk
    pieces.append(text[start:])
    
    # Each broken piece must be <= 10
    from rich.cells import cell_len
    for piece in pieces:
        assert cell_len(piece) <= 10
