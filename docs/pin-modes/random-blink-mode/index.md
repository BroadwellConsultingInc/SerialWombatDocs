---
title: Random Blink mode
---

<div class="guide">
<h1 id="h.ums1bi6bqe58">Random Blink mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Random Blink</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">42</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Digital Output</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, in Front panel Build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Minimal</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_random_blink.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_random_blink.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">TODO</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Random Blink Pin Mode allows an output pin to turn on and off at random intervals without requiring continuous host intervention. This is useful for decorative lighting, model railroads, holiday decorations, cosplay, simulated fire effects, and other applications where a natural-looking random lighting pattern is desired.</p>
<p class="sw left">The pin mode alternates between an ON state and an OFF state. Each state has independently configurable minimum and maximum durations, specified in milliseconds. Every time the output changes state, the firmware randomly selects a new duration within the configured range.</p>
<p class="sw left">In addition to random timing, the Random Blink mode supports random PWM duty cycles for both the ON and OFF states. The PWM output operates at approximately 120Hz, with 16-bit duty cycle values ranging from 0 (fully off) to 65535 (fully on).</p>
<p class="sw left">For example, the OFF state could be configured to produce a dim glow while the ON state randomly varies between medium and full brightness. This is useful for simulating effects such as flickering flames or malfunctioning lights.</p>
<p class="sw left">The following parameters can be configured independently:</p>
<ul>
<li>Minimum and maximum ON times</li>
<li>Minimum and maximum OFF times</li>
<li>Minimum and maximum ON PWM duty cycles</li>
<li>Minimum and maximum OFF PWM duty cycles</li>
</ul>
<p class="sw left">The pin mode supports the Serial Wombat Scaled Output block. By enabling output filtering, transitions between brightness levels can be smoothed instead of changing instantly. This can simulate the heating and cooling of an incandescent filament.</p>
<p class="sw left">The Scaled Output block can also invert the output, allowing the Random Blink mode to be used with low-side switching or open-drain outputs.</p>
<p class="sw left">The pin&#x27;s public data contains the current PWM target value. Other Serial Wombat pins can use this value through their Scaled Output blocks, allowing additional outputs to follow or invert the random lighting pattern.</p>
<p class="sw left">Multiple Serial Wombat pins can be configured for Random Blink independently, each operating with its own randomly generated timing and brightness.</p>
<p class="sw left">The Arduino library includes six examples demonstrating simple random blinking, variable brightness, filtered outputs, low-side drive, multiple LEDs, and an inverted PWM output on a second pin.</p>
<p class="sw left">The following example configures Serial Wombat pin 1 to randomly alternate between ON and OFF states, each lasting between 0 and 2000mS.</p>
<p class="sw left"><code>#include &lt;SerialWombat.h&gt;</code></p>
<p class="sw left"><code>SerialWombatChip sw;</code></p>
<p class="sw left"><code>SerialWombatRandomBlink randomBlink(sw);</code></p>
<p class="sw left"><code>void setup()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    Wire.begin();</code></p>
<p class="sw left"><code>    sw.begin(Wire, 0x60);</code></p>
<p class="sw left"><code>    // Random ON and OFF times</code></p>
<p class="sw left"><code>    // between 0 and 2000 milliseconds</code></p>
<p class="sw left"><code>    randomBlink.begin(1, 2000, 2000);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void loop()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    // Random blinking is handled</code></p>
<p class="sw left"><code>    // entirely by the Serial Wombat firmware</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left">The example assumes an LED and appropriate current-limiting resistor connected between Serial Wombat pin 1 and ground.</p>
<p class="sw left">After initialization, the Serial Wombat chip generates the random timing and controls the output autonomously. No further host communication is required.</p>
</div>
