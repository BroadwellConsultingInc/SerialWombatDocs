---
title: IR Receive mode
---

<div class="guide">
<h1 id="h.82pxswo0tpbd">IR Receive mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">IR Rx</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">39</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Digital I/O</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, IR Build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">TODO, Increases with Reception activity</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_i_r_rx.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_i_r_rx.html</u></a> </p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/9rq4D5acLpw"><u>https://youtu.be/9rq4D5acLpw</u></a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../../assets/857330a19930d3d4a88158ff.png"></p>
<p class="sw left">The Serial Wombat IR Receive Pin Mode allows a Serial Wombat chip to receive and decode infrared remote-control commands. The pin mode supports the NEC protocol and most Samsung remote controls.</p>
<p class="sw left">The pin mode connects to the digital output of a demodulating infrared receiver module, such as a 38kHz IR receiver commonly included in Arduino kits. The receiver module handles the infrared carrier detection, while the Serial Wombat firmware decodes the timing of the received signals.</p>
<p class="sw left">The firmware automatically decodes the 16-bit device address and 8-bit command value. It also recognizes NEC repeat codes, which are transmitted when a remote-control button is held down.</p>
<p class="sw left">Several configuration options are available:</p>
<ul>
<li><strong>Repeat Handling:</strong> Repeat codes can be added to the receive queue as additional occurrences of the most recently received command or ignored.</li>
<li><strong>Address Filtering:</strong> Commands can be accepted from all remote controls or only from a specified 16-bit device address.</li>
<li><strong>Input Polarity:</strong> The receiver can be configured for active-low or active-high signals.</li>
<li><strong>Public Data Timeout:</strong> When the public data represents the most recent command, a configurable default value can be substituted after a specified period without receiving a command.</li>
</ul>
<p class="sw left">Received commands are stored in an internal queue. The Arduino <code>SerialWombatIRRx</code> class inherits from the Arduino Stream class, allowing commands to be retrieved using familiar functions such as <code>available()</code>, <code>read()</code>, and <code>peek()</code>.</p>
<p class="sw left">The pin&#x27;s 16-bit public data can be configured to represent one of three values:</p>
<div class="table-scroll"><table><tbody><tr><td><p class="sw center"><strong>Public Data Mode</strong></p></td><td><p class="sw center"><strong>Description</strong></p></td></tr><tr><td><p class="sw left">COMMAND (0)</p></td><td><p class="sw left">The last successfully received 8-bit command, with an optional timeout value.</p></td></tr><tr><td><p class="sw left">ADDRESS (1)</p></td><td><p class="sw left">The 16-bit address of the last decoded message.</p></td></tr><tr><td><p class="sw left">DATACOUNT (2)</p></td><td><p class="sw left">The number of accepted commands added to the receive queue, including enabled repeat codes.</p></td></tr></tbody></table></div>
<p class="sw left">These public data options allow the IR Receive pin mode to interact with other Serial Wombat pin modes without host intervention.</p>
<p class="sw left">For example, the Pulse on Change or Blink pin mode can monitor the received command count and pulse an LED or buzzer whenever a valid infrared command is received.</p>
<p class="sw left">Multiple IR Receive pin modes can also monitor the same receiver signal with different address filters, allowing commands from different remote controls to be processed independently.</p>
<p class="sw left">The Serial Wombat Arduino library includes examples demonstrating basic command reception, reading device addresses, address filtering, multiple remote controls, and triggering another pin mode when infrared commands are received.</p>
<p class="sw left">A tutorial video is available:</p>
<p class="sw left"><a href="https://youtu.be/9rq4D5acLpw"><u>https://youtu.be/9rq4D5acLpw</u></a></p>
<p class="sw left">The following Arduino example receives NEC-compatible remote-control commands and prints the decoded command values to the serial terminal.</p>
<p class="sw left"><code>#include &lt;SerialWombat.h&gt;</code></p>
<p class="sw left"><code>SerialWombatChip sw;</code></p>
<p class="sw left"><code>SerialWombatIRRx irRx(sw);</code></p>
<p class="sw left"><code>void setup()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    Wire.begin();</code></p>
<p class="sw left"><code>    Serial.begin(115200);</code></p>
<p class="sw left"><code>    sw.begin(Wire, 0x60);</code></p>
<p class="sw left"><code>    // Configure WP3 for IR receive.</code></p>
<p class="sw left"><code>    // Defaults: NEC/Samsung, active low,</code></p>
<p class="sw left"><code>    // repeats enabled, no address filtering.</code></p>
<p class="sw left"><code>    irRx.begin(3);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void loop()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    int command = irRx.read();</code></p>
<p class="sw left"><code>    if (command &gt;= 0)</code></p>
<p class="sw left"><code>    {</code></p>
<p class="sw left"><code>        Serial.print(&quot;IR Command: 0x&quot;);</code></p>
<p class="sw left"><code>        Serial.println(command, HEX);</code></p>
<p class="sw left"><code>    }</code></p>
<p class="sw left"><code>    delay(10);</code></p>
<p class="sw left"><code>}</code></p>
</div>
