{#! fingerprint: 7b89d4e8f7ade61a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/interleave_match.cpp; src:include/openosc/application/measurement_wake.hpp; src:locales/en.json; wiki:Calibration; wiki:Performance-Profiles !#}
Interleave gain & timing matches the second converter to the first, when channel 1 runs interleaved. The
two converters can differ slightly in gain (how big their readings are) and in timing (when they sample).
That difference shows as a spur, a small false peak, in the trace. This row measures the difference with a
sine wave and stores a correction profile.

::: {.callout .jargon}
**Spur.** A small unwanted peak in a spectrum or a trace. Here it comes from the two converters being a
little different.
:::

This calibration is experimental. The outline below shows the steps the screen asks for.

**What it changes.** It stores a correction profile in `scope_interleave_match.json`. The file holds up to
four profiles. Each profile is for one combination of run mode, sample rate, input range, coupling and zero
position, and the correction is used only when a profile matches the setup. The change takes effect after a
restart.

**Before you start.**

- Measure {{ menu("Device", "Scope calibration", "Interleave offset") }} first for the run mode you use. The
  screen says {{ says("Calibrate Interleave offset first") }} until you do.
- Set {{ menu("Device", "Performance", "Interleave CH1") }} to On, switch channel 2 off, set the trigger to Auto
  and the time per division to 10 or 25 ns/div. The screen says {{ says("Use CH1 Interleave, Auto and 10/25 ns") }}
  when that is not so.
- You need a generator that gives a clean sine wave up to 66 MHz. Switch the instrument's own generator off.

**The outline.**

1. Hold {{ key("MENU") }} to open Settings and choose
   {{ menu("Device", "Scope calibration", "Interleave gain & timing") }}. Press {{ key("MENU") }}.
2. The page shows the frequency to apply to channel 1, for example 2 MHz. Feed a clean sine wave of that
   frequency into channel 1, below clipping, and select {{ says("Measure tone") }}.
3. Repeat for each frequency the page asks for. Six tones fit the correction, and five more check it.
4. Read the review. It shows the check tones and the median improvement of the spur. Select
   {{ says("Save profile") }}, then restart the instrument to apply it. The screen says
   {{ says("Profile saved. Restart to apply.") }}.

If a tone is not clean, the screen asks you to check the signal and measure that tone again. A profile that
fails the checks is not saved. A change to the capture settings stops the calibration. Cancel leaves it.

**If the file is full.** When the screen says {{ says("All four profile slots are used") }}, the file holds
four profiles already. The menu has no row to remove one profile. The file can be removed through Recovery,
which shows the storage as a USB drive. Removing it deletes all four profiles, then restart the instrument.
Without a matching profile, only the DC offset is corrected.
