{#! sources: zoyi:Overview (PDF p. 5); wiki:Home; wiki:Supported-Devices; README.md (OpenOSC firmware, restoring the stock firmware); README.md (this manual, licence) !#}
The {{ board.label }} is three instruments in one case. Each one does a different job, and you will
probably use the first one most often.

**The multimeter** gives you one number at a time. It measures voltage, current and resistance, and it
tells you whether a wire is broken. Its everyday job is to answer a simple question, such as
what voltage a battery gives or whether a fuse is still good.

**The oscilloscope** draws a picture. It shows how a voltage changes over time, many thousands of times a
second. Its everyday job is to show you what a signal looks like: whether it is steady, how often it
repeats, and whether it is clean or noisy. It can also decode serial signals, the digital messages that
chips and boards send along a wire.

**The signal generator** makes a known signal and puts it on its output terminals. Its everyday job is to test
something. You feed it a signal you control, and you watch what comes out at the other end, usually on
the oscilloscope. To connect it to the oscilloscope, see
{{ ref("generator/what-for", "What a signal generator is for") }}.

### What OpenOSC is

The instrument came from the factory with its own software, the stock firmware. **OpenOSC** is
open-source firmware, written by bve, that replaces that software. It keeps the same three instruments
and the same keys, and adds its own screens and settings. The source code is public.

OpenOSC is not affiliated with the manufacturer of the instrument. Its documentation says the stock firmware can always
be put back: OpenOSC does not change the factory bootloader, your calibration or the factory settings, and installing the
official firmware replaces OpenOSC completely. The steps are in
{{ ref("install/back-to-stock", "Going back to the factory firmware") }}.

### Which model you have

OpenOSC supports two models, the ZT-703S and the ZT-706S. Both have the same keys and the same screen.
They differ in some details, which {{ ref("welcome/this-model", "What differs between the two models") }}
explains. Check the label on your instrument before you download anything: the file names carry the
model.
