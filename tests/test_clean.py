"""Tests for the text-cleaning helper (no browser needed)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from page_snapshot import clean_text  # noqa: E402


def test_collapses_spaces_and_trims_lines():
    assert clean_text("  hello   \t world  \n   second line ") == "hello world\nsecond line\n"


def test_collapses_blank_lines():
    assert clean_text("a\n\n\n\n\nb") == "a\n\nb\n"


def test_empty_input():
    assert clean_text("") == ""
    assert clean_text("   \n  \n") == ""
