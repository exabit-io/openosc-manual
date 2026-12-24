{#! sources: wiki:USB-and-Remote-Mode; wiki:SCPI-Reference (the identity, parallel mode); src:src/application/remote/mode.cpp; src:src/scpi/common.cpp; src:src/scpi/system.cpp; src:docs/SCPI_DESKTOP.md (identity and profile; released waveform records, error -230); locales/en.json !#}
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

::: {.callout .jargon}
**VISA** is a standard library that programs use to talk to instruments over USB, Ethernet or serial links. **USBTMC** is
the USB class that VISA uses for instruments. You need it only if the program you use asks for it.
:::

Two things matter for a stable connection. Plug the cable straight into the computer, because USB hubs are a known
cause of disconnects. And the instrument's active screen sets the identity it reports, unless parallel mode is on
(below): the oscilloscope profile while the oscilloscope is in use, and the multimeter profile while the multimeter is
in use. Switching between the two reconnects the USB link, which the project's wiki puts at about 0.3 seconds: reopen
the connection and check the answer to `*IDN?`.

The profile name is not the model of your instrument. It is `DS1052` for the oscilloscope profile and `XDM1041` for the
multimeter profile, names that existing programs recognise. To read the model and the firmware version, send
`SYST:CAP?` and look for `MODEL=` and `FW=` in the answer. `SYST:PROF?` answers with the profile name alone. A saved setting,
`SYST:SET "usb.legacy_identity",OFF`, makes `*IDN?` put the model (`ZT706S` or `ZT703S`) where the profile name was; a program
written for the profile names may then not recognise the instrument, and `ON` brings them back.

{{ place("parallel") }}A program can also turn on **parallel mode** with `SYST:PAR ON`. The oscilloscope, the multimeter and the
generator are then served in one connection: changing screens does not reconnect it, and `SYST:PROF?` keeps the profile name
that was in force when parallel mode was turned on. `SYST:PAR?` answers `1` or `0`, and `SYST:PAR OFF` turns it off.
Then the identity follows the screen again, which can reconnect the link.

Parallel mode changes the instrument too. Outside it, the oscilloscope captures nothing while the meter is on the screen.
In it, both keep running, and the oscilloscope captures as its run and trigger state allow. The screen does not show
which of the two you have. Parallel mode is off after every start of the instrument, and only a program turns it on.

### Using the instrument while a computer reads

Outside Remote mode (below), the keys keep working while a program reads waveforms, measurements or pictures from the
instrument. A record that a program is still reading is held in memory, and when something done on the instrument needs that
memory, the instrument takes it back. The program is told: a reply not yet complete is filled out with zeros, or comes as
`NAN`, and `SYST:ERR?` reports error -230: ask for that reading again.

### Remote mode

The computer can take control of the instrument. Choose {{ menu("Settings", "Files & USB", "USB", "USB Remote") }}, or send
`SYST:REM ON`. The instrument refuses while the Recorder is open, or while a screenshot or a waveform is still
being saved. In Remote:

- the computer has control, and the local keys are locked;
- the screen stays on and keeps showing live data;
- with the USB controller on **Enabled**, entering Remote switches to the 200/100 profile if needed.

To leave Remote, hold {{ key("MENU") }} until the notice reads {{ says("USB Remote off") }}, or send `SYST:REM OFF`. That
hold only leaves Remote. It does not open Settings, as a held {{ key("MENU") }} does on a local screen: for Settings, let
go and hold it again. Holding {{ key("REL") }} still switches the instrument off, so do not use that key to leave. After
power-on the instrument is always in local mode.

The commands that this release of the firmware answers, and the programs that other people have made to drive the instrument, are in {{ ref("computer/remote-commands", "The commands, and the programs that use them") }}. It leads to four tables, one each for
{{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }},
{{ ref("computer/remote-scope", "Remote commands: the oscilloscope") }},
{{ ref("computer/remote-meter-generator", "Remote commands: the multimeter and the generator") }} and
{{ ref("computer/remote-decoder", "Remote commands: the decoder") }}.

::: {.callout .try}
Connect the instrument to a computer. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. First send `SYST:PAR?` from a terminal or a program. If
the answer is `1`, a program has left parallel mode on: send `SYST:PAR OFF`, and reopen the connection if it drops.
Now send `SYST:PROF?`. The answer should be `XDM1041`. Press {{ key("MODE") }} for the oscilloscope screen, reconnect,
and send `SYST:PROF?` again: it should now say `DS1052`.
:::
