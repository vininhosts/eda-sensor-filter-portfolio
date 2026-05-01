"""Validate EDA sample manifest and text-based design assets."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .spice import build_spice_report


def load_manifest(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _has_balanced_parentheses(path: Path) -> bool:
    depth = 0
    in_string = False
    escaped = False
    for char in path.read_text(encoding="utf-8"):
        if escaped:
            escaped = False
            continue
        if char == "\\" and in_string:
            escaped = True
            continue
        if char == '"':
            in_string = not in_string
            continue
        if in_string:
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0 and not in_string


def _sample_report(sample: dict[str, Any], root: Path) -> dict[str, Any]:
    required_files = [sample.get("entry_file", ""), *sample.get("core_files", [])]
    missing_files = [file_path for file_path in required_files if not (root / file_path).exists()]
    empty_files = [
        file_path
        for file_path in required_files
        if (root / file_path).exists() and (root / file_path).stat().st_size == 0 and not file_path.endswith(".lpp")
    ]
    sexpr_files = [
        file_path
        for file_path in required_files
        if file_path.endswith((".kicad_sch", ".lp")) and (root / file_path).exists()
    ]
    unbalanced_files = [file_path for file_path in sexpr_files if not _has_balanced_parentheses(root / file_path)]
    issues: list[str] = []
    if missing_files:
        issues.append("missing_files")
    if empty_files:
        issues.append("empty_files")
    if unbalanced_files:
        issues.append("unbalanced_s_expression")
    if len(sample.get("concepts", [])) < 3:
        issues.append("thin_concept_coverage")

    return {
        "tool": sample.get("tool"),
        "kind": sample.get("kind"),
        "entry_file": sample.get("entry_file"),
        "file_count": len(required_files),
        "missing_files": missing_files,
        "empty_files": empty_files,
        "unbalanced_s_expression_files": unbalanced_files,
        "concepts": sample.get("concepts", []),
        "issues": issues,
    }


def build_manifest_report(manifest: dict[str, Any], *, project_root: str | Path) -> dict[str, Any]:
    root = Path(project_root)
    samples = manifest.get("samples", [])
    sample_reports = [_sample_report(sample, root) for sample in samples]
    summary_issues = sorted({issue for sample in sample_reports for issue in sample["issues"]})

    ngspice_sample = next((sample for sample in samples if sample.get("tool") == "Ngspice"), None)
    spice_report = None
    if ngspice_sample:
        spice_report = build_spice_report(root / ngspice_sample["entry_file"])
        summary_issues.extend(f"spice_{issue}" for issue in spice_report["issues"])
        summary_issues = sorted(set(summary_issues))

    return {
        "project": manifest.get("project"),
        "domain": manifest.get("domain"),
        "sample_count": len(samples),
        "tools": [sample.get("tool") for sample in samples],
        "samples": sample_reports,
        "spice_report": spice_report,
        "summary_issues": summary_issues,
    }
