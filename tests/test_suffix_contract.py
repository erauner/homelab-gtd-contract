from __future__ import annotations

from pathlib import Path

import yaml

from homelab_gtd_contract import is_gtd_project, normalize_type_width, parse_type_suffix


_FIXTURE_PATH = Path(__file__).parent / "fixtures" / "suffix_contract.yaml"


def _load_fixture() -> dict:
    return yaml.safe_load(_FIXTURE_PATH.read_text(encoding="utf-8"))


def test_parse_type_suffix_contract() -> None:
    fixture = _load_fixture()

    for case in fixture["parse_cases"]:
        assert (
            parse_type_suffix(
                case["name"],
                width=case["width"],
                inbox_type=case.get("inbox_type"),
            )
            == case["expected"]
        )


def test_project_detection_contract() -> None:
    fixture = _load_fixture()

    for case in fixture["project_detection_cases"]:
        assert is_gtd_project(case["name"]) is case["expected"]


def test_normalize_type_width_contract() -> None:
    fixture = _load_fixture()

    for case in fixture["normalize_cases"]:
        assert normalize_type_width(case["type_str"], case["width"]) == case["expected"]
