{#! sources: course/examples.yml (q-wave, q-duty), worked by tools/course.py; this manual: the sections of this chapter !#}
{% set w = ex("q-wave") %}{% set d = ex("q-duty") %}
Work these out first, then try them on the instrument. The answers are in
{{ ref("answers/signals", "Answers: Signals") }}.

### Work it out

1. Suppose a sine has a peak of {{ w.peak }} and a frequency of {{ w.frequency }}. What are its peak to peak, its
   period and its RMS? ({{ ref("signals/waves", "Waves and their numbers") }})
2. Suppose a square wave runs from 0 V to {{ d.high }} with a duty of {{ d.duty }} at {{ d.frequency }}. How long is each
   pulse, and what does it average? ({{ ref("signals/pulses", "Pulses") }})
3. Why does the meter's AC volts give a smaller number than the oscilloscope's peak to peak for the same sine?
   ({{ ref("signals/waves", "Waves and their numbers") }})

### Try it

4. Show the 1 kHz reference, count the divisions across one wave, and work out its frequency from the time per
   division. Compare it with the frequency readout. ({{ ref("signals/signal", "A voltage that changes, and its picture") }})
5. Under the conditions of the one exception that {{ ref("signals/noise", "Noise") }} explains, the instrument
   on {% if board.inside is defined %}its cell{% else %}its own power{% endif %}, the USB cable out and nothing else connected,
   touch the probe's tip to its own ground clip at the smallest volts per division. Then take the clip off, leave it
   touching nothing, and hold the tip in your fingers.
   Which trace is larger, and why? ({{ ref("signals/noise", "Noise") }})
