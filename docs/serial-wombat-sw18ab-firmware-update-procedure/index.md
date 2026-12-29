---
title: Serial Wombat SW18AB Firmware Update procedure
---

<div class="guide">
<h1 id="h.j7lio058aawd">Serial Wombat SW18AB Firmware Update procedure</h1>
<p class="sw left">The Serial Wombat 18AB firmware can be updated to the latest version using the WombatPanel for windows application, or from the firmware update example sketch in the Arduino library, or using the firmware update sketch in the Python/CircuitPython/MicroPython library.</p>
<h2 id="h.3cl18hhmp8iq">Steps to update the Serial Wombat 18AB firmware over I2C with Arduino:</h2>
<p class="sw left"> (see the video at <a href="https://www.youtube.com/watch?v=q7ls-lMaL80"><u>https://www.youtube.com/watch?v=q7ls-lMaL80</u></a> ,starting about 2:20)</p>
<ol start="1">
<li>Connect your Serial Wombat 18AB chip to your Arduino board I2C, making sure that I2C Pull up resistors are in place.</li>
<li>Ensure that your Serial Wombat Arduino library is up to date in the Tools / Manage Libraries area of the Arduino IDE.  The most recent firmware is included with the most recent Arduino Library.</li>
<li>Open the SerialWombatChipFinder example at Files/Examples/SerialWombat/_SerialWombatChipFinder .  Run this example and view the results in the Arduino IDE Serial Monitor.  Ensure that a Serial Wombat 18AB chip is found.  Note the I2C address of the chip reported.  If no chip is found check your power and connections.  The firmware update sketch will not fix issues if no chip is found in the SerialWombatChipFinder example.</li>
<li>Open the Example sketch in the Files/Examples/SerialWombat/FirmwareUpdate/SW18B_FirmwareUpdateI2C example.</li>
<li>If your Serial Wombat chip is on an address other than 0x6B then change the line <br>#define I2C_ADDRESS 0x6B <br>To match your address</li>
<li>Upload the sketch to Arduino.  Note that because of the size of this sketch it cannot be used on very small memory boards such as Arduino Uno.</li>
<li>Check the Serial Monitor.  If the firmware is already reporting to be the latest version the sketch will prompt to send a capital Y to start the firmware update.  Type Y in the top text area and press send.  If the firmware on the chip does not match the version stored in the sketch then the update will start automatically.   The download will take a few minutes, with status updates appearing multiple times per second.  If status updates are coming slowly, then something is wrong.  Check your connections, or contact <a href="mailto:help@serialwombat.com"><u>help@serialwombat.com</u></a> .  </li>
<li>The sketch will check the CRC of the downloaded flash area against a known value.  If this is successful the chip will jump to the new application software upon reboot.  If not, the chip will remain in bootloader mode upon reboot.</li>
<li>Load a new sketch, such as the SerialWombatChipFinder sketch, into the Arduino board.</li>
<li>Power cycle the system.  The SerialWombatChipFinder sketch should find the Serial Wombat 18AB board with the new firmware version.</li>
</ol>
<h2 id="h.xtljbl3ptfc">Steps to update the Serial Wombat 18AB firmware over I2C with WombatPanel:</h2>
<ol start="1">
<li>Connect your Serial Wombat 18AB chip to your Arduino board or Raspberry Pi Pico Board I2C, making sure that I2C Pull up resistors are in place.  </li>
<li>If using Arduino, ensure your Arduino Serial Wombat library is updated, and load the File/Examples/SerialWombat/_Bridge_UART115toI2C_WithAddressing sketch.  If using a Raspberry Pi Pico download the bridge app as described in video <a href="https://youtu.be/8Q3kCeHXBUE"><u>https://youtu.be/8Q3kCeHXBUE</u></a><br></li>
<li>Install the latest Serial Wombat Panel application from <a href="https://github.com/BroadwellConsultingInc/SerialWombatCsharpLib/tree/main/WombatPanelReleases"><u>https://github.com/BroadwellConsultingInc/SerialWombatCsharpLib/tree/main/WombatPanelReleases</u></a> .  The installer is inside of a zip file.  Copy it out of the zip file before running it.  </li>
<li>Open Serial Wombat Panel.  Choose Port…OpenSerial .  Choose the COM port of your board, and set the I2C address.  For the Serial Wombat 18AB this is 0x6B by default, but could be 68, 69 or 6A depending on address resistors.  Choose an open button appropriate for your board type.  Different boards manipulate serial control pins differently.    Ensure any other applications that use the Serial Port, such as Arduino Serial Monitor or the 3d printing software CURA are closed before opening the port.</li>
<li>The WombatPanel application will interrogate the Serial Wombat chip.  If all goes well a line similar to<br>Serial Wombat SW18AB on port COM23 detected, firmware version 2.2.6 <br>Will be visible in the status box, or the WombatPanel application will alert that the chip is in bootloader mode.  If this doesn’t occur, check your connections, COM port number, etc.  Contact <a href="mailto:help@serialwombat.com"><u>help@serialwombat.com</u></a> if you need help.</li>
<li>Select the menu item Tools…Download New firmware.    The application will search github for the latest Serial Wombat 18AB firmware.  Select the radio button for the firmware on the left.  All pin modes are loaded with the Serial Wombat 18AB firmware, so ignore the Pin Modes window.  Choose download and install.  Alternatively, Use local HEX file can be chosen to downgrade to a prior version, or load a custom built firmware.</li>
<li>The firmware should download.   The process can be sped up slightly by unchecking the Display Packets checkbox in the main window.  Upon completion a CRC will be calculated on the programmed flash memory, and compared against a CRC stored in the image.  The numbers should match.</li>
<li>Close the download window.  The Serial Wombat chip is ready to use.</li>
</ol>
<h2 id="h.hwlrpbanawu5">Steps to update the Serial Wombat 18AB firmware over I2C with CircuitPython:</h2>
<ol start="1">
<li>Download the latest Serial Wombat hex file from <a href="https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat18A_18B/releases/latest"><u>https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat18A_18B/releases/latest</u></a><br></li>
<li> Connect your Serial Wombat 18AB chip to your Raspberry Pi Pico  or other CircuitPython compatible Board I2C that has CircuitPython installed, making sure that I2C Pull up resistors are in place.  Use a board with sufficient space to hold the 500kbyte long Serial Wombat 18AB Hex file. </li>
<li>Download the Serial Wombat Python library from <a href="https://github.com/BroadwellConsultingInc/SerialWombatPython"><u>https://github.com/BroadwellConsultingInc/SerialWombatPython</u></a></li>
<li>Copy to the CircuitPython device: <br>- the .hex file, <br>-<a href="http://SerialWombat.py"><u>SerialWombat.py</u></a> from the root directory of the library<br>-SerialWombatPython\examples\FirmwareUpdate\SW18B_FirmwareUpdate\SW18B_FirmwareUpdate.py <br>-SerialWombatPython\interfaces\circuitpython\<a href="http://ArduinoFunctions.py"><u>ArduinoFunctions.py</u></a><br>-SerialWombatPython\interfaces\circuitpython\SerialWombatChip_cp_i2c\SerialWombat_interface.py</li>
<li>Modify SW18AB_FirmwareUpdate.py SW_ADDRESS to match your Serial Wombat chip’s address (0x6B if no address resistor added) </li>
<li>Modify SerialWombat_interface.py  I2C Pins on your CircuitPython board ( for example: SW_SCL_PIN = board.GP3 <br>SW_SDA_PIN = board.GP2</li>
<li>Run the SW18AB_FirmwareUpdate.py script</li>
</ol>
<p class="sw left"><br></p>
</div>
