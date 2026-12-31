---
title: Matrix Keypad Pin mode
---

<div class="guide">
<h1 id="h.b7rzb5n8rfq9">Matrix Keypad Pin mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Matrix Keypad</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">15</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">no</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Matrix Keypad Build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Less than 1%</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_matrix_keypad.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_matrix_keypad.html</u></a></p><p class="sw left">And</p><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_matrix_button.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_matrix_button.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/hxLda6lBWNg"><u>https://youtu.be/hxLda6lBWNg</u></a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No </p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A </p></td></tr></tbody></table></div>
<p class="sw left">The  Serial Wombat Matrix Keypad mode implements a state machine that uses multiple pins to  scan matrix keypads up to 4x4</p>
<p class="sw left">This class allows the user to declare up to 4 row and 4 column pins which are strobed continuously to read up to 16 buttons.  The Serial Wombat chip&#x27;s internal pull-up resistors are used so no additional hardware is necessary.  Standard matrix keypads can be attached directly to the Serial Wombat chip pins.</p>
<p class="sw left">All Serial Wombat 18AB chip pins can be used in any combination or order.</p>
<p class="sw left">Results can be returned to the host as a binary 16 bit number indicating the state of 16 buttons, </p>
<p class="sw left">as an index indicating which button is currently pressed (0 for Col 0 Row 0,  3 for Col 3 Row 3 and 12 for Col 0 Row 3), or as ASCII values which assume a standard keypad layout.</p>
<p class="sw left">Index mode:</p>
<p class="sw left"><code>|0  1  2  3 |</code></p>
<p class="sw left"><code>|4  5  6  7 |</code></p>
<p class="sw left"><code>|8  9  10 11|</code></p>
<p class="sw left"><code>|12 13 14 15|</code></p>
<p class="sw left">With 16 being used for no current press, depending on mode setting</p>
<p class="sw left">Ascii Mode:</p>
<p class="sw left"><code>|1 2 3 A|</code></p>
<p class="sw left"><code>|4 5 6 B|</code></p>
<p class="sw left"><code>|7 8 9 C|</code></p>
<p class="sw left"><code>|* 0 # D|</code></p>
<p class="sw left">Note that the key indexes remain the same regardless of how many rows and columns are enabled.</p>
<p class="sw left">An internal translation table can be configured to modify what ASCII value is associated with what key index.</p>
<p class="sw left">The wrapper class under Arduino inherits from the Arduino Stream class, so queued keypad presses can be read like a Serial port.</p>
<p class="sw left">The Serial Wombat 18AB firmware also keeps track of button transition counts and time since last transition for all 16 buttons.  In this way each key of the keypad can be treated equivalently to a SerialWombatDebouncedInput class when encapsulated in a SerialWombatMatrixInput class.  See the documentation on this class and Arduino examples for details.</p>
<p class="sw left">The 16 Bit public data presented internally to other Serial Wombat pins and through the SerialWombatChip.readPublicData method can be configured to present the binary state of 16 buttons, the last button index pressed, the last button index pressed or 16 if no button is pressed, or ASCII of last button pressed.  The<a href="../pulse-on-change-pin-mode/"><u> Pulse On Change pin mode</u></a> can be combined with the Matrix Keypad class to beep or blink an LED when a key is pressed.</p>
<p class="sw left">A Tutorial video is available:</p>
<p class="sw left"><a href="https://youtu.be/hxLda6lBWNg"><img loading="lazy" width="480" alt="" src="../../assets/f274129a2e849b492784778f.png"></a></p>
<p class="sw left"><a href="https://youtu.be/hxLda6lBWNg"><u>https://youtu.be/hxLda6lBWNg</u></a></p>
<p class="sw left">The following is an example of a 16 key matrix keypad begin read in ASCII mode under Arduino:</p>
<p class="sw left"><code>#include</code><code> </code><code>&lt;</code><code>SerialWombat</code><code>.</code><code>h</code><code>&gt;</code></p>
<p class="sw left"><code>/*</code></p>
<p class="sw left"><code>This example shows how to initialize a 16 key, 8 pin 4x4 matrix keypad using the </code></p>
<p class="sw left"><code>Serial Wombat 18AB chip&#x27;sSerialWombatMatrixKeypad class.</code></p>
<p class="sw left"><code>This example shows how to treat the matrix keypad as a stream input </code></p>
<p class="sw left"><code>so that it can be treated as if keypresses are Serial Input</code></p>
<p class="sw left"><code>Note that firmware versions prior to 2.0.7 have a bug that may cause slow recognition of</code></p>
<p class="sw left"><code>button presses.</code></p>
<p class="sw left"><code>This example assumes a 4x4 keypad attached with rows connected to pins 10,11,12,13 </code></p>
<p class="sw left"><code>and columns attached to pins 16,17,18,19 .  This can be changed in the keypad.begin </code></p>
<p class="sw left"><code>statement to fit your circuit.</code></p>
<p class="sw left"><code>This example uses default modes for the SerialWombatMatrixKeypad.  The default values </code></p>
<p class="sw left"><code>send ASCII to the queue assuming a standard </code></p>
<p class="sw left"><code>123A</code></p>
<p class="sw left"><code>456B</code></p>
<p class="sw left"><code>789C</code></p>
<p class="sw left"><code>*0#D</code></p>
<p class="sw left"><code>keypad format.   See the pin mode documentation (link below) for more information on the </code></p>
<p class="sw left"><code>possible buffer and queue modes It is assumed that the Serial Wombat chip is at I2C </code></p>
<p class="sw left"><code>address 0x6B.</code></p>
<p class="sw left"><code>A video demonstrating the use of the SerialWombatMatrixKeypad class on the Serial Wombat 18AB chip is available at:</code></p>
<p class="sw left"><code><u>https://youtu.be/hxLda6lBWNg</u></code></p>
<p class="sw left"><code>*/</code></p>
<p class="sw left"><code><strong>SerialWombatChip</strong></code><code> sw;</code></p>
<p class="sw left"><code><strong>SerialWombatMatrixKeypad</strong></code><code> keypad(SW6B);</code></p>
<p class="sw left"><code>void</code><code> </code><code>setup</code><code>() {</code></p>
<p class="sw left"><code>  </code><code><strong>Serial</strong></code><code>.</code><code>begin</code><code>(115200);</code></p>
<p class="sw left"><code>  </code><code>Wire</code><code>.</code><code>begin</code><code>();</code></p>
<p class="sw left"><code>  </code><code>delay</code><code>(100);</code></p>
<p class="sw left"><code>  sw</code><code>.</code><code>begin</code><code>(</code><code>Wire</code><code>,</code><code>0x6B);</code></p>
<p class="sw left"><code>  keypad</code><code>.</code><code>begin</code><code>(10</code><code>,</code><code> </code><code>// Command pin, typically the same as the row0 pin</code></p>
<p class="sw left"><code>  10</code><code>,</code><code> </code><code>//row 0</code></p>
<p class="sw left"><code>  11</code><code>,</code><code> </code><code>// row 1</code></p>
<p class="sw left"><code>  12</code><code>,</code><code> </code><code>// row 2</code></p>
<p class="sw left"><code>  13</code><code>,</code><code> </code><code>// row 3</code></p>
<p class="sw left"><code>  16</code><code>,</code><code> </code><code>// column 0</code></p>
<p class="sw left"><code>  17</code><code>,</code><code> </code><code>// column 1</code></p>
<p class="sw left"><code>  18</code><code>,</code><code> </code><code>// column 2</code></p>
<p class="sw left"><code>  19); </code><code>// column 3</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void</code><code> </code><code>loop</code><code>() {</code></p>
<p class="sw left"><code>  </code><code>int</code><code> i </code><code>=</code><code> keypad</code><code>.</code><code>read</code><code>();  </code><code>// returns a byte, or -1 if no value is avaialble</code></p>
<p class="sw left"><code>  </code><code>if</code><code> (i </code><code>&gt;</code><code>0)</code></p>
<p class="sw left"><code>  {</code></p>
<p class="sw left"><code>    </code><code><strong>Serial</strong></code><code>.</code><code>write</code><code>((</code><code>char</code><code>)i);  </code><code>// We got a keypress.  Dump it to the Serial Terminal</code></p>
<p class="sw left"><code>  }</code></p>
<p class="sw left"><code>}</code></p>
</div>
