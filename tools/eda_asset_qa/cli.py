"""CLI for EDA portfolio asset QA."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .manifest import build_manifest_report, load_manifest


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate EDA portfolio samples and simulation assets.")
    parser.add_argument("manifest", type=Path, help="Path to data_manifest.json")
    parser.add_argument("--project-root", type=Path, default=Path("."), help="Project root directory")
    parser.add_argument("--output", "-o", type=Path, help="Write report JSON to this path")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    report = build_manifest_report(load_manifest(args.manifest), project_root=args.project_root)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
