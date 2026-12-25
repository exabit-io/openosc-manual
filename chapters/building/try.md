{#! sources: course/examples.yml (fault-ok, fault-top, bands-1m, ds-sn63pb37, ds-sac305), worked by tools/course.py; circuits/circuits.yml (led) and tools/circuits.py (led_facts); course/datasheets.yml (ds-1n4148: vr, the reverse limit); this manual: the sections of this chapter !#}
{% set ok = ex("fault-ok") %}{% set top = ex("fault-top") %}{% set big = ex("bands-1m") %}
{% set tin = ex("ds-sn63pb37") %}{% set free = ex("ds-sac305") %}{% set c = circuits["led"].facts %}{% set sd = ex("ds-1n4148") %}
Work these out first, then try the one that needs a circuit. The answers are in
{{ ref("answers/building", "Answers: Building for real") }}.

### Work it out

1. At what temperature does the tin-lead solder Sn63Pb37 melt, and between what temperatures does the lead-free SAC305?
   ({{ ref("building/soldering", "Joining with solder") }})
2. A divider of two {{ ok.top_ohms }} resistors hangs on {{ ok.volts }}. What should the voltage across each read?
   ({{ ref("building/faults", "When a circuit does not work") }})
3. One of the two is the pack's {{ top.top_ohms }} resistor instead. Across which part do you read nearly the whole
   supply, and how much does the other read? ({{ ref("building/faults", "When a circuit does not work") }})
4. Which colour bands mark the pack's {{ big.ohms }} resistor?
   ({{ ref("parts/resistor-codes", "Reading a resistor's value") }})

### Try it

5. Build {{ ref("practice/led", "An LED and its resistor") }} with the kit's small-signal diode, the 1N4148, in the LED's
   place and turned round. Do not turn the LED itself round: that section says why. Close the gap between rows B and C
   with a jumper wire, not with the meter, and connect the battery last. Read the voltage across the diode and across
   the resistor on DC volts. What does each reading say?
   ({{ ref("building/faults", "When a circuit does not work") }})
