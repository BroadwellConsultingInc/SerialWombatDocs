---
title: IR Transmit mode
---

<div class="guide">
<h1 id="h.rj5urmnscpxu">IR Transmit mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">IR Transmit</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">38</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Digital I/O</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, IR Build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">TODO, Increases with transmission activity</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_i_r_tx.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_i_r_tx.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">TODO</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat IR Transmit Pin Mode allows a Serial Wombat chip to transmit infrared remote-control commands using the NEC protocol. This is useful for controlling televisions, audio equipment, and other devices that respond to NEC-compatible infrared remote controls.</p>
<p class="sw left">The pin mode uses a firmware state machine to generate the precise timing required by the NEC protocol. Once a command is queued, the Serial Wombat chip handles the complete transmission without requiring further intervention from the host.</p>
<p class="sw left">NEC commands consist of a 16-bit address and an 8-bit command value. The IR Transmit mode also supports repeat transmissions, allowing a remote-control button to be simulated as being held down.</p>
<p class="sw left">The IR Transmit pin mode generates the <strong>NEC command timing envelope, but not the 38kHz carrier signal</strong> required by typical infrared receivers. A separate carrier signal must be combined with the command output to drive an infrared LED.</p>
<p class="sw left">On the Serial Wombat 18AB, a 38kHz carrier can be generated using the Frequency Output pin mode on an enhanced digital-capability pin.</p>
<p class="sw left">On the Serial Wombat 8B, the <code>enableSW8b38KHzWP6()</code> method enables a hardware-generated 38kHz carrier on WP6. This works particularly well with the Serial Wombat REMCON PCB0041 board, which uses WP7 for the IR command output and WP6 for the carrier. The board combines these signals using an AND gate and drives a high-power infrared LED through a transistor.</p>
<p class="sw left">The Arduino <code>SerialWombatIRTx</code> class provides methods to initialize the transmitter and send commands. The <code>sendMessage()</code> method accepts an 8-bit command, an optional 16-bit address, and an optional repeat count.</p>
<p class="sw left">The class also inherits from the Arduino Stream class, allowing commands to be sent using the familiar <code>write()</code> interface.</p>
<p class="sw left">The following example initializes IR transmission on a Serial Wombat 8B and sends an NEC command every five seconds.</p>
<p class="sw left"><code>#include &lt;SerialWombat.h&gt;</code></p>
<p class="sw left"><code>SerialWombatChip sw;</code></p>
<p class="sw left"><code>SerialWombatIRTx irTx(sw);</code></p>
<p class="sw left"><code>void setup()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    Wire.begin();</code></p>
<p class="sw left"><code>    sw.begin(Wire, 0x60);</code></p>
<p class="sw left"><code>    // Initialize IR TX on WP7</code></p>
<p class="sw left"><code>    // with default NEC address 0xC7EA</code></p>
<p class="sw left"><code>    irTx.begin(7, 0xC7EA);</code></p>
<p class="sw left"><code>    // Generate 38kHz carrier on WP6</code></p>
<p class="sw left"><code>    irTx.enableSW8b38KHzWP6();</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void loop()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    delay(5000);</code></p>
<p class="sw left"><code>    // Send command 0x10</code></p>
<p class="sw left"><code>    irTx.sendMessage(0x10);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left">The example requires appropriate hardware to combine the IR command output with the carrier and drive an infrared LED.</p>
<p class="sw left">See the <code>IRTx_Ex01_SimpleCommand</code> example in the Arduino library for an example supporting both Serial Wombat 8B and 18AB chips.</p>
</div>
