# Troubleshooting Serial Wombat

## No I2C response

Check power, common ground, SDA and SCL, pull-ups and the selected 7-bit address. Run an I2C scanner on the same bus. If the address is missing, resolve the wiring or address issue before debugging the pin mode. See the [address table](chips.md).

## The version query works but the pin does nothing

1. Check `sw.inBoot` after `sw.queryVersion()`. The bootloader can respond without running the application.
2. Match your installed image to the [compatibility table](modes.md). For example, SW8B Default and Front Panel can both report version 2.2.6, but only Front Panel of those two supports Debounced Input.
3. Verify that the pin supports the function and is free. SW18AB pins 3 and 4 are reserved when using I2C.
4. Check the configuration return value and enable the error handler shown in the [Arduino sketch](arduino.md).

## Stored commands appear to be missing

Power-cycle with the host sketch stopped and observe the outputs. A normal host initialization can reset the chip and reconfigure pins. The Arduino library's SW18AB startup detection method in version 2.2.60 returns false unconditionally. Test actual startup behavior before rewriting flash.
