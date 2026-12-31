---
title: Serial Wombat 8B PCB0029
---

<div class="guide">
<h1 id="h.51qomb3s6nld">Serial Wombat 8B PCB0029</h1>
<p class="sw left">TODO: Add pin diagram</p>
<p class="sw left">This board is a general purpose board.  It has two rows of 8 pins 300 mils apart (the center spacing distance of a standard breadboard).  4 solder jumpers on the bottom of the board allow specification of I2C address between 0x60 and 0x6F .  A pair of solder jumpers enable 2200 ohm pull up resistors on SDA and SCL.  Only one set of pull up resistors should be enabled per I2C bus.  </p>
<p class="sw left">A video is available that shows how to use this board:  </p>
<p class="sw left"><a href="https://youtu.be/M_dcgEdSnF8"><u>https://youtu.be/M_dcgEdSnF8</u></a></p>
<p class="sw left">The board has two sets each of GND/Vcc/SCL/SDA to support daisy chaining.</p>
<p class="sw left">WP0 is also the CH32V003 debug / programming interface.  Noise on this line before a pin mode is assigned to WP0 can disrupt operation, so a 100k pull down resistor is present on this pin.  This won’t matter in most cases, but could be relevant when making ADC measurements with this pin from relatively high impedance sources or when sleep power consumption is a concern.</p>
</div>
