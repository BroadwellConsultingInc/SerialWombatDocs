---
title: Scaled Output Pin Modes
---

<div class="guide">
<h1 id="h.jdy0hhd0k1nk">Scaled Output Pin Modes</h1>
<p class="sw left"><img loading="lazy" width="624" alt="" src="../assets/0d6bd73fbd0a6ce03658bbfe.png"></p>
<p class="sw left">Servo output, PWM output,  and other proportional output classes implement the Scaled Output set of services.  Scaled Output provides control blocks for manipulating output based on input.</p>
<p class="sw left">Each pin&#x27;s output block is separate from the others.</p>
<p class="sw left">Scaled output system is designed to facilitate real time control of outputs based on configuration from the host without the need to issue additional commands after the initial configuration. The block also includes a timeout function which is capable of setting an output to predetermined value if the host does not reset a countdown timer within a specified number of mS. This allows a controlled shutdown if the host crashes, the data bus becomes inoperable, etc. Because the output block is serviced every 1mS, real time control can be achieved with higher performance than if control was performed over the data bus. This functionality also frees the host of the need to maintain timing sensitive communication with the Serial Wombat chip.</p>
<p class="sw left">This block can limit output rate of change either by a limited amount of change per time, or by first-order filtering output changes. Rate limiting is useful to implement smooth motion over time (controlled within the Serial Wombat chip) such as a model railroad crossing gate attached to a servo. It also can prevent a current spike caused by requesting large changes in position at one time. First order filtering is useful to change position rapidly at the beginning, but slow near the end to reduce impact speed.</p>
<p class="sw left">The target output value can be provided by the host, or the Scaled Output block can be configured to get its target value from another pin or a public data source such as the Serial Wombat 18AB chip&#x27;s internal temperature sensor or source voltage measurement. This capability to act on another pin&#x27;s data would be useful for example if one wanted to control a 6 DOF / 6 servo robotic arm with 6 potentiometer outputs. The Serial Wombat chip could filter user inputs to provide smooth movement as well as scale the outputs so that the full range of potentiometer travel can be mapped to each joint&#x27;s range of servo motion in degrees. The Arduino or other host could monitor the controls and potentially intervene if higher level logic deemed it necessary, but would be freed of the need to constantly poll the pots and update servo pulse values.</p>
<p class="sw left">The Scaled Output block can also do simple real-time control of an output based on an input. For instance, a heater could be set to pwm at some duty cycle if an analog input dropped below a threshold, then shut off when it rose above some other higher threshold. This is hysteresis mode.</p>
<p class="sw left">Another control method is Proportional/Integral/Derivative (PID) control. In this mode the host provides P I and D calibrations for the system, and specifies an input pin and target value. The output of the Scaled Output block is then controlled via PID to try and reach the target value. As an example, a motor&#x27;s encoder output could be attached to a SerialWombatPulseInput pin configured to output the frequency of incoming pulses. The PID controller in the Scaled Output block could then vary the PWM driving a FET controlling the motor to keep the motor running at constant speed that adapts to changing motor load or source voltage. The PID controller requires that a positive output cause a positive input from the feedback system. If they are opposite then the invert function of the block can be used.</p>
<p class="sw left">Scaling operations happen in the following sequence:</p>
<ol start="1">
<li>Read the source pin&#x27;s or data source&#x27;s public data (Note that the Host can also provide the input value by setting the source pin to the output pin and writing that pin&#x27;s public data. In this case the output value of the pin will not be written to the pin&#x27;s public data)</li>
<li>Scale the inputs from a specified Min/Max range to 0 to 65535</li>
<li>Invert if configured by subtracting the scaled value from 65535</li>
<li>Pass the input value to the specified control algorithm (PID, Hysteresis or PassThrough) to determine the output value</li>
<li>Check to see if a communication timeout has occurred if configured. If so, substitute the default output value</li>
<li>Perform output filtering if configured to smooth transitions in the output value</li>
<li>Scale the output value from 0-65535 to some other range if configured. This is useful for example if a servo is physically limited to a portion of its normal rotation.</li>
<li>Write the output data to the output pin&#x27;s public data (unless the pin is configured to use its own public data as an input source)</li>
<li>Write the output data to the underlying pin mode (Servo, PWM, etc) so that the physical output is updated</li>
</ol>
<p class="sw left">The following videos demonstrate how to use the Scaled Output Functionality controlling the servos of a 6DOF robot arm:</p>
<p class="sw left">Robot Arm Construction:  <a href="https://youtu.be/MgNipyS8inQ">https://youtu.be/MgNipyS8inQ</a></p>
<p class="sw left">Robot Arm Numerical Conventions: <a href="https://youtu.be/YH8_pjeF5FU">https://youtu.be/YH8_pjeF5FU</a></p>
<p class="sw left">Range Limiting with the Output Scaling function: <a href="https://youtu.be/eskf7dI-IXs">https://youtu.be/eskf7dI-IXs</a></p>
<p class="sw left">Motor PID: <a href="https://youtu.be/kza-nPOlxgQ"><u>https://youtu.be/kza-nPOlxgQ</u></a></p>
<p class="sw left">Servo Widget: <a href="https://youtu.be/sITrMzIiWAk"><u>https://youtu.be/sITrMzIiWAk</u></a></p>
<p class="sw left">Thermostat: <a href="https://youtu.be/4SA_CkNewvg"><u>https://youtu.be/4SA_CkNewvg</u></a></p>
<p class="sw left">Rate Limiting: <a href="https://youtu.be/jL2x7Zhpk4A"><u>https://youtu.be/jL2x7Zhpk4A</u></a></p>
<p class="sw left">Servo Current Feedback: <a href="https://youtu.be/Z2G-dcsNELE"><u>https://youtu.be/Z2G-dcsNELE</u></a></p>
</div>
