---
title: Servo Output Pin Mode
---

<div class="guide">
<h1 id="h.brdl3sxhw9g3">Servo Output Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Servo Output</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">3</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any (enhanced  resolution on  SW18AB  pins that are enhanced digital performance)</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed (No Scaled Output Processing)</p></td><td><p class="sw left">Hardware Pulse Generation:  0.5%</p><p class="sw left">DMA Pulse Generation:  0.8%</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Some Builds including Default</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo__18_a_b.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_servo__18_a_b.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://www.youtube.com/watch?v=WiciAtS1ng0"><u>https://www.youtube.com/watch?v=WiciAtS1ng0</u></a> (Serial Wombat 4B chip equivalent pin mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources (SW18AB)</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">Resolution of pulses degrades from sub-microsecond to 17uS.</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat 18AB chip can drive up to 18 standard RC servos simultaneously.  Up to 6 servos can be driven with sub-microsecond precision, and the remaining 12 with 17uS precision  (Comparable to Arduino Uno precision).  What pins are what precision depends on the order in which they are initialized.  See the <a href="../timing-resource-manager/"><u>Timing Resource Manager section</u></a> for more information.</p>
<p class="sw left">The Serial Wombat 8B chip can drive up to 8 standard RC servos simultaneously with 17uS precision (Comparable to Arduino Uno precision).</p>
<p class="sw left">The Servo pin mode outputs a pulse every 20mS.   The minimum and maximum pulse lengths are specified when the pin mode is initialized (544uS and 2400uS maximum by default).</p>
<p class="sw left">The host then provides a 16 bit value between 0 and 65535 which scales the pulse between minimum and maximum length.  </p>
<p class="sw left">A reverse option can be specified at initialization which causes 0 to generate a maximum length pulse, and 65535 to generate a minimum length pulse.  This is useful to make operation intuitive in cases where the servo moves opposite of what “feels” like the natural direction for an increasing value.</p>
<p class="sw left">The Serial Wombat 18AB can position a servo based either on a position commanded by the host, or by constantly adjusting the servo input based on another Serial Wombat 18AB pin’s 16 bit Public Data.</p>
<p class="sw left">The Serial Wombat 18AB Servo pin mode implements the Scaled Output Pin Mode extension set of standardized output processing functions.  This is useful when adjusting the Servo’s position based on another pin’s Public Data value.  The Scaled Output Pin Mode extension can scale the input value, invert the input, limit the rate of change of the output, filter the output, control the output via hysteresis, control the output via PID control, and scale the final output.  See the <a href="../scaled-output-pin-modes/"><u>Scaled Output Pin Mode section</u></a> for more information.</p>
<p class="sw left">The Arduino class which wraps this functionality also provides an Arduino compatible interface which takes a value of 0 to 180 rather than 0 to 65535 to scale between minimum and maximum pulses.</p>
<p class="sw left">A video demonstrating the Servo pin mode on the Serial Wombat 4B is available here:</p>
<p class="sw left"><a href="https://www.youtube.com/watch?v=WiciAtS1ng0"><u>https://www.youtube.com/watch?v=WiciAtS1ng0</u></a></p>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../assets/8056cfdd5bca1c4163d20eab.png"></p>
<p class="sw left">Here’s an Arduino example of the Servo pin mode from the Arduino library examples which declares two servos and controls one using the 16 bit interface, and the other using the Arduino compatible interface.</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;    </code><code>//Declare a Serial Wombat chip</code></p>
<p class="sw left"><code><strong>SerialWombatServo</strong></code><code> ContinuousServo(sw);  </code><code>// Declare a Servo on pin 2 of Serial Wombat sw</code></p>
<p class="sw left"><code><strong>SerialWombatServo</strong></code><code> StandardServo(sw);   </code><code>// Declare a Servo on pin 3 of Serial Wombat sw</code></p>
<p class="sw left"><code>// A video tutorial is available which explains this example in detail at: </code><code><u>https://youtu.be/WiciAtS1ng0</u></code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code> </code></p>
<p class="sw left"><code>  {</code><code>//I2C Initialization</code></p>
<p class="sw left"><code>    </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>    sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6B);  </code><code>//Initialize the Serial Wombat library to use the primary I2C port, This SerialWombat&#x27;s address is 6B.</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>  ContinuousServo</code><code>.</code><code>attach</code><code>(2</code><code>,</code><code>500</code><code>,</code><code>2500</code><code>,</code><code>true</code><code>); </code><code>// Initialize a servo on pin 2, 500uS minimum pulse, 2500 us Maximum pulse, reversed</code></p>
<p class="sw left"><code>  StandardServo</code><code>.</code><code>attach</code><code>(0);  </code><code>// Initialize a servo on pin 0 using Arduino equivalent default values</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code>// put your main code here, to run repeatedly:</code></p>
<p class="sw left"><code>  ContinuousServo</code><code>.</code><code>write</code><code>(30);       </code><code>// Takes a number from 0 to 180</code></p>
<p class="sw left"><code>  StandardServo</code><code>.</code><code>write16bit</code><code>(5500);  </code><code>// Takes a number from 0 to 65535:  Higher resolution</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(5000);</code></p>
<p class="sw left"><code>  ContinuousServo</code><code>.</code><code>write</code><code>(140);</code></p>
<p class="sw left"><code>  StandardServo</code><code>.</code><code>write16bit</code><code>(50000);</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(5000);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>}</code></p>
</div>
