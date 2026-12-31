---
title: Hardware UART Receive and Transmit Pin Mode
---

<div class="guide">
<h1 id="h.h6fc93a1i1rz">Hardware UART Receive and Transmit Pin Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Hardware UART</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">17 (SW18AB, SW8B) and 23 (SW18AB only)</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Enhanced Digital Performance</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Communication build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Negligible</p></td></tr><tr><td><p class="sw left">API Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_u_a_r_t.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_u_a_r_t.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left"><a href="https://youtu.be/C1FjcaiBYZs"><u>https://youtu.be/C1FjcaiBYZs </u></a>(Serial Wombat 4B chip Equivalent Pin Mode)</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No </p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A </p></td></tr></tbody></table></div>
<p class="sw left">This pin mode allows use of the Serial Wombat 18AB chips&#x27;s internal two UART hardware modules to send and receive data at standard baud rates in 8-N-1 format.</p>
<p class="sw left">The Serial Wombat 8B chip has one UART hardware module.  Pins 4 and 5 must be used for Tx and Rx.</p>
<p class="sw left">The Serial Wombat 8C chip has two UART hardware modules.   Pins 4 and 5 must be used for Tx and Rx for UART 0.  Pins TODO and TODO must be used for UART 1 </p>
<p class="sw left">The Serial Wombat 18AB chip has a 64 byte transmit buffer and 128 byte receive buffer.</p>
<p class="sw left">Therefore, up to 64 bytes can be sent to the SerialWombatUART at a time.</p>
<p class="sw left">Attempts to send more than that will result in the write, print, etc command</p>
<p class="sw left">blocking until space is available on the SerialWombatUART to buffer the data.</p>
<p class="sw left">The Serial Wombat 8B and 8C chips have 64 byte transmit and receive buffers.</p>
<p class="sw left">Received data is buffered on the Serial Wombat chip until it is retrieved from the</p>
<p class="sw left">host.  </p>
<p class="sw left">Note:   Due to the overhead of querying and retrieving data from the SerialWombatUART,</p>
<p class="sw left">data loss is likely when receiving streams of data greater than the buffer size at higher</p>
<p class="sw left">baud rates.</p>
<p class="sw left">To minimize this possibility, read data frequently from the Serial Wombat chip.</p>
<p class="sw left">This pin mode can Send, Receive, or both. Two instances of this pin mode can be used on the Serial Wombat 18AB chip by using the interface begin() call which takes a hardware indicator of 0 or 1.</p>
<p class="sw left">On Arduino the wrapper class for this pin mode inherits from the Arduino Stream class, so functions such as println() can be used once the UART is initialized.</p>
<p class="sw left">A full Serial Wombat packet send / receive sequence (8 bytes in each direction) over I2C is necessary to query the status of the queues or to read or receive a byte of data.  Therefore, the protocol becomes more efficient if multiple bytes are read or written using the readBytes or </p>
<p class="sw left">write(const uint8_t* buffer, size_t size) interfaces rather than read() or write(uint8_t data).</p>
<p class="sw left">The class must be assigned to a pin.  This may be either the receive or transmit pin.</p>
<p class="sw left">Serial Wombat 18AB pins must be enhanced digital performance pins.</p>
<p class="sw left">Available baud rates are:</p>
<p class="sw left"> - 300  </p>
<p class="sw left"> - 1200 </p>
<p class="sw left"> - 2400  </p>
<p class="sw left"> - 4800  </p>
<p class="sw left"> - 9600  </p>
<p class="sw left"> - 19200 </p>
<p class="sw left"> - 38400  </p>
<p class="sw left"> - 57600  </p>
<p class="sw left"> - 115200</p>
<p class="sw left"><a href="https://youtu.be/C1FjcaiBYZs"><img loading="lazy" width="480" alt="" src="../../assets/010080bde4f617bea8781e56.png"></a></p>
<p class="sw left"><a href="https://youtu.be/C1FjcaiBYZs"><u>https://youtu.be/C1FjcaiBYZs</u></a></p>
</div>
