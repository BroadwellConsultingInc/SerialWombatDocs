---
title: Protected Output Pin Mode
---

<div class="guide">
<h1 id="h.8qap9fg7ooxs">Protected Output Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Protected Output</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">8</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any </p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Custom Build Required</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_protected_output.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_protected_output.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/p8CO04C1q_Y">https://youtu.be/p8CO04C1q_Y</a> (Serial Wombat 4B chip Equivalent Pin Mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Protected Output pin mode is assigned to a Serial Wombat output pin.  It monitors another previously configured pin&#x27;s public data, such as a digital I/O value or an Analog input.  If the monitored value does not meet expectations, then the protected pin changes values to a configured state.   This allows the Serial Wombat chip to constantly</p>
<p class="sw left">verify a condition without the need for constant polling from the host device.</p>
<p class="sw left"><strong>Warning:</strong> The Serial Wombat chip’s Protected Output Pin Mode is intended to help prevent accidental damage to hobby circuitry.  The Serial Wombat chip and its associated libraries are not designed for use in Safety Critical applications.  The Serial Wombat chip should not be used in situations where a malfunction or design defect could result in damage to property, economic loss, or harm to living people or creatures.</p>
<p class="sw left">The period of time that a mismatch must occur before going to the safe state</p>
<p class="sw left">is configurable.</p>
<p class="sw left">A video tutorial of the Serial Wombat chip’s protected output capabilities is available here:</p>
<p class="sw left"><a href="https://youtu.be/p8CO04C1q_Y">https://youtu.be/p8CO04C1q_Y</a></p>
<p class="sw left"><a href="https://youtu.be/p8CO04C1q_Y"><img loading="lazy" width="480" alt="" src="../../assets/8ec569f6e14a21644977e508.png"></a></p>
<p class="sw left">The Arduino class is documented here:</p>
<p class="sw left">https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_protected_output.html</p>
<p class="sw left">Here’s an Arduino example where pin 0 is configured to monitor pin 1, which is configured as an analog input.  The protected output pin is configured to be high unless pin one is higher than</p>
<p class="sw left">8000 for 10 mS, in which case it latches low until reset by the host.</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;    </code><code>//Declare a Serial Wombat chip</code></p>
<p class="sw left"><code><strong>SerialWombatProtectedOutput</strong></code><code> swpo(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatAnalogInput</strong></code><code> Feedback(sw);</code></p>
<p class="sw left"><code>// This example is explained in a video tutorial at: </code><code><u>https://youtu.be/p8CO04C1q_Y</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);  </code><code>//Initialize Arduino Serial Port for terminal use</code></p>
<p class="sw left"><code>  {</code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6C);  </code><code>//Initialize the Serial Wombat library to use the primary I2C port, SerialWombat is address 6C.</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  swpo</code><code>.</code><code>begin</code><code>(0</code><code>,</code><code>1);  </code><code>// Controlling pin 0.   Feedback from pin 1.</code></p>
<p class="sw left"><code>  Feedback</code><code>.</code><code>begin</code><code>(1);  </code><code>// Begin analog reading on pin 1</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>int</code><code> i;</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>      </code><code>if</code><code>(swpo</code><code>.</code><code>isInSafeState</code><code>())</code></p>
<p class="sw left"><code>     {</code></p>
<p class="sw left"><code>      </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot;Protected Output Fault Detected, Output set to Safe State!&quot;</code><code>);</code></p>
<p class="sw left"><code>     }</code></p>
<p class="sw left"><code>     </code><code>if</code><code> (i </code><code>&amp;</code><code> 0x01)</code></p>
<p class="sw left"><code>     {</code></p>
<p class="sw left"><code>        swpo</code><code>.</code><code>configure</code><code>(</code><code>PO_FAULT_IF_FEEDBACK_GREATER_THAN_EXPECTED</code><code>,</code><code>8000</code><code>,</code><code>10</code><code>,</code><code>SW_HIGH</code><code>,</code><code>SW_LOW</code><code>);</code></p>
<p class="sw left"><code>        </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot;On&quot;</code><code>);</code></p>
<p class="sw left"><code>     }</code></p>
<p class="sw left"><code>     </code><code>else</code></p>
<p class="sw left"><code>     {</code></p>
<p class="sw left"><code>        swpo</code><code>.</code><code>digitalWrite</code><code>(</code><code>LOW</code><code>);</code></p>
<p class="sw left"><code>        </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot;Off&quot;</code><code>);</code></p>
<p class="sw left"><code>     }</code></p>
<p class="sw left"><code>     </code><code>delay</code><code>(100);</code></p>
<p class="sw left"><code>     </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code> (</code><code>&quot;counts at drain: &quot;</code><code>);</code></p>
<p class="sw left"><code>     </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(Feedback</code><code>.</code><code>readCounts</code><code>());</code></p>
<p class="sw left"><code>     </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(Feedback</code><code>.</code><code>readVoltage_mV</code><code>());</code></p>
<p class="sw left"><code>     </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot; mV&quot;</code><code>);</code></p>
<p class="sw left"><code>     </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>();</code></p>
<p class="sw left"><code>     </code></p>
<p class="sw left"><code>     </code><code>delay</code><code>(3000);</code></p>
<p class="sw left"><code>     </code><code>++</code><code>i;</code></p>
<p class="sw left"><code>}</code></p>
</div>
