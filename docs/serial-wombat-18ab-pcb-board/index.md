---
title: Serial Wombat 18AB PCB Board
---

<div class="guide">
<h1 id="h.ff6bah4j6rk8">Serial Wombat 18AB PCB Board</h1>
<p class="sw center"><img loading="lazy" width="125" alt="" src="../assets/0e35473be411b48c12612f52.png"><img loading="lazy" width="135" alt="" src="../assets/839b3af85fa22101f5072df3.png"></p>
<p class="sw left">The Serial Wombat 18AB PCB Board is designed to make the Serial Wombat 18AB chip convenient to use alongside other hobby electronics boards.  It is designed to support a number of different use cases, including I2C connection, UART connection through an FTDI or similar USB to UART cable and standalone IOT board when combined with an ESP-01 ESP8266 module.</p>
<h2 id="h.g009uc3dz9gy">Basic Assembly</h2>
<p class="sw left">The Serial Wombat 18AB PCB board is designed to be used with the components included in the Serial Wombat 18AB kit sold on Amazon.   This kit consists of:</p>
<p class="sw left">2x Serial Wombat 18AB chips</p>
<p class="sw left">2x Serial Wombat 18AB PCB Board</p>
<p class="sw left">3x 10k through-hole resistors</p>
<p class="sw left">2x 10uF through-hole capacitors (blue)</p>
<p class="sw left">4x 100nF through-hole capacitors (yellow)</p>
<p class="sw left">2x 2.2k through-hole resistors</p>
<p class="sw left">Decal strip</p>
<p class="sw left">Reference cards</p>
<p class="sw left">The Serial Wombat 18AB PCB board is designed to be self-documenting.  Components are marked with functions on the top silkscreen.  Assembly in the following order is suggested:</p>
<ol start="1">
<li> Solder the Serial Wombat 18AB chip into the PCB.  <em><strong>Make sure that the chip is on the right side of the board, and that the chip is in the proper orientation.  </strong></em>The Serial Wombat 18AB PCB board has a rounded corner which corresponds to the #1 pin of the microcontroller (often embossed with a dot), and a notch at the top of the board which mimics the notch in the microcontroller.  When properly assembled the chip is inserted with the notched end matching the notch in the top of the board and the chip visible when the rounded corner of the board is in the upper left.  Do not insert the chip on the side of the board that says “CHIP OTHER SIDE”.</li>
<li>Solder a 10k resistor over the image of a resistor that includes the marking “10K”.  This resistor connects the reset pin to Vcc</li>
</ol>
<p class="sw center"><img loading="lazy" width="275" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<ol start="3">
<li>Solder two yellow 100nF capacitors into the boxes marked “YEL1” and “YEL2”</li>
</ol>
<p class="sw center"><img loading="lazy" width="70" alt="" src="../assets/0e35473be411b48c12612f52.png"><img loading="lazy" width="117" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<ol start="4">
<li>Solder a blue 10uF capacitor into the box marked “BLUE”</li>
</ol>
<p class="sw center"><img loading="lazy" width="70" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<ol start="5">
<li>Trim leads as necessary to make the board nice and neat</li>
<li>Apply the chip decal if desired</li>
</ol>
<p class="sw left">In this configuration the ADDR line is left floating, and will result in the chip responding to I2C address 0x6B</p>
<h2 id="h.viyd4sdkbzw9">Address Resistor (optional)</h2>
<p class="sw left">If an I2C address other than 0x6B is desired, a resistor can be soldered into the holes with the marking “ADDR” .  This set of holes connects the ADDR pin and ground.</p>
<p class="sw center"><img loading="lazy" width="205" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<h2 id="h.nbhz6v58w12m">UART Mode (optional)</h2>
<p class="sw left">The Serial Wombat 18AB will respond to UART commands rather than I2C if ADDR is grounded.  This can be achieved by using a wire in place of the ADDR resistor, or by using the UART jumper pins</p>
<p class="sw left">The “G” and “A” pins in the upper left corner of the board are designed to allow addition of a 2-pin 0.1” header which can be optionally closed with a jumper.  In this manner it’s possible to easily switch the Serial Wombat 18AB chip between I2C and UART mode.   (A power cycle is necessary to re-evaluate the state of the ADDR pin).</p>
<p class="sw center"><img loading="lazy" width="80" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<h2 id="h.44delsjoo8ht">I2C Pull up resistors (optional)</h2>
<p class="sw left">The I2C bus requires pull-up resistors on SCL and SDA to function properly.  If desired, these resistors can be soldered into the Serial Wombat 18AB PCB board in the “SCL” and “SDA” positions.  The Serial Wombat 18AB kit includes two 2200 ohm resistors for this purpose.   The user should evaluate their circuit to determine the best pull up resistance for their application.  The pull up resistors typically only appear in one place across an entire application circuit (hence the inclusion of only one set of two resistors for two boards).</p>
<h2 id="h.7ug6py59ot5">5V pins and traces</h2>
<p class="sw left">The Serial Wombat 18AB PCB board includes pins marked 5V for 5 volt power.  This set of traces goes to the 5V pins on each side of the board, the FTDI connector holes, and the 3.3V regulator locations.  Operation on 5V power requires addition of an additional regulator (not included).</p>
<h2 id="h.1lujflcqnan5">5V to 3.3V LDO Regulator circuit (optional)</h2>
<p class="sw center"><img loading="lazy" width="230" alt="" src="../assets/fd3f63fc874660d6f0eb2bab.jpg"></p>
<p class="sw left">The Serial Wombat 18AB chip power supply should never exceed 3.6V (3.3V recommended).  Therefore, it cannot be directly powered by a 5V supply.  For convenience, the Serial Wombat 18AB PCB board incorporates options for adding a 3.3v regulator (not included).  Mounting locations are available for either a TO-92 through hole part and input and output capacitors (C5V and C3V3, 0.1” pin spacing) or a SOT23-3 surface mount part and 0603 sized input (C4) and output (C5) capacitors.  </p>
<p class="sw left">The surface mount layout is designed with Microchip part MCP1702-3302 in mind.  Note that the pinout for SOT23-3 regulators is not uniform across manufacturers.  When using a surface mount regulator other than the MCP1702-3302 make sure it has an identical pinout.</p>
<p class="sw left">The throughhole option allows flexibility to use just about any TO-92 package regulator as it can be rotated and the pins flexed to attach to the Ground, 3.3V and 5V holes in the breadboard.</p>
<p class="sw left">Capacitor recommendations for stable operation can vary depending on regulator selected and expected current draw.  See your regulator’s datasheet for more information.</p>
<h2 id="h.nyyh7xpoqvyv">FTDI cable connector</h2>
<p class="sw left">The Serial Wombat 18AB PCB board supports connection of an FTDI or equivalent pinout USB to UART converter.  This allows the Serial Wombat 18AB chip to be easily connected to a PC or other USB based device to allow direct data acquisition and control without the need for an Arduino or other board.  </p>
<p class="sw left">The RX pin of the Serial Wombat 18AB chip is 5V tolerant, so both 3.3v and 5v versions of FTDI cables can be used.  </p>
<p class="sw center"><img loading="lazy" width="312" alt="" src="../assets/8f5e869b51aaaae82554e82d.png"></p>
<p class="sw left">The pinout of the FTDI connector is shown above.  The CTS and RTS lines are not used by the Serial Wombat 18AB PCB board.  The dual row of headers is designed to make these lines accessible should the user want I/O lines that are controlled directly by the host rather than the Serial Wombat 18AB chip.  </p>
<p class="sw left">The User must verify that the pinout of a cable matches the PCB footprint before connecting the cable.  Note that the WP9_RX pin is an input from the point of view of the Serial Wombat 18AB chip.  This pin may be marked TX or similar on the FTDI pinout.</p>
<h2 id="h.lc1d8lv7n8ng">ESP-01 Module connector</h2>
<p class="sw center"><img loading="lazy" width="248" alt="" src="../assets/82e7c1830d4c317f0969ea95.jpg"></p>
<p class="sw left">ESP-01 modules with their onboard ESP8266 WiFi enabled SOC provide an exceptional value in terms of wireless connectivity and processing power for the price.  However, they are lacking with regard to I/O capability.  When combined with a Serial Wombat 18AB chip, the ESP-01 becomes a very reasonably priced IOT powerhouse.  </p>
<p class="sw left">The Serial Wombat 18AB PCB board includes holes in which a 4x2 socket can be mounted which connects an ESP-01 board to the 3.3V, ground, and I2C lines of the PCB, allowing it to control the Serial Wombat chip.</p>
<p class="sw left">The Serial Wombat 18AB PCB board is not designed to allow in-circuit programming of the ESP-01 chip through the FTDI interface.   The chip must be externally programmed, then placed in the Serial Wombat 18AB PCB board.</p>
<p class="sw left">Addition of an LDO regulator (see above) allows the system to run on 5V if desired.</p>
<h2 id="h.5n2p41n9vdi1">Qwiic/Stemma Connector Pads</h2>
<p class="sw left">Pads are available to add Qwiic/Stemma connectors (not included) to the Serial Wombat 18AB PCB board.  These connectors connect to the PCB’s I2C, 3.3V and Gnd networks.</p>
<p class="sw center"><img loading="lazy" width="199" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
<p class="sw left">Part number <a href="https://www.digikey.com/en/products/detail/jst-sales-america-inc/SM04B-SRSS-TB/926710"><u>SM04B-SRSS-TB</u></a> is compatible with this footprint.  Generic similar parts bought from online flea markets have also been compatible based on the author’s experience.</p>
<h2 id="h.d1x6w83kikrl">OLED / I2C port</h2>
<p class="sw left">A 4 pin connector is available which connects to the PCB’s I2C, 3.3V and Gnd networks.  The pinout for this connector is designed to facilitate direct connection of the most common pinout of ubiquitous SSD1306 0.96” OLED displays to the 3.3V power and I2C bus.  The Serial Wombat firmware does not drive SSD1306 displays.  The port provides a convenient way to add an SSD1306 to the same I2C bus controlling the Serial Wombat Chip.</p>
<p class="sw center"> <img loading="lazy" width="79" alt="" src="../assets/0e35473be411b48c12612f52.png"> <img loading="lazy" width="159" alt="" src="../assets/82e7c1830d4c317f0969ea95.jpg"></p>
<h2 id="h.hnlr3vqmic10">Surface mount Resistor / Capacitor alternate pads</h2>
<p class="sw left">Many experienced electronics practitioners prefer surface mount components to through-hole due to the speed with which they can be manually placed.  The Serial Wombat 18AB PCB board includes alternative 0603 surface mount pads for all throughhole resistors and 100nF capacitors on the back side of the PCB.  An 0805 pad is available for the 10uF capacitor.  Surface mount components are not included with the Serial Wombat 18AB kit.</p>
<h2 id="h.v4iw1jaok42j">Header Pin Connectors</h2>
<p class="sw left">The Serial Wombat 18AB PCB board includes standard 0.1” holes to mount typical headers.  Straight header pins are included in the Serial Wombat 18AB kit, but other parts can be used.  For instance, the author often uses boards with right angle pins due to the ease with which connections can be seen when shooting overhead video of a project.</p>
<h2 id="h.oz9h0jnap91t">RST Pin</h2>
<p class="sw left">A hole is available for adding a pin which connects to the reset line of the Serial Wombat 18AB chip.  This hole is primarily intended for use during firmware development to allow an ICD4 or similar debugger to connect to the reset line.</p>
<p class="sw center"><img loading="lazy" width="74" alt="" src="../assets/0e35473be411b48c12612f52.png"></p>
</div>
