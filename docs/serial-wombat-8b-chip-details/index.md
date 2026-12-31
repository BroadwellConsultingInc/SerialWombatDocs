---
title: Serial Wombat 8B Chip Details
---

<div class="guide">
<h1 id="h.dxdguwwkb6yv">Serial Wombat 8B Chip Details</h1>
<p class="sw left">The Serial Wombat 8B chip is custom firmware running on the low cost CH32V003 microcontroller.  The capabilities of this microcontroller determine the capabilities and limitations of the Serial Wombat project.  TODO: Add diagram</p>
<p class="sw left">Because all CH32V003 packages are surface-mount all Serial Wombat products based on that micro are complete PCBs.  Shown above is the pinout of the most common Serial Wombat 8B board.  All 8 pins are capable of Analog input functions in addition to digital functions. The chip can function on input voltage from 3V to 5.5V .  Pin input voltages should not exceed the chip’s source voltage.</p>
<p class="sw left">Jumpers on SW8B boards set the I2C address.  The default address is 0x60 but can range from 0x60 to 0x6F depending on which jumpers are closed.  Most Serial Wombat 8B boards use solder jumpers to select the I2C address, although some higher cost boards use pin jumpers.  Some boards with multiple chips such as the SW8B Xiao board have some bits of the address fixed.</p>
<p class="sw left">The I2C bus can run at any voltage between 3.0v and the Serial Wombat chip supply voltage.  External pull-up resistors are required.  2200 ohm resistors are suggested.  I2C clock frequencies up to 100kHz are supported.  The Serial Wombat 8B firmware utilizes I2C clock stretching as defined in the I2C specification.  Host systems controlling the Serial Wombat chip must support clock stretching (note that the Raspberry Pi built in I2C does not support clock stretching in versions prior to RPi5.  The Raspberry Pi Pico Microcontroller does support clock stretching).  </p>
<p class="sw left">The Serial Wombat 8B chip is open-source firmware running on a CH32V003.  See the datasheet of that part for additional electrical specifications.</p>
<p class="sw left">The Serial Wombat 8B chip utilizes an internal phase-locked-loop RC oscillator to generate its internal clock.  The nominal value of this clock is 48MHz, but may vary based on manufacturing variation (variation may increase with temperature change).  Since all timing done on the chip is based on this clock, absolute timing values such as PWM frequency, servo pulse, pulse measurement, UART bits, etc may vary slightly.  This can be improved by tuning the oscillator.  See the <a href="../oscillator-tuning/"><u>Oscillator Tuning</u></a> section for more detail.</p>
</div>
