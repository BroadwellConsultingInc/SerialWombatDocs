---
title: Pulse on Change Pin Mode
---

<div class="guide">
<h1 id="h.5wd7uzrrrajg">Pulse on Change Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Pulse on Change</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">25</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Front Panel build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_on_change.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_on_change.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">N/A</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Pulse on Change Pin Mode monitors other pins’ or public data in the Serial Wombat chip and generates a pin pulse on change.  See the Section on Public Data for more information about public data.  </p>
<p class="sw left">This pin mode is a much more capable version of the Blink pin mode.</p>
<p class="sw left">Pulse on Change is useful to generate a pulse that can drive an interrupt on the host Arduino, or for creating user alerts such as LED pulses or buzzer tones that acknowledge data reception or human input.</p>
<p class="sw left">For instance, a pulse could be generated when the output value of a rotary encoder state machine on other pins changes value. Or an LED could be pulsed to command traffic on the Serial Wombat chip by making it pulse when SW_DATA_SOURCE_PACKETS_RECEIVED changes.</p>
<p class="sw left">Each Pulse On Change pin can monitor up to 8 other pins or data sources for changes. A pulse will be generated when any of the criteria (orNotAnd == 1) or all (simultaneously) of the criteria (orNotAnd == 0) are met. Criteria can be any of the following:</p>
<ul>
<li>Pin data or public data changed</li>
<li>Pin data or public data increased</li>
<li>Pin data or public data decreased</li>
<li>Pin data or public data equals a fixed value</li>
<li>Pin data or public data below a fixed value</li>
<li>Pin data or public data above a fixed value</li>
<li>Pin data or public data not equal to a fixed value</li>
<li>Pin data or public data crosses a fixed value</li>
<li>Pin data or public data crosses (ascending) a fixed value</li>
<li>Pin data or public data crosses (descending) a fixed value</li>
<li>Pin data or public data equals another pin</li>
<li>Pin data or public data below another pin</li>
<li>Pin data or public data above another pin</li>
<li>Pin data or public data not equal to another pin</li>
<li>Pin data or public data is within a range</li>
<li>Pin data or public data is outside a range</li>
</ul>
<p class="sw left">The pin mode can be configured with regard to the length and polarity of the pulse produced.   In addition, an active pulse condition can cause a PWM output.  This is useful to drive a passive buzzer or speaker circuit.</p>
</div>
