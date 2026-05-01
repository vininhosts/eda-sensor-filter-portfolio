(librepcb_circuit
 (net "VIN")
 (net "ADC_IN")
 (net "GND")
 (component "RIN" (value "1k") (nets "VIN" "ADC_IN"))
 (component "CFILT" (value "100nF") (nets "ADC_IN" "GND"))
 (component "RLOAD" (value "1M") (nets "ADC_IN" "GND"))
)
