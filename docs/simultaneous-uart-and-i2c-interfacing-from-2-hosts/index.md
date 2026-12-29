---
title: Simultaneous UART and I2C interfacing from 2 Hosts
---

<div class="guide">
<h1 id="h.d98r6sclggof">Simultaneous UART and I2C interfacing from 2 Hosts</h1>
<p class="sw left">The Serial Wombat 18AB chip can be controlled via UART or I2C.  When controlling the Serial Wombat chip over I2C it is possible to enable the UART interface on pins 7 and 9 to process commands over both UART and I2C.  A command sent to one interface will be responded to on that interface.   Commands can be sent to both interfaces simultaneously, and the correct response will be sent to each.</p>
<p class="sw left">This functionality allows easy monitoring and modification of the Serial Wombat operation from a PC using the Serial Wombat Panel application over UART while the chip is interacting with an Arduino or Micropython embedded host over I2C.  </p>
<p class="sw left">In order to enable this functionality the host communicating with the Serial Wombat chip over I2C calls the <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#ac442ab7bdf05e52f04b4c9f21c0c997b"><u>enable2ndCommandInterface </u></a>method of the SerialWombatChip class</p>
</div>
