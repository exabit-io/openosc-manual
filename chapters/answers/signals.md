{#! sources: course/examples.yml (q-wave, q-duty), worked by tools/course.py; this manual: the chapter Signals !#}
{% set w = ex("q-wave") %}{% set d = ex("q-duty") %}
The questions are in {{ ref("signals/try", "Things to try and to work out") }}.

### Work it out

1. **{{ w.peak_to_peak }}, {{ w.period }}, {{ w.rms }}.** Peak to peak is twice the peak for a sine; the period is one
   over the frequency; the RMS of a sine is its peak divided by the square root of two.
2. **Each pulse lasts a tenth of the period of {{ d.period }}, and the wave averages {{ d.average }}.** The average of a
   square from zero is its high level times its duty.
3. **The meter shows the RMS,** the steady voltage that heats a resistor as much, which for a sine is a little more than
   a third of the peak to peak. The oscilloscope's peak to peak is the whole height of the wave.

### Try it

4. The two agree within a count or two. One period of a 1 kHz wave lasts one millisecond; the reference's own frequency
   is nominal, and on one ZT-706S we read it a little under 1 kHz.
5. The tip on its own ground clip gives the smallest trace: the instrument's own noise. Held in the fingers, the tip
   picks up what is around you, mostly from the mains wiring of the room, and the trace grows and becomes regular.
