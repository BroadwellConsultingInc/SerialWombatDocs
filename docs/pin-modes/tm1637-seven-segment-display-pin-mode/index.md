---
title: TM1637 Seven Segment Display Pin Mode
---

<div class="guide">
<h1 id="h.lm68332eg71k">TM1637 Seven Segment Display Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">TM1637</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">11</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">5% (varies by configuration)</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, TM1637 Build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_t_m1637.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_t_m1637.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/AwW12n6o_T0"><u>https://youtu.be/AwW12n6o_T0</u></a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No </p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A </p></td></tr></tbody></table></div>
<p class="sw left">The TM1637 Pin Mode  connects a  TM1637 Seven-Segment Display to two Serial Wombat pins.</p>
<p class="sw left">The pin mode is State Machine driven in firmware for a TM1637 Seven Segment LED Display.</p>
<p class="sw left">The Serial Wombat TM1637 driver can be configured in a number of ways:</p>
<ul>
<li>The Display shows the current value in Hex or decimal of a Pin&#x27;s public data (including values written to the pin used to control the display)</li>
<li>The Display shows an array of characters (as best they can be shown on a seven segment display) commanded by the host</li>
<li>The Display shows raw 7-segment bitmaps commanded by the host</li>
<li>The Display shows an animation downloaded to the Serial Wombat chip by the host.</li>
</ul>
<p class="sw left">See the available examples in the Arduino Library for usage.</p>
<p class="sw left">Note:  Different TM1637 displays behave differently based on how the manufacturer routed the LED matrix pins to the TM1637 outputs on the PCB.  This can cause digits to be displayed in the wrong order, or cause decimal points or clock colons to malfunction.  This is a display issue, not an issue with this library or the Serial Wombat firmware.  Display order issues can be corrected with the orderDigits() command in the Arduino / Python / C# libraries.</p>
<p class="sw left">A tutorial is available here:</p>
<p class="sw left"><a href="https://youtu.be/AwW12n6o_T0"><img loading="lazy" width="480" alt="" src="../../assets/8066c82dfbd8d26da511bcfe.png"></a></p>
<p class="sw left">https://youtu.be/AwW12n6o_T0</p>
</div>
