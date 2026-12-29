---
title: Serial Wombat 18AB Throughput Management
---

<div class="guide">
<h1 id="h.ed1jj4a7syh6">Serial Wombat 18AB Throughput Management</h1>
<p class="sw left">The Serial Wombat 18AB chip is firmware running on a 32MHz 16-bit microcontroller.  As such, it has a finite amount of processing power.  Some use cases may be limited by the amount of processing power (throughput) available when running many processor-intensive pin modes.  </p>
<p class="sw left">The Serial Wombat executive runs the state machine for all 20 pins every 1mS.  This is called a 1mS Frame.  It is essential that each frame complete in 1mS or less.  For some pin modes, such as digital I/O or Analog input, very little processing is required.  Some other pin modes such as PWM depend on whether the PWM signal is being generated in hardware or in software via DMA.  A hardware based PWM takes up very little processing power, but a software based PWM takes up significantly more.  Eventually this guide will have an estimate of how much processing power each pin mode takes up.</p>
<p class="sw left">The Serial Wombat chip has internal tracking metrics to allow verification that the current configuration is not overloading the chip.  The public data <a href="../public-data/#h.dpy7pefhhy5"><u>SW_DATA_SOURCE_OVERRUN_FRAMES</u></a> increments any time the processing of a frame takes more than 1mS and delays the beginning of the next frame.  This value should always be 0.  If this value is incrementing, then real-time deadlines for pin-mode operation may be missed, causing malfunctions.</p>
<p class="sw left">The<a href="../public-data/#h.8l8te0eh7xak"><u> SW_DATA_SOURCE_SYSTEM_UTILIZATION </u></a>provides a constantly updating value of proportion of the frame being used, scaled from 0 to 65535 .  This value can be read by the host, or output as a PWM to be measured by a volt meter or other means.</p>
<p class="sw left">The <a href="../pin-modes/frame-timer-pin-mode/"><u>Frame Timer Pin Mode</u></a> can be used to view the Serial Wombat 18AB throughput level externally.  It goes high at the beginning of each frame, and low after all pin state machines have been serviced in that 1mS frame</p>
<p class="sw left">The <a href="../pin-modes/throughput-consumer-pin-mode/"><u>Throughput Consumer Pin Mode</u></a> can be used during testing to stress the system by increasing the throughput load on the Serial Wombat chip.  There is no reason to do this in production.</p>
</div>
