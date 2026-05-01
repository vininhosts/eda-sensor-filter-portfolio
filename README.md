# Precision Sensor Filter: EDA Portfolio Samples

A compact electronics design and simulation portfolio project covering KiCad, LibrePCB-style project organization, Ngspice, and Qucs-S. The sample circuit is a 3.3 V sensor-input RC low-pass filter for a microcontroller ADC input.

This repo is intentionally beginner-sized but practical: it includes design notes, text-based EDA assets, simulation files, expected analytical results, and Python QA tooling that checks file coverage and RC simulation math.

## What is included

- KiCad project and schematic notes in `kicad/`
- LibrePCB-oriented project skeleton in `librepcb/sensor-filter-librepcb/`
- Ngspice simulation netlist in `simulations/ngspice/`
- Qucs-S schematic sample in `simulations/qucs-s/`
- Design brief in `docs/design_brief.md`
- Asset manifest and QA tooling in `tools/`
- Generated QA report in `examples/eda_asset_qa_report.json`

## Circuit summary

- `RIN`: 1 k series input resistor
- `CFILT`: 100 nF shunt capacitor
- `RLOAD`: 1 M ADC/load model
- Time constant: 100 us
- Expected cutoff frequency: 1.59 kHz

## Run validation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
eda-asset-qa data_manifest.json --project-root . --output examples/eda_asset_qa_report.json
```

## Run simulation

If Ngspice is installed:

```bash
cd simulations/ngspice
ngspice -b precision_sensor_filter.cir
```

The netlist includes operating-point, AC, and transient directives and writes transient data to `rc_lowpass_tran.csv`.

## Tool samples

- KiCad: `.kicad_pro` project metadata and `.kicad_sch` S-expression schematic notes.
- LibrePCB: project directory layout with `.librepcb-project`, `.lpp`, project metadata, circuit, schematic, and board placeholder files.
- Ngspice: simulation-ready RC netlist with `.op`, `.ac`, `.tran`, and measurements.
- Qucs-S: schematic-style `.sch` file with the same RC filter and simulation blocks.

## Example report snippet

```json
{
  "project": "Precision Sensor Filter",
  "tools": ["KiCad", "LibrePCB", "Ngspice", "Qucs-S"],
  "summary_issues": []
}
```

## References

- KiCad schematic file format: https://dev-docs.kicad.org/en/file-formats/sexpr-schematic/index.html
- LibrePCB file format overview: https://librepcb.org/features/file-format/
- LibrePCB project specification: https://developers.librepcb.org/d5/d75/doc_project.html
- Ngspice manual: https://ngspice.sourceforge.io/docs/ngspice-manual.pdf
