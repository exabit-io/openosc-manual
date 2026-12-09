{#! sources: .team/METHOD.md (M0, M3); .team/job9/PLAN.md section 9 !#}
Every digital part of the instrument keeps time from a clock, and its counter measures time against one. This chapter
builds up a clock from the parts that make one. It starts with a resistor and a capacitor, whose charge sets a rate,
and a circuit that turns that charge into a repeating wave. Then the 555 timer, a chip made for that job, and the
crystal oscillator, which holds its rate far more steadily. It ends with counting: how a counter turns edges into a
frequency, and the two ways this instrument's firmware does it.
