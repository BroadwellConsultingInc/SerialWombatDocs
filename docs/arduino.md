# Read an SW8B analog input with Arduino

Use a PCB0029 board with the **Default** SW8B firmware, a potentiometer and the Arduino IDE. This sketch reads pin 0 ten times per second and prints its 16-bit value.

## Connect the board

With power off, connect the following signals. Use a supply and I2C pull-ups compatible with both boards. Check the [user guide](resources.md) if the host and board use different logic voltages.

| PCB0029 | Connect to |
|---|---|
| GND | Host ground and one outside potentiometer terminal |
| VDD | Board supply and the other outside terminal |
| SDA and SCL | Corresponding host I2C signals |
| Pin 0 | Potentiometer wiper |

## Upload the sketch

Install **SerialWombat** in Arduino Library Manager. If the address jumpers have been changed, replace `0x60` with the selected 7-bit address.

```cpp
#include <Wire.h>
#include <SerialWombat.h>

SerialWombatChip sw;
SerialWombatAnalogInput knob(sw);
bool ready = false;

void setup()
{
    Serial.begin(115200);
    Wire.begin();
    if (sw.begin(Wire, 0x60) < 0 || !sw.queryVersion() || sw.inBoot)
    {
        Serial.println("Check power, wiring, I2C address and application firmware.");
        return;
    }
    if (!sw.isPinModeSupported(PIN_MODE_ANALOGINPUT))
    {
        Serial.println("Select an SW8B image with Analog Input.");
        return;
    }
    sw.registerErrorHandler(SerialWombatSerialErrorHandlerBrief);
    ready = knob.begin(0) >= 0;
}

void loop()
{
    if (ready)
    {
        Serial.println(sw.readPublicData(0));
    }
    delay(100);
}

```

## Check the result

Open Serial Monitor at 115200 baud. Turn the knob slowly from end to end. Expect approximately 0 at ground, 32768 at half supply and 65535 at the supply rail. Swap the outer terminals with power off to reverse the direction.

[Understand the scale](analog-input.md) · [Diagnose a missing reading](troubleshooting.md)
