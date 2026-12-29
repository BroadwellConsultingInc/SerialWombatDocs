# Servo control

Serial Wombat generates the repeating control pulses for a hobby servo. The host sends a new target only when the desired position changes. On SW8B 2.2.6, the Default, IR and Ultrasonic Distance images include Servo Output.

## Set a midpoint from Arduino

Use a servo supply appropriate for the motor current and connect its ground to the Serial Wombat ground. Connect the control signal to SW8B pin 3. Keep the linkage free for the first test. Verify the pulse range against your servo specifications before attaching the load.

```cpp
SerialWombatServo arm(sw);

// In setup() after sw.begin(), for a servo rated for 1000–2000 microseconds.
arm.attach(3, 1000, 2000);
arm.write16bit(32768);
```

The configured endpoints correspond to 0 and 65535. The midpoint generates approximately 1500 microseconds in this example. Mechanical travel depends on the servo and linkage.

[Check compatible modes](modes.md) · [Servo API](https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo.html)
