---
title: Debounced Input Pin Mode
---

<div class="guide">
<h1 id="h.ho1zfoh8db88">Debounced Input Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Debounced Input</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">10</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any </p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Front Panel build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_debounced_input.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_debounced_input.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://www.youtube.com/watch?v=R1KM0J2Ug-M"><u>https://www.youtube.com/watch?v=R1KM0J2Ug-M</u></a> (Serial Wombat 4B chip Equivalent Pin Mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left"><img loading="lazy" width="192" alt="" src="../assets/c9278b572b8acbe3364eedae.jpg"></p>
<p class="sw left">Debounced Input pin mode is designed to facilitate button and other switch style inputs which may oscillate before settling to a constant value.  </p>
<p class="sw left">The Debounced Input pin mode monitors an input pin 1000 times per second and reports back a value only after it has stabilized for a specified period of time.  </p>
<p class="sw left">The Debounced Input pin mode also counts debounced transitions and records how long in milliseconds the pin has been in the present state.   This allows easy creation of user interfaces or pulse counters without the need to constantly query the Serial Wombat chip.  </p>
<p class="sw left">The Debounced Input pin mode allows inversion of the signal so that inputs can report “true” when the input is low, such as when the pin is connected to ground through a button.  This can make interfaces that produce a low input when active more intuitive to process.  </p>
<p class="sw left">The Debounced Input pin mode can enable an internal pull up resistor in the Serial Wombat chip which allows a typical button or switch to be used with no additional components when connected to ground.</p>
<p class="sw left">A wrapper class is available on Arduino which can increment or decrement a variable at increasing speeds based on how long a button is held down.  The Processed Input integration function is also useful in this regard.</p>
<p class="sw left">A video tutorial on this pin mode is available here for the Serial Wombat 4B chip (the Serial Wombat 18AB chip implements equivalent functionality):</p>
<p class="sw left"><a href="https://www.youtube.com/watch?v=R1KM0J2Ug-M"><u>https://www.youtube.com/watch?v=R1KM0J2Ug-M</u></a></p>
<p class="sw left"><a href="https://www.youtube.com/watch?v=R1KM0J2Ug-M"><img loading="lazy" width="480" alt="" src="../assets/ade3e474a0f5c2b504b6abc4.png"></a></p>
<p class="sw left">Here’s an Arduino example of the Debounced Input pin mode from the Arduino library examples:</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;    </code><code>//Declare a Serial Wombat</code></p>
<p class="sw left"><code><strong>SerialWombatDebouncedInput</strong></code><code> redButton(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatDebouncedInput</strong></code><code> greenButton(sw);</code></p>
<p class="sw left"><code>// This example is explained in a video tutorial at: </code><code><u>https://youtu.be/R1KM0J2Ug-M</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  {</code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6B);  </code><code>//Initialize the Serial Wombat library to use the primary I2C port, SerialWombat is address 6B.</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>   redButton</code><code>.</code><code>begin</code><code>(0);</code></p>
<p class="sw left"><code>   greenButton</code><code>.</code><code>begin</code><code>(1);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> clearTerminal()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>write</code><code>(27);       </code><code>// ESC command</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;[2J&quot;</code><code>);    </code><code>// clear screen command</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>write</code><code>(27);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;[H&quot;</code><code>);     </code><code>// cursor to home command</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>int</code><code> greenTransitions </code><code>=</code><code> 0;</code></p>
<p class="sw left"><code>int</code><code> redTransitions </code><code>=</code><code> 0;</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>    clearTerminal();</code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    redButton</code><code>.</code><code>readTransitionsState</code><code>();</code></p>
<p class="sw left"><code>    redTransitions </code><code>+=</code><code> redButton</code><code>.</code><code>transitions</code><code>;</code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    greenButton</code><code>.</code><code>readTransitionsState</code><code>();</code></p>
<p class="sw left"><code>    greenTransitions </code><code>+=</code><code> greenButton</code><code>.</code><code>transitions</code><code>;</code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(greenTransitions);</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(greenButton</code><code>.</code><code>readDurationInTrueState_mS());</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(redTransitions);</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);    </code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(redButton</code><code>.</code><code>readDurationInTrueState_mS());</code></p>
<p class="sw left"><code>   </code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    </code><code>delay</code><code>(50);</code></p>
<p class="sw left"><code> </code></p>
<p class="sw left"><code>}</code></p>
</div>
