---
title: Software UART Receive and Transmit Mode
---

<div class="guide">
<h1 id="h.gk0lawkjffya">Software UART Receive and Transmit Mode</h1>
<div class="table-scroll"><table><tbody><tr><td><p class="sw left">Pin Mode Name</p></td><td><p class="sw left">Software UART</p></td></tr><tr><td><p class="sw left">Pin Mode Firmware ID</p></td><td><p class="sw left">13</p></td></tr><tr><td><p class="sw left">Pin Type Required</p></td><td><p class="sw left">Any</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 4B chips</p></td><td><p class="sw left">no</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8B chips</p></td><td><p class="sw left">Yes, Communication build</p></td></tr><tr><td><p class="sw left">Available on Serial Wombat 8C chips</p></td><td><p class="sw left">Yes</p></td></tr><tr><td><p class="sw left">Serial Wombat 18AB Throughput consumed</p></td><td><p class="sw left">Varies with baud rate and send/receive frequency. 10 to 15% for a TX/RX pair at 19,200.</p></td></tr><tr><td><p class="sw left">Arduino Class Documentation</p></td><td><p class="sw left"><a href="https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_u_a_r_t.html"><u>https://broadwellconsultinginc.github.io/SerialWombatArdLib/class_serial_wombat_u_a_r_t.html</u></a></p></td></tr><tr><td><p class="sw left">Tutorial Video</p></td><td><p class="sw left">N/A</p></td></tr><tr><td><p class="sw left">Implements Processed Input Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Implements Scaled Output Functions</p></td><td><p class="sw left">No</p></td></tr><tr><td><p class="sw left">Requires Timing Resource Manager resources</p></td><td><p class="sw left">No </p></td></tr><tr><td><p class="sw left">Functions if Timing Resource Manager resources are unavailable</p></td><td><p class="sw left">N/A </p></td></tr></tbody></table></div>
<p class="sw left">This pin mode allows pins to send or receive UART data via signal processing implemented in the Serial Wombat firmware.  This mode can be used when insufficient hardware based UARTs are available to meet user needs and relatively low data rates are acceptable.  </p>
<p class="sw left">The pin mode’s memory is used by default for queuing RX and TX data.  </p>
<p class="sw left">For deeper queues a queue in the User Buffer area can be allocated for RX and one for TX prior to as part of begin for this mode.  Size of these queues should be determined based on system needs.  The User needs to ensure that the created queues do not overlap with other structures created in the User Buffer.  See the section on <a href="../../serial-wombat-18ab-and-8b-user-ram-buffer-queues/"><u>User RAM Buffer Queues</u></a> for more information</p>
<p class="sw left">Warning:  The Serial Wombat Software UART pin mode requires significant CPU utilization on the Serial Wombat microcontroller.  This utilization increases as baud rates and bytes processed increase.   The Serial Wombat chip is not capable of running the Software UART pin mode on all pins simultaneously due to processing speed constraints.  Exceeding more than the available CPU power may cause the Serial Wombat chip to malfunction.  See the section on Serial Wombat 18AB Throughput management for more information.</p>
<p class="sw left">Note: Due to the overhead of querying and retrieving data over I2C from the SerialWombat Software UART, data loss is likely when receiving streams of data greater than the buffer size at higher</p>
<p class="sw left">baud rates.</p>
<p class="sw left">On Arduino the wrapper class for this pin mode inherits from the Arduino Stream class, so functions such as println() can be used once the UART is initialized.</p>
<p class="sw left">A full Serial Wombat packet send / receive sequence (8 bytes in each direction) over I2C or the main UART is necessary to query the status of the queues or to read or receive a byte of data.  </p>
<p class="sw left">The protocol becomes more efficient if multiple bytes are read or written using the readBytes or </p>
<p class="sw left">write(const uint8_t* buffer, size_t size) interfaces rather than read() or write(uint8_t data).</p>
<p class="sw left">The class must be assigned to a pin.  This may be either the receive or transmit pin.</p>
<p class="sw left">Available baud rates are:</p>
<p class="sw left"> - 300  </p>
<p class="sw left"> - 1200 </p>
<p class="sw left"> - 2400  </p>
<p class="sw left"> - 4800  </p>
<p class="sw left"> - 9600  </p>
<p class="sw left"> - 19200 </p>
<p class="sw left"> - 38400  (Transmit only, receive may be unreliable )</p>
<p class="sw left"> - 57600  (Transmit only, receive may be unreliable )</p>
</div>
