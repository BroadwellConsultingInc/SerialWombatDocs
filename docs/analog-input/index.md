---
title: Analog Input Pin Mode
---

<div class="guide">
<h1 id="h.vuc34u50hmcb">Analog Input Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Analog Input</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">2</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Analog Capable</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Most Builds including default</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed (Default Processed Input settings)</p></td><td><p class="sw left">0.8%</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input__18_a_b.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input__18_a_b.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Videos</p></td><td><p class="sw left"><a href="https://www.youtube.com/watch?v=_EKlrEVaEhg"><u>https://www.youtube.com/watch?v=_EKlrEVaEhg</u></a> (Serial Wombat 4B chip equivalent pin mode)</p><p class="sw left"><a href="https://youtu.be/LI0orU_TIb0"><u>https://youtu.be/LI0orU_TIb0</u></a> (Analog Joystick example)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources (SW18AB)</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat 18AB chip can measure up to 9 separate analog inputs with 12-Bit resolution in UART mode or 7 separate analog inputs in I2C mode, plus its own source voltage.</p>
<p class="sw left">The Serial Wombat 8B chip can measure up to 8 separate analog inputs with 10-Bit resolution, plus its own source voltage.</p>
<p class="sw left">The Serial Wombat firmware makes a new ADC measurement every 1mS.  The pin state machine implements the Processed Input Pin Mode set of standardized signal measurement features for filtering, averaging, queuing, scaling, min/max tracking and outlier exclusion.  See the <a href="../processed-input-pin-modes/"><u>Processed Input Pin Mode</u></a> section for more information.</p>
<p class="sw left">Serial Wombat analog measurements are ratiometric, ranging from 0 to 65535 where 0 means that the incoming voltage was equal (within the 10 or 12-bit resolution) to ground, and 65535 means that the incoming voltage was equal (within the 10 or 12-bit resolution) to the Serial Wombat chip’s source voltage.  Because 0-65535 represents a 16 bits of resolution but the Serial Wombat 18AB chip’s A/D unit is only 12 bits, values will exhibit quantization in 16 count increments (e.g. the raw results can be 0, 16, 32, 48, 64, 32768, 51216 …  but not 15, 45, 68, 32784, 51213, etc).  In the case that the A/D reports a maximum value of 65520, this value is reported as 65535 (to be consistent with using that value to represent positive maximum scale).  SW8B increments move in 64 bit increments corresponding with 10 bit conversion.</p>
<p class="sw left">An Arduino equivalent function .readAnalog() can be called directly from a Serial Wombat Chip instance.  This function initializes a pin as an analog input, takes a reading, and scales it to a value between 0 and 1023 to correspond with the behavior of the Arduino Uno.</p>
<p class="sw left">The Serial Wombat 18AB and 8B chips are capable of measuring an internal reference voltage which in turn can be used to infer the system voltage.  The Arduino library has functions to retrieve the system voltage, as well as output A/D conversions in mV rather than counts using the measured system voltage as the high value for the ratiometric conversion.</p>
<p class="sw left">Input impedance for A/D inputs should be 5 kOhm or less.  See the PIC24FJ256GA702 / CH32V003 datasheets for additional performance and electrical characteristics of the A/D converter circuit.</p>
<p class="sw left">A video tutorial of the Serial Wombat 4B chip’s analog capabilities, which are similar but less capable than the Serial Wombat 18AB’s  is available here:</p>
<p class="sw left">https://www.youtube.com/watch?v=_EKlrEVaEhg</p>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../assets/5dfc6b9e12788c7984c92021.png"></p>
<p class="sw left">The Arduino class is documented here:</p>
<p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_analog_input.html</u></a></p>
<p class="sw left">Here’s an Arduino example of the using 3 pins to monitor two potentiometers and a TMP32 temperature sensor using the Analog Input pin mode:</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw6B;    </code><code>//Declare a Serial Wombat</code></p>
<p class="sw left"><code><strong>SerialWombatAnalogInput</strong></code><code> leftPot(sw6B);  </code><code>//5k linear Pot</code></p>
<p class="sw left"><code><strong>SerialWombatAnalogInput</strong></code><code> rightPot(sw6B); </code><code>//5k linear Pot      </code></p>
<p class="sw left"><code><strong>SerialWombatAnalogInput</strong></code><code> temperatureSensor(sw6B);</code></p>
<p class="sw left"><code>// This example is explained in a video tutorial at: </code><code><u>https://youtu.be/_EKlrEVaEhg</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  { </code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw6B</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code> 0x6B); </code><code>//Initialize the Serial Wombat library to use the primary I2C port, SerialWombat is address 6C</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  leftPot</code><code>.</code><code>begin</code><code>(0);</code></p>
<p class="sw left"><code>  rightPot</code><code>.</code><code>begin</code><code>(1);</code></p>
<p class="sw left"><code>  temperatureSensor</code><code>.</code><code>begin</code><code>(2</code><code>,</code><code>64</code><code>,</code><code>65417); </code><code>// Wombat pin 2, average 64 samples, .5 Hz Low Pass filter</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;Source V: &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code>uint16_t</code><code> supplyVoltage </code><code>=</code><code> sw6C</code><code>.</code><code>readSupplyVoltage_mV</code><code>();</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(supplyVoltage );</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;mV      Left Pot: &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(leftPot</code><code>.</code><code>readCounts</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code>uint16_t</code><code> leftVoltage </code><code>=</code><code> leftPot</code><code>.</code><code>readVoltage_mV</code><code>();</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(leftVoltage);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;mV      Right Pot:&quot;</code><code>);</code></p>
<p class="sw left"><code> </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(rightPot</code><code>.</code><code>readCounts</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);</code></p>
<p class="sw left"><code>   </code><code>uint16_t</code><code> rightVoltage </code><code>=</code><code> rightPot</code><code>.</code><code>readVoltage_mV</code><code>();</code></p>
<p class="sw left"><code>   </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(rightVoltage);</code></p>
<p class="sw left"><code>   </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;mV      T:&quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(temperatureSensor</code><code>.</code><code>readCounts</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(temperatureSensor</code><code>.</code><code>readVoltage_mV</code><code>());</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot;mV &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code>float</code><code> tempSensor_mV </code><code>=</code><code> temperatureSensor</code><code>.</code><code>readAveraged_mV</code><code>();</code></p>
<p class="sw left"><code>  </code><code>//See datasheet for TMP36 Temperature sensor for conversion</code></p>
<p class="sw left"><code>   </code><code>float</code><code> temperature </code><code>=</code><code> (tempSensor_mV </code><code>-</code><code> 750) </code><code>/</code><code> 10.0 </code><code>+</code><code> 25;</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(temperature);</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>print</code><code>(</code><code>&quot; deg C &quot;</code><code>);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>println</code><code>();</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(200);</code></p>
<p class="sw left"><code>}</code></p>
</div>
