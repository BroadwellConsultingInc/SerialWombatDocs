---
title: Sleep Mode
---

<div class="guide">
<h1 id="h.a0fwshltihvq">Sleep Mode</h1>
<p class="sw left">Sleep mode is not currently implemented in the Serial Wombat 18AB firmware.</p>
<p class="sw left">The Serial Wombat 8B firmware supports sleep mode starting with firmware V2.2.3 .  A sleep command can be issued which puts the chip into a low power mode (approximately 10uA under ideal conditions).  The chip wakes up on the next high to low transition of the I2C SCL line, after which Serial Wombat chip resets (requiring reconfiguration of the pin modes).  The SW8B sleep command includes a countdown timer before going to sleep, allowing a period during which additional I2C traffic can occur before shutting down.  Ensure that no I/O pin is left as a floating input as this will greatly increase sleep current.  There is no shutdown process in the Serial Wombat firmware; when the shutdown countdown expires the chip stops.  It is therefore often a good idea to put all pins in digital input or output modes that make the most sense to minimize current prior to sleep.</p>
</div>
