{#! sources: wiki:Controls (Status bar); wiki:Oscilloscope (memory label); wiki:Multimeter; zoyi:Oscilloscope Mode Main Interface (PDF pp. 8-10); src:src/ui/screens/scope_status.cpp; src:src/ui/application_view.cpp; src:include/openosc/companion/wireless_glyph.hpp; src:src/application/instruments/scope_adjustments.cpp; src:src/ui/components/battery_indicator.cpp; src:src/application/instruments/meter_qc.cpp; src:src/ui/screens/screen_host.cpp; release:v0.23.11; release:v0.23.16; release:v0.23.20; release:v0.24.3; release:v0.24.4; screenshot dmm-vdc; screenshot scope-first-look !#}
The top line of the screen is the **status bar**. It tells you what the instrument is doing right now:
whether it is live or frozen, whether the oscilloscope is waiting for a trigger, and what the battery
is doing. Read it before you read the numbers. This page covers the multimeter and oscilloscope screens.
Their items differ, so each has its own part below.

### The multimeter

{{ shot("dmm-vdc", "The multimeter screen. The top line has the LIVE badge at the left and the battery icon in the corner. On the second line, at the right, the range is shown.") }}

- **{{ says("LIVE") }}** at the top left. The reading follows the probes. Press {{ key("HOLD") }} and
  the badge changes to {{ says("HOLD") }}, and the reading stays still. Press {{ key("HOLD") }} again
  to return to live readings.
- **{{ says("REC") }}** appears while the multimeter is writing a log file to the storage. See
  {{ ref("dmm-tools/logging", "Logging to a file") }}.
- A tag such as *QC ±5%* or *QC Min-Max* stands after the badge while a
  {{ ref("dmm-tools/qc-check", "QC check") }} is running. Its colour follows the latest result.
- On the second line, at the right, **{{ says("AUTO") }}** and the top of the range show the range. The
  unit follows the function you have chosen, such as V, A or Ω. The range is chosen for you.
  {{ ref("dmm-tools/ranges", "Auto and manual range") }} explains the choice.
- The **battery** icon sits in the top right corner. {{ ref("settings/display/status-bar/battery", "Battery") }}
  changes it to show volts or a percentage instead.
- A small **wireless** icon appears near the battery once a Wireless Module has been fitted and has answered.
  See {{ ref("settings/wireless-module", "Wireless Module") }}.

### The oscilloscope

{{ shot("scope-first-look", "The oscilloscope screen. The top line has the TRIG'D badge at the left, the record label and a small bar toward the right, and the battery icon in the corner.") }}

- **The run state** is the word at the top left. In the picture it says {{ says("TRIG'D") }}, which
  means the oscilloscope has found its trigger and is drawing a picture from it. The words are:

  | Word | Meaning |
  | --- | --- |
  | {{ says("RUN") }} | The oscilloscope is running and taking pictures. |
  | {{ says("WAIT") }} | Normal mode is waiting for the trigger to happen. |
  | {{ says("SGL WAIT") }} | Single mode is waiting for its trigger to happen. |
  | {{ says("TRIG'D") }} | The trigger happened, and the picture is from it. |
  | {{ says("SINGLE") }} | Single mode has caught its trigger, and the picture stays on the screen. |
  | {{ says("AUTO") }} | Auto mode, with no trigger, is drawing the picture anyway. |
  | {{ says("ROLL") }} | Roll mode is running. The trace scrolls across the screen. {{ ref("scope-controls/roll", "Slow signals and Roll mode") }} explains it. |
  | {{ says("STOP") }} | The picture is frozen. {{ key("HOLD") }} stopped it. |

  The trigger itself is explained in {{ ref("scope-trigger", "Making the picture stand still") }}.

- **The record label**, here {{ says("8K") }} with a small bar beside it. The label is the size of the
  record the picture uses. The bar shows which part of the record is on the screen. A label such as
  {{ says("<512K") }} means the record used fewer points than its budget.
- **The counter** shows frames per second, or the sample rate, or nothing at all. Which one is set in
  {{ ref("settings/display/status-bar/top-bar-counter", "Top bar counter") }}.
- **A letter**, {{ says("L") }}, {{ says("M") }} or {{ says("H") }}, shows the speed profile the
  oscilloscope is using: 200, 280 or 360 MHz. It only appears when
  {{ ref("settings/display/status-bar/clock-indicator", "Clock indicator") }} is On.
- **Small icons** show the state of the rest of the instrument. A USB icon shows that a computer is
  connected. A generator icon shows that the signal generator's output is on. A wireless icon appears once a
  {{ ref("settings/wireless-module", "Wireless Module") }} has been fitted and has answered, on the oscilloscope, the multimeter
  and the generator screens. It is hidden while the module's power is off. It is muted while the module's Wi-Fi is not up: while
  the link is starting, stopping or unavailable, when Wi-Fi is off and only Bluetooth runs, or when Station mode has no network
  to join or a join has failed. It has faint arcs while it joins or scans for a network. It is in the accent colour when it is connected, or when
  the module runs its own network.
- **The battery** is at the top right, as on the multimeter. While the battery charges, the icon shows a
  plus sign, and the text modes show {{ says("CHG") }}, except Percent at 100 %, which shows the number. The colour of
  the number is set in {{ menu("Settings", "Display", "Status bar", "Battery color") }}.

### Pop-ups over the picture

When a key changes a setting, a short pop-up can appear over the picture with the new value. The multimeter and the
oscilloscope each have their own choice, under {{ menu("Settings", "Keys & tips", "Adjustment pop-ups") }}. The choice is
Off by default. With Off, changing the coupling of a channel with its shortcut still shows a short message, such as
CH1 DC. {{ ref("settings/keys-and-tips/adjustment-popups", "Adjustment pop-ups") }} lists the choices.

### When the word changes

Most of the time the word at the top left is one of the run states above. When something is wrong, or
an operation is running, the word changes to a message instead, such as a capture error or {{ ref("scope-first/auto-setup", "Auto Setup") }}
in progress. Read the word before you change anything. It tells you what the instrument is waiting for.

::: {.callout .try}
On the oscilloscope, press {{ key("HOLD") }}. The word at the top left changes to {{ says("STOP") }},
and the picture stops moving. Press {{ key("HOLD") }} again. The word goes back to a run state, and the
picture moves again.
:::
