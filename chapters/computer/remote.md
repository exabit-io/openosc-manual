{#! sources: wiki:SCPI-Reference; wiki:Third-Party-Applications; wiki:USB-and-Remote-Mode; docs/SCPI_DESKTOP.md; src:src/application/remote/mode.cpp; src:src/scpi/common.cpp; src:src/scpi/system.cpp; locales/en.json !#}
**SCPI** (Standard Commands for Programmable Instruments) is a plain-text language that a computer uses to talk to an
instrument. A program sends a line such as `*IDN?` and the instrument answers with `OpenOSC`, a profile name, its serial
number and its firmware version. Commands can set a range, read a measurement, start a capture or save a file, so a computer can
do the job of the front panel. You do not need to know SCPI to use the instrument; this page is for when you want a
computer to drive it.

**You need:** the {{ board.label }}, a USB data cable, and a computer. The connection and its choices are in
{{ ref("computer/usb-modes", "USB modes") }}.

::: {.callout .safety}
Remote control does not change the USB isolation rule. While the instrument is on a computer, the ground clips of both
probes are joined to the computer's USB ground. Do not leave probes on a circuit unless you know its common and that it
is separated from mains. {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} gives the rule.
:::

### How the computer connects

On current operating systems the instrument appears as a USB instrument with two interfaces. The **USBTMC** interface
carries SCPI and binary waveforms, and is used by programs built on a VISA library. The **CDC** interface is a virtual
serial port that carries the same SCPI commands as text. The serial port needs no driver on current systems.
Each command line ends with a line feed, or with a carriage return and a line feed. If a command gets no answer in a
terminal program, set the program to send one of these when you press Enter.

Two things matter for a stable connection. Plug the cable straight into the computer, because USB hubs are a known
cause of disconnects. And the instrument's active screen sets the identity it reports, unless parallel mode is on
(below): the oscilloscope profile while the oscilloscope is in use, and the multimeter profile while the multimeter is
in use. Switching between the two reconnects the USB link, which the project's wiki puts at about 0.3 seconds: reopen
the connection and check the answer to `*IDN?`.

The profile name is not the model of your instrument. It is `DS1052` for the oscilloscope profile and `XDM1041` for the
multimeter profile, names that existing programs recognise. To read the model and the firmware version, send
`SYST:CAP?` and look for `MODEL=` and `FW=` in the answer.

{{ place("parallel") }}A program can also turn on **parallel mode** with `SYST:PAR ON`. The oscilloscope, the multimeter and the
generator are then served in one connection: changing screens does not reconnect it, and `*IDN?` keeps the profile name
that was in force when parallel mode was turned on. `SYST:PAR?` answers `1` or `0`, and `SYST:PAR OFF` turns it off.
Then the identity follows the screen again, which can reconnect the link.

Parallel mode changes the instrument too. Outside it, the oscilloscope captures nothing while the meter is on the screen.
In it, both keep running, and the oscilloscope captures as its run and trigger state allow. The screen does not show
which of the two you have. Parallel mode is off after every start of the instrument, and only a program turns it on.

### Remote mode

The computer can take control of the instrument. Choose {{ menu("Settings", "Files & USB", "USB Remote") }}, or send
`SYST:REM ON`. In Remote:

- the computer has control, and the local keys are locked;
- the screen stays on and keeps showing live data;
- with the USB controller on **Enabled**, entering Remote switches to the 200/100 profile if needed.

To leave Remote, hold {{ key("MENU") }} until the notice reads {{ says("USB Remote off") }}, or send `SYST:REM OFF`. That
hold only leaves Remote. It does not open Settings, as a held {{ key("MENU") }} does on a local screen: for Settings, let
go and hold it again. Holding {{ key("REL") }} still switches the instrument off, so do not use that key to leave. After
power-on the instrument is always in local mode.

### Some commands

A few of the commands in the project's reference show how the language reads:

- `*IDN?` asks for the instrument's identity.
- `SYST:CAP?` lists what the instrument is and can do.
- `SYST:REM ON` and `SYST:REM OFF` enter and leave Remote.
- `DISP:DATA?` returns the screen as a bitmap block of 320 by 240 pixels.
- `SYST:REC` closes the files and restarts the instrument into {{ ref("install/recovery", "Recovery") }}, where its storage shows as a drive.
- `MMEM:CAT? "CAPTURES"` lists the files in a folder.
- `MMEM:DATA? "CAPTURES/NAME"` downloads one file: put a name from that list in place of `NAME`. This is how a program
  reads screenshots and captures; {{ ref("files", "Screenshots and saved data") }} says what the folders hold.

The full list of commands, with their values and errors, is in the project's SCPI reference at
https://github.com/bve/OpenOSC/wiki/SCPI-Reference. The desktop extensions for the oscilloscope, the multimeter and
the generator, such as the measurement fields and the binary waveform blocks, are in the document `docs/SCPI_DESKTOP.md`
in the firmware's own repository.

::: {.callout .jargon}
**VISA** is a standard library that programs use to talk to instruments over USB, Ethernet or serial links. **USBTMC** is
the USB class that VISA uses for instruments. You need it only if the program you use asks for it.
:::

### Programs that work with the instrument

The following programs are made by other people. The project lists them and links to their pages.

- **OpenOSC Panel** by Fyfar: controls the oscilloscope, the multimeter and the generator from a browser over USB, with Bode
  sweeps and multimeter logging. It needs a supported desktop browser and OpenOSC 0.21.4 or later.
- **zoyi_gui** by fletto2: a desktop app for Windows, macOS and Linux, with a live oscilloscope view, measurements and panels
  for the multimeter and generator. It needs OpenOSC 0.21.9 or later.
- **OpenOSC Panel Desktop** by HakDavid: a wrapper around the panel, with test builds for Windows, Linux and macOS. The project describes its device communication as awaiting hardware tests.
- **QtDMM**: plots and logs multimeter readings from the ZT703S in multimeter mode.
- **ngscopeclient**: oscilloscope acquisition, analysis and decoding on Linux, over USBTMC.

The **Wireless Module**, an optional add-on for either model, provides SCPI over Wi-Fi or Bluetooth LE, and a browser
file manager: see {{ ref("settings/wireless-module", "Wireless Module") }}.

::: {.callout .try}
Connect the instrument to a computer. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. First send `SYST:PAR?` from a terminal or a program. If
the answer is `1`, a program has left parallel mode on: send `SYST:PAR OFF`, and reopen the connection if it drops.
Now send `*IDN?`. The profile in the answer should be `XDM1041`. Press {{ key("MODE") }} for the oscilloscope screen, reconnect,
and send `*IDN?` again: it should now say `DS1052`.
:::

For the saved files that a program can download, see {{ ref("files", "Screenshots and saved data") }}.
