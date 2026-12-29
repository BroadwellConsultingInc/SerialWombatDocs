# Serial Wombat user documentation

Serial Wombat® chips add programmable I/O to a host over I2C or UART. Configure a pin once and the chip can keep counting encoder steps, measuring voltage or generating servo pulses between host commands.

<div class="grid cards" markdown>

-   **Connect your first board**

    Read an SW8B potentiometer from an Arduino and check the result in the Serial Monitor.

    [Start with Arduino →](arduino.md)

-   **Find a firmware image**

    Check which SW8B builds combine the features you need on one chip.

    [Compare all eight images →](firmware.md)

-   **Choose a chip**

    Compare the SW4B, SW8B, SW8C and SW18AB by interface, pin count and restrictions.

    [Compare models →](chips.md)

-   **Look up a pin mode**

    Find the Arduino class and firmware support for a specific job.

    [Browse pin modes →](modes.md)

</div>

## Common questions

- [Can I read a pushbutton without polling every millisecond?](debounced-input.md)
- [How do I set a servo position over I2C?](servo.md)
- [Why does my ADC return values up to 65535?](analog-input.md)
- [Can one pin control another without a host loop?](public-data.md)
- [Why does my sketch compile but the pin do nothing?](troubleshooting.md)

[Full user guides, libraries and videos](resources.md)
