---
title: Serial Wombat 18AB Temperature Sensor
---

<div class="guide">
<h1 id="h.ega0wfov8hsc">Serial Wombat 18AB Temperature Sensor</h1>
<p class="sw left">The Serial Wombat’s base PIC24FJ256GA702 microcontroller includes a low accuracy temperature sensor based on 3 internal diodes.  This sensor can be accessed by reading the <a href="../public-data/"><u>Public Data Source</u></a> associated with the temperature sensor.  </p>
<p class="sw left">The temperature sensor has good linearity over 0 to 55 degrees C or more.  Therefore it is possible for the user to greatly improve the accuracy by measuring it’s output at two known temperatures and creating an mX+b correction on the host side.</p>
<p class="sw left">Serial Wombat Red Label chips are much more accurate around room temperature, as the internal voltage reference, current source and temperature are compared against high accuracy references during programming.  The Serial Wombat Red Label chips use a single temperature point calibration as an offset.  Users wishing to measure wide temperature ranges may still wish to do a two point calibration. </p>
<p class="sw left">See this video for a tutorial:</p>
<p class="sw left"><a href="https://youtu.be/Ab-H2pE9ZZk"><u>https://youtu.be/Ab-H2pE9ZZk</u></a></p>
<p class="sw left"><a href="https://youtu.be/Ab-H2pE9ZZk"><img loading="lazy" width="480" alt="" src="../assets/c7c471a156520a678ca51358.png"></a></p>
</div>
