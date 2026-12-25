{#! sources: physics: an oscillator keeps a resonator ringing with an amplifier, so its frequency is the resonator's; a phase-locked loop makes a clock at a set multiple of the frequency of a steady input, so the share by which the input is off is the share by which the clock is off; a chip's timer divides its clock, so an output made by a timer from the clock has the clock's error, in parts per million, and the measured difference of two clocks is the difference of their errors; datasheet:Microchip, ATmega48A/PA/88A/PA/168A/PA/328/328P Data Sheet Complete, DS40002061A, 2018, p38 (the crystal oscillator on XTAL1 and XTAL2: the two parts it takes, and the two capacitors), p132 (the output of Timer/Counter1 in CTC mode, toggled on each compare match, and its frequency formula), p140 (the compare output mode that toggles OC1A), printed through ex("ds-atmega328p"); datasheet:STMicroelectronics, STM32H7B0xB Datasheet, DS13196 Rev 7, May 2022, p16 (the phase-locked loops), through ex("ds-stm32h7b0"), cited as the sheet of the chip the firmware is built for (platformio.ini builds with -DSTM32H7B0xx), not as the processor of our instrument, which is unmarked; datasheet:Arduino, Uno R3 (A000066) p6 (the board topology, the part Y1) and its official schematic, A000066-schematics.pdf, p1 (the resonator on the ATmega328P, the crystal Y1 on the ATmega16U2), through ex("ds-uno-r3-schematic") and ex("ds-uno-r3"); datasheet:ECS Inc., HC-49USX quartz crystal, Rev. 2017, p1 (the sheet that the maker's page for the ECS-160-20-4X-DU links: tolerance at +25 °C, the part numbering guide and the version with a third lead in line), through ex("ds-crystal-16"); datasheet:ECS Inc., ECS-CTE SMD ceramic resonator, Rev. 2024, p1 (tolerance and pad connections), through ex("ds-resonator-16"); course/examples.yml (resonator-ppm, clock-scale, reciprocal) through ex(); board:inside.parts (processor: where; crystal-25: what, does), as the first team's board file gives them from src:src/platform/clocks.cpp (RCC_HSE_ON, and the first phase-locked loop taking the outside oscillator as its source) and platformio.ini (HSE_VALUE=25000000U); src:include/openosc/settings/run_mode.hpp (the multiple of each run mode); src:src/acquisition/pulse_counters.cpp (TIM5, the microsecond reference, divided from the timer clock); src:src/platform/interrupts.cpp (TimerClock::apb1); firmware checkout release, commit 545d809; circuits/sketches/clock_toggle (NOT RUN); this manual: time/crystal, parts/crystal, scope-measure/counter, time/rc-clock, time/counting, settings/device/performance/run-mode, practice/sketches, safety/usb-not-isolated; figure crystal-oscillator !#}
{% set a = ex("ds-atmega328p") %}
{% set st = ex("ds-stm32h7b0") %}
{% set uno = ex("ds-uno-r3") %}
{% set x = ex("ds-crystal-16") %}
{% set rs = ex("ds-resonator-16") %}
{% set us = ex("ds-uno-r3-schematic") %}
{% set rp = ex("resonator-ppm") %}
{% set rec = ex("reciprocal") %}
{% set k = ex("clock-scale") %}
A crystal rings only when something drives it. This section is about the circuit a chip builds to drive one, and ends by measuring a small computer board's clock. {{ ref("time/crystal", "The crystal and the ceramic resonator") }} gives how far each part may be off.

### A chip's oscillator

On the ATmega328P two pins, XTAL1 and XTAL2, are the input and the output of an inverting amplifier that the chip can use as an oscillator: the amplifier drives the crystal, takes its beat back and drives it again, so the loop rings at the crystal's frequency. The sheet puts two capacitors beside the crystal, one from each pin to the common, and asks for {{ a.xtal_caps }} (page {{ a.xtal_caps_page }}).

{{ figure("crystal-oscillator", "A chip's inverting amplifier between two pins, XTAL1 at its input and XTAL2 at its output, with a crystal joined across the two pins and a capacitor from each pin to the common.") }}

The sheet allows either of two parts in that oscillator: {{ a.xtal_kinds }} (page {{ a.xtal_kinds_page }}). So a ceramic resonator takes the crystal's place in the same circuit, with a looser tolerance ({{ ref("time/crystal", "The crystal and the ceramic resonator") }}).

A chip often does not run at the crystal's frequency. The clock controller of the chip our firmware is built for, the STM32H7B0, has {{ st.plls }} ({{ st.plls_condition }}, page {{ st.plls_page }}). A phase-locked loop makes a clock at a set multiple of the frequency of a steady input such as a crystal's, so the share by which the crystal is off is the share by which the chip's clock is off.

### Where it sits in the instrument

{% if board.inside is defined %}{% set cpu = onboard("processor") %}{% set can = onboard("crystal-25") %}The processor is the part {{ cpu.where }}. Its top is blank and the instrument does not read out what the chip is; the firmware is built for the STM32H7B0 above. The can is {{ can.what }}, known from {{ can.known_from }}, and its job, as far as we know it, is {{ can.does }}. We did not follow a lead from the can to the processor. The firmware switches that oscillator on and makes the processor's clock with the first phase-locked loop, fed from it: {{ rec.clock }} in the default run mode ({{ ref("settings/device/performance/run-mode", "Run mode") }}). The hardware counter's microsecond reference is divided down from that clock ({{ ref("time/counting", "Counting and dividing") }}), so its readings are only as exact as the crystal. The other two cans are in {{ ref("parts/crystal", "The crystal") }}.{% else %}We have not examined the board of the ZT-703S.{% endif +%}

### Measure the clock of a small computer board

We measure the board's clock without touching its parts: a hardware timer in the chip counts it, and toggles one pin every time it has counted a set number, so the pin's frequency is the board's clock divided by a fixed number ({{ a.timer_ctc }}, page {{ a.timer_ctc_page }}). If the board's clock is a little off, the pin's frequency is off by the same share. The oscilloscope's counter then reads the pin, and the difference is the difference of two clocks.

The sketch `clock_toggle` sets pin {{ k.pin }}, the timer's own output pin (the sheet's OC1A), to {{ k.set }}, worked out from the clock the board's software assumes, {{ k.nominal }}. We compiled it on a computer; nobody has loaded it onto a board yet, so what follows is what we expect, not what we saw.

{{ sketch("clock_toggle") }}

Look first at the board's clock part. The pin is a timer output of the ATmega328P, so its clock is that chip's. On the Uno R3 Arduino's schematic draws {{ us.clock_328p }} on that chip ({{ us.clock_328p_condition }}, page {{ us.clock_328p_page }}). The Uno's datasheet lists {{ uno.clock_part }} (page {{ uno.clock_part_page }}): that crystal is on the other chip ({{ us.clock_16u2_condition }}, page {{ us.clock_16u2_page }}), so its tolerance, {{ x.tolerance }} ({{ ref("time/crystal", "The crystal and the ceramic resonator") }}), is not this pin's. We have not read the resonator maker's own sheet. A compatible board may carry either part on that chip. We call it **the board's clock**. Find the part with the frequency printed on it, and look at its shape, its leads or pads, and its print. A ceramic resonator has {{ rs.terminals }} (page {{ rs.terminals_page }}), but a crystal may have a third lead ({{ x.three_lead }}, page {{ x.three_lead_page }}), so a count of leads does not settle it. Write down what you see, and do not name it if you cannot tell.

You need the board with its USB cable, a USB power bank, the oscilloscope with one probe, and a computer for loading ({{ ref("bench/kit", "What to buy") }}).

::: {.callout .safety}
A short through the instrument and the computer can damage both. The instrument's USB port is not isolated ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}): run the instrument on its battery, with its USB cable out, for the whole measurement.
:::

1. Load `clock_toggle` as {{ ref("practice/sketches", "Load a sketch") }} says, with no probe on the board. Then unplug the board from the computer.
2. With the board unplugged from the computer and from the power bank, plug the channel 1 probe tip onto pin {{ k.pin }}, and clip its ground clip to the GND pin. Check both. Then connect the USB power bank, last.
3. Press {{ key("MODE") }} for the oscilloscope if the meter is showing, and let Auto Setup find the picture, as in {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
4. Show the counter on channel 1, as in {{ ref("scope-measure/counter", "Show the counter on the waveform") }}. Leave {{ says("Clock correction") }} at zero. Wait until no {{ says("?") }} follows the number.
5. Read the counter, and write down every digit it shows with its unit. Read the {{ says("f") }} readout beside it, as in {{ ref("scope-measure/readouts", "Automatic measurements") }}, and write that down too.
6. Read the counter again every minute, until the reading stops moving in one direction. Write down the lowest and the highest reading.
7. Work out the difference, where $f$ is the reading:

   $$\frac{f - {{ k.set | tex }}}{ {{ k.set | tex }} } \times 10^6$$

   At {{ k.set }}, 1 ppm is {{ k.one }}, 100 ppm is {{ k.hundred }} and 1000 ppm is {{ k.thousand }}.

**Check.** The counter and the {{ says("f") }} readout agree as far as the readout's digits go. The difference you found is the two clocks together, the board's and the instrument's, and neither has been checked against a standard. A small difference does not show that both clocks are exact, because their errors can cancel. On a genuine Uno R3 the clock of this pin is the ceramic resonator, and a difference of thousands of parts per million is within what a sheet allows for that kind: ECS's sheet, for another maker's resonator, gives {{ rs.tolerance }} ({{ rs.tolerance_condition }}, page {{ rs.tolerance_page }}), which on 16 MHz is {{ rp.ppm }} parts per million, {{ rp.off }} either way. A difference far beyond the crystal's tolerance ({{ ref("time/crystal", "The crystal and the ceramic resonator") }}) does not come from that tolerance alone. The part you looked at is the evidence for which clock the board has: the number only agrees with it, or does not.

**Read more.** {{ book() }}.
