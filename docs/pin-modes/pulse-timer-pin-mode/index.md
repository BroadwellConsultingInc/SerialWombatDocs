---
title: Pulse Timer Pin Mode
---

<div class="guide">
<h1 id="h.z6tek5ruh8de">Pulse Timer Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Pulse Timer</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">18</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any (future firmware versions may perform better on enhanced digital performance pins)</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Brushed Motor build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">7 to 10% depending on transition frequency.  </p><p class="sw left">Input Processing functions can add throughput.</p><p class="sw left">Firmware versions prior to V2.1.1 had significantly higher throughput.</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_timer__18_a_b.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_pulse_timer__18_a_b.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/V8e8qEd67u0"><u>https://youtu.be/V8e8qEd67u0</u></a> </p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No (future improvements will use TRM resources to increase resolution)</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A (future versions  will degrade to 17uS resolution)</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Pulse Timer pin mode is useful for timing pulses such as RC Servo pulses, or reading PWM frequency and duty cycle.  </p>
<p class="sw left">The pin state machine implements the Processed Input Pin Mode set of standardized signal measurement features for filtering, averaging, queuing, scaling, min/max tracking and outlier exclusion.  See the <a href="../../processed-input-pin-modes/"><u>Processed Input Pin Mode section</u></a> for more information.</p>
<p class="sw left">The Serial Wombat chip can measure pulses in either millisecond or microsecond units.  The user should select the correct units based upon pulse length.  Measurements with a maximum value of less than 65535uS should use microsecond mode.  Measurements with a maximum value longer than 65535 uS should use millisecond mode.</p>
<p class="sw left">This pin mode has a 17uS precision and 2% accuracy (due to internal FRC variation from part to part).  This can be improved by tuning the oscillator.  See the <a href="../../oscillator-tuning/"><u>Oscillator Tuning</u></a> section for more detail.</p>
<p class="sw left">A future improvement is intended that will microsecond precision when Timing Resource Manager resources are used.</p>
<p class="sw left">The Serial Wombat Protocol and Arduino library supports requesting both high and low times in a single transaction.  This allows the most recent high and low times to be read together, which is important when calculating a PWM duty cycle.  However, either the high time or low time may be the most recently measured value depending on when the request is made which may cause variation in duty cycle or frequency calculation for quickly changing PWM values.</p>
<p class="sw left">The number of measured pulses increments for each high/low combination.  By reading this value twice over a given period of time, the host can calculate an approximate frequency of a signal.  The measured pulses value overflows from 65535 to 0 without notice.</p>
<p class="sw left">A video tutorial on this pin mode is available here (written for the Serial Wombat 4B, but similar for Serial Wombat 18AB):</p>
<p class="sw left">https://www.youtube.com/watch?v=YtQWUub9gYw</p>
<p class="sw left"><a href="https://www.youtube.com/watch?v=YtQWUub9gYw"><img loading="lazy" width="346" alt="" src="../../assets/71cf6ffbe3c7bc9b446b6e77.png"></a></p>
<p class="sw left">Here’s an Arduino example of the Pulse Timer pin mode from the Arduino library examples which reads the high time of 4 channels of an R/C servo receiver:</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;    </code><code>//Declare a Serial Wombat chip</code></p>
<p class="sw left"><code><strong>SerialWombatPulseTimer</strong></code><code> steering(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatPulseTimer</strong></code><code> throttle(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatPulseTimer</strong></code><code> button(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatPulseTimer</strong></code><code> thumbSwitch(sw);</code></p>
<p class="sw left"><code>// This example is explained in a video tutorial at: </code><code><u>https://youtu.be/YtQWUub9gYw</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  {</code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6B);  </code><code>//Initialize the Serial Wombat library to use the primary I2C port, SerialWombat is address 6B.</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>   steering</code><code>.</code><code>begin</code><code>(0);</code></p>
<p class="sw left"><code>   throttle</code><code>.</code><code>begin</code><code>(1);</code></p>
<p class="sw left"><code>   button</code><code>.</code><code>begin</code><code>(2);</code></p>
<p class="sw left"><code>   thumbSwitch</code><code>.</code><code>begin</code><code>(19);</code></p>
<p class="sw left"><code>   </code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> clearTerminal()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>write</code><code>(27);       </code><code>// ESC command</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;[2J&quot;</code><code>);    </code><code>// clear screen command</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>write</code><code>(27);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;[H&quot;</code><code>);     </code><code>// cursor to home command</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>int</code><code> i;</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>    clearTerminal();</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(steering</code><code>.</code><code>readHighCounts</code><code>());</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(throttle</code><code>.</code><code>readHighCounts</code><code>());</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(button</code><code>.</code><code>readHighCounts</code><code>());</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(thumbSwitch</code><code>.</code><code>readHighCounts</code><code>());</code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    </code><code>delay</code><code>(50);</code></p>
<p class="sw left"><code> </code></p>
<p class="sw left"><code>}</code></p>
</div>
