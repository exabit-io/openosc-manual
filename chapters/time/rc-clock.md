{#! sources: physics: a capacitor charging through a resistor reaches a share of about 63 % of the gap to its supply in each time constant RC, and the time between two levels is RC times the natural logarithm of the two gaps to the level the charge heads for; circuits/circuits.yml (relaxation: the parts, R4 and C1, and the levels); tools/circuits.py (relaxation_facts); course/examples.yml (rc-clock: the rise, the fall, the period and the spread; tol-100k, tol-103); circuits/parts.yml (r-100k, c-10n; the kit's resistors are 1 % metal film); datasheet:Texas Instruments, LM358 and family, SLOS068AB, revised October 2024 (the high level's drop and the input offset, each given as a range; ds-lm358; neither is in the band); book: The Art of Electronics (book citations are printed by book() from the manual's data; the writer of this section opened neither book; nothing is copied); this manual: parts/capacitor-time, practice/rc-step, practice/relaxation, scope-measure/counter, time/crystal, time/oscillator !#}
{% set c = circuits["relaxation"].facts %}
{% set rc = ex("rc-clock") %}
{% set tc = ex("tol-103") %}
{% set tr = ex("tol-100k") %}
A capacitor charging through a resistor does not reach its final voltage at once. In each time constant, RC, it covers
about 63 % of the gap that is left, and {{ ref("parts/capacitor-time", "The time constant") }} and {{ ref("practice/rc-step", "Watch the capacitor charge") }} show the charge. Now let a circuit watch the capacitor's voltage, switch the charge's direction when the voltage reaches one level, and switch it back when the voltage reaches a second level. The voltage then swings between the two levels, over and over, for as long as the power lasts. That is a clock.

**What it teaches.** That the time of one swing is RC times a logarithm, that a circuit which switches at two levels is a clock, and that the tolerances of its parts set how steady it is.

### The time for one swing

The time to charge from a level V1 to a level V2, when the charge heads for a voltage V, is RC times the natural logarithm of (V − V1) over (V − V2). The relaxation circuit of {{ ref("practice/relaxation", "An oscillator from one op-amp") }} is such a clock. Its output heads for {{ c.top }} while the capacitor rises from {{ c.lower }} to {{ c.upper }}, and then heads for the bottom of the output, close to 0 V, while the capacitor falls back. Its resistor R4 is {{ rc.resistor }} and its capacitor C1 is {{ rc.capacitor }}, so the time constant is {{ rc.tau }}.

The rise takes {{ rc.rise }} and the fall takes {{ rc.fall }}. The period is their sum, {{ rc.period }}, and the frequency is {{ rc.frequency }}.

{{ figure("rc-clock", "The capacitor's voltage between two levels over two periods: the rise towards the top and the fall towards the bottom, with the two levels, and the rise and fall times marked.") }}

### How steady it is

The frequency depends on R4 and C1 through their product alone, so a larger RC gives a slower clock. The parts are not exact. The kit's resistors are {{ tr.tolerance }} (metal film). The ceramic capacitor's tolerance is {{ tc.tolerance }}: a {{ tc.value }} capacitor may be anywhere from {{ tc.low }} to {{ tc.high }}. The capacitor moves the frequency more than the resistor does, so the capacitor sets most of the spread.

Taken together, the tolerances of all four resistors and the capacitor give a frequency between {{ rc.low }} and {{
rc.high }}, around {{ rc.frequency }}. A clock that must be steadier than that is not an RC pair: a crystal and a
ceramic resonator have tolerances of their own, which {{ ref("time/crystal", "The crystal and the ceramic resonator")
}} gives for the sheets we read.

### Measure it

Build the relaxation circuit as {{ ref("practice/relaxation", "Build it") }} says. Then read its frequency with the counter, as {{ ref("scope-measure/counter", "Show the counter on the waveform") }} shows. The reading should lie between {{ rc.low }} and {{ rc.high }}, and near {{ rc.frequency }}.

**Check.** The band covers the parts' tolerances only: the four resistors and the capacitor, each at its limit. The op-amp's high level is not in it. The LM358's drop there is a range on its sheet, and so is its input offset, and either moves the two levels. A reading a little outside the band is therefore not yet a fault. A reading outside it by more than those shifts could account for points to a part or to the wiring: check the parts and the wiring first, then the arithmetic.

### How it fails

- **The reading is outside the band by more than those shifts.** The capacitor may be the wrong value, or a resistor may be. Read the marks against the parts list, and check the time constant with the arithmetic above.
- **The clock stops, or the levels move.** Check the wiring against the drawing and the battery's connection, as the relaxation section's troubleshooting says.

**Read more.** {{ book() }}.
