---
title: Arduino Library
---

<div class="guide">
<h1 id="h.xv59eivuwrpd">Arduino Library</h1>
<p class="sw left">An Arduino library is available that abstracts the communication protocol used by the Serial Wombat family of chips.  The examples shown in this document assume that the Arduino library </p>
<p class="sw left">is used.  The source code for the Serial Wombat Arduino library is available here:</p>
<p class="sw left"><a href="https://github.com/BroadwellConsultingInc/SerialWombatArdLib"><u>https://github.com/BroadwellConsultingInc/SerialWombatArdLib</u></a></p>
<p class="sw left">The library is updated each time a new firmware release is released, but is also sometimes updated between firmware releases to add new examples, fix bugs, etc.   In order to facilitate this, the final digit of the Arduino library is multiplied by 10 for the first release of each firmware.  For instance, if the firmware release was version 2.3.4, the first Arduino release for that firmware would be 2.3.40 , and subsequent releases of the Arduino without a firmware update would be 2.3.41, 2.3.42, etc.  It is assumed that there will never be more than 10 Arduino release between firmware releases.   (All Arduino library releases also support the Serial Wombat 4B version 2.0.3, which is stable and unchanging).</p>
<p class="sw left">An extensive collection of examples are included in the Examples section of the library.</p>
<p class="sw left">The library is heavily documented using Doxygen in-line comment documentation.  A compilation of this documentation is available here:</p>
<p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/</u></a></p>
<p class="sw left">The Arduino library can be installed using the Arduino library manager:</p>
<p class="sw left"><img loading="lazy" width="624" alt="" src="../assets/be4f5b34574b1ebca0fe13a0.png"></p>
<p class="sw left">Some Arduino based interfaces are available directly from the <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html"><u>SerialWombatChip class</u></a> in the library, such as <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#af03e88cc84ff6a978acc88e257398c87"><u>pinMode</u></a>, <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#a2e25c58f541b5215aafac0f599cc528f"><u>digitalWrite</u></a>, <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#adbec29f08e04205a790259240fada476"><u>digitalRead</u></a>, <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#acde62f1ee0c84e8c482c1757333e6229"><u>analogWrite</u></a>, and <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_chip.html#ada6e396dc420f1c9d08367240b54f959"><u>analogRead</u></a>.  These provide a convenient way for Arduino programmers to get started quickly with Serial Wombat chips.  Over time, it is recommended that programmers transition to using the more powerful native Serial Wombat interfaces shown in the examples and videos.</p>
<p class="sw left">A getting started video which includes the library installation procedure is available on YouTube:</p>
<p class="sw left"><a href="https://youtu.be/mYTGZtJX6po"><img loading="lazy" width="480" alt="" src="../assets/b178765e37c60ce023021dab.png"></a></p>
<p class="sw left"><a href="https://youtu.be/mYTGZtJX6po">https://youtu.be/mYTGZtJX6po</a></p>
</div>
