# Compare Serial Wombat chips

Choose a chip by the number of pins, host connection and combination of [pin modes](modes.md) your project needs. A Serial Wombat pin number refers to the coprocessor, not a host GPIO or physical package lead.

| Chip | Host | Available I/O | Address and pin selection |
|---|---|---|---|
| SW4B | I2C | 4 | Preprogrammed address in 0x6C–0x6F. Pin 0 is input only. Pins 1–3 can drive outputs. |
| SW8B | I2C | 8 | Pins 0–7. PCB0029 defaults to 0x60, with jumpers for 0x60–0x6F. |
| SW8C | I2C | 8 | Pins 0–7. Check the board address and supplied application. |
| SW18AB | I2C or UART | 18 | ADDR selects the interface. Default I2C address is 0x6B. |

## Which chip should I choose?

For an eight-pin project, first check whether a single [SW8B image](firmware.md) includes every function you need. The SW8C application source enables more modes together. Confirm the build installed on your board. For larger combinations, check the SW18AB Standard image.

## Why does the SW18AB have pin numbers up to 19?

Two of the 20 numbered pins handle communication. Reserve pins 3 and 4 for I2C or 7 and 9 for UART. Analog inputs use pins 0–4 and 16–19, excluding communication pins. That leaves seven analog inputs in I2C mode and nine in UART mode.

Check the [hardware guide](resources.md) for supply voltage, pull-ups and board-specific connections before wiring.
