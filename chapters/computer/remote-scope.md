{#! sources: src:src/scpi/scope.cpp; src:src/scpi/channel.cpp; src:src/scpi/waveform.cpp; src:src/scpi/engine.cpp (Engine::dispatch); src:include/openosc/scpi/engine.hpp (a comment quoted); src:src/scpi/errors.cpp (the text of error -241); src:src/application/remote/menus.cpp (the MATH and FFT names; refusals); src:include/openosc/ui/scope/options.hpp; docs/SCOPE_MATH.md; docs/SCPI_DESKTOP.md; docs/SCOPE_TRIGGERS.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. A reply that is a block says only that it is a block and how it begins; what its data is, where the source does not say, is not described. !#}
These are the oscilloscope's commands: the channels, the timebase, the trigger, the acquisition, and the waveform, spectrum and Bode data that a computer reads. A name is written as the firmware writes it: the capital letters are the short form that you may type, and the small letters after them are optional, so `TRIGger:EDGE:LEVel` may be sent as `TRIG:EDGE:LEV`, in capitals or not. A **query** is the name with `?` after it, and the instrument answers. A **set** tells the instrument to do something or to change a setting. **Answers in** says which profile must be on the screen: `RUN` answers in the oscilloscope profile, so while the multimeter is showing the instrument does not recognise it, unless parallel mode is on ({{ ref("computer/remote#parallel", "Parallel mode") }}). How to send a command is in {{ ref("computer/remote", "How the computer connects") }}. The rows are read from the firmware's source, as {{ ref("computer/remote-system", "How to read a table") }} explains in full, and we have run none of them against an instrument.

Some replies are **blocks**: a reply that begins with `#`, then one digit that says how many digits the length has, then the length, then the data. A row says when the source makes a command's reply a block and, for some commands, what the firmware's own comment says that the data holds. Where the source says nothing, the row says nothing either.

{{ scpi_table("scope") }}

A command can also answer with an error when the instrument cannot carry it out, or does not offer what it asks. Where the command's own code answers the error with the message Hardware missing (the instrument lacks the hardware) or Execution error (it could not carry the command out), the row says so. The syntax and parameter errors that a wrong argument draws are not in the rows, and neither is a refusal that another part of the firmware makes for the command.

### MATH and the FFT readout

The rows of the Display menu are set from the computer with `DISPlay:CONTrol`, or `DISP:CONT`, the name of the row and a
number, the place of a choice counted from 0. It answers in the oscilloscope profile. What the choices do is in
{{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }} and
{{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}. Version {{ version }} has these rows for them:

| Row | Choices |
| --- | --- |
| `MATH` | 0 Off, 1 `CH1+CH2`, 2 `CH1-CH2`, 3 `CH1×CH2`, 4 `CH1÷CH2`, 5 Integral, 6 Derivative, 7 Low-pass, 8 High-pass, 9 Notch 50 Hz, 10 Notch 60 Hz, 11 Average |
| `MATHINPUT` | 0 CH1, 1 CH2, for the operations from 5 up, which take one channel |
| `MATHCUTOFF` | 0 to 15, from 10 Hz to 1 MHz in steps of 1, 2, 5, for Low-pass and High-pass; 6 is 1 kHz |
| `MATHPOINTS` | 0 to 9, from 2 to 1024 points, each twice the one before, for Average; 3 is 16 |
| `MATHCOUPLING` | 0 DC, 1 Remove DC, for every operation |
| `FFTSCALE` | 0 Linear, 1 dBFS, 2 dBV, 3 dBu |
| `FFTTHD` | 0 Off, 1 THD, 2 THD+N, 3 SINAD |

Set `MATH` first: `MATHINPUT`, `MATHCUTOFF` and `MATHPOINTS` exist only with an operation that uses them, and otherwise the
answer is error -224. `DISP:CONT? MATH` reads the choice, with its name, and `DISP:CONT:OPT? MATH` lists all the names. For a 1 kHz
low-pass on CH1, with CH1 on, send `DISP:CONT MATH,7`, then `DISP:CONT MATHINPUT,0`, then `DISP:CONT MATHCUTOFF,6`.

`WAV:SPEC:DIST?`, in the table above, answers with one line even when the readout on the screen is off:
`revision,thd,harmonic,thdn,sinad,noise_dbfs,noise_vrms,band_hz,band_low_hz`.

- `revision` is the number that `WAV:SPEC?` gives for the same spectrum. If the two differ, the spectrum changed in between.
- `thd` and `thdn` are percentages. `harmonic` is the highest harmonic that `thd` counts, from 2 to 5.
- `sinad` is in dB.
- `noise_dbfs`, in dBFS, and `noise_vrms`, in volts RMS at the probe tip, are given only when no tone is found.
  `noise_vrms` also needs a calibrated channel.
- `band_hz` and `band_low_hz` are the highest and the lowest frequency counted, in Hz.

A figure that is not available reads `NAN`, except `harmonic`, which reads 0. With no usable spectrum on the screen the
answer is error -221. We have not tried any of this on an instrument.
