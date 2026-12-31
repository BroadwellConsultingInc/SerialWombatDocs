---
title: Serial Wombat Panel Application
---

<div class="guide">
<h1 id="h.n8nf82lwd13l">Serial Wombat Panel Application</h1>
<p class="sw left">The <a href="https://github.com/BroadwellConsultingInc/SerialWombatCsharpLib"><u>Serial Wombat C# library</u></a> includes a sample application called Serial Wombat Panel Application.  This application uses .Net Windows Forms for its GUI and therefore is only compatible with Windows. </p>
<p class="sw left">The Serial Wombat Panel Application provides an easy way to experiment with Serial Wombat 18AB features.  The Serial Wombat Panel application is designed to interface to a Serial Wombat Chip over UART.   It is also possible to interface to a Serial Wombat Chip over I2C if a UART to I2C bridge program is used on an Arduino or Micropython board.  Many Arduino boards can be used as a USB to UART converter if a blank sketch is loaded into the Arduino board.  See the video here for details ( <a href="https://youtu.be/jWoeuAKRCKI"><u>https://youtu.be/jWoeuAKRCKI</u></a> )</p>
<p class="sw left">A Raspberry Pi Pico makes a great USB to I2C converter for use with Serial Wombat Panel:</p>
<p class="sw left"><a href="https://youtu.be/8Q3kCeHXBUE"><u>https://youtu.be/8Q3kCeHXBUE</u></a></p>
<p class="sw left">The Serial Wombat Panel Application can be used to help debug Serial Wombat applications running over I2C by simultaneously connecting to the UART.  See <a href="../simultaneous-uart-and-i2c-interfacing-from-2-hosts/"><u>Simultaneous UART and I2C interfacing from 2 Hosts</u></a> .</p>
<p class="sw left">Launch the application either through Visual Studio or by double clicking the .exe file in the </p>
<p class="sw left">SerialWombatCsharpLib\WombatPanelWindowsForms\bin\Debug\net6.0-windows\WombatPanelWindowsForms.exe</p>
<p class="sw left">Location.</p>
<p class="sw left">Use the Port…Open Serial menu item to connect to the Serial Wombat chip.</p>
<p class="sw left"><img loading="lazy" width="398" alt="" src="../assets/fbaab1b98b8ffb0be2116459.png"></p>
<p class="sw left">A successful connection will result in a reading of the Serial Wombat chip’s firmware version and other information.</p>
<p class="sw left">Pins can be configured by right clicking them and selecting the desired pin mode:</p>
<p class="sw left"><img loading="lazy" width="624" alt="" src="../assets/81624986c00fcc15805a8fca.png"></p>
<p class="sw left"><img loading="lazy" width="624" alt="" src="../assets/abf3858c29bbc8181838318a.png"></p>
<p class="sw left">The public data of a pin or public data source can be monitored by right clicking a pin and selecting Monitor Public Data.  Clicking the Autosample box will cause continuous requests to be sent for that piece of data.</p>
<p class="sw left"><img loading="lazy" width="466" alt="" src="../assets/4de99f8e154fe2ca3874c046.png"></p>
<p class="sw left">An introduction to the Serial Wombat Panel Application is available in this video:</p>
<p class="sw left"><a href="https://youtu.be/RgrjuJcJMmM"><u>https://youtu.be/RgrjuJcJMmM</u></a></p>
<p class="sw left"><a href="https://youtu.be/RgrjuJcJMmM"><img loading="lazy" width="480" alt="" src="../assets/899a553f1298c08213a2659a.png"></a></p>
</div>
