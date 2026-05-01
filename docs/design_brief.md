# Precision Sensor Filter Design Brief

This portfolio sample models a small analog front-end block for a 3.3 V microcontroller ADC input.

## Circuit

- `VIN`: 0 to 3.3 V sensor input.
- `RIN`: 1 k series resistor for input current limiting.
- `CFILT`: 100 nF capacitor to ground for a first-order low-pass filter.
- `RBIAS_TOP` and `RBIAS_BOTTOM`: 100 k / 100 k divider used as a mid-supply reference node in related simulations.
- `DCLAMP_HI` and `DCLAMP_LO`: clamp diode placeholders documented in the KiCad schematic notes.

## Expected behavior

For the simple RC low-pass path:

- Time constant: 100 us.
- Approximate -3 dB cutoff: 1.59 kHz.
- Step response should settle near the input value.

## Review goals

- Keep the design files text-based and easy to diff.
- Provide a simulation-ready Ngspice netlist.
- Provide a Qucs-S schematic counterpart for GUI-based simulation review.
- Provide KiCad and LibrePCB-oriented project assets for EDA file organization review.
