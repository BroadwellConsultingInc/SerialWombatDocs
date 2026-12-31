---
title: WS2812 RGB LED Pin Mode (SW18AB only)
---

<div class="guide">
<h1 id="h.2qouir1xmhjb">WS2812 RGB LED Pin Mode (SW18AB only)</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">WS2812</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">12</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Enhanced Digital Performance</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">5% (varies by configuration)</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_w_s2812.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_w_s2812.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/WoXvLBJFpXk"><u>https://youtu.be/WoXvLBJFpXk</u></a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No </p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A </p></td></tr></tbody></table></div>
<p class="sw left">A pin mode for controlling a WS2812 or compatible RGB LED array from  a Serial Wombat pin</p>
<p class="sw left">This class is only supported on the Serial Wombat SW18AB chip. </p>
<p class="sw left">This class controls a State Machine driven driver for a WS2812 compatible RGB LED string.</p>
<p class="sw left">The Serial Wombat WS2812 driver can be configured in a number of ways:</p>
<ul>
<li>The driver lights up the LEDs one at a time in sequence (intended for initial testing and led sequence verification)</li>
<li>The driver shows colors as commanded by the host</li>
<li>The driver cycles through arrays of colors at a specified rate</li>
<li>The driver shows a two-color bar graph based on a pin’s 16 bit public data.</li>
</ul>
<p class="sw left">See the available examples in the Arduino/Python/C# Libraries for usage.</p>
<p class="sw left">Note!   Different WS2812 pcbs behave differently based on how the manufacturer routed the LEDs on the PCB Board.  For instance a square 4x4 matrix may not light in the order expected.  This is not an issue with the Serial Wombat pin mode.</p>
<p class="sw left">Warning: An array of WS2812 LEDs can pull lots of current.  Lighting multiple LEDs at full brightness may consume more power than your supply can provide, causing the system voltage to become unstable.  An unstable system voltage can cause unreliable operation of the Serial Wombat chip.</p>
<p class="sw left">The Serial Wombat WS2812 driver is extremely efficient in terms of processor time since it uses</p>
<p class="sw left">the PIC24FJ256GA702&#x27;s DMA and SPI hardware to generate the WS2812 signal.  This allows the Serial Wombat firmware to easily clock out WS2812 signals while doing other things.  However, this method is very RAM intensive, requiring about 50 bytes of ram for each LED. </p>
<p class="sw left">The RAM used for buffering this signal is stored in the <a href="../../serial-wombat-18ab-and-8b-user-ram-buffer/"><u>User RAM Buffer</u></a>, an array available for the user to allocate to various PIN modes&#x27; uses (see User RAM Buffer for more information).  In Version 2.1.0 of the Serial Wombat 18AB firmware there is 8k of RAM allocated to User RAM Buffer, allowing about 160 LEDs to be used if all RAM is allocated to the WS2812 pin.  </p>
<p class="sw left">A number of frames to be shown in rotation with configurable delays in between can also be stored in the User Buffer.  This is in addition to the rendering buffer.  Each animation frame requires</p>
<p class="sw left">2+3*NumberOfLEDs bytes.</p>
<p class="sw left">The Update rate is variable with the number of LEDs so that rendering of colors into the User Buffer is spread across multiple Serial Wombat 1mS execution frames.  The LEDs will be updated approximately every X mS, where X is the number of LEDs plus 20.</p>
<p class="sw left">This pin mode requires access to the Serial Wombat 18AB’s DMA Channel 5 and SPI internal peripherals.  LED clock-out will be delayed if these resources are not available.</p>
<p class="sw left">A tutorial is available here:</p>
<p class="sw left"><a href="https://youtu.be/WoXvLBJFpXk"><img loading="lazy" width="480" alt="" src="../../assets/6bf5b749e7a2a6a0683cda5d.png"></a></p>
<p class="sw left"><a href="https://youtu.be/WoXvLBJFpXk"><u>https://youtu.be/WoXvLBJFpXk</u></a></p>
<p class="sw left">The following is an example of a Serial Wombat 18AB chip creating a “Stop Light” style animation on a 3 LED WS2812 LED strip.   The Serial Wombat chip updates the LEDs automatically in a pattern without additional instructions from the host.</p>
<p class="sw left"><code>#include</code><code> </code><code>&quot;SerialWombat.h&quot;</code></p>
<p class="sw left"><code>/*</code></p>
<p class="sw left"><code>This example shows how to initialize an animation on a strip/board of WS2812b or equivalent LEDs.  This sketch uses</code></p>
<p class="sw left"><code>the SerialWombat18AB&#x27;s SerialWombatWS2812 class to configure a pin to drive the LEDs.  The</code></p>
<p class="sw left"><code>selected pin must be an enhanced performance pin.</code></p>
<p class="sw left"><code>When executed this sketch will download 3 frames of 3 leds each to the Serial Wombat chip&#x27;s user buffer area.  It will cycle the frames</code></p>
<p class="sw left"><code>out to the WS2812 LED array and delay between each frame based on a specified per-frame delay.  In this example a Green/Yellow/Red</code></p>
<p class="sw left"><code>traffic light will be simulated, with red and green on for 5 seconds each, and yellow on for 1 second.</code></p>
<p class="sw left"><code>Change the WS2812_PIN below to fit your circuit.</code></p>
<p class="sw left"><code>A video demonstrating the use of the WS2812b pin mode on the Serial Wombat 18AB chip is available at:</code></p>
<p class="sw left"><code>//TODO</code></p>
<p class="sw left"><code>Documentation for the SerialWombatTM1637 Arduino class is available at:</code></p>
<p class="sw left"><code><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_w_s2812.html#details</u></code></p>
<p class="sw left"><code>*/</code></p>
<p class="sw left"><code>SerialWombat sw;</code></p>
<p class="sw left"><code><strong>SerialWombatWS2812</strong></code><code> ws2812(sw);</code></p>
<p class="sw left"><code>#define</code><code> WS2812_PIN 15  </code><code>// Must be an enhanced performance pin: 0,1,2,3,4,7,9,10-19</code></p>
<p class="sw left"><code>#define</code><code> NUMBER_OF_LEDS 3</code></p>
<p class="sw left"><code>#define</code><code> WS2812_USER_BUFFER_INDEX 0x0000  </code><code>// Set this to an index into the on-chip user buffer.  Can&#x27;t overlap with area used by other pins.</code></p>
<p class="sw left"><code>// Define colors.  prefix them with SW_ so we don&#x27;t conflict with any other libraries, such as a graphic display library.</code></p>
<p class="sw left"><code>#define</code><code> SW_RED 0x000F0000   </code><code>// Red, changed from 0x00FF0000 to reduce power</code></p>
<p class="sw left"><code>#define</code><code> SW_GREEN 0x0000F00</code></p>
<p class="sw left"><code>#define</code><code> SW_WHITE 0x000F0F0F</code></p>
<p class="sw left"><code>#define</code><code> SW_YELLOW 0x000F0F00</code></p>
<p class="sw left"><code>#define</code><code> SW_BLUE 0x0000000F</code></p>
<p class="sw left"><code>#define</code><code> SW_OFF 0x00000000</code></p>
<p class="sw left"><code>#define</code><code> SW_PURPLE 0x000F000F</code></p>
<p class="sw left"><code>#define</code><code> NUMBER_OF_FRAMES 3</code></p>
<p class="sw left"><code>uint32_t</code><code> Frames[NUMBER_OF_LEDS][NUMBER_OF_FRAMES] </code><code>=</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    {SW_OFF</code><code>,</code><code>SW_OFF</code><code>,</code><code>SW_GREEN}</code><code>,</code></p>
<p class="sw left"><code>    {SW_OFF</code><code>,</code><code>SW_YELLOW</code><code>,</code><code>SW_OFF}</code><code>,</code></p>
<p class="sw left"><code>    {SW_RED</code><code>,</code><code>SW_OFF</code><code>,</code><code>SW_OFF}</code><code>,</code></p>
<p class="sw left"><code>};</code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// put your setup code here, to run once:</code></p>
<p class="sw left"><code>  </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(500);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  </code><code>uint8_t</code><code> i2cAddress </code><code>=</code><code> sw</code><code>.</code><code>find</code><code>();</code></p>
<p class="sw left"><code>  </code><code>if</code><code> (i2cAddress </code><code>==</code><code> 0) { showNotFoundError(); </code><code>while</code><code>(1){</code><code>delay</code><code>(100);}}</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>  sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>i2cAddress);</code></p>
<p class="sw left"><code>  ws2812</code><code>.</code><code>begin</code><code>(WS2812_PIN</code><code>,</code><code>  </code><code>// The Pin connected to WS2812 array</code></p>
<p class="sw left"><code>    NUMBER_OF_LEDS</code><code>,</code><code>         </code><code>// The number of LEDs being used</code></p>
<p class="sw left"><code>    WS2812_USER_BUFFER_INDEX);  </code><code>// A location in the Serial Wombat chip&#x27;s user RAM area where LED output signals will be buffered</code></p>
<p class="sw left"><code>    </code><code>int16_t</code><code> offset </code><code>=</code><code> ws2812</code><code>.</code><code>readBufferSize</code><code>();  </code><code>// We have a second location in the Serial Wombat chip&#x27;s user buffer.  This is where</code></p>
<p class="sw left"><code>                                               </code><code>// The animation frames are stored.  The readBufferSize() method gets the length of</code></p>
<p class="sw left"><code>                                               </code><code>// buffer used by the configured number of LEDs.</code></p>
<p class="sw left"><code>    ws2812</code><code>.</code><code>writeAnimationUserBufferIndex</code><code>(WS2812_USER_BUFFER_INDEX </code><code>+</code><code> offset</code><code>,</code><code>  </code><code>// Location in memory to store the animation frames, after the main WS2812 buffer</code></p>
<p class="sw left"><code>                                        NUMBER_OF_FRAMES       </code><code>// Number of frames</code></p>
<p class="sw left"><code>                                        );</code></p>
<p class="sw left"><code>    </code><code>for</code><code> (</code><code>int</code><code> i </code><code>=</code><code> 0; i </code><code>&lt;</code><code> NUMBER_OF_FRAMES; </code><code>++</code><code>i)</code></p>
<p class="sw left"><code>    {</code></p>
<p class="sw left"><code>       ws2812</code><code>.</code><code>writeAnimationFrame</code><code>(i</code><code>,</code><code>Frames[i]);    </code><code>// Transfer the frame to the animation buffer on the Serial Wombat chip</code></p>
<p class="sw left"><code>       ws2812</code><code>.</code><code>writeAnimationFrameDelay</code><code>(i</code><code>,</code><code>5000);</code><code>// Initalize All Frames 5000 mS delay</code></p>
<p class="sw left"><code>    }</code></p>
<p class="sw left"><code>    </code></p>
<p class="sw left"><code>    ws2812</code><code>.</code><code>writeAnimationFrameDelay</code><code>(1</code><code>,</code><code>1000);</code><code>//Make the yellow frame (index 1 )  only 1000 mS instead of 5000.</code></p>
<p class="sw left"><code>    ws2812</code><code>.</code><code>writeMode</code><code>(</code><code>ws2812ModeAnimation</code><code>);</code></p>
<p class="sw left"><code>  </code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>// No code in here.  The Serial Wombat chip handles generating the LED sequence with no additional </code></p>
<p class="sw left"><code>  </code><code>// help from the Arduino.  In fact, you could unplug the I2C lines and it would continue working until</code></p>
<p class="sw left"><code>  </code><code>// powered down.</code></p>
<p class="sw left"><code>}</code></p>
</div>
