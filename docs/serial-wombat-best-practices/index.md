---
title: Serial Wombat Best Practices
---

<div class="guide">
<h1 id="h.apep133kziv8">Serial Wombat Best Practices</h1>
<h2 id="h.6dew6zbtfiih">System Architecture Best Practices</h2>
<ul>
<li>Think of Serial Wombat chips and their attached hardware as subsystems, not simple extensions of the host.  For instance, a single Serial Wombat 18AB chip might be in control of all of the physical user interface items for a project, such as a matrix keypad, buttons, rotary encoders, and a series of NeoPixel LED status indicators.  In this case the entire front panel could potentially be connected to the host using only Power, Ground, SCL and SDA.</li>
<li>Avoid high speed polling over I2C.  A Serial Wombat Chip isn’t a typical I2C expander.  It is an embedded coprocessor designed to solve common interfacing tasks.  In most cases it is possible to offload tasks that require constant polling of other devices to the Serial Wombat Firmware.  If you’re polling because you have a use case that isn’t supported by a Serial Wombat Pin Mode, email Jon.   Pin modes are often created based on user needs.  The SPI pin mode, for example, was created based on user request.</li>
<li>When using multiple Serial Wombat chips, or when using a board that includes multiple chips such as the 8B Xiao board, The Serial Wombat Yellow board, or the Crazy 8 board, consider pins that might interact with each other (such as H Bridge control pins and endstop sensors, or a motor PWM and a speed feedback hall sensor) and assign those pins to the same Serial Wombat Chip so they can interact with each other.</li>
<li>Examples of pin to pin interaction:
<ul>
<li>Don’t take a lot of analog values and average them.  Use the Scaled Input pin mode functionality to sample and average on chip, then only get the average over I2C</li>
<li>Don’t poll pins to determine transitions of a rotary encoder.   Use the Quadrature Encoder pin mode instead</li>
<li>Don’t send multiple servo positon commands to control the speed at which the servo moves.  Use the Scaled Output functionality to set a rate of change, then command your desired end position.</li>
<li>Don’t run a PID loop on your host based on inputs and outputs attached to the Serial Wombat chip.  Use the on-chip PID controller instead.</li>
<li>Don’t find the endstop of a motor drive system based on polling of the endstop sensor.  Use the endstop functionality of the Scaled Output mode instead to stop the motor at the endstop</li>
<li>Don’t blink an LED or chirp a buzzer on the host based on inputs from a keypad, button or rotary encoder.  Use the Blink or Pulse On Change pin modes to offload this to the Serial Wombat Chip to increase responsivity and reduce host load</li>
<li>Don’t bit-bang SPI output.  Use the SPI pin mode instead</li>
</ul></li>
<li>The Serial Wombat 8B, 8C and 18AB chips have the ability to replay stored configuration commands at powerup.  This can be configured easily using the Serial Wombat Panel application.  Use this functionality to ensure your Serial Wombat chip’s outputs are in a known safe state at powerup.  This is useful for platforms that take a long time to boot such as a Raspberry Pi, or for cases where a power or other glitch can cause an  unexpected reset.</li>
<li>Serial Wombat chips use an internal oscillator that can vary from chip to chip.  For applications where increased absolute timing accuracy is desirable use the Oscillator Tuning function to tune the internal oscillator based on the host’s more accurate crystal based timing.</li>
<li>The Serial Wombat Scaled Output block timeout function can drive an output to a specified value if a watchdog timer expires without being reset by the host.  This can be useful for driving outputs to safe states if the host or I2C bus becomes unresponsive.</li>
<li>Include a way to monitor in real time for incorrect Serial Wombat Chip configuration.  Methods for doing this include:
<ul>
<li>Inclusion of a method to access the I2C bus with a logic analyzer.  The Serial Wombat Protocol Analyzer will annotate error packets and their error codes</li>
<li>Use of the <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#ac9657776e3da2c820ea90adc80eb025d"><u>SerialWombatChip.registerErrorHandler</u></a> method to register an error handler.  A default handler is available that outputs error messages to Serial , but other handlers are available as well.  </li>
<li>Use of the <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_blink.html"><u>blink </u></a>or <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_on_change.html"><u>pulseOnChange</u></a> pin modes to make a Serial Wombat Pin change when a protocol error occurs by linking it to the SW_DATA_SOURCE_ERRORS  enumeration public data source.</li>
</ul></li>
</ul>
<h2 id="h.76kh8g2ekdmo">Programming Best Practices</h2>
<ul>
<li>Only access the Serial Wombat Library from a single priority level.  The library is not reentrant.  For example, don’t access the Serial Wombat chip from your application’s main loop, but also access it from an interrupt.  If you’re using a multi-core system or with a real-time operating system only access it from a single thread on a single core</li>
<li>Take advantage of the object oriented nature of the Serial Wombat Library.  While it is possible to access some pin aspects from the SerialWombatChip class (such as mySerialWombatChip0x60.readPublicData(ROTARY_ENCODER_PIN_NUMBER) , use the pin’s method when possible (such as myVolumeRotaryEncoder.readPublicData() ).   This makes it easier to rearchitect your code to move different parts of your project between Serial Wombat chips with minimal effort.</li>
<li>Reading and setting a Serial Wombat Pin’s public data can be done in a single operation because <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pin.html"><u>SerialWombatPin</u></a>.writePublicData() returns the value of the pin’s public data prior to writing.  This happens at the Serial Wombat Firmware level inside of a single protocol transaction, so it’s possible to read then reset a value without the possibility of missing data.   This is important if you’re monitoring net change for pin modes like Quadrature encoder where you might set the pin’s public data to 32768 then read it back later to determine net positive or negative change:<br></li>
</ul>
<p class="sw left"><code>int32_t readEncoderChange()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    uint16_t readEncoderValue = mySerialWombatEncoder.writePublicData(32768);</code></p>
<p class="sw left"><code>    return ( ((int32_t)readEncoderValue) - 32768);</code></p>
<p class="sw left"><code>}</code></p>
<h2 id="h.gajsvobowvc4">Hardware Best Practices</h2>
<ul>
<li>Always use I2C Pull up resistors, either discrete or enabled through solder jumpers on some Serial Wombat boards.  The internal pull ups provided by some boards are not adequate</li>
<li>Separate load power supplies from logic power supplies if your system is unstable.  For example, running your Arduino, your Serial Wombat chip and your servos from the same set of batteries may cause an unstable power supply when the servo moves quickly or with effort.</li>
<li>Provide a convenient place to monitor I2C bus using a logic analyzer and the Serial Wombat Protocol analyzer.   This is very helpful in debugging problems.</li>
</ul>
</div>
