---
title: SW18AB Circuit Construction
---

<div class="guide">
<h1 id="h.ibjzh8oavoqm">SW18AB Circuit Construction</h1>
<p class="sw left">Before starting, consider subscribing to the Serial Wombat YouTube Channel:</p>
<p class="sw left"><a href="https://www.youtube.com/@SerialWombat"><u>https://www.youtube.com/@SerialWombat</u></a></p>
<p class="sw left">and Instagram:</p>
<p class="sw left"><a href="https://www.instagram.com/serialwombat/"><u>https://www.instagram.com/serialwombat/</u></a></p>
<p class="sw left">When bugs are discovered or fixed or new firmware or library updates are made available a post will be made on these platforms.</p>
<p class="sw center"><img loading="lazy" width="363" alt="" src="../assets/8b1e3ea7708983aac43d33df.png"></p>
<p class="sw left">The Serial Wombat 18AB chip requires power and ground to be attached to the pins as shown in the figure above.  Additionally, 100nF ceramic decoupling capacitors must be connected between each Vcc line and ground.   A 10uF capacitor must be connected between VCAP and ground, and a 10k resistor must be connected between the reset pin and Vcc.  Appropriate capacitors and resistors are included with the Serial Wombat 18AB kits created by Broadwell Consulting Inc. sold on Amazon.  All resistors and capacitors shown must be installed and all connections to Vcc and Ground must be connected or the microcontroller may function erratically</p>
<p class="sw left">An optional connection to the ADDR pin can be used to change the address or interface to the Serial Wombat chip as described prior in this document.</p>
<p class="sw left">Serial Wombat 18AB kits created by Broadwell Consulting Inc. include user-applyable  labels which indicate pin functions and provide a mini-schematic of the minimal resistor and capacitor connections.  The labels are provided in a multiple-label strip.  Using a rotary cutter or precision hobby knife to cut them apart is recommended, as scissors may not provide the precision needed to position the cuts perfectly.</p>
<p class="sw center"><img loading="lazy" width="313" alt="" src="../assets/e6cdd682ee2778a92450cdf4.jpg"></p>
<p class="sw left">I2C lines should be pulled up with appropriate resistors.  Appropriate values vary with application and clock speed.  2200 ohm pull up resistors are suggested as a starting point.  Reliance on internal Arduino or other micros’ pull ups instead of discrete resistors may cause communication errors.  </p>
<p class="sw left">Multiple Serial Wombat Chips can be used in the same circuit as long as they (and all other I2C devices) have unique addresses.  The Serial Wombat 2-chip kit sold on Amazon includes a total of three 10k resistors so that one may be used to set the address pin if using both chips in the same circuit is desired.</p>
<p class="sw left">The Serial Wombat 18AB chip requires a stable power supply to function properly.  It is suggested that loads which may cause supply instability (such as relays, servos, motors, or other loads with large inductive or capacitive values) be powered from a separate power supply from that used for the Serial Wombat 18AB chip, as power fluctuations caused by these loads may trip the Serial Wombat 18AB chip’s internal low-voltage reset circuit.</p>
</div>
