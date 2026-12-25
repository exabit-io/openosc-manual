{#! sources: physics: a frequency may be off from the one meant by a share of a million, parts per million, and the share of a measured frequency from a set one is the difference over the set one; datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018, p313 (the accuracy of the internal RC oscillator, as it leaves the factory and calibrated by the user), printed through ex("ds-atmega328p"); datasheet:ECS Inc., HC-49USX quartz crystal, Rev. 2017, p1 (the tolerance of a 16 MHz crystal at +25 °C), through ex("ds-crystal-16"); datasheet:ECS Inc., ECS-CTE SMD ceramic resonator, Rev. 2024, p1 (its tolerance from 8.00 MHz to 16.00 MHz, and what the sheet says the part is for), through ex("ds-resonator-16"); course/examples.yml (rc-factory, resonator-ppm) through ex(); this manual: parts/crystal, scope-measure/counter, time/rc-clock, time/oscillator; figure crystal-pair !#}
{% set a = ex("ds-atmega328p") %}
{% set x = ex("ds-crystal-16") %}
{% set rs = ex("ds-resonator-16") %}
{% set rc = ex("rc-factory") %}
{% set rp = ex("resonator-ppm") %}
A clock is a circuit that repeats at a rate, and every digital chip runs from one. The chip's timing is only as steady as that rate. In {{ ref("time/rc-clock", "A resistor and a capacitor as a clock") }} the rate came from a resistor and a capacitor. This section is about two steadier parts, the quartz crystal and the ceramic resonator, and about how far the rate of each may be off. The next section, {{ ref("time/oscillator", "A clock from a crystal") }}, puts one in a circuit and measures a real clock.

### What a crystal holds that an RC pair does not

The rate of an RC clock follows its resistor and its capacitor, and each has a tolerance. The ATmega328P, the chip of the small computer boards we use, has an RC oscillator of its own. Its sheet gives its accuracy as {{ a.rc_factory }} ({{ a.rc_factory_condition }}, page {{ a.rc_factory_page }}). On {{ rc.frequency }} that is {{ rc.ppm }} parts per million, or {{ rc.off }} either way. The same sheet gives {{ a.rc_user }} after the user has calibrated it ({{ a.rc_user_condition }}, page {{ a.rc_user_page }}).

A crystal holds its rate by the size of a slice of quartz, as {{ ref("parts/crystal", "The crystal") }} explains, and its sheet gives the tolerance in parts per million. One maker's sheet for a 16 MHz crystal gives {{ x.tolerance }} ({{ x.tolerance_condition }}, page {{ x.tolerance_page }}; {{ x.document }}). That is one part, not a rule for every crystal: every crystal has its own sheet.

**Parts per million** (ppm) says how far a frequency is off, as a share of the frequency itself: 1 ppm of 1 MHz is 1 Hz ({{ ref("scope-measure/counter", "The frequency counter") }} has the box). To find the difference of a measured frequency from a set one in parts per million, take the measured one less the set one, divide by the set one, and multiply by a million.

{{ figure("crystal-pair", "A metal can with two leads, beside the symbol of a crystal.") }}

### The ceramic resonator

A ceramic resonator is the other part that sets a clock's frequency, and its tolerance is looser. One maker's sheet for a ceramic resonator that covers 16 MHz gives {{ rs.tolerance }} ({{ rs.tolerance_condition }}, page {{ rs.tolerance_page }}; {{ rs.document }}). On 16 MHz that is {{ rp.ppm }} parts per million, or {{ rp.off }} either way. The same sheet describes the part as {{ rs.purpose }} (page {{ rs.purpose_page }}). As with the crystal, that is one part and not a rule for every resonator.

Both kinds of part are made for 16 MHz, so the frequency a board gives for its clock does not say which kind the board carries. {{ ref("time/oscillator", "Measure the clock of a small computer board") }} shows how to look at the part, and what a measurement of the clock can and cannot tell.

**Read more.** {{ book() }}.
