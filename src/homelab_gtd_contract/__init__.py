"""Shared GTD semantics contract for homelab Todoist tooling."""

from .suffix import is_gtd_project, normalize_type_width, parse_type_suffix

__all__ = ["parse_type_suffix", "is_gtd_project", "normalize_type_width"]
