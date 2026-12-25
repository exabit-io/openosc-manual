{#! sources: wiki:Troubleshooting; wiki:FAQ; zoyi:baseline-calibration (ZT-703S manual, PDF p23); src:src/recovery/controller.cpp; src:include/openosc/ui/format/meter.hpp; src:src/measurement/dmm/uart_dma.cpp; src:src/measurement/dmm/link_watchdog.cpp; release:v0.23.20; release:v0.23.32; src:src/storage/volume_guard.cpp; src:include/openosc/generator/waveform.hpp; src:include/openosc/generator/capabilities.hpp; wiki:Calibration; src:src/application/controller.cpp; src:src/application/data_actions.cpp; src:src/instrument/data_access.cpp !#}
Find what you see in the first column of the table for your instrument. The second column gives the cause. The
third column gives the fix, with a link to the section that explains it. The Recovery screens are listed in
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.

::: {.callout .jargon}
**SCPI.** The command language that a computer uses to send commands to the instrument over USB. **Auto Setup**
is the oscilloscope's one-press setting that fits the picture to the signal. **DMA** is a way of moving data
from the converters to memory without the processor doing each copy.
:::

### Multimeter

| Symptom | Cause | What to do |
| --- | --- | --- |
| The reading shows {{ says("NO VALUE") }}. | The meter has no number yet: its display shows blanks or dashes. {{ says("NO VALUE") }} during a range change is normal. | Wait for the range change to finish. Auto and manual range are explained in {{ ref("dmm-tools/ranges", "Auto and manual range") }}. |
| The reading shows OL and the {{ says("OVERLOAD") }} badge. | The input is above the range you are on. | In AUTO the meter moves up by itself. In MANUAL, lift both probes, step up one range, check the unit on the screen, then connect black first and red second. If OL stays on the top range, leave the probes off and check {{ ref("safety/limits", "What the inputs can take") }}. See {{ ref("dmm-tools/ranges", "Auto and manual range") }}. |
| Continuity or diode test shows OL. | These have no range to step up. OL is what to expect with no path between the probes, or with a diode the wrong way round. | If the part is in a circuit, disconnect every supply first: {{ ref("bench/safe", "Stay safe while you build") }}. Then see {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}. |
| The reading shows {{ says("INVALID") }}. | A reading that cannot be interpreted. Just after the multimeter starts, it can also be an error on the link to the meter's chip, which the instrument then restarts by itself. | Just after a start, wait a few seconds. If it stays, report it: {{ ref("troubleshooting/symptoms#report", "Reporting a problem") }}. |

### Oscilloscope

| Symptom | Cause | What to do |
|---------------|-------------|-------------|
| A tap of AUTO starts Auto Setup, not a reset of the pan. | The default AUTO key is Quick: a tap starts Auto Setup. | Choose Classic under {{ menu("Settings", "Keys & tips", "Scope shortcuts", "AUTO key") }} (Scope shortcuts is on the {{ row_page("settings/keys-and-tips/scope-shortcuts") }} page of the Keys & tips list). See {{ ref("settings/keys-and-tips/scope-shortcuts/auto-key", "AUTO key") }} and {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}. |
| The arrows on the Trigger card change how much is captured before the trigger. | From version 0.21.7 the left and right arrows on the Trigger card set the pretrigger. | To pan an existing record, use the Position card, selected with {{ key("F2") }}. See {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }} and {{ ref("scope-controls/zoom-pan", "Zoom and pan") }}. |
| After Back from the F4 hold cursor shortcut, the arrows do not act as you expect. | The arrows move the selected cursor. {{ key("F4") }} selects the next cursor line or pair. | See {{ ref("scope-measure/cursors", "Cursors") }}. |
| The top line shows `<512K`. | The picture used fewer points than the memory budget. Fast acquisitions can keep some memory for DMA. | Not a fault. For the exact length per channel, see {{ ref("scope-controls/horizontal", "Time per division") }}. |
| The screen shows {{ says("Factory calibration unavailable") }} and {{ says("Scope readings use approximate defaults") }}. | The built-in calibration record could not be read. The oscilloscope then uses built-in zero and scale values, and its readings are approximate. The notice comes up again each time you enter the Scope while this is so. | Report the unit, as in {{ ref("troubleshooting/symptoms#report", "Reporting a problem") }}, with the output of `SYST:CAL:FACT:FORM?` if you can. See {{ ref("computer/remote", "Remote control") }} for SCPI. |
| A reading is ten times too big or too small. | The channel's probe ratio does not match the switch on the probe. | Set the ratio to match X1 or X10. See {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. |
| A known DC voltage reads too high or too low on a channel. | The gain of that range is off, or the zero is: one known level shows only the two together. The zero calibrations do not change the gain. | Ground the tip and read it first: if the trace is not on the zero line, run Hardware zero ({{ ref("calibration/how#hardware-zero", "Running the calibrations, Hardware zero") }}). Check the probe ratio. Then correct the range with the known voltage: {{ ref("calibration/how#gain", "Running the calibrations, Gain") }}. If you do not know the source's common point, or that it is separated from mains, do not connect to it: {{ ref("safety/usb-not-isolated#what-to-do", "The USB port is not isolated, What to do") }}. |
| CH1 and CH2 read the same signal differently. | The two channels' gains differ, or their zeros do: on one level a higher trace can be either. | Ground both tips and put both zero markers at one height. If the traces differ there, run Hardware zero as in the next row. If they agree, compare the height of a wave with two levels, not one level, and see {{ ref("calibration/how#match", "Running the calibrations, Match the two channels") }}. It makes them agree with each other, not with the true voltage. Both ground clips go on the same common point of the source. If you do not know that point, or that the source is separated from mains, do not connect to it: {{ ref("safety/usb-not-isolated#what-to-do", "The USB port is not isolated, What to do") }}. |
| The oscilloscope zero is off. | The analog zero does not sit where the built-in calibration expects. | Take both probes off any circuit, connect each probe tip to its own ground clip, and run Hardware zero, as in {{ ref("calibration/how#hardware-zero", "Running the calibrations, Hardware zero") }}. To switch your corrections off, use {{ ref("settings/device/scope-calibration/use-factory-zero", "Use factory zero") }}. |
{% if board.id == "zt703s" %}| The zero has moved after a large change of temperature, or after the instrument was not used for a long time. | The manufacturer's manual for the ZT-703S calls this a baseline offset, and names those two causes (page 19). | Take both probes off any circuit first. For a small offset, disconnect both inputs and run {{ ref("settings/device/scope-calibration/software-zero", "Software zero") }}. For a larger one, ground both inputs and run {{ ref("settings/device/scope-calibration/hardware-zero-pwm", "Hardware zero (PWM)") }}, as in {{ ref("calibration/how", "Running the calibrations") }}. |
{% endif %}

{{ shot("troubleshooting-notice", "The two notices together, as the firmware's screen test draws them: the factory calibration notice and a settings notice from start-up.") }}

### Generator

| Symptom | Cause | What to do |
| --- | --- | --- |
| You measure a square wave of about 1 kHz, not your wave, or a square wave is on the generator output while the output reads {{ says("Off") }}. | This is the 1 kHz reference: while the oscilloscope is in use and the generator output is off, the instrument puts its probe-check square on the output. It is not a fault. | To use your own wave, switch the output on. To stop the square, switch the reference off: {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}. Before you change the wiring or connect another circuit, take the signal lead off and disconnect every other supply: {{ ref("bench/safe", "Stay safe while you build") }}. Finish the wiring and check it before you connect a supply again, and clip the signal lead on last. |
| There is no signal on the generator output while it reads {{ says("Off") }}. | That is normal when {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off, when the oscilloscope is not in use, while a zero calibration runs, or while the multimeter's serial output is on. | For your own wave, switch the output on. For the 1 kHz square, switch to the oscilloscope and check that the reference is on. |
{% if board.id == "zt706s" %}| The amplitude is smaller than you set, with the note {{ says("Amplitude clamped to shape limit") }}. | The frequency is too high for that amplitude. | Lower the frequency or the amplitude. See {{ ref("generator/level-module", "Output level") }}. |
{% endif %}| The output level is not the value you set. | The generator is not calibrated. A wrong probe ratio also changes what you read. | {% if board.id == "zt703s" %}On this model the level is set in volts, DAC codes or profiles. See {{ ref("generator/level-dac", "Output level") }}.{% else %}On this model the amplitude is nominal. See {{ ref("generator/level-module", "Output level") }}.{% endif %} Calibration in this manual covers the oscilloscope only. |

### Installing and files

| Symptom | Cause | What to do |
| --- | --- | --- |
| The instrument does not start the firmware. Recovery opens by itself. | No valid firmware is installed. | Hold {{ key("F2") }} while you switch the instrument on to open Recovery. {{ ref("install/empty-drive#save", "Save your files first") }}, then install the firmware again: {{ ref("install/firmware", "Step 2: install the firmware") }}. See also {{ ref("install/updating", "Updating later") }}. |
{% if board.id == "zt703s" %}| The Recovery file disappears from the drive, but nothing is installed. | Some ZT-703S units, with boot version 1.0.15, install only files with a name like `ZOYI-703S-FW-V143.ZTK`. | Rename the file to `ZOYI-703S-FW-V143.ZTK` and copy it again. See {{ ref("install/recovery", "Step 1: install Recovery") }}. |
{% endif %}| {{ says("IMAGE REJECTED") }} in Recovery. | The file is for the other model, or it is damaged. | Check the model in the file name and the SHA-256 on the release page. The other Recovery messages are in {{ ref("troubleshooting/recovery-screens", "Recovery") }}. |
| The computer does not see a USB drive. | The storage appears as a USB drive only in Recovery. The running firmware appears as a USB instrument. | Start Recovery to see the drive. See {{ ref("install/recovery", "Step 1: install Recovery") }} and {{ ref("computer/usb-modes", "USB modes") }}. |
| USB disconnects or is not detected. | USB data works only in the 200/100 profile. Switching between the oscilloscope and the multimeter makes the instrument change what it reports itself as, and it reconnects, unless a program has turned on parallel mode (`SYST:PAR ON`). | Use the 200/100 profile, see {{ ref("settings/device/performance/run-mode", "Run mode") }}. Connect directly to a computer port. After switching instruments, reopen the connection. See {{ ref("computer/usb-modes", "USB modes") }}. |
| The keys do nothing, while the screen still updates. | The instrument is in USB Remote: a computer has control. | Hold {{ key("MENU") }} until the notice reads {{ says("USB Remote off") }}. See {{ ref("computer/remote", "Remote control") }}. |
| Settings look wrong after you edited a file on the computer. | A file that cannot be read is renamed to `.bad`. The settings then come from the previous version, or from the copy in `/openosc/SETCOPY/`. | Compare the file with your new one, fix it, then choose {{ ref("settings/files-and-usb/reload-settings-json", "Reload settings JSON") }}. To return to the defaults, use {{ ref("settings/device/restore-settings", "Restore settings") }}. |
| The screen shows {{ says("Bad settings archived; backup copy restored") }} at start-up. | A settings file could not be read. It was archived as `.bad`, and the copy in `/openosc/SETCOPY/` was used. If no valid copy was there, the screen says {{ says("Bad settings archived; defaults written") }} and the defaults are used. | As in the row above: compare, fix the file and reload it, or restore the defaults. |
| The screen says {{ says("Disk read-only. Run Check FAT in Recovery") }}, Recovery says {{ says("USB READ ONLY. CHECK FAT") }}, or the `openosc` folder or your files are gone. | The drive's record of its files is damaged, and OpenOSC has stopped writing to it, or the damage is already done. | Copy what you can read before anything else. Then see {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}. |
| The instrument starts in English although you chose another language, or Recovery refuses a localised file with {{ says("INVALID OPENOSC IMAGE HEADER") }} or {{ says("FONT PACK IS INVALID") }}. | The plain `.OSC` holds English only, the fonts have been lost from the drive, or your Recovery is older than the file. | Take the `.OSC` for your model and language from the localised package, check its checksum, and install a Recovery of the same release first if yours is older. See {{ ref("install/updating", "Updating later") }}. |
| {{ says("FAT ERROR") }} or {{ says("FAT REPAIR REQUIRED") }} in Recovery, for example during {{ says("BACKUP FACTORY BOOT") }}. The file system is damaged. | The file system on the storage needs a repair. | {{ ref("install/empty-drive#save", "Save your files first") }}: copy what you can read, stop if a file you cannot replace will not copy, and eject the drive. Then choose {{ says("CHECK / REPAIR FAT") }}, confirm the repair it offers, and select the action again. Format only as a last resort. See {{ ref("troubleshooting/recovery-screens", "Recovery") }}. |

### Power and battery

| Symptom | Cause | What to do |
| --- | --- | --- |
| Settings were lost after a reset. | Settings are saved at an orderly power-off, at a restart and when Recovery is entered. Changes made since the last save are lost. | Switch the instrument off with the red {{ key("POWER") }} key before you remove the battery or reset it. See {{ ref("tour/power", "Switching on and off") }}. |
| The instrument switches off when you release the power button. | No cause is given: the OpenOSC documentation gives only the fix. | If you can reach the drive, {{ ref("install/empty-drive#save", "Save your files first") }}. Then install a Recovery and a firmware from the same stable release, the one the releases page marks as *Latest*. It may be older than the version of this manual: see {{ ref("install/updating", "Updating later") }}. |
| The battery indicator shows CHG. | The firmware detects active charging from the board's status lines. It has no battery current reading, so a percentage can reach 100 % early during the constant-voltage phase. | This is expected while charging. {{ ref("settings/device/power/battery-correction/battery-gain", "Battery gain") }} and {{ ref("settings/device/power/battery-correction/battery-offset", "Battery offset") }} correct the displayed voltage and the estimate. For charging, see {{ ref("safety/battery", "Battery and charging") }}. |

### Reporting a problem

{{ place("report") }}Open a [bug report](https://github.com/bve/OpenOSC/issues/new/choose) with:

- the model and the firmware version, from {{ ref("settings/device/about", "About") }};
- the performance profile, see {{ ref("scope-controls/performance", "Performance profiles") }};
- what you did, what you expected and what happened;
- a screenshot, taken by holding {{ key("HOLD") }}, if the problem is on the screen. Some screens cannot be saved:
  see {{ ref("files/screenshots", "Screenshots") }};
- for USB problems: the operating system, the computer software, and whether a hub is used.

Do not attach your factory block backup. It contains your unit's calibration, and the report does not need it.
Questions go in the project's [Discussions](https://github.com/bve/OpenOSC/discussions).
{% if corrections %}

A mistake in this manual does not go to the project, whose author did not write it: report it at
{{ corrections }}, with the edition ({{ edition }}) and the page.
{% endif %}
