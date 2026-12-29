---
title: Oscillator Tuning
---

<div class="guide">
<h1 id="h.iaog29os0yog">Oscillator Tuning</h1>
<p class="sw left">The Serial Wombat 18AB chip uses an internal oscillator as a clock to avoid the need for an external crystal.  This oscillator may vary from nominal frequency by up to 1.5% at room temperature.  Therefore absolute time measurements such as pulse high time, UART frequency, or time required for an Ultrasonic distance sensor ping to travel can be impacted by this amount.  It is possible to tune the oscillator in real time to match a millisecond counter on the host using the SerialWombatOscillatorTuner class  (<a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_a_b_oscillator_tuner.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat18_a_b_oscillator_tuner.html</u></a>) .  </p>
<p class="sw left">See the following video for a demonstration.  Example code is provided in the Serial Wombat Arduino, C#, and Python libraries.</p>
<p class="sw left"><a href="https://youtu.be/T2uBQM3s_JM">https://youtu.be/T2uBQM3s_JM</a></p>
<p class="sw left">Tuning may be added to the Serial Wombat 8B in a future update.</p>
</div>
