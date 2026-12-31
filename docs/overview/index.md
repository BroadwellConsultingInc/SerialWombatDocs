---
title: Overview
---

<div class="guide">
<h1 id="h.j8dy2ucgs6du">Overview</h1>
<p class="sw left">The Serial Wombat 8B, 8C  and 18AB chips are smart IO Expander and Real-Time-Control co-processors.  They are designed to add smart I/O capability to Arduino, Raspberry Pi, PCs, Circuit/MicroPython boards or other systems capable of communicating over I2C (8B or 18AB) or UART (18AB).  Each Serial Wombat 8B or 8C chip adds up to 8 I/O pins.  Each 18AB chip adds up to 18 I/O pins.  Each pin runs its own state machine 1000 times per second, allowing the chip to offload many common hardware interfacing tasks from the host.   Pins configured to drive outputs (Digital, PWM, Servo, H-Bridge, etc) can respond to pins configured as inputs (pulse width, duty cycle, analog, frequency, distance sensing,  etc) through on-chip control algorithms such as hysteresis or PID.</p>
<p class="sw left">The following video demonstrates how a Serial Wombat chip can overcome some of the architectural limitations of the Arduino platform: <a href="https://youtu.be/gTg7oG38O48"><u>https://youtu.be/gTg7oG38O48</u></a> .</p>
<p class="sw left">The major difference between the Serial Wombat 8B and 8C chips is the ability of the 8C to fit all pin modes in a single flash image simultaneously.  The Serial Wombat 8B chip’s smaller flash can only fit a subset of pin modes.  Serial Wombat 8C firmware releases consist of a single large image.  Serial Wombat 8B firmware releases consist of a number of smaller images with subsets of pin modes targeted towards different use cases.  The 8C also has a 12-bit ADC, a second hardware UART and the ability to control WS2812/NeoPixel LEDs.</p>
<p class="sw left">An additional Serial Wombat chip, the Serial Wombat 4B, is also available.  It is more compact but has fewer features.  See <a href="https://SerialWombat.com"><u>https://SerialWombat.com</u></a> for more information.  Its capabilities are compatible but often lack features of equivalent pin modes in the 8B, 8C or 18AB. </p>
<p class="sw left">The Serial Wombat  firmware is open source under MIT license  available here:</p>
<p class="sw left"><a href="https://github.com/BroadwellConsultingInc/SerialWombat"><u>https://github.com/BroadwellConsultingInc/SerialWombat</u></a></p>
<p class="sw left">“Serial Wombat” is a registered trademark of Broadwell Consulting Inc with the US Patent and Trademark Office.  Use of the trademark is discussed here:</p>
<p class="sw left"><a href="https://www.serialwombat.com/copyright-™"><u>https://www.serialwombat.com/copyright-™</u></a></p>
<p class="sw left">The Serial Wombat chips are  peripheral chips that are commanded by a host device.  It is not a device that runs downloaded user code directly.  An Arduino C++ library is available to control Serial Wombat chips from an Arduino host over I2C or UART through the Arduino Library Manager.  Libraries are also available for C# and MicroPython which abstract the functionality of  Serial Wombat chips into easy to use interfaces.  As much as technically possible, the Arduino, MicroPython and C# libraries implement the same interfaces, so example code and videos are typically applicable to all platforms.</p>
<p class="sw left">The Serial Wombat communication protocol is available for users that wish to interface to  Serial Wombat chips from other platforms.  The heavily documented Arduino library is a good source of code examples.</p>
<p class="sw left">The Serial Wombat firmware is heavily commented using Doxygen compatible commenting.  The compiled Doxygen documentation is available here:</p>
<p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombat/sw18AB/index.html"><u>https://broadwellconsultinginc.github.io/SerialWombat/sw18AB/index.html</u></a></p>
<p class="sw left">This code can be informative for users, but direct modification of the firmware is not necessary for most users.  </p>
<p class="sw left">The documentation embedded in the firmware exposes the internal workings of the Serial Wombat chip and its protocol.  This documentation is typically not needed in order to use Serial Wombat chips from Arduino, C# or MicroPython due to the availability of a wrapper library.</p>
<p class="sw left">Each Serial Wombat pin runs an individual state machine every 1mS allowing that pin to solve common embedded systems problems.  Pin modes can be mixed and matched (for example, two debounced inputs, an analog input, and a servo output).</p>
<p class="sw left">The Serial Wombat 8B and 18AB chips support the following pin modes.  Note that the Serial Wombat 18AB chip has enough storage to implement all pin modes in one firmware image.  The low-cost Serial Wombat 8B chip provides a number of images with different subsets of pin modes which can be downloaded using the Serial Wombat bootloader.</p>
<p class="sw left"><strong>SW8B / SW18AB pin modes (All pins)</strong></p>
<ul>
<li>GPIO Input or Output</li>
<li>Blink (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_blink.html"><strong>SerialWombatBlink</strong></a> class)</li>
<li>Button Debouncing ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_debounced_input.html"><strong>SerialWombatDebouncedInput</strong></a> class )</li>
<li>Pulse Timing ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_timer.html"><strong>SerialWombatPulseTimer</strong></a> or extended <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_timer__18_a_b.html"><strong>SerialWombatPulseTimer_18AB</strong></a> class )</li>
<li>Digital Input (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#adbec29f08e04205a790259240fada476"><strong>SerialWombatChip.digitalRead()</strong></a> ) with optional Weak Pull Up or Pull Down</li>
<li>Digital Output (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#a2e25c58f541b5215aafac0f599cc528f"><strong>SerialWombatChip.digitalWrite()</strong></a> ) with optional Open Drain Mode</li>
<li>Matrix Keypad (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_matrix_keypad.html"><strong>SerialWombatMatrixKeypad</strong></a> class)</li>
<li>Protected Output (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_protected_output.html"><strong>SerialWombatProtectedOutput</strong></a> class)</li>
<li>PWM (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_p_w_m.html"><strong>SerialWombatPWM</strong></a> class, or extended <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_p_w_m__18_a_b.html"><strong>SerialWombatPWM_18AB</strong></a> class)</li>
<li>Pulse on Change ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_on_change.html"><strong>SerialWombatPulseOnChange</strong></a> class)</li>
<li>Quadrature Encoder ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_quad_enc.html"><strong>SerialWombatQuadEnc</strong></a> class)</li>
<li>Servo (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo.html"><strong>SerialWombatServo</strong></a> class or extended <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo__18_a_b.html"><strong>SerialWombatServo_18AB</strong></a> class)</li>
<li>Software UART TX/RX ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_s_w_u_a_r_t.html"><strong>SerialWombatSWUART</strong></a> class)</li>
<li>TM1637 Display Driver (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_t_m1637.html"><strong>SerialWombatTM1637</strong></a> class)</li>
<li>Ultrasonic distance sensing (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_ultrasonic_distance_sensor.html"><strong>SerialWombatUltrasonicDistanceSensor</strong></a> class)</li>
<li>Watchdog (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_watchdog.html"><strong>SerialWombatWatchdog</strong></a> class)</li>
</ul>
<p class="sw left"><strong>SW8B / </strong><strong>SW18AB Analog pin modes ( SW18AB pins 0,1,2,3,4,16,17,18,19 /  All SW8B pins)</strong></p>
<ul>
<li>Analog Input (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input.html"><strong>SerialWombatAnalogInput</strong></a> class or extended <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input__18_a_b.html"><strong>SerialWombatAnalogInput_18AB</strong></a>)</li>
</ul>
<p class="sw left"><strong>SW18AB exclusive Analog pin modes ( SW18AB pins 0,1,2,3,4,16,17,18,19)</strong></p>
<ul>
<li>Capacitive Touch (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_cap_touch.html"><strong>SerialWombat18CapTouch</strong></a> class)</li>
<li>Resistance Input (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_resistance_input.html"><strong>SerialWombatResistanceInput</strong></a> class)</li>
</ul>
<p class="sw left"><strong>Digital pin modes </strong>High Frequency Servo (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_high_frequency_servo.html"><strong>SerialWombatHighFrequencyServo</strong></a> class)</p>
<ul>
<li>Hardware UART ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_u_a_r_t.html"><strong>SerialWombatUART</strong></a> class)  (SW18AB Enhanced Digital  Pins Only)</li>
<li>WS2812 Driver (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_w_s2812.html"><strong>SerialWombatWS2812</strong></a> class) (SW18AB Enhanced Digital  Pins Only)</li>
<li>PWM with enhanced frequency/resolution ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_p_w_m__18_a_b.html"><strong>SerialWombatPWM_18AB</strong></a> class) (SW18AB and SW8B)</li>
<li>Servo with enhanced resolution ( <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo__18_a_b.html"><strong>SerialWombatServo_18AB</strong></a> class) (SW18AB and SW8B)</li>
<li>IBM PS2 Keyboard input (SW18AB and SW8B)</li>
<li>VGA monitor output  (SW18AB Enhanced Digital  Pins Only)</li>
<li>High Speed Clock Output  (SW18AB Enhanced Digital  Pins Only)</li>
<li>High Speed Counter Input  (SW18AB Enhanced Digital  Pins Only)</li>
</ul>
</div>
