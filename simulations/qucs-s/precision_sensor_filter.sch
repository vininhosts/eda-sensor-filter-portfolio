<Qucs Schematic 0.0.24>
<Properties>
  <View=-60,-40,980,640,1,0,0>
  <Grid=10,10,1>
  <DataSet=precision_sensor_filter.dat>
  <DataDisplay=precision_sensor_filter.dpl>
  <OpenDisplay=1>
  <Script=precision_sensor_filter.m>
  <RunScript=0>
</Properties>
<Symbol>
</Symbol>
<Components>
  <Vdc V1 1 80 140 18 -26 0 1 "3.3 V" 1>
  <Vac Vac1 1 80 230 18 -26 0 1 "1 V" 1 "0" 0>
  <R RIN 1 220 140 -26 15 0 0 "1 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0>
  <C CFILT 1 360 220 17 -26 0 1 "100 nF" 1 "" 0 "neutral" 0>
  <R RLOAD 1 470 220 15 -26 0 1 "1 MOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0>
  <GND * 1 360 300 0 0 0 0>
  <.AC AC1 1 610 110 0 43 0 0 "log" 1 "10 Hz" 1 "1 MHz" 1 "121" 1 "no" 0>
  <.TR TR1 1 610 210 0 63 0 0 "lin" 1 "0" 1 "2 ms" 1 "1001" 1 "Trapezoidal" 0 "2" 0 "1 ns" 0 "1e-16" 0 "150" 0 "0.001" 0 "1 pA" 0 "1 uV" 0 "26.85" 0 "1e-3" 0 "1e-6" 0 "1" 0 "CroutLU" 0 "no" 0 "yes" 0 "0" 0>
</Components>
<Wires>
  <110 140 190 140 "" 0 0 0 "">
  <250 140 360 140 "ADC_IN" 300 110 30 "">
  <360 140 360 190 "" 0 0 0 "">
  <360 250 360 300 "" 0 0 0 "">
  <470 250 470 300 "" 0 0 0 "">
  <360 300 470 300 "" 0 0 0 "">
  <80 170 80 300 "" 0 0 0 "">
  <80 300 360 300 "" 0 0 0 "">
</Wires>
<Diagrams>
  <Rect 70 500 420 180 3 #c0c0c0 1 00 1 10 1 1e+06 1 -60 20 5 1 -1 0.5 1 315 0 225 "" "" "">
    <"dB(V(ADC_IN))" #0000ff 0 3 0 0 0>
  </Rect>
</Diagrams>
<Paintings>
  <Text 70 40 12 #000000 0 "Precision Sensor Filter - Qucs-S schematic sample">
  <Text 70 65 10 #000000 0 "RC low-pass: RIN=1k, CFILT=100nF, expected cutoff about 1.59 kHz">
</Paintings>
