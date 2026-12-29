---
title: Serial Wombat Versioning
---

<div class="guide">
<h1 id="h.w2rndkl7kkj1">Serial Wombat Versioning</h1>
<p class="sw left">The Serial Wombat firmware is updated periodically.   Versions are 3 digits, currently 2.2.3 .  For most releases the final digit is incremented, with other digits incrementing for major changes, or because the final digit would have reached 10.  </p>
<p class="sw left">The C#, Arduino and Python libraries are typically updated more frequently than the firmware.  It is important that firmware and libraries are synchronized to prevent protocol issues.  When new firmware is released, a new set of libraries is released.  The library versioning is the firmware version, with the final digit multiplied by 10, and incremented for library releases between firmware releases.  For example, Arduino library versions 2.2.30, 2.2.31, 2.2.32, etc. would all be targeted to be used with firmware 2.2.3 .  </p>
<p class="sw left">The Serial Wombat 4B is permanently stable at version 2.0.3, and is supported by all libraries.</p>
</div>
