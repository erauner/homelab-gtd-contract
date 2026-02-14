# homelab-gtd-contract

Shared machine-readable GTD suffix semantics for `homelab-autodoist` and `homelab-todoist-cli`.

## Scope (v0.1.0)

This package defines and tests:

- suffix parsing for sequential (`-`) / parallel (`=`) notation
- shorthand expansion by target width (project=3, section=2, task=1)
- GTD project detection parity for audit/reporting

## API

- `parse_type_suffix(name, s_suffix='-', p_suffix='=', width=3, inbox_type=None) -> str | None`
- `is_gtd_project(name, s_suffix='-', p_suffix='=') -> bool`
- `normalize_type_width(type_str, width) -> str | None`

Returned type strings use `s` and `p` only.

## Examples

- `parse_type_suffix('Work -', width=3) -> 'sss'`
- `parse_type_suffix('Roadmap =-', width=3) -> 'spp'`
- `parse_type_suffix('Sprint =', width=2) -> 'pp'`
- `is_gtd_project('Project -=') -> True`
- `is_gtd_project('Project') -> False`

## Development

```bash
uv run pytest
```
