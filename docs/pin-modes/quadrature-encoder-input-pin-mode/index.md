---
title: Quadrature Encoder Input Pin Mode
---

<div class="guide">
<h1 id="h.otz19oidbzjy">Quadrature Encoder Input Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Quadrature Encoder</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">5</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any </p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Front Panel, Brushed Motor, TM1637  and Default builds</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">1% in polling mode</p><p class="sw left">Between 7 and 19% in DMA sampling mode depending on frequency of pin changes  (Optimizations were added in V2.1.2 .  Prior versions were significantly worse in DMA mode)</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_quad_enc.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_quad_enc.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/_wO8cOada3w"><u>https://youtu.be/_wO8cOada3w</u></a> (Serial Wombat 4B chip Equivalent Pin Mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No  TODO  -  On frequency?</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Quadrature Encoder Pin Mode configures two pins on the Serial Wombat chip to work together to read quadrature encoder inputs.</p>
<p class="sw left">By offloading the reading of an encoder to the Serial Wombat chip, it makes it easy for the host to track multiple encoders at once. The host need only periodically retrieve the net change in rotary encoder position from the Serial Wombat chip rather than monitoring for every signal change.</p>
<p class="sw left">The Serial Wombat Quadrature Encoder Pin Mode is capable of running in either polled or DMA driven modes.</p>
<p class="sw left">Polled mode is recommended for manual inputs such as rotary encoder knobs. It polls at 1 kHz which is fast enough for most applications.</p>
<p class="sw left">DMA driven mode on the Serial Wombat chip samples at 57600 Hz rather than 1 kHz and can decode pulse inputs from rapidly spinning encoders, but using DMA mode consumes much more CPU throughput on the Serial Wombat 18AB chip.  When using DMA mode on the 18AB Chip both pins must be on the same microcontroller port on the 18AB chip.</p>
<p class="sw left">The Serial Wombat Quadrature Encoder Pin Mode can make use of the Serial Wombat chip&#x27;s built in pull-up resistors to make connecting a rotary encoder knob very simple. Debouncing is available which prevents additional transitions from being measured for a specified number of mS after a transition.</p>
<p class="sw left">Rotational direction measurement can be changed by switching the &quot;pin&quot; and &quot;second pin&quot; parameters in the begin call.</p>
<p class="sw left">The reported position can be changed on low to high transitions of &quot;pin&quot;, high to low transitions, or both transitions. This allows knobs that make and break connection on each click/detent and knobs that either make or break connection on each detent to report one change per detent to the host.</p>
<p class="sw left">The default mode for simple initialization is to measure both, which will result in 2 increments per detent for encoders that make and break connection on each detent.</p>
<p class="sw left">The Serial Wombat 8B and 18AB have advanced capabilities to chain multiple encoders together to do 1’s / 10’s / 100’s etc number incrementing, min max enforcement, etc.  See the library examples for details.</p>
<p class="sw left">A video tutorial of the Serial Wombat 4B chip’s Quadrature Encoder capabilities (Serial Wombat 18AB chips work similarly)  is available here:</p>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../../assets/fdb6cd706b31b380ad8e75a0.png"></p>
<p class="sw left"><a href="https://youtu.be/_wO8cOada3w"><u>https://youtu.be/_wO8cOada3w</u></a></p>
<p class="sw left">The following code shows Initializing two Quadrature/Rotary encoders on a Serial Wombat chip and reading them periodically.   </p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw6C;    </code><code>//Declare a Serial Wombat chip</code></p>
<p class="sw left"><code><strong>SerialWombatQuadEnc</strong></code><code> qeBasic(sw6C);</code></p>
<p class="sw left"><code><strong>SerialWombatQuadEnc</strong></code><code> qeWithPullUps(sw6C);</code></p>
<p class="sw left"><code>// This example is explained in a video tutorial at: </code><code><u>https://youtu.be/_wO8cOada3w</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  { </code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw6C</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code> 0x6C); </code><code>//Initialize the Serial Wombat library to use the primary I2C port, SerialWombat is address 6C</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  qeBasic</code><code>.</code><code>begin</code><code>(0</code><code>,</code><code> 1);  </code><code>// Initialize a QE on pins 0 and 1</code></p>
<p class="sw left"><code>  qeWithPullUps</code><code>.</code><code>begin</code><code>(2</code><code>,</code><code> 3);  </code><code>// Initialize a QE on pins 2 and 3</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(qeBasic</code><code>.</code><code>read</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(qeWithPullUps</code><code>.</code><code>read</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>();</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(50);</code></p>
<p class="sw left"><code>}</code></p>
</div>
