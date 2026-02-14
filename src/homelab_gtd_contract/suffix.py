"""Suffix parsing and GTD project detection contract."""

from __future__ import annotations

import re
from typing import Optional


def normalize_type_width(type_str: str | None, width: int) -> Optional[str]:
    """Normalize a type string of `s`/`p` chars to the requested width."""
    if type_str is None:
        return None
    if width < 1:
        raise ValueError("width must be >= 1")

    cleaned = type_str.strip().lower()
    if not cleaned:
        return None
    if any(char not in {"s", "p"} for char in cleaned):
        raise ValueError("type_str must contain only 's' and 'p'")

    if len(cleaned) < width:
        return cleaned + cleaned[-1] * (width - len(cleaned))
    if len(cleaned) > width:
        return cleaned[:width]
    return cleaned


def parse_type_suffix(
    name: str | None,
    s_suffix: str = "-",
    p_suffix: str = "=",
    width: int = 3,
    inbox_type: str | None = None,
) -> Optional[str]:
    """Parse trailing suffix semantics into a normalized `s`/`p` type string."""
    if name is None:
        return None
    if width < 1:
        raise ValueError("width must be >= 1")

    stripped = name.rstrip()

    if stripped == "Inbox" and inbox_type is not None:
        return normalize_type_width(inbox_type, width)

    pattern = f"[{re.escape(s_suffix)}{re.escape(p_suffix)}]{{1,{width}}}$"
    match = re.search(pattern, stripped)
    if not match:
        return None

    suffix = match.group(0)
    type_chars = "".join("s" if ch == s_suffix else "p" for ch in suffix)
    return normalize_type_width(type_chars, width)


def is_gtd_project(name: str | None, s_suffix: str = "-", p_suffix: str = "=") -> bool:
    """Return True when a project name carries any recognized GTD suffix semantics."""
    return parse_type_suffix(name, s_suffix=s_suffix, p_suffix=p_suffix, width=3) is not None
