---
title: PS2 Keyboard Input Mode
---

<div class="guide">
<h1 id="h.g61embsk0ni3">PS2 Keyboard Input Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">PS2 Keyboard</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">32</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any, 5V tolerant lines recommended</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Custom Build Required</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">20 to 25% in V2.1.1 .   Less in V2.1.2</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_p_s2_keyboard.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_p_s2_keyboard.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/YV00GfyxFJU">https://youtu.be/YV00GfyxFJU</a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">A pin mode which receives input from IBM PS2 Keyboards.</p>
<p class="sw left">The class inherits from the Arduino Stream class, so queued ps2 keyboard presses can be read like a Serial port.</p>
<p class="sw left">Keys can also be read as PS2 key codes, or as a bitmap of currently pressed keys</p>
<p class="sw left">This class allows the user to declare a PS2 Keyboard. The PS2 Keyboard class is currently only supported on the Serial Wombat 18AB chip.</p>
<p class="sw left">TODO is this still true?</p>
<p class="sw left">Note: The PS2 Keyboard pin mode requires 20 to 25% of the Serial Wombat 18AB chip&#x27;s processor capacity.  Assigning pin modes which together exceed available processing capacity causes malfunctions within the Serial Wombat chip.</p>
<p class="sw left">The PS2 Keyboard pin mode requires a clock pin (to which this pin mode is assigned) and an additional data pin. Both should be tied high to 5v with a pull up resistor. I use a 5.1k.</p>
<p class="sw left">Warning</p>
<p class="sw left">The PS2 Keyboard inputs are 5V inputs. It is suggested that pins 9,10,11,12,14, or 15 on the Serial Wombat 18AB chip be used for PS2 Keyboard because they are 5V tolerant. Using other pins may damage the Serial Wombat chip.</p>
<p class="sw left">A video Tutorial on this pin mode is available:</p>
<p class="sw left"><a href="https://youtu.be/YV00GfyxFJU"><img loading="lazy" width="480" alt="" src="../../assets/be64ab2f79f6a15e3b14d751.png"></a></p>
<p class="sw left"><a href="https://youtu.be/YV00GfyxFJU"><u>https://youtu.be/YV00GfyxFJU</u></a></p>
</div>
