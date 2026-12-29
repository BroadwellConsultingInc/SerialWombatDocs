---
title: CharliePlex mode
---

<div class="guide">
<h1 id="h.96awd030imcj">CharliePlex mode</h1>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../../assets/87d83d5b9f6069e2a0b4a123.png"></p>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Charlie Plex</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">43</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">2 to 8 Digital Pins</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Custom build Required</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Minimal, varies with number of LEDs</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_charlieplex.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_charlieplex.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">https://youtu.be/txgIDSngdUc</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Charlieplex Pin Mode allows a small number of I/O pins to control a much larger number of LEDs without an external LED driver chip. Charlieplexing uses the ability of microcontroller pins to be driven high, driven low, or placed in high-impedance input mode. LEDs are connected between pairs of pins in different directions, allowing each LED to be controlled independently.</p>
<p class="sw left">The maximum number of LEDs is N × (N − 1), where N is the number of I/O pins used. Three pins can control 6 LEDs, four pins can control 12 LEDs, and eight pins can control up to 56 LEDs.</p>
<p class="sw left">The Serial Wombat firmware scans the enabled LEDs, illuminating one LED during each approximately 1mS processing frame. This scanning occurs autonomously without requiring the host to continuously update the pins. Because only one LED is illuminated at a time, brightness and refresh rate decrease as more LEDs are enabled. Visible flicker may occur when more than approximately 20 LEDs are illuminated simultaneously.</p>
<p class="sw left">The pin mode supports four display modes:</p>
<ul>
<li><strong>Bitmap Mode (0):</strong> A 56-bit bitmap specifies which LEDs are illuminated. Individual LEDs can also be set or cleared without rewriting the entire bitmap.</li>
<li><strong>Public Data Bitmap Mode (1):</strong> The controlling pin&#x27;s 16-bit public data value is used as a bitfield to control the first 16 LEDs.</li>
<li><strong>Single LED Mode (2):</strong> The Scaled Output value selects one LED to illuminate.</li>
<li><strong>Bargraph Mode (3):</strong> All LEDs from LED 0 through the LED selected by the Scaled Output value are illuminated.</li>
</ul>
<p class="sw left">The Scaled Output modes allow the Charlieplex display to respond directly to another Serial Wombat pin&#x27;s public data, such as an analog input or quadrature encoder position, without intervention from the host. This is particularly useful for making stand-alone bargraphs or position indicators.</p>
<p class="sw left">A configurable scan period allows the firmware to add frames with no LEDs illuminated, providing more consistent LED brightness as the number of illuminated LEDs changes.</p>
<p class="sw left">The pin mode also supports a configurable 56-entry LED lookup table. This allows the logical LED order to differ from the physical wiring order, making PCB layout easier. Each LED must have an appropriate current-limiting resistor.</p>
<p class="sw left">The Arduino library includes four examples demonstrating bitmap patterns, a moving LED, custom LED ordering, and a quadrature encoder driving a 12-LED bargraph.</p>
<p class="sw left">The following example uses four Serial Wombat pins to control 12 LEDs. One LED moves through the display every 200mS.</p>
<p class="sw left"><code>#include &lt;SerialWombat.h&gt;</code></p>
<p class="sw left"><code>#include &lt;SerialWombatCharlieplex.h&gt;</code></p>
<p class="sw left"><code>SerialWombatChip sw;</code></p>
<p class="sw left"><code>SerialWombatCharlieplex charlieplex(sw);</code></p>
<p class="sw left"><code>uint8_t currentLED = 0;</code></p>
<p class="sw left"><code>void setup()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    Wire.begin();</code></p>
<p class="sw left"><code>    sw.begin(Wire, 0x60);</code></p>
<p class="sw left"><code>    charlieplex.begin(0, 1, 2, 3,</code></p>
<p class="sw left"><code>                     SerialWombatCharlieplex::UNUSED_PIN);</code></p>
<p class="sw left"><code>    charlieplex.setLEDs(currentLED);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void loop()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    delay(200);</code></p>
<p class="sw left"><code>    charlieplex.clearLEDs(currentLED);</code></p>
<p class="sw left"><code>    currentLED = (currentLED + 1) % 12;</code></p>
<p class="sw left"><code>    charlieplex.setLEDs(currentLED);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left">The host only sends commands when the displayed LED changes. The Serial Wombat firmware handles the continuous LED scanning independently.</p>
</div>
