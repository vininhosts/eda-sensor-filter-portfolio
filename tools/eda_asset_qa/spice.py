"""Small SPICE netlist checks for RC simulation samples."""

from __future__ import annotations

import math
import re
from pathlib import Path
from typing import Any

PREFIXES = {
    "t": 1e12,
    "g": 1e9,
    "meg": 1e6,
    "k": 1e3,
    "m": 1e-3,
    "u": 1e-6,
    "n": 1e-9,
    "p": 1e-12,
    "f": 1e-15,
}


def parse_spice_number(raw_value: str) -> float:
    """Parse a SPICE-style number with common engineering suffixes."""

    value = raw_value.strip().strip("{}")
    match = re.fullmatch(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)([a-zA-Z]*)", value)
    if not match:
        raise ValueError(f"Could not parse SPICE value: {raw_value}")
    number = float(match.group(1))
    suffix = match.group(2).lower()
    if not suffix:
        return number
    if suffix in PREFIXES:
        return number * PREFIXES[suffix]
    # SPICE often ignores trailing unit names after the scale prefix, e.g. 1kOhm.
    for prefix, multiplier in sorted(PREFIXES.items(), key=lambda item: len(item[0]), reverse=True):
        if suffix.startswith(prefix):
            return number * multiplier
    raise ValueError(f"Unsupported SPICE suffix: {suffix}")


def parse_spice_values(path: str | Path) -> dict[str, float]:
    """Extract simple `.param` values from a SPICE netlist."""

    values: dict[str, float] = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped.lower().startswith(".param"):
            continue
        for name, raw_value in re.findall(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([^\s]+)", stripped):
            values[name.upper()] = parse_spice_number(raw_value)
    return values


def build_spice_report(path: str | Path) -> dict[str, Any]:
    """Return expected RC metrics and basic analysis directive coverage."""

    netlist_path = Path(path)
    text = netlist_path.read_text(encoding="utf-8")
    lowered = text.lower()
    values = parse_spice_values(netlist_path)
    rin = values.get("RIN")
    cfilt = values.get("CFILT")
    issues: list[str] = []

    if rin is None:
        issues.append("missing_rin_param")
    if cfilt is None:
        issues.append("missing_cfilt_param")

    tau = None if rin is None or cfilt is None else rin * cfilt
    cutoff = None if tau is None else 1.0 / (2.0 * math.pi * tau)

    required_directives = [".op", ".ac", ".tran", ".control"]
    missing_directives = [directive for directive in required_directives if directive not in lowered]
    if missing_directives:
        issues.append("missing_analysis_directives")

    return {
        "path": str(netlist_path),
        "parameters": values,
        "time_constant_seconds": None if tau is None else round(tau, 9),
        "cutoff_hz": None if cutoff is None else round(cutoff, 6),
        "analysis_directives": {
            "required": required_directives,
            "missing": missing_directives,
        },
        "issues": issues,
    }
