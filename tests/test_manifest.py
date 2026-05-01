from pathlib import Path

from eda_asset_qa import build_manifest_report, load_manifest


def test_manifest_report_covers_all_eda_samples():
    root = Path(__file__).parents[1]
    manifest = load_manifest(root / "data_manifest.json")

    report = build_manifest_report(manifest, project_root=root)

    assert report["sample_count"] == 4
    assert report["tools"] == ["KiCad", "LibrePCB", "Ngspice", "Qucs-S"]
    assert report["summary_issues"] == []
    assert report["spice_report"]["cutoff_hz"] == 1591.549431
