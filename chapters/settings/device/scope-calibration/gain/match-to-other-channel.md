{#! fingerprint: 318e938aa58daf3a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/gain_match.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Match to other channel makes the channel you chose read the same as the other channel, on one shared
signal. The two channels can differ slightly in gain. This row corrects the gain of the chosen channel so
the two agree.

**What it does not do.** It does not set an absolute voltage. It matches the channels to each other. For
an absolute gain, use {{ menu("Device", "Scope calibration", "Gain", "Start measurement") }} with a known
voltage.

**What it changes.** The gain of the chosen channel, for the V/div both channels are set to on the oscilloscope,
saved in `scope_gain.json` when you save the match. The V/div row of this page is not used.

**Before you start.**

- Select the oscilloscope as the instrument. Otherwise the screen says {{ says("Select Scope first") }}.
- Enable RUN, and finish any other operation first. Otherwise the screen says
  {{ says("Enable RUN and finish other operations") }}.
- Connect both probe tips to the same stable square wave, and both ground clips to its ground, one and the same
  point. With a source of your own, you must know which point that is and that the source is separated from mains,
  or leave it unconnected: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
- While the oscilloscope is in use and the generator output is off, the instrument puts a 1 kHz square on the
  generator's signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is
  switched off.
- Set the same probe ratio on both channels.
- Turn both channels on, set DC coupling and the same V/div on both. The match is refused in Roll, and when
  the channels use different ranges or AC coupling. There is no Roll at a time per division faster than
  {{ constant("roll.from_ms_per_div") }} ms.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Match to other channel") }}, on the {{ row_page("settings/device/scope-calibration/gain/match-to-other-channel") }} page of its list, and press
   {{ key("MENU") }}. The match page opens with the title {{ says("MATCH CHANNEL GAIN") }}.
3. Follow the rows on the match page. It measures the signal, and then shows the new correction and how
   far the two channels differ near their edges. If it says {{ says("Under 60 codes: lower V/div") }} or
   {{ says("Input at the ADC limit: raise V/div") }}, change V/div on both channels and measure again. With equal
   probe ratios, use {{ says("Swap probes") }} too, as in {{ ref("calibration/how#match", "Running the calibrations") }}.
4. Save the correction if the result is right. Choose Cancel to leave it as it was.

**How to undo it.** Choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}. It switches
off the gain corrections, both channels. For the full procedure, see
{{ ref("calibration/how#match", "Running the calibrations") }}.
