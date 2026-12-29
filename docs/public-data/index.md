---
title: Serial Wombat Public Data Sources
---

<div class="guide">
<h1 id="h.rveiqb57hac3">Serial Wombat Public Data Sources</h1>
<p class="sw left">The Serial Wombat chip provides pin reading and writing and pin-to-pin interaction through unsigned 16-bit numbers (0 to 65535, or 0 to 0xFFFF in hexadecimal).</p>
<p class="sw left">The concept of 0 to 65535 representing the full range of available variation is central to the philosophy and architecture of the Serial Wombat 8B and 18AB chips.  By expressing all inputs and outputs in these terms (where possible) the Serial Wombat Chip abstracts inputs and outputs to all mean the same thing.  Some values are represented in absolute units (such as temperature, resistance, time and voltage), but most others are proportional.</p>
<p class="sw left">For instance, the position of a servo is represented by a range of 0 to 65535.  0 means the furthest possible location in one direction, and 65535 means the furthest possible location in the other.  Different servos may require different pulse widths to reach their furthest operation in each direction, but that is abstracted at the lowest level when the pin mode is initialized.  That way a standard 50Hz signal servo can be controlled in the same way as a high frequency servo that requires a 333Hz update rate, despite the fact that the pulse width for each is much different.  </p>
<p class="sw left">The ability to scale inputs and outputs through the Processed input and Scaled Output pin mode capabilities provides higher abstraction capabilities.  For instance, a given servo may move 185 degrees when provided with a pulses that range from 500uS to 2500uS.  However, the available range of motion may be reduced if this servo is installed as a “wrist” in a robot arm, in which case, the range of motion might be reduced to 110 degrees between 30 and 140 degrees.  In this case, the servo’s Scaled Output scaling function could be used to scale a value of 0-65535 to 30-140 degrees, which would then be converted to appropriate pulse outputs.   This would allow an analog potentiometer (which outputs from 0 to 65535) to control the robot arm’s wrist directly, using the full range of the potentiometer to control the robot wrist in only its range of motion.  </p>
<p class="sw left">In another example, a pin configured for pulse measurement mode and connected to an R/C receiver might read input pulses that range from 750uS to 2250uS.  Using the input processing </p>
<p class="sw left">This concept is why the Serial Wombat 4B, 8B  and 18AB chips provide A/D conversion results in 0 to 65535 ranges rather than 0-1023 or 0-4095 for 10- and 12-bit conversions.  This method has a number of interesting side effects:</p>
<ol start="1">
<li> A PWM output (with a duty cycle of 0-65535) will produce an analog input reading equal to the PWM setting if filtered and fed back to an analog input pin.</li>
<li>Serial Wombat 18AB a/d conversion and Serial Wombat 4B a/d conversion results are directly comparable.  The SW18AB version is more precise, but scaled the same (assuming equal Vdd values).</li>
</ol>
<p class="sw left">Each pin outputs one 16-bit unsigned value as its public data.  This value is updated by the pin mode’s state machine.  In some cases updates are as frequent as every 1mS, and in others updates come when new measurements are complete.</p>
<p class="sw left">Some pin modes allow a choice of what measurement becomes that pin’s public data.  For instance, the pulse measurement mode can output the latest high time, low time, period, or frequency as its public data.  Duty cycle would be relevant when reading a PWM signal, period would be relevant when reading the speed of a motor feedback, and high-time would be relevant when reading pulses from a servo controller or Radio Control radio receiver.</p>
<p class="sw left">Other system wide pieces of public data are available in addition to public data provided by each pin state machine.</p>
<p class="sw left"><strong>Pin Mode Public Data and Meanings</strong></p>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin mode</p></td><td><p class="sw left">0x0000 Meaning</p></td><td><p class="sw left">0x8000 (32768) meaning</p></td><td><p class="sw left">0xFFFF (65535) meaning</p></td></tr><tr><td><p class="sw left">Digital input</p></td><td><p class="sw left">Low (input or output)</p></td><td><p class="sw left">High (Output)</p></td><td><p class="sw left">High (input or output)</p></td></tr><tr><td><p class="sw left">Analog Input</p></td><td><p class="sw left">Vss</p></td><td><p class="sw left">(Vdd + Vss) / 2</p></td><td><p class="sw left">Vdd</p></td></tr><tr><td><p class="sw left">PWM</p></td><td><p class="sw left">Off</p></td><td><p class="sw left">50% duty cycle</p></td><td><p class="sw left">100% On</p></td></tr><tr><td><p class="sw left">H Bridge</p></td><td><p class="sw left">100% duty cycle negative direction</p></td><td><p class="sw left">Off</p></td><td><p class="sw left">100% duty cycle positive direction</p></td></tr><tr><td><p class="sw left">Servo</p></td><td><p class="sw left">Full counter Clockwise</p></td><td><p class="sw left">Centered</p></td><td><p class="sw left">Full Clockwise</p></td></tr><tr><td><p class="sw left">Frequency output</p></td><td><p class="sw left">Off</p></td><td><p class="sw left">32768 Hz</p></td><td><p class="sw left">65535 Hz</p></td></tr></tbody></table></div>
<h2 id="h.1788tt104aso">Public Data Sources:</h2>
<h3 id="h.8lovse1gquc6">SW_DATA_SOURCE_INCREMENTING_NUMBER(65)</h3>
<p class="sw left">An number that increments each time it is accessed.</p>
<h3 id="h.uo64c5tmx1qs">SW_DATA_SOURCE_1024mvCounts(66)</h3>
<p class="sw left">The number of ADC counts that result from a 1.024V reading</p>
<h3 id="h.x0dpo44yyhv">SW_DATA_SOURCE_FRAMES_RUN_LSW(67)</h3>
<p class="sw left">The number of frames run since reset, least significant 16 bits</p>
<h3 id="h.rsnggti61cul">SW_DATA_SOURCE_FRAMES_RUN_MSW(68)</h3>
<p class="sw left">The number of frames run since reset, most significant 16 bits</p>
<h3 id="h.dpy7pefhhy5">SW_DATA_SOURCE_OVERRUN_FRAMES(69)</h3>
<p class="sw left">The number of frames that ran more than 1mS</p>
<h3 id="h.kfo0toj98hob">SW_DATA_SOURCE_TEMPERATURE(70)</h3>
<p class="sw left">The internal core temperature expressed in 100ths deg C</p>
<h3 id="h.8axepmf1p6q4">SW_DATA_SOURCE_PACKETS_RECEIVED(71)</h3>
<p class="sw left">The number of incoming command packets that have been processed since reset (rolls over at 65535)</p>
<h3 id="h.626ghu7kqw71">SW_DATA_SOURCE_ERRORS(72)</h3>
<p class="sw left">The number of incoming packets that have caused errors since reset (rolls over at 65535)  </p>
<h3 id="h.xsnj24o9q6ma">SW_DATA_SOURCE_FRAMES_DROPPED(73)</h3>
<p class="sw left">The number of times since reset that a frame ran so far behind that it crossed two subsequent 1ms boundaries, causing a permanent lost frame</p>
<h3 id="h.8l8te0eh7xak">SW_DATA_SOURCE_SYSTEM_UTILIZATION(74)</h3>
<p class="sw left">A number between 0 and 65535 that scales to the average length of pin processing frames between 0 and 1000mS</p>
<h3 id="h.p6s8y76e5mat">SW_DATA_SOURCE_VCC_mVOLTS(75)</h3>
<p class="sw left">The system source voltage in mV</p>
<h3 id="h.4ewgk8c4xf9c">SW_DATA_SOURCE_VBG_COUNTS_VS_VREF(76)</h3>
<p class="sw left">A/D conversion of VBG against VRef .  Used for mfg calibration</p>
<h3 id="h.45v640yyjziv">SW_DATA_SOURCE_RESET_REGISTER(77)</h3>
<p class="sw left">Hardware dependent reset reason register contents</p>
<h3 id="h.cd5rfgohqav2">SW_DATA_SOURCE_LFSR(78)</h3>
<p class="sw left">A Linear FeedBack Shift register (32,7,5,3,2,1) based pseudo-random number generator</p>
<h3 id="h.cuwje2yhshb3">SW_DATA_SOURCE_PIN_0_MV(100)</h3>
<p class="sw left">The public data of Pin 0 expressed as mV.  Only applicable to Analog Input mode</p>
<p class="sw left">mode</p>
<h3 id="h.spjbnljl92n">SW_DATA_SOURCE_2HZ_SQUARE(164)</h3>
<p class="sw left">Square wave that alternates between 0 and 65535 every 256 frames</p>
<h3 id="h.xnsdg8xw1kwm">SW_DATA_SOURCE_2HZ_SAW(165)</h3>
<p class="sw left">Sawtooth wave that goes from  0 to 65535 to 0 every  512 frames</p>
<h3 id="h.oykuo4c4m32w">SW_DATA_SOURCE_1HZ_SQUARE(167)</h3>
<p class="sw left">Square wave that alternates between 0 and 65535 every 512 frames</p>
<h3 id="h.z9c6t7t5ok8">SW_DATA_SOURCE_1HZ_SAW(168)</h3>
<p class="sw left">Sawtooth wave that goes from  0 to 65535 to 0 every  1024 frames</p>
<h3 id="h.eh4v19iisxg">SW_DATA_SOURCE_2SEC_SQUARE(170)</h3>
<p class="sw left">Square wave that alternates between 0 and 65535 every 1024 frames</p>
<h3 id="h.pvaajwi30267">SW_DATA_SOURCE_2SEC_SAW(171)</h3>
<p class="sw left">Sawtooth wave that goes from  0 to 65535 to 0 every  2048 frames</p>
<h3 id="h.7dq539s54u7u">SW_DATA_SOURCE_8SEC_SQUARE(173)</h3>
<p class="sw left">Square wave that alternates between 0 and 65535 every 4096 frames</p>
<h3 id="h.ngr6k911987l">SW_DATA_SOURCE_8SEC_SAW(174)</h3>
<p class="sw left">Sawtooth wave that goes from  0 to 65535 to 0 every  8192 frames</p>
<h3 id="h.77hn9vmx2tr9">SW_DATA_SOURCE_65SEC_SQUARE(176)</h3>
<p class="sw left">Square wave that alternates between 0 and 65535 every 32768 frames</p>
<h3 id="h.p49t0vjfvrpm">SW_DATA_SOURCE_65SEC_SAW(177)</h3>
<p class="sw left">Sawtooth wave that goes from  0 to 65535 to 0 every  65536 frames</p>
</div>
