# Analog input

Serial Wombat normalizes analog readings to **0–65535**. The chip's ADC resolution determines the number of distinct levels. A 16-bit result does not imply a 16-bit ADC.

For a raw, supply-referenced measurement, estimate the input in millivolts using the measured supply. The 32-bit multiplication prevents overflow on 16-bit Arduino targets.

```cpp
uint16_t counts = sw.readPublicData(0);
uint16_t supply = sw.readSupplyVoltage_mV();
uint32_t millivolts = (uint32_t(counts) * supply + 32767UL) / 65535UL;
```

For example, 32768 counts at 3300 mV corresponds to about 1650 mV. If you selected a transformed output, check what the pin publishes before converting it.

[Complete Arduino example](arduino.md) · [Firmware support](modes.md) · [Arduino API](https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input.html)
