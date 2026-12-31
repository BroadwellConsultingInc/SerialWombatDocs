---
title: Watchdog Pin Mode
---

<div class="guide">
<h1 id="h.k97c3ts8cxy8">Watchdog Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Watchdog</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">7</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any </p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Custom Build Required</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_watchdog.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_watchdog.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/fIObjmHmprY"><u>https://youtu.be/fIObjmHmprY</u></a> (Serial Wombat 4B chip Equivalent Pin Mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat Watchdog Pin Mode is designed to improve system reliability in case of communications loss with the host device.  This may be because the communications lines are no longer functional (e.g. I2C bus locked up) or the host ceases to communicate (Such as when an Arduino malfunctions due to issues allocating string memory).</p>
<p class="sw left">Once enabled, the Serial Wombat Watchdog will change its output and optionally other Serial Wombat  outputs to predefined states and optionally reset the Serial Wombat itself if a new Watchdog feeding message isn&#x27;t received within a period of time specified in the initialization.</p>
<p class="sw left">The output can be used to reset the host, for instance when connected to an Arduino reset pin, or used to shut off an output.  For instance, a motor controlled by a SerialWombatWatchdog pin </p>
<p class="sw left">could be configured to turn off if the host doesn&#x27;t periodically feed the watchdog.</p>
<p class="sw left">A video tutorial for the Serial Wombat 4B chip (Serial Wombat 18AB chips work similarly) is available:</p>
<p class="sw left"><a href="https://youtu.be/fIObjmHmprY"><img loading="lazy" width="480" alt="" src="../../assets/4da9e0ff18460c590220149b.png"></a></p>
<p class="sw left">https://youtu.be/fIObjmHmprY</p>
<p class="sw left">Here’s an example where pin 2 of a Serial Wombat 18AB chip is tied to the reset pin of an Arduino.  The Arduino chip is designed to malfunction, leaving it stuck in a loop.  Eventually, the Serial Wombat 18AB pin will pull the Arduino’s reset pin due to not being serviced.</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;    </code><code>//Declare a Serial Wombat chip</code></p>
<p class="sw left"><code><strong>SerialWombatWatchdog</strong></code><code> Watchdog(sw);  </code><code>// Declare a Watchdog pin</code></p>
<p class="sw left"><code>// A video tutorial for this example is available at: </code><code><u>https://youtu.be/fIObjmHmprY</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code> </code></p>
<p class="sw left"><code>  {</code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6B);  </code><code>//Initialize the Serial Wombat library to use the primary I2C port, This SerialWombat&#x27;s address is 6B.</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  Watchdog</code><code>.</code><code>begin</code><code>(2</code><code>,</code><code>                               </code><code>// Start the watchdog on pin 2.</code></p>
<p class="sw left"><code>                 </code><code>SW_INPUT</code><code>,</code><code>                        </code><code>// Make the pin Input for normal operation</code></p>
<p class="sw left"><code>                 </code><code>SW_LOW</code><code>,</code><code>                          </code><code>// Make the pin go low on timeout</code></p>
<p class="sw left"><code>                 10000</code><code>,</code><code>                           </code><code>// Timeout is 10 seconds</code></p>
<p class="sw left"><code>                 </code><code>false</code><code>);                          </code><code>// The Serial Wombat won&#x27;t self-reset on timeout</code></p>
<p class="sw left"><code>                                                   </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);                             </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>();</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot;Setup Complete.&quot;</code><code>);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>// This flawed routine works well if A is a multiple of B, but </code></p>
<p class="sw left"><code>// acts badly otherwise because quotient is unsigned and rolls</code></p>
<p class="sw left"><code>// back to a big number if the subtraction goes negative.</code></p>
<p class="sw left"><code>// Some values, such as 60 / 7 eventually end up returning a</code></p>
<p class="sw left"><code>// (wrong) result as the rollover(s) end up eventually</code></p>
<p class="sw left"><code>// giving a number that is a multiple of B.</code></p>
<p class="sw left"><code>// others such as 60 / 8 stay trapped in the loop forever.</code></p>
<p class="sw left"><code>uint8_t</code><code> DivideAByB( </code><code>uint8_t</code><code> A</code><code>,</code><code> </code><code>uint8_t</code><code> B)</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>  </code><code>uint8_t</code><code> C </code><code>=</code><code> 0;</code></p>
<p class="sw left"><code>  </code><code>while</code><code>(A </code><code>&gt;</code><code> 0)</code></p>
<p class="sw left"><code>  {</code></p>
<p class="sw left"><code>    A </code><code>=</code><code> A </code><code>-</code><code> B;</code></p>
<p class="sw left"><code>    </code><code>++</code><code>C;</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  </code><code>return</code><code> C;</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>int</code><code> x </code><code>=</code><code> 1;</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code>// put your main code here, to run repeatedly:</code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>();</code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;60 / &quot;</code><code>); </code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(x) ; </code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; = &quot;</code><code>); </code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(DivideAByB(60</code><code>,</code><code>x));</code></p>
<p class="sw left"><code>   </code><code>++</code><code>x;</code></p>
<p class="sw left"><code>   </code></p>
<p class="sw left"><code>   Watchdog</code><code>.</code><code>updateResetCountdown</code><code>(10000); </code><code>// Reset the watchdog clock to 10 seconds</code></p>
<p class="sw left"><code>   </code><code>delay</code><code>(1000);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>}</code></p>
</div>
