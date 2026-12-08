{#! sources: tools/inventory.py (the Settings rows and pages of both models, read from the firmware); wiki:Menu-Map; src:locales/en.json !#}
Every panel and menu of the {{ board.label }}, as a tree. Read it from the top. A `→` marks a sub-page.
Values in `[ ]` are the choices of a row. *action* runs when you press {{ key("MENU") }}, and "asks first"
means a question comes up before anything changes.

### Settings

Hold {{ key("MENU") }} for about a second to open Settings. The {{ ref("settings", "Settings") }} chapter
follows this tree row by row.

```{.wide}
Settings
├── Display
│   ├── Brightness .................... 10–100 %
│   ├── Top bar counter ............... [Off | FPS | Sample rate]
│   ├── Battery ....................... [Icon | Volts | Percent]
│   ├── Clock indicator ............... [Off | On]
│   ├── Pan direction ................. [Move view | Move waveform]
│   ├── Left key in menus ............. [Back | Step]
│   ├── Swap CH1/CH2 .................. [Off | On]
│   ├── Scope shortcuts →
│   │   ├── AUTO key .................. [Quick | Classic]
│   │   ├── F2 hold ................... [Home view | Reset zoom & pan]
│   │   ├── F4 hold ................... [Cursor settings | Measurements | Acquisition |
│   │   │                                Record memory | Interleave CH1]
│   │   ├── Keep zoom ................. [Off | On]
│   │   └── Invert scale keys ......... [Off | On]
│   ├── Generator layout .............. the order of the generator screen's blocks
│   ├── Tooltips →
│   │   ├── Usage tips ................ [Off | On]
│   │   ├── Action unavailable ........ [Off | On]
│   │   ├── Progress .................. [Off | On]
│   │   ├── Completions ............... [Off | On]
│   │   ├── Advisory warnings ......... [Off | On]
│   │   └── Critical alerts ........... always on
│   ├── Menu contrast ................. [Theme | High contrast]
│   ├── Appearance →
│   │   ├── Reload theme JSON ......... action
│   │   └── Use built-in theme ........ action
│   ├── Reading digits size ........... [Normal | Large]
│   └── DMM: remember function ........ [Off | On]
├── Files & USB
│   ├── Reload settings JSON .......... action
│   ├── Recovery / USB files .......... action: restarts into Recovery
│   ├── USB controller ................ [Disabled | Enabled | Auto]
│   ├── USB Remote .................... action
│   ├── Screenshots ................... viewer of the saved screenshots
│   ├── Clear screenshots ............. action (asks first)
│   ├── Waveforms ..................... list of the saved captures
│   └── Clear waveforms ............... action (asks first)
├── Language ......................... [the languages the firmware holds]
├── Wireless Module .................. action
└── Device
    ├── About ......................... page: firmware version and model
    ├── Storage ....................... page: flash size, file system, free space
    ├── Performance →
    │   ├── Run mode .................. [200/100 | 280/140 | 360/90]
{% if board.id == "zt706s" %}
    │   ├── Interleave CH1 ............ [Off | On: CH1 alone | Auto: factory rules]
{% endif %}
{% if board.id == "zt703s" %}
    │   ├── Interleave CH1 ............ [Off | On: CH1 alone | Auto: CH1, 10/25 ns]
{% endif %}
    │   ├── Record memory ............. [64K | 128K | 256K | 512K] total points
    │   └── Restart device ............ action (asks first)
    ├── Power →
    │   ├── Backlight timeout ......... [Off | 30 s | 60 s | 120 s]
    │   ├── Idle backlight ............ [Off | 5% | 10% | 15% | 20% | 25%]
    │   ├── Auto power off ............ [Off | 15 min | 30 min | 60 min]
    │   ├── Wake on measurement ....... [Off | DMM | Scope | Both]
    │   ├── Power-off hold ............ [1 s | 1.5 s | 2 s]
    │   ├── Generator at startup ...... [Off | Restore last]
    │   ├── Battery gain .............. −10.0 to +10.0 %, in 0.1 % steps
    │   └── Battery offset ............ −250 to +250 mV, in 5 mV steps
    ├── Restore settings .............. action (asks first)
    └── Scope calibration →
        ├── Hardware zero (PWM) ....... action
        ├── Software zero ............. action
        ├── Gain →
        │   ├── Channel ............... [CH1 | CH2]
        │   ├── V/div ................. 20 mV to 10 V, in 11 ranges
        │   ├── Reference at tip ...... number, 1 mV resolution
        │   ├── Reference step ........ [1 mV | 10 mV | 100 mV | 1 V | 10 V]
        │   ├── Probe ................. shown: the channel's probe ratio
        │   ├── Expected span ......... shown: codes the reference gives
        │   ├── Gain in force ......... shown: the correction now active
        │   ├── Start measurement ..... action
        │   ├── Factory gain .......... shown: CH1 / CH2
        │   ├── Match to other channel .... action: opens the match page
        │   └── Use factory gain ...... action
{% if board.id == "zt703s" %}
        ├── Interleave offset ......... action (measure with CH1 grounded)
        ├── Interleave gain & timing .. action, opens the match page
{% endif %}
{% if board.id == "zt706s" %}
        ├── Interleave offset ......... →
        │   ├── Offset ................ ±16 codes, in 0.1 steps
        │   ├── In force .............. shown
        │   ├── Saved ................. shown
        │   ├── Start measurement ..... action (measure with CH1 grounded)
        │   ├── Save .................. action
        │   ├── Cancel ................ action
        │   └── Reset to factory ...... action
{% endif %}
        ├── Reload calibration JSON ... action
        └── Use factory zero .......... action
```

For what each row does, see its own section in the {{ ref("settings", "Settings") }} chapter, and the
{{ ref("calibration/how", "Running the calibrations") }} section for the calibration procedures.

### Oscilloscope

The oscilloscope screen has panels for each of its parts. Each panel is a list of rows. The rows below are the
main ones; the chapters on the oscilloscope explain each in turn.

```{.wide}
Oscilloscope panels
├── Channel ........................... Channel, Enabled, Coupling, Probe, Scale / div,
│                                        Analog zero, Invert, Trace brightness, Density
├── Trigger ........................... Type [Edge | Pulse width | Runt | Rise/fall time | Video],
│                                        Source, Level, Slope, Mode [Auto | Normal | Single],
│                                        Pretrigger, Noise reject, Center trigger
├── Measurements ...................... channel readouts, Measure over [Screen | Full record]
├── Cursors ........................... Channel, Time cursors, Voltage cursors
├── Layout ............................ the order of the waveform, the readouts and the soft keys
├── Colors ............................ Scheme, Element (Cursors: both pairs of cursors), Reset element, Reset all
├── Acquisition ....................... Time / div, Record memory, Captured, Sample rate,
│                                        Rolling, Deep memory
├── Analyze →
│   ├── Display →
│   │   ├── View ...................... view and zoom of the waveform
│   │   ├── Cursors ................... cursors on the captured record
│   │   ├── History ................... Persistence, reference traces
│   │   ├── FFT ....................... FFT source, FFT window, FFT scale
│   │   └── Frequency counter ......... Counter, Readings averaged, Decimals
│   ├── Save CSV ...................... action
│   ├── Rearm Single .................. action
│   ├── Center channels ............... action
│   ├── Reset pan ..................... action
│   ├── Trigger 50% ................... action
│   └── Bode (FRA) .................... the Bode analyzer
└── Decoder ........................... Protocol, View
```

### Multimeter

The multimeter screen has its own panel. The rows are:

```{.wide}
Multimeter panel
├── Range ............................. [Auto | Manual]
├── Display ........................... the screen's readout style
├── Appearance →
│   ├── Element ....................... the screen element to change
│   ├── Reset element ................. action
│   └── Reset all ..................... action
├── Layout ............................ the order of the screen's blocks
├── Statistics ........................ [Off | On]
├── Bar graph ......................... [Off | On]
├── Relative .......................... [Off | On]
├── Hold →
│   ├── Mode .......................... the hold mode
│   └── (the delay and stability rows of the mode)
├── Reset statistics .................. action
├── CSV logging ....................... [Off | On]
├── Session log →
│   ├── Start session ................. action
│   ├── Stop session .................. action
│   ├── Mode .......................... [Interval | Event]
│   ├── Duration ...................... the length of a session
│   ├── Estimate ...................... projected file size
│   └── Saved sessions ................ the recorded sessions
├── Thermocouple type ................. the thermocouple letter
├── Junction source ................... how the cold junction temperature is set
├── Manual junction ................... the temperature used when set by hand
├── Temp units ........................ [°C | °F]
└── Serial 115200 .................... [Off | On]
```

### Signal generator

The generator has two panels, a waveform panel and a parameters panel, and a frequency editor.

```{.wide}
Waveform panel
├── Wave .............................. the shape of the output
├── Duty .............................. the duty cycle, for square waves
├── Level or Amplitude ................ the output level
├── Sample rate ....................... with an arbitrary waveform selected
├── Frequency ......................... the output frequency
└── AWG file .......................... load a CSV table of samples

Parameters panel
├── Duty
├── Level or Amplitude
{% if board.id == "zt703s" %}
├── Square out ........................ how a square wave is made: [Factory: DAC <1kHz | PWM | PWM always]
├── DAC min, DAC max .................. the DAC codes of the Custom level
{% endif %}
├── Preset ............................ a frequency preset, or Reference 1kHz
├── Frequency ......................... shown; set in the frequency editor
└── Layout ............................ the order of the screen's blocks
```

### Recovery

Recovery has its own screens. It opens when the instrument starts with {{ key("F2") }} held, or from
{{ menu("Settings", "Files & USB", "Recovery / USB files") }}. Its screens are described in
{{ ref("troubleshooting/recovery-screens", "Recovery") }}.
