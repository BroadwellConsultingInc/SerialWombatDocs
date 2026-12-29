---
title: Powerup Self-Configuration
---

<div class="guide">
<h1 id="h.jfy64td1qww5">Powerup Self-Configuration</h1>
<p class="sw left">The Serial Wombat 18AB chip is capable of capturing a sequence of commands and playing it back at powerup prior to any communication.  This is useful for putting the Serial Wombat chip into a state with known outputs immediately after powerup or an unexpected reset.  It also allows the Serial Wombat 18AB chip to be used in a stand-alone fashion for signal conversion tasks (e.g. analog signal to servo, RC receiver pulse to PWM, UART baud rate conversion, etc).</p>
<p class="sw left">Up to 256 configuration packets can be stored.  The number of packets generated from various library calls will vary.  Assuming 2 packets per library call is a good estimate.  Exact numbers for a given configuration can be measured using the <a href="../protocol-analyzer/"><u>Serial Wombat Protocol Analyzer</u></a>.</p>
<p class="sw left">Three library functions are used to store commands.  startStartupCommandCapture() begins the capture process.  stopStartupCommandCapture() stops the process, and writeStartupCommandCapture() initiates a write of the captured commands to flash memory.  The write command may take 10s or 100s of milliseconds to complete.</p>
<p class="sw left">Packets are stored to the Serial Wombat User Ram area during capture prior to writing.  The top 3072 bytes of Serial Wombat User Ram  (index 5120 and up) are used for capturing.  This area should not be written to by the host or by pin mode state machines during this time.  Doing so will result in a corrupt startup sequence being written, with unpredictable results at the next powerup.</p>
<p class="sw left">It is acceptable for a program to call these three commands every time it runs.  When writeStartupCommandCapture() is called the existing stored commands are examined against the captured commands.  No flash write occurs if they are identical.</p>
<p class="sw left">Warning:  There may be ways that the Powerup Self-Configuration function could cause the Serial Wombat chip to be unusable if an unacceptable sequence of commands was replayed at powerup.  The user should consider the results of a startup sequence before programming it.  Use of a socket for the Serial Wombat chip when developing applications using Power Self-Configuration is recommended </p>
<p class="sw left">The following video shows an example of using Powerup Self-Configuration to allow the Serial Wombat 18AB chip to use an Ammeter as a room-temperature indicator.</p>
<p class="sw left">TODO add link</p>
<p class="sw left">The Serial Wombat 8B can be recompiled to make a custom firmware version with a self-configuration array.</p>
</div>
