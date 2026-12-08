{#! sources: wiki:USB-and-Remote-Mode; wiki:Multimeter; zoyi:safety instructions (ZT-703S and ZT-706S manuals, PDF p6), multimeter extended functions (ZT-703S manual, PDF p32), signal generator notes: the generator output shares the oscilloscope's ground (ZT-706S manual, PDF p25) !#}
The USB port is **not isolated** from the measurement inputs. While the cable is plugged into a
computer, the ground clips of both probes are joined to the computer's USB ground, and each probe tip measures from
that ground. This is easy to
forget, and forgetting it can damage the instrument and the computer, and can be dangerous.

::: {.callout .jargon}
Two things are **isolated** from each other when no current can pass directly between them. This
instrument's measurement side and its USB side are not.
:::

### When it matters

Any time the USB cable is plugged in: to move files, to use {{ ref("computer/remote", "remote control") }},
or to charge. Think of every ground clip as a wire running to the computer.
{% if board.id == "zt703s" %}

The multimeter's serial output is a second way to a computer, and it also shares the probe's ground
(manufacturer's manual, page 28): read the caution under "Send readings to a computer" in
{{ ref("dmm-tools/logging", "Logging to a file") }} before you use it.
{% endif %}

::: {.callout .safety}
Measuring a circuit with a different ground potential, such as mains-powered equipment, a car or
anything not floating, can short that potential through the instrument and the computer. That can
damage both and is dangerous. For such measurements, unplug the USB cable and run on battery, or use a
USB isolator. **Never measure mains voltages with the USB cable connected.**
:::

The manufacturer also warns about charging: while the USB cable is connected for charging, the
probe's ground wire must never touch high voltage. It may damage the instrument or injure you.

### An example

Suppose a small circuit board is powered from a USB port of the same computer that your instrument
is plugged into. You want to look at a signal, so you clip the probe's ground clip to the board.

1. If you clip it to the board's ground, the clip and the computer's ground are the same point.
2. If you clip it by mistake to the board's positive supply, that supply is now connected, through the
   clip, the instrument and the USB cable, straight to the computer's ground. That is a **short
   circuit**: a path with almost nothing to limit the current.

The same applies to the two probes: their ground clips are joined inside, and to the ground of the generator output.
Two clips on two different points of one circuit connect those points to each other, whether or not USB is plugged
in.

### What to do

1. Before you connect a probe or a test lead, look whether the USB cable is plugged in.
2. If the circuit may have a different ground from your computer, unplug the cable and run on
   battery, or use a USB isolator. An isolator does not part the two ground clips: they stay joined to each other.
3. Clip the ground clip only to a point that you know is the circuit's ground.
4. Clip both probes' ground clips to the same point.
5. Never measure mains voltages with the USB cable connected. See
   {{ ref("safety/mains", "Mains electricity") }}.

Turning off USB data does **not** help. Setting
{{ menu("Settings", "Files & USB", "USB controller") }} to **Disabled** switches off the data side
only. The cable still connects power and ground.

::: {.callout .tip}
If you only need to move files or screenshots, copy them with no probes connected, then unplug.
:::
