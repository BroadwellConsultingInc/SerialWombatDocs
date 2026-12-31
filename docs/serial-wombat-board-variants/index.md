---
title: Serial Wombat Board Variants
---

<div class="guide">
<h1 id="h.kf2jjy8ueq33"><br>Serial Wombat Board Variants</h1>
<p class="sw left">Each Serial Wombat Board variant has a PCB number on it which identifies the model.  </p>
<p class="sw left">Serial Wombat boards come in different shapes and sizes with different target use cases.  Many Serial Wombat boards also include additional interfacing hardware, such as H Bridge chips, transistors, or other application specific circuitry.</p>
<h2 id="h.hbo1kg4jpo4o">Serial Wombat 18AB PCB0023 Xiao Expansion</h2>
<p class="sw left">A version of the Serial Wombat 18AB board which includes an onboard socket for a Seeed Xiao module is available.  This board connects the Xiao’s I2C bus to the Serial Wombat I2C pins and includes on-board 2200 ohm pull up resistors.  This board is intended to be used in I2C mode only.</p>
<p class="sw left">This board can be used as a general purpose Serial Wombat 18AB chip by leaving the Xiao socket empty and  connecting power, ground, SDA and SCL to the board from other microcontrollers.  </p>
<p class="sw left"><a href="https://youtu.be/NDqiGceyoK8"><u>https://youtu.be/NDqiGceyoK8</u></a></p>
<h2 id="h.51qomb3s6nld">Serial Wombat 8B PCB0029</h2>
<p class="sw left">TODO: Add pin diagram</p>
<p class="sw left">This board is a general purpose board.  It has two rows of 8 pins 300 mils apart (the center spacing distance of a standard breadboard).  4 solder jumpers on the bottom of the board allow specification of I2C address between 0x60 and 0x6F .  A pair of solder jumpers enable 2200 ohm pull up resistors on SDA and SCL.  Only one set of pull up resistors should be enabled per I2C bus.  </p>
<p class="sw left">A video is available that shows how to use this board:  </p>
<p class="sw left"><a href="https://youtu.be/M_dcgEdSnF8"><u>https://youtu.be/M_dcgEdSnF8</u></a></p>
<p class="sw left">The board has two sets each of GND/Vcc/SCL/SDA to support daisy chaining.</p>
<p class="sw left">WP0 is also the CH32V003 debug / programming interface.  Noise on this line before a pin mode is assigned to WP0 can disrupt operation, so a 100k pull down resistor is present on this pin.  This won’t matter in most cases, but could be relevant when making ADC measurements with this pin from relatively high impedance sources or when sleep power consumption is a concern.</p>
<h2 id="h.y9bzqnkhttjl">Serial Wombat 8B BRIDGE PCB0030 I2C Smart H Bridge Board</h2>
<p class="sw left"><a href="https://youtu.be/XYiEdBgjhHg"><u>https://youtu.be/XYiEdBgjhHg</u></a></p>
<p class="sw left">Projects:</p>
<h2 id="h.96xzeohckcxc">Serial Wombat 8B GRIP PCB0031 Servo controller with  Feedback </h2>
<p class="sw left"><a href="https://youtu.be/HMHOm75F8vg"><u>https://youtu.be/HMHOm75F8vg</u></a></p>
<p class="sw left">Projects:</p>
<p class="sw left">Don’t crush the cup:  https://youtu.be/SVjtjGIrIqY</p>
<h2 id="h.5939kp6wq3xc">Serial Wombat 8B VELOCITY PCB0034 presoldered with Terminal Blocks</h2>
<p class="sw left"><a href="https://youtu.be/k6zYfq1I8uw"><u>https://youtu.be/k6zYfq1I8uw</u></a></p>
<h2 id="h.g0thy33xw51x">Serial Wombat 8B CRAZY8 PCB0035 64 pin smart I/O expander</h2>
<p class="sw left"><a href="https://youtu.be/kDrOC3F2tO4"><u>https://youtu.be/kDrOC3F2tO4</u></a></p>
<h2 id="h.lxxn0obcr7qd">Serial Wombat 8B BACKPACK PCB0036 I2C Interface Board</h2>
<p class="sw left">Projects:</p>
<p class="sw left">Rotary Encoder with beep on change:  <a href="https://youtu.be/35eQYp4csjE"><u>https://youtu.be/35eQYp4csjE</u></a></p>
<p class="sw left">Adding I2C to a Flysky FR-IA6B RC Receiver:  <a href="https://youtu.be/sXTt6DXpwqo"><u>https://youtu.be/sXTt6DXpwqo</u></a></p>
<h2 id="h.a9nzcwxwwsv3">Serial Wombat 8B Xiao PCB0037 Expansion Board for Seeed Xiao</h2>
<p class="sw left"><a href="https://youtu.be/xy-dYhGfwwg"><u>https://youtu.be/xy-dYhGfwwg</u></a></p>
<h2 id="h.2r8ju8nq3sqo">Serial Wombat 8B BUZZ PCB0038 tone generator</h2>
<p class="sw left"><a href="https://youtu.be/lKe_awPVlXk"><u>https://youtu.be/lKe_awPVlXk</u></a></p>
<h2 id="h.8pvcfvp9ywmc">Serial Wombat 8B REMCON PCB0041 Remote Control RX/TX</h2>
<p class="sw left">Project with Cheap Yellow Display:</p>
<p class="sw left"><a href="https://youtu.be/4sRvFuCCQh8"><u>https://youtu.be/4sRvFuCCQh8</u></a></p>
<h2 id="h.uk6zb9dnfzde">Serial Wombat 8B LSD PCB0042 Low Side Driver</h2>
<p class="sw left">https://youtu.be/aFFruakKQzI</p>
<h2 id="h.p47etmbew1ku">Serial Wombat 8B HSD PCB0046 High Side Driver</h2>
<p class="sw left">https://youtu.be/saRVuCaTFc0</p>
<h2 id="h.u7pgo8zfp0m">Serial Wombat 8B MUX PCB0048 Mux</h2>
<p class="sw left">https://youtu.be/CaBmAK-Z9ZM</p>
</div>
