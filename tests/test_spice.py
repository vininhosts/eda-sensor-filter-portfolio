from pathlib import Path

import pytest

from eda_asset_qa import build_spice_report, parse_spice_values
from eda_asset_qa.spice import parse_spice_number


def test_parse_spice_number_with_engineering_suffixes():
    assert parse_spice_number("1k") == pytest.approx(1000)
    assert parse_spice_number("100n") == pytest.approx(100e-9)
    assert parse_spice_number("1Meg") == pytest.approx(1e6)


def test_spice_report_computes_rc_cutoff():
    root = Path(__file__).parents[1]
    netlist = root / "simulations" / "ngspice" / "precision_sensor_filter.cir"

    values = parse_spice_values(netlist)
    report = build_spice_report(netlist)

    assert values["RIN"] == pytest.approx(1000)
    assert values["CFILT"] == pytest.approx(100e-9)
    assert report["time_constant_seconds"] == pytest.approx(0.0001)
    assert report["cutoff_hz"] == pytest.approx(1591.549431)
    assert report["issues"] == []
