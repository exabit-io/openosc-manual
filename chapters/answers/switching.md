{#! sources: course/examples.yml (amp-gain, feedback, comparator-levels, attenuator-divider, ds-2n7000); this manual: the chapter Switching and amplifying !#}
{% set a = ex("amp-gain") %}{% set f = ex("feedback") %}{% set c = ex("comparator-levels") %}
{% set d = ex("attenuator-divider") %}{% set n = ex("ds-2n7000") %}
The questions are in {{ ref("switching/try", "Things to try and to work out") }}.

### Work it out

1. **To carry the coil's current on.** A coil's current cannot stop at once; without the diode the drain would rise until
   the transistor breaks down, past its rating of {{ n.vds_max }}.
2. **{{ a.gain_db }}:** twenty times the logarithm of {{ a.gain }}.
3. **{{ f.gain }},** one plus R2 over R1; with 1 % resistors, between {{ f.gain_low }} and {{ f.gain_high }}.
4. **About {{ f.slew_pp }} peak to peak:** the slew rate over 2π times the frequency, doubled. A taller output is
   limited by the slew rate, not the gain.
5. **The feedback moves the reference with the output,** so the input must pass the raised level to switch one way and
   the lowered level to switch back: {{ c.vh }} rising, {{ c.vl }} falling, a gap of {{ c.gap }}. Noise smaller than the
   gap cannot make it chatter.
6. **{{ d.out_volts }},** one part in {{ d.ratio }}.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

7. At 1:1 the reading should be a tenth of the signal: the probe divides by ten and the channel does not know it. At
   10:1 the channel multiplies the reading back.
