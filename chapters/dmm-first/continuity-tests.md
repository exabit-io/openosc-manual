{#! sources: wiki:Multimeter; zoyi:continuity !#}
This section uses the continuity function as {{ ref("dmm-first/continuity", "Find a broken wire") }} sets it up: the
black lead in COM, the red lead in the voltage and resistance jack, and the beeper on.

### Testing a fuse

A fuse is a thin wire inside a small holder, built to break on purpose if too much current flows. Take it
out of its holder before you test it, so the meter does not measure the rest of the circuit as well. An
intact fuse makes the beeper sound: its resistance between the two ends is below the threshold. A blown fuse does
not, because the two ends are no longer joined.

### Testing the leads themselves

Before you trust a silent result, check that the meter and its leads work. Touch the two probe tips
together. The beeper should sound. If it does not, check the leads are fully pushed into their jacks, and
that the black lead is in COM and the red lead in the voltage and resistance jack.

::: {.callout .try}
Touch the two probe tips together, and watch the number while they touch. The beep sounds, and the number is
small: that is the resistance of the leads and the tips. Write it down. Later, in
{{ ref("dmm-tools/relative", "Relative measurement") }}, you will see how the {{ key("REL") }} key takes that number away
from your readings.
:::
