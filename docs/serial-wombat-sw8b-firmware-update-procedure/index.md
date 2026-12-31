---
title: Serial Wombat SW8B Firmware Update procedure
---

<div class="guide">
<h1 id="h.m4s01ueatefj">Serial Wombat SW8B Firmware Update procedure</h1>
<p class="sw left">The Serial Wombat 8B firmware can be updated to the latest version using the WombatPanel for windows application, or from the firmware update example sketch in the Arduino library, or using the firmware update sketch in the Python/CircuitPython/MicroPython library.</p>
<h2 id="h.a16webvi35me">Available Serial Wombat 8B Builds</h2>
<p class="sw left">The Serial Wombat 8B chip does not have enough flash memory to hold all pin modes simultaneously.  Therefore, different firmware build images are available for different use cases.  Each firmware build contains a different subset of pin modes.   As of version 2.2.6 these are the available prebuilt firmware images:</p>
<p class="sw left">  <img loading="lazy" width="624" alt="" src="../assets/93c68c473661f5086052f286.png"></p>
<p class="sw left">The most recent firmware builds are available at: </p>
<p class="sw left"><a href="https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat8B/releases/latest"><u>https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat8B/releases/latest</u></a></p>
<p class="sw left">It is possible to build a custom firmware image:</p>
<p class="sw left"><a href="https://youtu.be/cxfktizCmNE"><u>https://youtu.be/cxfktizCmNE</u></a></p>
<h2 id="h.iw2hbbvanw1x">Steps to update the Serial Wombat 8B firmware over I2C with Arduino:</h2>
<p class="sw left"> (see the video at <a href="https://youtu.be/M_dcgEdSnF8">https://youtu.be/M_dcgEdSnF8</a>  ,starting about 7:15)</p>
<ol start="1">
<li>Connect your Serial Wombat 8B chip to your Arduino board I2C, making sure that I2C Pull up resistors are enabled.</li>
<li>Ensure that your Serial Wombat Arduino library is up to date in the Tools / Manage Libraries area of the Arduino IDE.  The most recent firmware is included with the most recent Arduino Library.</li>
<li>Open the SerialWombatChipFinder example at Files/Examples/SerialWombat/_SerialWombatChipFinder .  Run this example and view the results in the Arduino IDE Serial Monitor.  Ensure that a Serial Wombat 8B chip is found.  Note the I2C address of the chip reported.  If no chip is found check your power and connections.  The firmware update sketch will not fix issues if no chip is found in the SerialWombatChipFinder example.</li>
<li>Open the Example sketch in the Files/Examples/SerialWombat/FirmwareUpdate/SW8B_FirmwareUpdateI2C example.</li>
<li>Comment in the line <br>//#define I2C_ADDRESS 0x60<br>By removing the // and change 0x60 to your address if necessary.</li>
<li>Comment in the specific firmware image you want, such as:<br>#define BRUSHED_MOTOR_FIRMWARE </li>
<li>Upload the sketch to Arduino.  Note that because of the size of this sketch it cannot be used on very small memory boards such as Arduino Uno.</li>
<li>Check the Serial Monitor.  If the firmware is already reporting to be the latest version the sketch will prompt to send a capital Y to start the firmware update.  Type Y in the top text area and press send.  If the firmware on the chip does not match the version stored in the sketch then the update will start automatically.   The download will take under a minute, with status updates appearing multiple times per second.  If status updates are coming slowly, then something is wrong.  Check your connections, or contact <a href="mailto:help@serialwombat.com"><u>help@serialwombat.com</u></a> .  </li>
<li>The sketch will do 100% verification of the programmed bytes.  </li>
<li>Load a new sketch, such as the SerialWombatChipFinder sketch, into the Arduino board.</li>
<li>Power cycle the system.  The SerialWombatChipFinder sketch should find the Serial Wombat 8B board with the new firmware version.</li>
</ol>
<h2 id="h.xa8ly94tw8cj">Steps to update the Serial Wombat 8B firmware over I2C with WombatPanel:</h2>
<p class="sw left"> (see the video at <a href="https://www.youtube.com/watch?v=8Q3kCeHXBUE&amp;feature=youtu.be"><u>https://www.youtube.com/watch?v=8Q3kCeHXBUE&amp;feature=youtu.be</u></a>  , for easy creation of a USB to I2C bus)<br></p>
<ol start="1">
<li>Connect your Serial Wombat 8B chip to your Arduino board or Raspberry Pi Pico Board I2C, making sure that I2C Pull up resistors are in place.  </li>
<li>If using Arduino, ensure your Arduino Serial Wombat library is updated, and load the File/Examples/SerialWombat/_Bridge_UART115toI2C_WithAddressing sketch.  If using a Raspberry Pi Pico download the bridge app as described in video <a href="https://youtu.be/8Q3kCeHXBUE"><u>https://youtu.be/8Q3kCeHXBUE</u></a><br></li>
<li>Install the latest Serial Wombat Panel application from <a href="https://github.com/BroadwellConsultingInc/SerialWombatCsharpLib/tree/main/WombatPanelReleases"><u>https://github.com/BroadwellConsultingInc/SerialWombatCsharpLib/tree/main/WombatPanelReleases</u></a> .  The installer is inside of a zip file.  Copy it out of the zip file before running it.  </li>
<li>Open Serial Wombat Panel.  Choose Port…OpenSerial .  Choose the COM port of your board, and set the I2C address.  For the Serial Wombat 8B boards vary from address 0x60 to 0x6F depending on model, and solder jumpers. The silkscreen printing on the Serial Wombat board documents the base address and the address addition for each jumper.  Choose an “open” button appropriate for your board type.  Different boards manipulate serial control pins differently.    Ensure any other applications that use the Serial Port, such as Arduino Serial Monitor or the 3d printing software CURA are closed before opening the port.</li>
<li>The WombatPanel application will interrogate the Serial Wombat chip.  If all goes well a line similar to<br>Serial Wombat SW8B on port COM23 detected, firmware version 2.2.6 <br>Will be visible in the status box, or the WombatPanel application will alert that the chip is in bootloader mode.  If this doesn’t occur, check your connections, COM port number, etc.  Contact <a href="mailto:help@serialwombat.com"><u>help@serialwombat.com</u></a> if you need help.</li>
<li>Select the menu item Tools…Download New firmware.    The application will search github for the latest Serial Wombat 8B firmware images.  Select a firmware image on the left.  If you are unsure which image to load, select the pin modes you need on the right and images without those modes will be disabled.  Choose download and install.  Alternatively, Use local HEX file can be chosen to downgrade to a prior version, or load a custom built firmware.</li>
<li>The firmware should download.   The process can be sped up slightly by unchecking the Display Packets checkbox in the main window.  </li>
<li>Close the download window.  The Serial Wombat chip is ready to use.</li>
</ol>
<h2 id="h.adm74mbpv7ws">Steps to update the Serial Wombat 8B firmware over I2C with CircuitPython:</h2>
<ol start="8">
<li>Download the latest Serial Wombat hex file from https://github.com/BroadwellConsultingInc/SerialWombat/tree/main/SerialWombat8B/releases/latest<br></li>
<li> Connect your Serial Wombat 8B chip to your Raspberry Pi Pico  or other CircuitPython compatible Board I2C that has CircuitPython installed, making sure that I2C Pull up resistors are enabled.  </li>
<li>Download the Serial Wombat Python library from <a href="https://github.com/BroadwellConsultingInc/SerialWombatPython"><u>https://github.com/BroadwellConsultingInc/SerialWombatPython</u></a></li>
<li>Copy to the CircuitPython device: <br>- the .hex file, <br>-<a href="http://SerialWombat.py"><u>SerialWombat.py</u></a> from the root directory of the library<br>-SerialWombatPython\examples\FirmwareUpdate\SW8B_FirmwareUpdate\SW8B_FirmwareUpdate.py <br>-SerialWombatPython\interfaces\circuitpython\<a href="http://ArduinoFunctions.py"><u>ArduinoFunctions.py</u></a><br>-SerialWombatPython\interfaces\circuitpython\SerialWombatChip_cp_i2c\SerialWombat_interface.py</li>
<li>Modify SW8B_FirmwareUpdate.py SW_ADDRESS to match your Serial Wombat chip’s address</li>
<li>Modify SerialWombat_interface.py  I2C Pins on your CircuitPython board ( for example: SW_SCL_PIN = board.GP3 <br>SW_SDA_PIN = board.GP2</li>
<li>Run the SW8B_FirmwareUpdate.py script</li>
</ol>
</div>
