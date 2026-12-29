---
title: SPI mode
---

<div class="guide">
<h1 id="h.kp420d8ouwov">SPI mode</h1>
<p class="sw left"><img loading="lazy" width="480" alt="" src="../../assets/aa2e50e78b2c5cea095addc7.png"></p>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">SPI</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">41</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Digital Input and Output</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Communication build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Varies with transaction length.  Consumption occurs during communication section of packet.</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_random_blink.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_random_blink.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/TPwNbclAd5s"><u>https://youtu.be/TPwNbclAd5s</u></a></p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A</p></td></tr></tbody></table></div>
<p class="sw left">The Serial Wombat SPI Pin Mode allows a Serial Wombat chip to communicate with SPI peripherals using commands sent over I2C or UART. It implements an SPI controller in software, allowing the host to communicate with SPI devices without needing to directly control the SPI clock and data pins.</p>
<p class="sw left">This is useful when a host has limited available I/O pins or when an SPI peripheral needs to be located near a Serial Wombat chip. Example applications include shift registers, EEPROMs, analog-to-digital converters, and LED drivers.</p>
<p class="sw left">The SPI pin mode is assigned to the clock pin. Additional pins can be assigned for MOSI (Master Out Slave In), MISO (Master In Slave Out), and Chip Select (CS). The MOSI, MISO, and CS pins are optional, allowing devices that only require input or output to use fewer pins.</p>
<p class="sw left">The pin mode supports SPI modes 0, 1, and 3. Mode 2 is not supported to reduce firmware size. Data is transmitted most significant bit first (MSB first).</p>
<p class="sw left">The SPI clock rate is fixed rather than configurable. On the Serial Wombat 8B, it is approximately 250kHz. Because communication between the host and the Serial Wombat adds overhead, this mode is most appropriate for low- to moderate-bandwidth SPI peripherals.</p>
<p class="sw left">The SPI pin mode supports the following features:</p>
<ul>
<li>Transmit and receive SPI data simultaneously.</li>
<li>Transfer individual bytes, 16-bit values, or arrays of bytes.</li>
<li>Support transactions containing up to 40 bits per command.</li>
<li>Automatically assert and release a configured Chip Select pin.</li>
<li>Optionally keep Chip Select asserted between transfers to support longer transactions.</li>
</ul>
<p class="sw left">Unlike many other Serial Wombat pin modes, SPI operations occur during communication packet processing rather than during the periodic 1mS pin update. Long transactions can therefore affect processing throughput, particularly on the Serial Wombat 18AB when many other pin modes are operating.</p>
<p class="sw left">The Arduino <code>SerialWombatSPI</code> class provides an interface similar to the standard Arduino SPI library. The <code>transfer()</code> method is used to send and receive data. Clock frequency and bit order are fixed, so the settings normally provided to the Arduino SPI library are not configurable.</p>
<p class="sw left">The Arduino library includes examples demonstrating communication with an MCP3201 ADC, a 25AA040A SPI EEPROM, and a 74HC595 shift register.</p>
<p class="sw left">A tutorial video is available:</p>
<p class="sw left"><a href="https://youtu.be/TPwNbclAd5s"><u>https://youtu.be/TPwNbclAd5s</u></a></p>
<p class="sw left">The following example uses a Serial Wombat chip to send a sequence of bytes to a 74HC595 shift register.</p>
<p class="sw left"><code>#include &lt;SerialWombat.h&gt;</code></p>
<p class="sw left"><code>SerialWombatChip sw;</code></p>
<p class="sw left"><code>SerialWombatSPI spi(sw);</code></p>
<p class="sw left"><code>void setup()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    Wire.begin();</code></p>
<p class="sw left"><code>    sw.begin(Wire, 0x60);</code></p>
<p class="sw left"><code>    spi.begin(</code></p>
<p class="sw left"><code>        4,    // SPI Clock Pin</code></p>
<p class="sw left"><code>        0,    // SPI Mode 0</code></p>
<p class="sw left"><code>        7,    // MOSI Pin</code></p>
<p class="sw left"><code>        255,  // No MISO Pin</code></p>
<p class="sw left"><code>        6);   // Chip Select / Latch Pin</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left"><code>void loop()</code></p>
<p class="sw left"><code>{</code></p>
<p class="sw left"><code>    spi.transfer((uint8_t)0xAA);</code></p>
<p class="sw left"><code>    delay(500);</code></p>
<p class="sw left"><code>    spi.transfer((uint8_t)0x55);</code></p>
<p class="sw left"><code>    delay(500);</code></p>
<p class="sw left"><code>}</code></p>
<p class="sw left">In this example, the Serial Wombat SPI Clock pin is connected to the 74HC595 shift clock input, MOSI is connected to its serial data input, and Chip Select is connected to its latch clock input.</p>
<p class="sw left">The Serial Wombat generates the SPI clock and transfers the data as each command is received from the host.</p>
</div>
