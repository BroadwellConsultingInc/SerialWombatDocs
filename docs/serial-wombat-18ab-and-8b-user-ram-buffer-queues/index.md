---
title: Serial Wombat 18AB and 8B User RAM Buffer Queues
---

<div class="guide">
<h1 id="h.feys9d1yu2f4">Serial Wombat 18AB and 8B User RAM Buffer Queues</h1>
<p class="sw left">Some pin modes that use the User Ram Buffer store data in queues.  In most cases it is up to the User to initialize those queues before calling the begin() function for a pin mode that uses that queue.  A Serial Wombat Queue is a <a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_queue.html"><u>class defined in the libraries</u></a>.  On Arduino this class inherits from Stream so it can be used with any code which expects a stream interface.</p>
<p class="sw left">It is possible for two pins to utilize the same queue.  For instance, one could set up a software UART which received data into the queue at one baud rate, then a second software UART that transmitted any data in that queue at a different baud rate.</p>
<p class="sw left">At present two queue types are available.  One is a traditional queue with moving head and tail pointers.    It uses 8 bytes of RAM, plus however many bytes are allocated to the queue.</p>
<p class="sw left">A second type of queue fills its data area with data, then shifts out the oldest data to make room for new data.  In this way, the data remains stored in indexed order based on First In First Out.  This can be useful for making a queue which is easily transferred internally to an LCD or other similar output.</p>
</div>
