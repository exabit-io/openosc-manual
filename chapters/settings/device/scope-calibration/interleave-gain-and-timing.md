{#! fingerprint: 7b89d4e8f7ade61a !#}
{#! open: ZT-703S, Interleave gain & timing: written from the source (three tones); wiki:Calibration still describes eleven tones up to 66 MHz. No picture. !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/interleave_match.cpp; src:src/calibration/interleave_match_wizard.cpp; src:src/calibration/interleave_match_file.cpp; src:src/instrument/scope_capture.cpp; src:src/instrument/interleave_match.cpp; src:include/openosc/calibration/interleave_match_wizard.hpp; src:locales/en.json; wiki:Calibration; wiki:Performance-Profiles; release:v0.23.11; release:v0.23.14; release:v0.23.15 !#}
Interleave gain & timing matches the second converter to the first when channel 1 runs interleaved. The two
converters can differ slightly in gain, which is how big their readings are, and in timing, which is when they
sample. That difference shows in the trace as a spur, a small false peak. This row measures it with a sine wave and
stores a correction profile.

::: {.callout .jargon}
**Spur.** A small unwanted peak in a spectrum or a trace. Here it comes from the two converters being a little
different.
:::

This calibration is experimental. The steps below are the ones the screen asks for.

**What it changes.** It stores a correction profile in `scope_interleave_match.json`. The file holds up to four
profiles. Each profile is for one combination of run mode, sample rate, input range, coupling and zero position,
and the correction applies only when a profile matches the setup. The file is bound to this unit's own calibration
record. A new profile takes effect after a restart.

**Before you start.** The first four points are checked when the panel opens, and the screen says which one is not met.

- Select the oscilloscope as the instrument. Otherwise the screen says {{ says("Select Scope before calibration") }}.
- Measure {{ menu("Device", "Scope calibration", "Interleave offset") }} first, for the run mode you use. Until you
  do, the screen says {{ says("Calibrate Interleave offset first") }}.
- Set {{ menu("Device", "Performance", "Interleave CH1") }} to {{ says("On: CH1 alone") }}, switch channel 2 off, set the
  trigger to Auto and the time per division to 10 or 25 ns/div. Otherwise the screen says
  {{ says("Use CH1 Interleave, Auto and 10/25 ns") }}.
- Enable RUN, and stop the instrument's own generator. Otherwise the screen says
  {{ says("Enable RUN and stop GEN / other operations") }}.
- An external signal generator is needed: it gives clean sine waves of 2, 12 and 24 MHz. The instrument's own
  sine stops far lower (see {{ ref("reference/specifications", "Specifications") }}). The panel cannot check the
  generator. Connect only one whose output ground you know and that you know is separated from mains: put the
  ground clip on that ground, and see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

If the input has clipped, the instrument widens the CH1 range, and the panel does not open. The screen says
{{ says("Reduce sine level or change CH1 scale") }}. Reduce the sine level. The wider range stays until you change
the volts per division, the position or the coupling of channel 1, or switch interleave off. So change one of these
too, then open the panel again.

**The outline.**

1. Hold {{ key("MENU") }} to open Settings and choose
   {{ menu("Device", "Scope calibration", "Interleave gain & timing") }}, on the {{ row_page("settings/device/scope-calibration/interleave-gain-and-timing") }} page of its list. Press
   {{ key("MENU") }}. The panel opens.
2. The panel shows {{ says("Capture rate") }}, for example 200 MS/s, {{ says("Progress") }} and
   {{ says("Reference frequency") }}, the frequency to apply, for example 2 MHz. The notice says
   {{ says("Apply the requested sine to CH1") }}. Feed a clean sine of that frequency into channel 1, below
   clipping, and press {{ key("MENU") }} on {{ says("Measure tone") }}. The row shows {{ says("Measuring...") }}
   while it measures.
3. Repeat for each tone. There are three: 2, 12 and 24 MHz. Progress counts them from `Fit 1/3` to `Fit 3/3`.
4. After the 24 MHz tone the instrument fits the correction and checks it on its own, then shows the review.
   Press {{ key("MENU") }} on {{ says("Save profile") }}. The screen says
   {{ says("Profile saved. Restart to apply.") }}. Restart the instrument to apply it. The check covers these three
   frequencies only.

**If a tone fails.** The notice gives the reason, and you can measure that tone again:

- {{ says("Need a clean sine. Check signal.") }}: the signal is noisy or distorted. The instrument tries up to five
  fresh captures before it says so. {{ says("Capture rate") }} then changes to {{ says("Sine error / limit") }},
  with one figure for each converter, A and B. A figure above 1 means that converter's samples were refused.
- {{ says("Check generator frequency.") }}: the frequency is not the one the page asks for.
- {{ says("Check sine level and frequency.") }}: the input clips, or the signal is too small. Change the sine level
  or the CH1 scale.
- {{ says("No fresh capture. Retry.") }}: no new capture arrived. Check that RUN is on, then measure the tone again.

If the fit or the check after the third tone fails, the panel shows {{ says("Calibration failed") }}, with the reason
({{ says("Fit exceeds calibration limits.") }} or {{ says("Profile failed the tone checks.") }}). Cancel is then the only
choice, and nothing is saved.

If a capture setting is changed during the measurement, the panel closes with
{{ says("Capture settings changed. Start again.") }}. To leave the panel yourself, choose Cancel. The screen says
{{ says("Interleave calibration cancelled") }}.

**If the file is full.** When the screen says {{ says("All four profile slots are used") }}, the file holds four
profiles already. The menu has no row to remove one profile. The file can be removed through Recovery, which shows
the storage as a USB drive. Removing it deletes all four profiles, so copy it to your computer first if you may want
them back. Eject the drive before you leave Recovery. Then restart the instrument.

**Where the correction applies.** Without a matching profile, only the DC offset is corrected. In Roll, during a zero
calibration, and after an automatic range step, the profile is not applied, and again only the DC offset is
corrected. If a profile cannot be saved, the screen says {{ says("Profile file invalid") }} or
{{ says("Cannot save profile. Retry.") }}.
