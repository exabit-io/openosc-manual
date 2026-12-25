{#! sources: docs/SCOPE_MATH.md; src:include/openosc/ui/scope/options.hpp; src:src/ui/scope/source.cpp; src:src/ui/scope/control_groups.cpp; src:src/ui/scope/control_properties.cpp; src:src/ui/scope/markers.cpp; src:src/ui/screens/scope_screen.cpp; locales/en.json; screenshot scope-math-lowpass; screenshot display-math-average-1 !#}
{#! open: The MATH operations beyond sum and difference have not been tried on an instrument; the text follows the firmware's source. !#}
MATH can do more than add and subtract
({{ ref("scope-measure/math-fft", "MATH and FFT") }}). It can multiply or divide the two channels, or work on one channel
alone: add it up over time, take its slope, filter or average it. One operation runs at a time.

**What it is for.** To see a quantity that no probe can touch, such as power or charge, or to clean a trace.

**When would I use it?** You want to see the power a load takes as a curve, or how fast an edge rises, or to take noise or
mains hum off a signal so that you can see what is under it.

We have not tried these operations on an instrument. What follows is what the firmware does. To see it on yours, start with
the test signal ({{ ref("scope-first/first-signal", "Put a signal on the screen") }}), whose shape you know:
{{ says("Low-pass") }} rounds its corners, and {{ says("Derivative") }} shows a spike at each edge.

::: {.callout .safety}
{{ says("CH1×CH2") }} and {{ says("CH1÷CH2") }} use two probes, and the two ground clips are joined inside the instrument.
Put **both clips on one common point** of the circuit, and nowhere else. If you cannot say which point that is, stop.
Measure only circuits you know are separated from the mains. See
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }}.
:::

### Choose an operation

1. Connect the probes and get the signal on screen in the {{ says("Y-T") }} view. Multiply and divide need both channels
   on; the others need one.
2. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("MATH") }}.
3. On the {{ says("MATH") }} row, choose the operation. Further rows appear where they apply:
   {{ says("Input") }} (which channel a one-channel operation works on), {{ says("Cutoff") }} (the two filters) and
   {{ says("Points") }} (the average).
4. {{ says("MATH coupling") }}: {{ says("DC") }} draws the result as it is; {{ says("Remove DC") }} takes the average of
   what is on screen out of it.
5. Press {{ key("F4") }} until you are back on the waveform.
6. To size the trace, press {{ key("F1") }} until the card reads {{ says("Scale MATH") }}, then {{ key("↑") }} or
   {{ key("↓") }}. While MATH is selected, {{ key("MENU") }} opens its page again. With a long unit such as V/s, the time
   per division moves from the first card to the second.

{{ shot("meas-math-panel", "The MATH page set to Average. The rows on it change with the operation. From the firmware's own screen test.") }}

### What each operation gives

| {{ says("MATH") }} | The trace shows | Unit |
| --- | --- | --- |
| {{ says("CH1×CH2") }} | The two voltages multiplied | V² |
| {{ says("CH1÷CH2") }} | How many times CH2 goes into CH1 | none |
| {{ says("Integral") }} | The area under the input, from the left edge of the screen | V·s |
| {{ says("Derivative") }} | How fast the input rises or falls | V/s |
| {{ says("Low-pass") }} | The slow part; fast noise is weakened | V |
| {{ says("High-pass") }} | The fast part; the steady level and slow drift are weakened | V |
| {{ says("Notch 50 Hz") }}, {{ says("Notch 60 Hz") }} | The input with mains hum taken off | V |
| {{ says("Average") }} | The mean of the {{ says("Points") }} samples around each point | V |

A channel without a calibration gives counts (cnt) in place of volts. On the left edge, the tag at the trace's zero shows
M with a mark for the operation.

{{ shot("meas-math-lowpass", "Low-pass on a noisy sine: CH1 is the yellow trace, the MATH result the green one. It is smooth, and it runs a little late. A made-up signal from the firmware's screen test.") }}

### Power, charge and slope

A voltage probe cannot read a current. With the circuit's supply off, put a small resistor of known value in the load's
negative lead: the voltage across it is the current times its resistance. Put both ground clips on the supply's negative end
of that resistor, the CH2 tip on its other end, and the CH1 tip on the positive end of the load. Then switch the supply on.
With $R$ in ohms:

$$P = \frac{V_{\mathrm{CH1}} \cdot V_{\mathrm{CH2}}}{R}$$

So the {{ says("CH1×CH2") }} reading divided by $R$ is the power in watts. With 1 Ω, the reading in V² is already watts.
It includes the small power the resistor itself takes. The MATH trace has no readout of its own: count how many divisions it
stands above its zero tag, and multiply by the scale on the {{ says("Scale MATH") }} card.

With the same resistor, {{ says("Integral") }} of CH2 gives the charge that has passed since the left edge, in coulombs
(amperes times seconds):

$$Q = \frac{1}{R} \int V_{\mathrm{CH2}} \, dt$$

{{ says("Derivative") }} gives the slope $\frac{\Delta V}{\Delta t}$, in volts per second. The current into a capacitor $C$
follows from it:

$$I = C \cdot \frac{\Delta V}{\Delta t}$$

A 1 µF capacitor whose voltage rises at 2000 V/s takes 2 mA.

### The limits of each

- **Divide.** Where CH2 is within half a step of the converter from zero, the trace runs off the screen.
- **Integral.** It starts from zero at the left edge, so moving the picture sideways changes its start. A small steady
  offset, real or the instrument's own, makes it climb or fall in a straight line.
- **Derivative.** It takes the change across about one column of the screen. Noise stands out more when you zoom in.
- **Low-pass and High-pass.** {{ says("Cutoff") }} is the frequency at which a sine comes out at about 71 % of its size,
  from 10 Hz to 1 MHz. A filter also shifts a wave in time: after {{ says("Low-pass") }} it runs late against the input,
  after {{ says("High-pass") }} a sine runs ahead of it. Near the start of a capture the filter may still be settling.
- **Notch.** It estimates the hum, and its second and third harmonics, from what is on screen, and takes off only that.
  The steady level stays. If the mains frequency drifts from 50 or 60 Hz, some hum remains.
- **Average.** {{ says("Points") }} goes from 2 to 1024, doubling each time. More points make a smoother line and flatten
  short pulses.

### What can go wrong {.checks}

When there is no trace, the plot shows a message instead. A narrow plot uses the shorter form.

| Message | What to do |
| --- | --- |
| {{ says("MATH N/A") }} | Switch on the channel, or both channels, that the operation needs. Without a calibration, give both the same volts per division and probe row |
| {{ says("MATH: cutoff above half the sample rate") }}, or {{ says("MATH: cutoff too high") }} | Choose a lower {{ says("Cutoff") }}, or shorten the time per division, which samples faster. A notch shows this too when the time per division is very long: shorten it |
| {{ says("MATH: needs one mains period on screen") }}, or {{ says("MATH: lengthen the time/div") }} | Lengthen the time per division until the screen covers at least 20 ms (50 Hz) or 16.7 ms (60 Hz) |

With a trace on the screen:

- **The power is ten times out.** A probe row does not match the switch on its probe. See
  {{ ref("scope-first/probe", "The probe") }}.
- **The integral runs away.** That is a steady offset. Setting the channel to AC coupling removes the input's real steady
  part; what the instrument adds itself remains, so read the integral over a short stretch.
