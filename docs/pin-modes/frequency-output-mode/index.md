---
title: Frequency Output mode
---

<div class="guide">
<h1 id="h.zdvirrr2tphw">Frequency Output mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Frequency Output</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">36</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any pin can be used with 17uS resolution.  Enhanced Digital Performance increases resolution on Serial Wombat 18AB.  </p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Default, Front Panel builds</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Minimal</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left">https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_frequency_output__18_a_b.html</p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">https://youtu.be/QyboKB7tHkI</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">Yes</p></td></tr></tbody></table></div>
<p class="sw left">Serial Wombat 18AB P WM outputs are driven either by hardware peripherals or by a DMA based software PWM scheme.  Up to 6 hardware PWM outputs are available</p>
<p class="sw left">on Enhanced Digital Performance pins (0-4,7,9-19).  The first six Enhanced Digital</p>
<p class="sw left">Performance pins configured after reset will claim hardware resources.  Any additional</p>
<p class="sw left">pins configured for Frequency output will use DMA based output.  Hardware capable pins can </p>
<p class="sw left">generate high resolution signals up to about 100kHz.  DMA based output is limited</p>
<p class="sw left">to transitions every 17uS, so a 1kHz output will have about 6 bits of resolution and</p>
<p class="sw left">a 100 Hz output will have about 9 bit resolution.  Since the DMA runs at only 57600 Hz, </p>
<p class="sw left">frequency accuracy will suffer on DMA pins as frequency increases, unless the desired frequency is an integer divisor of 57600.</p>
<p class="sw left">Each pin can output a different frequency.</p>
<p class="sw left">For very slow signals (under 20 Hz) the low frequency option should be used.  Otherwise these signals cannot be generated.  The low frequency option works on a mS rather than uS timer, so its resolution becomes increasingly poor at higher frequencies, but may be useful for applications such as simulation of speedometers or tachometers which operate at relatively low frequencies.</p>
<p class="sw left">Note that a single very high speed frequency output is available on the Serial Wombat 18AB through the High Speed Clock Output function.</p>
</div>
