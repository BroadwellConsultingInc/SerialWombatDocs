---
title: Capacitive Touch (CapTouch) Pin Mode (SW18AB Only)
---

<div class="guide">
<h1 id="h.cab7o8xe15v5">Capacitive Touch (CapTouch) Pin Mode (SW18AB Only)</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Capacitive Touch or CapTouch</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">22</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Analog</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_cap_touch.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_cap_touch.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Videos</p></td><td><p class="sw left"><a href="https://youtu.be/c4B0_DRVHs0"><u>https://youtu.be/c4B0_DRVHs0</u></a> (General pin mode overview)</p><p class="sw left"><a href="https://youtu.be/wHsDJsw18b4"><u>https://youtu.be/wHsDJsw18b4</u></a> (Measuring a slinky)</p><p class="sw left"><a href="https://youtu.be/phpcL-5jA88"><u>https://youtu.be/phpcL-5jA88</u></a> (Use with a custom PCB)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">No</p></td></tr></tbody></table></div>
<p class="sw left">This pin mode allows a metallic object with a thin insulating layer to be used as a capacitive touch surface. Items like a coin, PCB board, metal plate, etc can be connected directly to the pin and covered by a thin insulating layer. A finger touch can be detected by the change in capacitance caused by its presence.</p>
<p class="sw left">The mode can output either analog or digital values back to the host and as public data to other pins. In analog mode the A/D reading at the end of a charge cycle is presented. This value gets smaller when a finger or item causes the capacitance of the sensor to increase. (Smaller A/D values when finger present, higher values when absent).</p>
<p class="sw left">In digital mode the class is configured with a high and low limit which cause a digital change in hysteresis manner. This is useful when treating the touch sensor like a button. In digital mode the class implements the same interfaces as the SerialWombatDebouncedInput class so that physical buttons and cap touch inputs can be treated equivalently. Setting the high and low limits further apart will decrease the chance of false transitions but will also typically decrease the responsiveness of the sensor.</p>
<p class="sw left">Output public data values for touched and not touched are configurable. This allows other pin modes to react based on touch. For instance, the touch and not touched values might be set to 0x4000 and 0xC000 so that a servo set to monitor that public data would move back and forth between 25% and 75% of its range depending on whether or not a touch is present.</p>
<p class="sw left">The final touch value is the result of 8 averaged samples in firmware remove noise.</p>
<p class="sw left">For particularly noisy signals a debounce option is also available. This requires the specified number of samples to match before a transition is detected. This can help eliminate false transitions but makes the system less responsive in terms of time to transition after a touch is made or removed.</p>
<p class="sw left">For good performance a CapTouch sensor needs to be calibrated.  The response of the system is dependent on the capacitance of the plate, and the dielectric properties of the insulator.  An example sketch is included in Arduino, Python, and C# that will calibrate a sensor.  See the tutorial video for this procedure.</p>
<p class="sw left">NOTE:  The Cap touch pin mode in the firmware takes exclusive access to the Microcontroller&#x27;s A/D hardware for a few milliseconds at a time. This isn&#x27;t an issue for most users if the default 5ms delay between samples is used. However, it should be considered if multiple Cap Touch pins are being used simultaneously or if the delay is decreased as they may combine to starve other analog channels and make conversions sporadic, affecting filtering and averaging. This may also impact performance of real-time control pin modes run on the Serial Wombat chip such as PID control.</p>
<p class="sw left">A Tutorial video is available: </p>
<p class="sw left"><a href="https://youtu.be/c4B0_DRVHs0"><img loading="lazy" width="480" alt="" src="../../assets/b70604b21ade19ba4a6f8c7b.png"></a></p>
<p class="sw left"><a href="https://youtu.be/c4B0_DRVHs0"><u>https://youtu.be/c4B0_DRVHs0 </u></a></p>
<p class="sw left">The following example shows using two pins in CapTouch mode along with a wrapper class that allows a button, captouch, or matrix button input to increment a variable with increasing speed the longer it is held.  The calibration values in begin and makeDigital calls are based on a prior calibration using the calibration sketch in the library examples collection.</p>
<p class="sw left"><code>#include</code><code> </code><code>&quot;SerialWombat.h&quot;</code></p>
<p class="sw left"><code>/*</code></p>
<p class="sw left"><code>This example shows how to configure two Serial Wombat 18AB pins to Touch input and use the</code></p>
<p class="sw left"><code>SerialWombat18CapTouchCounter class to implement a two touch sensor interface to increment</code></p>
<p class="sw left"><code>a counter at various speeds by two different increments.</code></p>
<p class="sw left"><code>The example was created using a Serial Wombat 18AB chip in I2C mode with a Node MCU clone Arduino</code></p>
<p class="sw left"><code>and a penny and quarter both covered with electrial tape wired to pins WP16 and WP17.  </code></p>
<p class="sw left"><code>When the penny is touched briefly the total will increment by 1 cent.  When the quarter is touched</code></p>
<p class="sw left"><code>the total will increment by 25 cents.  If a finger is held on them then they will increment slowly, then</code></p>
<p class="sw left"><code>more quickly, then very quickly.  This type of interface could be easily integrated into a complete solution</code></p>
<p class="sw left"><code>for user configuration of parameters.</code></p>
<p class="sw left"><code>SerialWombat18CapTouch class documentation can be found here:</code></p>
<p class="sw left"><code><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_cap_touch.html#details</u></code></p>
<p class="sw left"><code>A demonstration video of this class can be found here:</code></p>
<p class="sw left"><code><u>https://youtu.be/c4B0_DRVHs0</u></code></p>
<p class="sw left"><code> */</code></p>
<p class="sw left"><code>#define</code><code> I2C_ADDRESS 0x6B</code></p>
<p class="sw left"><code>#define</code><code> PENNY_PIN 16  </code><code>//Must be an Analog capable pin:  0,1,2,3,4,16,17,18,19</code></p>
<p class="sw left"><code>#define</code><code> QUARTER_PIN 17 </code><code>//Must be an Analog capable pin:  0,1,2,3,4,16,17,18,19</code></p>
<p class="sw left"><code>SerialWombat sw;</code></p>
<p class="sw left"><code><strong>SerialWombat18CapTouch</strong></code><code> penny(sw);</code></p>
<p class="sw left"><code><strong>SerialWombat18CapTouch</strong></code><code> quarter(sw);</code></p>
<p class="sw left"><code><strong>SerialWombatButtonCounter</strong></code><code> quarterCounter(quarter)</code><code>,</code><code> pennyCounter(penny);</code></p>
<p class="sw left"><code>long</code><code> </code><code>int</code><code> moneyCount </code><code>=</code><code> 0;  </code><code>//Place to keep track of total money count in pennies</code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>Wire</code><code>.</code><code>begin</code><code>();  </code><code>// Initialize I2C</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>I2C_ADDRESS</code><code>,</code><code>false</code><code>); </code><code>//Initialize the Serial Wombat Chip</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200); </code><code>//Initialize the UART</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(1000);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  VersionCheck();  </code><code>//Check to ensure the Serial Wombat chip is responding (see other tab)</code></p>
<p class="sw left"><code>  </code><code>// Initialize the Penny sensor</code></p>
<p class="sw left"><code>  </code><code>//9000 based on previous calibration of this penny on this pin with this wire using the Calibration example</code></p>
<p class="sw left"><code>  penny</code><code>.</code><code>begin</code><code>(PENNY_PIN</code><code>,</code><code>9000</code><code>,</code><code>0);  </code></p>
<p class="sw left"><code>  </code><code>// Initialize the Penny sensor</code></p>
<p class="sw left"><code>  </code><code>//9250 based on previous calibration of this quarter on this pin with this wire using the Calibration example</code></p>
<p class="sw left"><code>  quarter</code><code>.</code><code>begin</code><code>(QUARTER_PIN</code><code>,</code><code>9250</code><code>,</code><code>0);</code></p>
<p class="sw left"><code>     </code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(500);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  penny</code><code>.</code><code>makeDigital</code><code>(53985</code><code>,</code><code>57620</code><code>,</code><code>1</code><code>,</code><code>0</code><code>,</code><code>0</code><code>,</code><code>0);</code><code>//Low and High limits based on previous calibration of this penny on this pin with this wire</code></p>
<p class="sw left"><code>  quarter</code><code>.</code><code>makeDigital</code><code>(54349</code><code>,</code><code>57792</code><code>,</code><code>1</code><code>,</code><code>0</code><code>,</code><code>0</code><code>,</code><code>0);</code><code>//Low and High limits based on previous calibration of this quarter on this pin with this wire</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(250);</code></p>
<p class="sw left"><code>  pennyCounter</code><code>.</code><code>begin</code><code>(</code><code>&amp;</code><code>moneyCount</code><code>,</code><code> </code><code>//moneyCount is the variable we want to increment.  </code></p>
<p class="sw left"><code>    1</code><code>,</code><code>  </code><code>//Increment by 1</code></p>
<p class="sw left"><code>    500</code><code>,//Every 500 ms </code></p>
<p class="sw left"><code>    2000</code><code>,</code><code> </code><code>// for 2000ms, then...</code></p>
<p class="sw left"><code>    1</code><code>,</code><code>  </code><code>// by 1 </code></p>
<p class="sw left"><code>    250</code><code>,</code><code> </code><code>// every 250ms </code></p>
<p class="sw left"><code>    5000</code><code>,</code><code> </code><code>// for 5000 ms, then</code></p>
<p class="sw left"><code>    1</code><code>,</code><code>    </code><code>// by 1</code></p>
<p class="sw left"><code>    100); </code><code>// every 100ms</code></p>
<p class="sw left"><code>    </code><code>//Initialization of the quarter Counter is the same, but incrments by 25.</code></p>
<p class="sw left"><code>   quarterCounter</code><code>.</code><code>begin</code><code>(</code><code>&amp;</code><code>moneyCount</code><code>,</code><code> 25</code><code>,</code><code>500</code><code>,</code><code>2000</code><code>,</code><code>25</code><code>,</code><code>250</code><code>,</code><code>5000</code><code>,</code><code>25</code><code>,</code><code>100);</code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(</code><code>&quot;Touch or hold the penny or the quarter:&quot;</code><code>);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>long</code><code> </code><code>int</code><code> lastCount </code><code>=</code><code> </code><code>-</code><code>1;  </code><code>// A copy of moneyCount so we can send a Serial update on changes.</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  quarterCounter</code><code>.</code><code>update</code><code>();  </code><code>//Service the counter periodically</code></p>
<p class="sw left"><code>  pennyCounter</code><code>.</code><code>update</code><code>();    </code><code>//Serivce the counter periodically</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code>if</code><code> (lastCount </code><code>!=</code><code> moneyCount)  </code><code>// Did the counter change the moneyCount variable?</code></p>
<p class="sw left"><code>  {</code></p>
<p class="sw left"><code>    </code><code>//Yes, the counter changed</code></p>
<p class="sw left"><code>    lastCount </code><code>=</code><code> moneyCount;  </code><code>//Make a copy for comparison</code></p>
<p class="sw left"><code>    </code><code>//Then build a string and send it.</code></p>
<p class="sw left"><code>    </code><code>char</code><code> moneyCountStr[20];</code></p>
<p class="sw left"><code>    </code><code>sprintf</code><code>(moneyCountStr</code><code>,</code><code>&quot;$%ld.%02ld&quot;</code><code>,</code><code>moneyCount </code><code>/</code><code> 100</code><code>,</code><code> moneyCount</code><code>%</code><code>100);</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>(moneyCountStr);</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>}</code></p>
</div>
