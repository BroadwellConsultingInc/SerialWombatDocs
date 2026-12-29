---
title: Firmware Updates (Bootloader)
---

<div class="guide">
<h1 id="h.tw44shdfugcv">Firmware Updates (Bootloader)</h1>
<p class="sw left">The Serial Wombat 18AB chip is programmed with a bootloader program which allows loading of new firmware versions over I2C or UART.  Bootloading of the latest firmware can be done through an Arduino sketch included in the arduino examples (a relatively high memory part such as an ESP8266 is required - an Uno doesn’t have enough flash to hold the image).  </p>
<p class="sw left">Bootloading can also be done using the WombatPanel application for windows.  Hex images are available here:  <a href="https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat18A_18B/releases"><u>https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat18A_18B/releases</u></a></p>
<p class="sw left">A python/micropython script is also available.</p>
<p class="sw left">Video Tutorials are available for updating over UART:</p>
<p class="sw left"><a href="https://youtu.be/7UIp910sPS4">https://youtu.be/7UIp910sPS4</a></p>
<p class="sw left">And I2C:</p>
<p class="sw left"><a href="https://youtu.be/q7ls-lMaL80">https://youtu.be/q7ls-lMaL80</a></p>
<p class="sw left">The Serial Wombat 8B chip can be bootloader over I2C.   Different scripts / examples are available for the 18AB and 8B.</p>
</div>
