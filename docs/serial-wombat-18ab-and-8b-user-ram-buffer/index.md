---
title: Serial Wombat 18AB  and 8B User RAM Buffer
---

<div class="guide">
<h1 id="h.3bgl3jyscgyx">Serial Wombat 18AB  and 8B User RAM Buffer</h1>
<p class="sw left">Each pin in the Serial Wombat 18AB firmware is allocated a static set of bytes to use for its pin mode state machine.  However, some pin modes require more RAM than is allocated by default.  Examples include WS2812, VGA, and software UART pin modes.</p>
<p class="sw left">The Serial Wombat 18AB firmware V2.2.0 allocates 8192 bytes of RAM to an array called the User RAM Buffer.   The Serial Wombat 8B allocates 128 bytes.  This area is used to provide additional RAM to pin modes as needed.  The User is responsible for allocating this RAM in a way that doesn’t result in multiple pins using the same RAM.  </p>
<p class="sw left">This RAM can also be used as volatile storage for the host.</p>
</div>
