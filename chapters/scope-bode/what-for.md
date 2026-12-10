{#! sources: wiki:Bode-Analyzer; circuits/circuits.yml (rc-lowpass); src:src/application/bode.cpp; src:include/openosc/settings/bode_preferences.hpp; RC low-pass cutoff 1/(2πRC), stated generally; screenshot bode; locales/en.json !#}
{% set c = circuits["rc-lowpass"].facts %}
A circuit changes the signals that pass through it. A filter lets some frequencies through and weakens
others. A **Bode plot** shows exactly how a circuit treats each frequency: how much it weakens or
strengthens the signal, and how much it delays it. The {{ board.label }} draws that plot itself, with its
own signal generator and its two oscilloscope inputs.

::: {.callout .jargon}
**Gain** is how much bigger or smaller the output is than the input. The plot measures it in decibels
(dB). 0 dB means the output is the same size as the input.
:::

::: {.callout .jargon}
**Phase** is how far the output is shifted from the input in time, measured in degrees of one cycle. The output
can lag, coming later, or lead, coming earlier. A
phase of 0° means the output follows the input exactly. A phase of −90° means it lags by a quarter of a
cycle.
:::

The simplest filter is a **low-pass filter** made of two parts: a resistor and a capacitor. Put the
resistor in the wire from the input to the output. Put the capacitor from the output to the ground
point. Low frequencies pass through almost unchanged. High frequencies are weakened, and the output
lags further behind. For example, a 1 kΩ resistor and a 100 nF capacitor. With $R$ the resistance and $C$ the capacitance, the cutoff frequency $f_c$ is:

$$f_c = \frac{1}{2\pi RC}$$

That is {{ c.cutoff }} for these parts. The default sweep runs from 100 Hz to 100 kHz, so this cutoff falls inside it.

::: {.callout .jargon}
On a low-pass filter, the point where the gain has fallen by 3 dB is called the **cutoff**, or the −3 dB
point. Below it the filter passes most of the signal. Above it the filter weakens the signal more and more.
The Bode plot finds that point for you.
:::

A sweep of this filter should show three readings. Well below the cutoff, at {{ c.tenth }}, the gain is {{ c.share_tenth }}
of its passband level. At the cutoff, {{ c.cutoff }}, it is {{ c.share_cutoff }}, the −3 dB point, and the phase lags by about
{{ c.lag_cutoff }}. At {{ c.ten_times }}, ten times the cutoff, it is {{ c.share_ten_times }}.

{{ shot("bode-plot", "A Bode plot with sample numbers, not a measurement of any circuit. Gain is blue and phase is yellow.") }}

Read the plot from left to right. The frequency runs along the bottom, from 10 Hz to 100 kHz. Each
label is ten times the one before it. The blue gain curve shows how much the output is weakened at each
frequency. The yellow phase curve shows how far it lags. Phase and gain are separate readings: two circuits can show the same phase and
still differ in gain.

The {{ board.label }} makes the plot by playing a sine wave into the circuit at one frequency after another.
It compares the signal going into the circuit with the signal coming out. The circuit's input is read on
CH1 and its output on CH2. The result is one point on the plot for each frequency.

{{ ref("scope-bode/run", "Running a sweep") }} shows how to wire the circuit and run a sweep.

::: {.callout .safety}
The USB port is not isolated from the measurement inputs. While the instrument is connected to a computer,
the ground clips of both probes are joined to the computer's USB ground. For a circuit that is not floating,
Unplugging the USB cable, running on battery or using a USB isolator only takes the computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know that it is separated from mains, do not connect. Read {{ ref("safety/usb-not-isolated", "the USB isolation section") }}
before you connect a circuit.
:::

The Bode analyzer works on both models. On the ZT-706S it has not been tested on hardware yet.
