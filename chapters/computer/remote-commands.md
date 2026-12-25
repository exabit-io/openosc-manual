{#! sources: wiki:SCPI-Reference; wiki:Third-Party-Applications; docs/SCPI_DESKTOP.md; src:src/scpi/common.cpp; src:src/scpi/system.cpp; src:src/application/shutdown.cpp (the restart ends every background file user first); the four tables of every command (read from the source by tools/scpi.py) !#}
This section shows a few commands to give the language a face, points to the four sections whose tables list every command this release of the firmware answers, and lists the programs that other people have made to drive the instrument. How a computer connects, and how to send a line, is in {{ ref("computer/remote", "How the computer connects") }}.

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

The commands that this release of the firmware answers are listed in four sections, each read from the firmware's source:
{{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }},
{{ ref("computer/remote-scope", "Remote commands: the oscilloscope") }},
{{ ref("computer/remote-meter-generator", "Remote commands: the multimeter and the generator") }} and
{{ ref("computer/remote-decoder", "Remote commands: the decoder") }}.

### Programs that work with the instrument

The following programs are made by other people. The project lists them and links to their pages.

- **OpenOSC Panel** by Fyfar: controls the oscilloscope, the multimeter and the generator from a browser over USB, with Bode
  sweeps and multimeter logging. It needs a supported desktop browser and OpenOSC 0.21.4 or later.
- **zoyi_gui** by fletto2: a desktop app for Windows, macOS and Linux, with a live oscilloscope view, measurements and panels
  for the multimeter and generator. It needs OpenOSC 0.21.9 or later.
- **OpenOSC Panel Desktop** by HakDavid: a wrapper around the panel, with test builds for Windows, Linux and macOS. The project describes its device communication as awaiting hardware tests.
- **QtDMM**: plots and logs multimeter readings from the ZT-703S in multimeter mode.
- **ngscopeclient**: oscilloscope acquisition, analysis and decoding on Linux, over USBTMC.
- **OpenOSC** for iPhone and iPad: live waveforms, the oscilloscope, multimeter and generator controls, and export of
  measurements. It needs iOS or iPadOS 17 or later, and for live use a Wireless Module on the same Wi-Fi network.
- **OpenOSC Android** by smokkelaar: the same controls with Bode sweeps and decoding, on Android 8.0 or later, over a USB
  cable or the Wireless Module. The project calls it experimental: most of it awaits tests on hardware.
- **OpenOSC skill for Claude Code** by randomodbuild: lets Claude, an AI assistant for programmers, log readings, capture
  waveforms and set the generator over Wi-Fi or USB. The project calls it experimental.

For the CSV files that the instrument saves from the multimeter and the Recorder, the project also lists **OpenOSC Log Viewer**
by Nikonist, which plots them on Windows.

The **Wireless Module**, an optional add-on for either model, provides SCPI over Wi-Fi or Bluetooth LE, and a browser
file manager: see {{ ref("settings/wireless-module", "Wireless Module") }}.

For the saved files that a program can download, see {{ ref("files", "Screenshots and saved data") }}.
