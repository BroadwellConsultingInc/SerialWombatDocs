---
title: Sleep Mode
---

<div class="guide">
<h1 id="h.a0fwshltihvq">Sleep Mode</h1>
<p class="sw left">Sleep mode is not currently implemented in the Serial Wombat 18AB firmware.</p>
<p class="sw left">The Serial Wombat 8B firmware supports sleep mode starting with firmware V2.2.3 .  A sleep command can be issued which puts the chip into a low power mode (approximately 10uA under ideal conditions).  The chip wakes up on the next high to low transition of the I2C SCL line, after which Serial Wombat chip resets (requiring reconfiguration of the pin modes).  The SW8B sleep command includes a countdown timer before going to sleep, allowing a period during which additional I2C traffic can occur before shutting down.  Ensure that no I/O pin is left as a floating input as this will greatly increase sleep current.  There is no shutdown process in the Serial Wombat firmware; when the shutdown countdown expires the chip stops.  It is therefore often a good idea to put all pins in digital input or output modes that make the most sense to minimize current prior to sleep.</p>
<p class="sw left">The Serial Wombat 4B chip is typically running firmware at 32MHz internally, leading to a constant consumption of a few mA of current.  The Serial Wombat 4B chip can be configured to enter Sleep mode in which execution of the executive stops, and the Serial Wombat 4B chip waits for an I2C command to wake and resume operation.   In Sleep mode the current is typically in the low microamps range, dependent on the configuration of the chip when Sleep was commanded.   Note that the chip stops execution of all functions, including protected output and PWM generation, when Sleep is commanded.   The state of PWM and UART outputs (high or low) is not specified at this point.  Any outputs should be put in a known state by the host prior to entering Sleep mode.</p>
<p class="sw left">A video on using Sleep Mode is available here:</p>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../assets/c950b13a889e3a036bc38486.png"></p>
<p class="sw left"><a href="https://youtu.be/jVkQ1YoqcpI">https://youtu.be/jVkQ1YoqcpI</a></p>
</div>
