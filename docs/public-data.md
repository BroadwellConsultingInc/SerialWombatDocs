# Public data and pin-to-pin control

Each Serial Wombat pin has a 16-bit public data value that the host or another pin can use. The pin mode determines the units.

| Pin mode | Meaning |
|---|---|
| Analog input | Normally 0–65535 from ground to supply |
| PWM | 0–65535 for 0–100% duty cycle |
| Servo | 0–65535 across the configured pulse range |
| Pulse timer | A measured interval, often in microseconds |

## Can a knob control an LED without a host loop?

Yes. On a build with Analog Input, PWM and Scaled Output, such as SW8B Default 2.2.6, configure a potentiometer as an analog input. Configure another pin as PWM and select the analog pin as its scaled output source. Leave the full input and output ranges selected. Half supply should produce about 50% duty cycle.

**Processed Input** can smooth measurements before publication. **Scaled Output** can invert or remap the value before driving the output. For a pulse measured in microseconds, map the expected interval to the output range first.

The chip continues updating after the host stops polling. To restore the configuration after a power cycle, see Self Configuration in the [user guide](resources.md).
