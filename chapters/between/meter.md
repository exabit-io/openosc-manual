{#! sources: src:src/measurement/dmm/ranges.cpp (the voltsDc row of each model's namespace: each range's decimals and full scale), src:include/openosc/measurement/dmm/scale.hpp (the counts), read through course/firmware.yml (dc_* and meter_counts_*) and worked by tools/course.py (meter_step); this manual: dmm-first/battery (measure a battery), dmm-functions/dc-voltage, dmm-tools/ranges (auto and manual range), dmm-tools/statistics, inside/blocks (the block diagram); book citations are printed by book() from the manual's data !#}
{% set m = ex("meter-706s") if board.id == "zt706s" else ex("meter-703s") %}
A meter does not show a voltage as it is. Its chip turns the voltage into a count, the number of steps of the last digit
that fit, and the display shows that count with the decimal point where its range puts it. The display counts up to
{{ m.counts }}. So a range is a scale of counts: the same count is a different voltage on each range, and the range is
what sets the size of the step.

### The step of the last digit

A range has a full scale, the largest voltage it shows, and a number of decimals, the places after the point. The step
of the last digit is the full scale over the counts: one count, one step. The display's last digit has a step of its
own too, one unit of its last decimal. Where the display uses its counts in full, the two steps are the same. We work
both from the firmware's figures, and {{ ref("dmm-tools/ranges", "Auto and manual range") }} explains the ranges themselves.

{{ figure("meter-counts", "One range as a bar from zero to its full scale, not to scale, since its counts are too many to draw. Beneath it, ten counts magnified: one count is one step of the last digit.") }}

On each range the two ways of finding the step give:

- {{ m.range_1 }}: {{ m.step_counts_1 }} by the counts, and {{ m.step_digit_1 }} by the decimals.
- {{ m.range_2 }}: {{ m.step_counts_2 }} by the counts, and {{ m.step_digit_2 }} by the decimals.
- {{ m.range_3 }}: {{ m.step_counts_3 }} by the counts, and {{ m.step_digit_3 }} by the decimals.
- {{ m.range_4 }}: {{ m.step_counts_4 }} by the counts, and {{ m.step_digit_4 }} by the decimals.

On the first three ranges the two ways agree. On the {{ m.range_4 }} range they do not: the display's decimals rule there.
The counts would give {{ m.step_counts_4 }}, but the display's last digit steps by {{ m.step_digit_4 }}, so that is the step you read.

### Measure it

You need the {{ board.label }}, the test leads, a battery and the meter. A new battery is above the top of the
{{ m.range_1 }} range, so we measure it on the next two ranges, {{ m.range_2 }} and {{ m.range_3 }}.

1. Check the battery first, as {{ ref("dmm-first/battery", "Measure a battery") }} says: the leads in the right jacks,
   DC volts selected, and the unit and the hint on the display.
2. Select DC volts, as {{ ref("dmm-functions/dc-voltage", "DC voltage") }} shows. Press {{ key("AUTO") }} once, so the label
   reads {{ says("MANUAL") }}. Step the range with the arrow keys until the range label shows {{ m.range_2 }}, as
   {{ ref("dmm-tools/ranges", "Manual range") }} explains. Lift the leads before you change the range.
3. Put the black lead on the battery's minus end and the red lead on its plus end. Wait for the reading to settle, write it
   down with its decimals, and lift the leads.
4. Step the range to {{ m.range_3 }} with the leads lifted. Connect the same two leads again, read the battery, and write
   the reading down.
5. Return to automatic range: hold {{ key("AUTO") }} for about two seconds, and the label reads {{ says("AUTO") }} again.

**Check.** On the two ranges you used, the display shows {{ m.decimals_2 }} decimal places on {{ m.range_2 }} and
{{ m.decimals_3 }} on {{ m.range_3 }}, so its last digit moves in steps of {{ m.step_digit_2 }} and {{ m.step_digit_3 }}. Your two
readings of the battery should agree to within a few of those steps. This section does not state the meter's accuracy: each
range has its own gain and offset, so a difference larger than a few steps is not, on its own, a fault in your work. The
{{ m.range_4 }} range is not one of the two: its step is the display's, as above.

### In the instrument

{% if board.inside is defined %}The meter chip is one of the blocks in {{ ref("inside/blocks", "How the parts work together") }}. Its counts, {{ m.counts }}, come from the
firmware, and the decimals of each range come from the firmware's table of ranges.{% else %}We have not examined the board of the ZT-703S, so we do not say what its meter chip does inside.{% endif +%}

**Read more.** {{ book() }}.
