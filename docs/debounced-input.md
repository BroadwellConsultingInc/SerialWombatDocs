# Debounced input

The Serial Wombat samples a switch every millisecond and tracks stable changes while the host does other work. On SW8B 2.2.6, use **Front Panel** for a button and encoder, or **TM1637** for a button and display. The Default image omits Debounced Input.

## Read a normally open button

Connect a switch between SW8B pin 7 and ground. With a connected SerialWombatChip object named `sw`, declare the button globally and initialize it once after communication starts.

```cpp
SerialWombatDebouncedInput button(sw);

// In setup(), debounce for 30 ms, invert the active-low signal and enable pull-up.
button.begin(7, 30, true, true);

// In loop(), read the stable state and collect transitions since the last read.
bool pressed = button.readTransitionsState(true);
uint16_t changes = button.transitions;
```

A complete press and release normally produces two transitions. A short press may have ended by the time the host reads the state. Use the transition count to detect that activity. Consume the count before the next resetting read.

Double-click and toggle support depend on the specific build. Check the [2.2.6 feature walkthrough](https://youtu.be/fjP10aMeMXI) and the [firmware settings](https://github.com/BroadwellConsultingInc/SerialWombat/blob/main/SerialWombat8B/SerialWombat8B_App/User/swFeatureEnable.h).

[Compare firmware images](firmware.md) · [Arduino API](https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_debounced_input.html)
