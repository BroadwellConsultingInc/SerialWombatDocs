---
title: SW8B Board Variants
---

<div class="guide">
<h1 id="h.wxxlqytdoez2">SW8B Board Variants</h1>
<p class="sw left">Each Serial Wombat 8B Board variant has a PCB number on it which identifies the model.  The firmware and pin capabilities for each board are the same.  The location of the pins on the PCB and additional chips to add functionality may vary from board to board.</p>
<p class="sw left">SW8B boards come in different shapes and sizes with different target use cases.  Many Serial Wombat boards also include additional interfacing hardware, such as H Bridge chips, transistors, or other application specific circuitry.</p>
<h2 id="h.ljcetma2vjoc">PCB0029 (P29)</h2>
<p class="sw left">TODO: Add pin diagram</p>
<p class="sw left">This board is a general purpose board.  It has two rows of 8 pins 300 mils apart (the center spacing distance of a standard breadboard).  4 solder jumpers on the bottom of the board allow specification of I2C address between 0x60 and 0x6F .  A pair of solder jumpers enable 2200 ohm pull up resistors on SDA and SCL.  Only one set of pull up resistors should be enabled per I2C bus.  </p>
<p class="sw left">The board has two sets each of GND/Vcc/SCL/SDA to support daisy chaining.</p>
<p class="sw left">WP0 is also the CH32V003 debug / programming interface.  Noise on this line before a pin mode is assigned to WP0 can disrupt operation, so a 100k pull down resistor is present on this pin.  This won’t matter in most cases, but could be relevant when making ADC measurements with this pin from relatively high impedance sources or when sleep power consumption is a concern.</p>
<p class="sw left">TODO add overview of all Serial Wombat 8B boards</p>
</div>
