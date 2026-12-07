"""Text-cleaning helpers for page snapshots (no browser needed)."""
from __future__ import annotations

import re

_SPACES = re.compile(r"[ \t ]+")
_BLANKS = re.compile(r"\n{3,}")


def clean_text(text: str) -> str:
    """Normalise extracted page text.

    - collapse runs of spaces/tabs on each line and trim line edges
    - drop empty lines at the start/end, collapse 3+ newlines to 2
    - return the result with a single trailing newline (or "" if empty)
    """
    if not text:
        return ""
    lines = [_SPACES.sub(" ", line).strip() for line in text.splitlines()]
    cleaned = _BLANKS.sub("\n\n", "\n".join(lines)).strip()
    return cleaned + "\n" if cleaned else ""
