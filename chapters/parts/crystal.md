{#! sources: board:inside.parts (crystal-25, crystal-8, crystal-4 and the processor and the meter chip beside them; photographs 4086, 4089, 4029; one ZT-706S, board V2.7); src:include/stm32h7xx_hal_conf.h:16 (HSE_VALUE 25000000U, the processor's outside clock); board:observed.probe_reference and board:observed.generator_sine (our readings of 2026-12-08 and 2026-12-09, one ZT-706S each); scope-measure/counter (the counter and its clock correction); physics: quartz is piezoelectric, and a slice of the right size and cut rings at a frequency set mostly by that size !#}
### What it does

A crystal is a slice of quartz that vibrates at one frequency when a circuit drives it. A chip uses it as the beat of its clock, so the chip's timing is only as exact as the crystal.

Quartz is piezoelectric: a voltage bends it, and a bent slice makes a voltage. The chip's amplifier and the crystal form a loop that keeps the slice ringing. The chip counts the beats, so a crystal's frequency sets the chip's clock.

### What it looks like

{% if board.inside is defined %}
Three crystals are on our board. Each is a metal can with its frequency printed on it. The one printed {{ onboard("crystal-25").marking }}: {{ onboard("crystal-25").where }}. The one printed {{ onboard("crystal-8").marking }}: {{ onboard("crystal-8").where }}. The one printed {{ onboard("crystal-4").marking }}: {{ onboard("crystal-4").where }}.

{{ photo("part-processor", "The blank square part with a white dot and a dent at one corner, and the can printed " ~ onboard("crystal-25").marking ~ " beside it, on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}

{{ photo("part-crystal-chip", "The part printed " ~ onboard("chip-by-tx-rx").marking ~ " and the can printed " ~ onboard("crystal-8").marking ~ " beside it, on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}

{{ photo("part-meter-chip", "The part printed " ~ onboard("meter-chip").marking ~ ", the can printed " ~ onboard("crystal-4").marking ~ " above it, and the part printed " ~ onboard("rs3112a").marking ~ ", on one ZT-706S, board " ~ board.inside.board.revision ~ ".") }}
{% else %}
We have not examined the board of the ZT-703S. A crystal is a small metal can with a frequency printed on it: look for one by that shape and print.
{% endif %}

### Its symbol

{{ figure("crystal-pair", "A metal can with two leads, beside the symbol of a crystal.") }}

In a circuit drawing a crystal has its symbol beside the chip it drives. The drawing does not show its frequency: that is in the marking.

### How it is specified, and what may replace it

Four things are specified. Each must match, or may differ only as stated.

- **Frequency.** The exact printed value. A chip's clock is designed for one frequency, and a crystal of another frequency makes the chip run at the wrong speed, or not at all.
- **Tolerance, in ppm.** How far the frequency may be from its printed value, in parts per million: 1 ppm of 1 MHz is 1 Hz (the box in {{ ref("scope-measure/counter", "The frequency counter") }}). A replacement must be as exact or more exact. {% if board.inside is defined %}Our cans print no tolerance, so we cannot give one.{% endif +%}
- **Load capacitance.** The capacitance the circuit around the crystal must present for it to ring at its frequency. The small capacitors beside the crystal, in the chip's circuit, set it. A replacement with another load value moves the frequency. The chip's own data sheet states the load its oscillator expects. Fit a crystal with that load, and read the crystal's load from its data sheet, by the type printed on the crystal you buy.
- **Package.** The shape may differ, if the leads go into the same holes.

### How it fails, and how the instrument shows it

- **A cracked crystal** stops ringing, or rings at another frequency. The chip may not start, or may run on a rougher clock of its own.
- **Lost load capacitors** move the frequency, and can stop the loop from starting.

We have not tried a failed crystal on an instrument. The instrument's own check is the counter, which counts the frequency of a signal, as {{ ref("scope-measure/counter", "The frequency counter") }} says.

### Where it sits in the instrument

{% if board.inside is defined %}
The firmware for the ZT-706S is built for a 25 MHz outside clock. So the can printed {{ onboard("crystal-25").marking }} is the most likely clock of the processor. We have not tied its leads to the chip with a meter, so this is the firmware's statement and a place that agrees, not a track we followed.

The crystal printed {{ onboard("crystal-8").marking }} is {{ onboard("crystal-8").where }}; we have not established what it clocks. The crystal printed {{ onboard("crystal-4").marking }} is {{ onboard("crystal-4").where }}. The firmware names the meter's controller as DTM0660, and the part beside it is marked {{ onboard("meter-chip").marking }}; what this crystal clocks is not established.
{% else %}
We have not examined the crystals of the ZT-703S, so we cannot say which chip each one clocks.
{% endif %}

### Measure it

The 1 kHz reference is on both instruments, and its frequency can be read with the counter. The crystal itself is not measured here.

1. With the generator output off, hook the channel 1 probe on the signal terminal. The square wave there is the {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}.{% if not board.generator_terminals_checked %} Nobody on this project has checked the terminals of the {{ board.label }}; compare the drawing with your instrument.{% endif +%}
2. Set the probe and the channel as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}.
3. Press {{ key("MODE") }} for the oscilloscope if the meter is showing, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
4. Show the counter on channel 1, as in {{ ref("scope-measure/counter", "Show the counter on the waveform") }}.
5. Read the counter beside the {{ says("f") }} readout, as in {{ ref("scope-measure/readouts", "Automatic measurements") }}.

The check is that the counter and the readout agree, since both count the same signal. Then compare the reading with the nominal 1 kHz.{% if board.observed is defined %} On one ZT-706S the readout gave {{ board.observed.probe_reference.frequency }}, against a nominal 1 kHz, with the probe at X10. We cannot say which of the two is off.{% else %} We have not read the reference of the ZT-703S.{% endif %} If the counter and the reference share a clock, their agreement shows only that they agree. If they do not share one, a difference does not show which of them is off. The counter's {{ says("Clock correction") }} row is zero; leave it at zero unless you have a better reference.

**Read more.** {{ book() }}.
