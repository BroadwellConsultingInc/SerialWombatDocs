---
title: Processed Input Pin Modes
---

<div class="guide">
<h1 id="h.k4gfvqkenjcc">Processed Input Pin Modes</h1>
<p class="sw left">TODO add flowchart</p>
<p class="sw left">The Processed Input Pin Mode system allows services to be applied to Serial Wombat inputs which inherit from it. These include Analog Input,  Pulse Timer,  Resistance Input, and UltraSonic Distance Sensor and will include others in the future.  The result of the Processed Input system becomes a pin’s 16 bit public data, available for use by other pins.</p>
<p class="sw left">This system allows various transformations and filters to be performed on incoming measurements within the Serial Wombat firmware using the Serial Wombat chip&#x27;s cpu cycles. Since this class is processed every 1mS for each pin configured to an input class, it can do tasks like filtering or averaging much more quickly and consistently than could be achieved by sampling the value over I2C or UART and doing the computation on the host device. Minimum and Maximum measured values are also tracked for retrieval by the host</p>
<p class="sw left">Additionally, this class is capable of limiting input (for example any value below 10000 is processed as 10000, and any value above 62331 is processed as 62331), scaling input (e.g. an expected input range of 3000 to 7000 is scaled linearly to the full Serial Wombat Range of 0 to 65535), mx+b linear transformations, exclusion of outlier data (e.g. any value over 50000 is ignored, and the previous valid measurement is substituted in its place).</p>
<p class="sw left">Inputs can be inverted (scaled from 0-65535 to 65535-0 by substracting the raw value from 65535). This is useful for reversing the direction of things like analog measured potentiometers.</p>
<p class="sw left">The final output of the SerialWombatAbstractProcessedInput operations can be queued in a User Memory Area queue on a periodic basis. This allows synchronous sampling and storage of input data for retrieval and processing by the host. This allows waveforms to be stored and processed. Sampling period is an enumerated type ranging from 1mS to 1024mS in power of 2 intervals.  When multiple pins use the queue system with the same sampling period, all pins queue their data in the same frame, allowing further processing of channel differences on the host.</p>
<p class="sw left">Data processing happens in the following order each 1mS for any enabled feature:</p>
<ol start="1">
<li>The pin mode measures the physical input</li>
<li>Any outlier values are excluded. if a value is excluded the last valid measured raw input is substituted in its place</li>
<li>Inversion of input (subtraction of value from 65535)</li>
<li>Transformation of output value (Scale of smaller input range (e.g. 8000-12000 to 0-65535) or mx+b linear transformation</li>
<li>Averaging and filtering of the result of prior steps and storage of averaged / filtered values for access by the host.</li>
<li>Selection of the result to be passed to the next steps. The unfiltered value, the averaged value, or the filtered value can be selected to be the pin&#x27;s public data output</li>
<li>Updating the minimum and maximum recorded value for retreival by the host</li>
<li>Sampling the data into a queue in the user buffer</li>
<li>Placement of the value into the pin&#x27;s 16-bit public data buffer for access by the host or other pin modes that react to a pin&#x27;s public data buffer.</li>
</ol>
<p class="sw left">To use this class first configure the pin to its mode using the normal begin() call for that pin mode. Then call any configuration commands ( writeInverted, writeTransformLinearMXB, etc) then call writeProcessedInputEnable(true) to enable processing.</p>
<p class="sw left">The following video shows using the processed input functionality to implement time integration of joysticks:</p>
<p class="sw left"><a href="https://youtu.be/t8AbpdBmESs"><u>https://youtu.be/t8AbpdBmESs</u></a></p>
</div>
