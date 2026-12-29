---
title: Serial Wombat API
---

<div class="guide">
<h1 id="h.w2rndkl7kkj1">Serial Wombat API</h1>
<p class="sw left">Link to Serial Wombat API:</p>
<p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/</u></a></p>
<p class="sw left">A project using a Serial Wombat Chip is typically comprised of three different software levels:</p>
<ul>
<li><strong>Your high level code</strong> that achieves your goal.  For instance, perhaps you are measuring soil moisture using an analog input, then controlling a pump to add water when necessary</li>
<li><strong>The Serial Wombat Library</strong>  that converts high level Serial Wombat API interfaces into Serial Wombat Protocol Packets and sends them out over a communication bus like I2C.  Currently there are libraries for Arduino/C++, Python/MicroPython/CircuitPython, and C# </li>
<li><strong>The Serial Wombat Firmware  </strong>The firmware running on the Serial Wombat Chip.   Between the firmware and the Libraries most microcontroller differences between different Serial Wombat models is abstracted, so reading a sensor or controlling an output is the same on any chip, assuming that functionality exists for that chip</li>
</ul>
<p class="sw left">The Serial Wombat Library API is documented based on Doxygen comments in the Arduino Library source code, and is <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/"><u>available on GitHub Docs</u></a>. </p>
<p class="sw left">The interfaces for Arduino, Python and C# are kept as similar as possible, so examples for one platform can easily be ported to other platforms.  Class Names and  Class inheritance is similar across platforms,  and class methods and public members are generally the same.  Some interfaces will vary by platform based on the convention of the language.  For instance, an Arduino method that returns multiple different values in one call may use variable references, where as the same python method may pass multiple return values as a list.   In other cases, best practices or conventions  for C# or Python may be compromised to provide a higher degree of congruency between those languages and the Arduino code (which is implemented first when new functionality is added).</p>
</div>
