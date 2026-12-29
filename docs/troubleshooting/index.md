---
title: Troubleshooting
---

<div class="guide">
<h1 id="h.cr1jvsmivdab">Troubleshooting</h1>
<h2 id="h.uxjgbha52vyd">Step 1:  Check the basics</h2>
<p class="sw left"><strong>General Stuff:</strong></p>
<ul>
<li>Make sure your chip has a stable, in-range power supply and that the included capacitors are attached across the power and ground pins.  If you can, verify power voltage using a multimeter</li>
<li>Make sure your chip is connected properly.  Ensure that the chip is in the proper orientation (power pins are near the notch) and that  both100uF capacitors are connected across Vdd and GND.</li>
<li>Make sure the 10k reset resistor is providing voltage to the reset pin (measure it with a multimeter)</li>
<li>Make sure the 10uF capacitor is connecting the Vcap pin to ground.</li>
</ul>
<p class="sw center"><img loading="lazy" width="363" alt="" src="../assets/8b1e3ea7708983aac43d33df.png"></p>
<ul>
<li>Disconnect any loads (such as motors, servos, or relays) from your circuit.  Frequently these devices can sufficiently disrupt the power supply such that the Serial Wombat chip’s internal low-voltage-reset circuit triggers.   It is suggested that inductive loads not be driven  directly from the same supply driving logic portions of the circuit.</li>
</ul>
<ul>
<li>If you’re using a decal on the Serial Wombat chip, is it oriented in the correct direction?  Make sure the black notch at one end of the decal matches up with the black dot on the chip</li>
</ul>
<ul>
<li>Make sure you’re using the latest Arduino / C# / Python library.  It’s possible your issue is fixed in a newer version than you have</li>
<li>Is your pin mode supported in your Serial Wombat 8B build?  Not all pin modes are supported in all builds.</li>
<li>In Arduino, consider registering the default error handler.  This provides helpful information (particularly on the 18AB) about configuration errors.</li>
</ul>
<p class="sw left"><strong>I2C related Stuff </strong></p>
<ul>
<li>Make sure you’re talking to the correct address.  The address the Serial Wombat 18AB chip responds to depends on the configuration of the address pin (see <a href="../sw18ab-circuit-construction/"><u>Circuit Construction</u></a> )</li>
<li>If connected using I2C, make sure you have pull up resistors on SCL and SDA (don’t rely on internal pull ups on your chip, they’re typically out of spec for I2C).</li>
</ul>
<ul>
<li>Make sure your SDA line from the Arduino or other host is attached to the SDA line on the Serial Wombat Chip.   Same for SCL.  Did you accidentally cross them?</li>
<li>Make sure you have the correct pins assigned on your Arduino or MicroPython board.  The begin or initialization call for I2C communications allows you to specify which pins are being used on many platforms.  The examples included with the library may assume different I2C pins on the host than what you are using due to variation between boards.</li>
</ul>
<ul>
<li>Does the Serial Wombat chip finder sketch in the Arduino Examples / Serial Wombat directory find the Serial Wombat chip?  This should always work if your hardware is setup correctly</li>
</ul>
<ul>
<li>In your sketch, do you call begin on Wire then on the Serial Wombat chip?</li>
</ul>
<ul>
<li>Can you verify proper I2C traffic operation using a Logic analyzer?  See this video for a cheap way to do this. <a href="https://youtu.be/cL7kUm9qjvU">https://youtu.be/cL7kUm9qjvU</a></li>
</ul>
<p class="sw left"><strong>UART Related Stuff</strong></p>
<ul>
<li>Make sure you are connected to the correct UART port.  </li>
<li>Make sure that the ADDR pin of the Serial Wombat 18AB chip is grounded.  It needs to be grounded at powerup.  Grounding it after power is applied will result in the chip operating in I2C mode</li>
<li>Make sure you are opening the port using 115200 / 8 / N / 1 / No Flow Control settings</li>
<li>Double check that your RX and TX connections are correct.  Try swapping them</li>
<li>If connecting from an Arduino or MicroPython board ensure that you’re connecting the proper pins from the board to the Serial Wombat Chip.  Some boards require the UART pins to be declared in the initialization or begin of the UART.</li>
</ul>
<h2 id="h.azuvcdbtwnv8">Step 2:  Check the YouTube video and comments</h2>
<p class="sw left">Go to the<a href="https://www.youtube.com/channel/UCG_6rQBf_OG-WLd7tRDCQQQ"><u> Broadwell Consulting Inc. YouTube channel </u></a>and take a look at the Serial Wombat playlist.  Watch the video for the task you’re trying to achieve, and check the comments to see if any other users have asked a question about your issue.</p>
<p class="sw left">If not, then leave a comment with your question on the video that best matches what you’re trying to do.</p>
</div>
