{#! sources: board:inside.pins (91 rows, typed from the firmware's pin configuration); src:src/platform/input.cpp; src:src/platform/power.cpp; src:src/platform/board.cpp; src:src/platform/control_latch.cpp; src:src/platform/battery_monitor.cpp; src:src/platform/clocks.cpp; src:src/acquisition/frontend.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/capture.cpp; src:src/acquisition/pulse_counters.cpp; src:src/acquisition/trigger_gate.cpp; src:src/display/panel.cpp; src:src/storage/spi_bus.cpp; src:src/measurement/dmm/uart_dma.cpp; src:src/generator/module_output.cpp; src:src/usb/pcd_init.cpp; src:src/application/companion/uart.cpp; src:boards/zt706s.json; src:platformio.ini; web:STMicroelectronics, STM32H7B0xB data sheet DS13196 Rev 7, Table 7 (pin/ball definition, LQFP100 column) !#}
This is every lead of the processor, in lead order, so that a reader with a probe can follow the package round from lead 1. Find
lead 1 first: {{ ref("inside/lead1", "Find lead 1 of the processor") }} says how, and its drawing shows the count.

### What the columns say

A lead is one metal leg of the package. Each lead has a name in the firmware, such as PB12: the letter is a port, a group of
sixteen leads, and the number is the lead's place in that port.

- **Mode, in words.** The mode is what the firmware sets the lead to. **Input** means the processor reads the lead. **Output**
  means the processor drives it. **Push-pull** means an output that drives the lead both high and low itself. **Pull-up** is a weak connection inside the chip to its supply, which holds an input high when
  nothing else drives it. **Pull-down** is a weak connection inside the chip to ground, which holds an input low when nothing else drives it. **No pull** means no such connection is set. **Very high**, **high** or **low speed** is the drive strength
  the firmware asks for: a faster edge takes more current and more care with the wiring.
- **Alternate function n (AF n).** A lead can be wired to one of the processor's built-in blocks instead of being a plain
  input or output. The number is the setting that selects that block. **Analog** means the lead is connected to an analog
  block (a converter or a reference) and is not a digital input.
- **The blocks named in the table.** A **DAC** (digital-to-analog converter) turns a number into a voltage. An **ADC**
  (analog-to-digital converter) turns a voltage into a number. A **comparator** compares a voltage with a level and gives a
  yes or no. A **timer** counts clock edges, and a timer channel can drive a lead. **SPI** and **UART** are serial links:
  SPI is a synchronous link with a shift clock, a line the processor sends a clock on so that the other device reads each bit
  in step; UART is an asynchronous link with no shared clock. A **shift clock** is the clock line of a serial link.
  **LTDC** is the display controller, and **USART3** and **UART5** are two serial ports of the processor.
  **SWJ** is the processor's programming and debug port, on the two leads that the Wireless Module also uses (alternate
  function 0). **USB OTG HS** is the processor's USB block (OTG: it can act as a device or as a host; HS: high speed).
- **Backup domain.** Some leads belong to a part of the chip that keeps running on a battery when the main supply is off.
  The table below marks such leads (supply). A **regulator** holds a supply at a set voltage. A **reference voltage** is
  a fixed voltage that other voltages are compared with.
- **Reset and boot select.** **Reset** (NRST) is the input that starts the chip again from the beginning. **Boot select**
  (BOOT0) chooses where the chip starts from. Both are marked (supply) in the table below, and no firmware line sets them.

### What the numbers rest on

The names are the firmware's, and the last column gives the firmware's file and line for each lead (or the data sheet,
for a lead that no firmware line sets). The lead numbers are those of ST's data sheet DS13196 Rev 7 for the 100-lead
package, Table 7. Lead 1 is found by its marks, as {{ ref("inside/lead1", "Find lead 1 of the processor") }} explains,
and it is still not checked with a meter. No lead in this table was tied to anything by a meter.

### Every lead, in order

All 100 leads, from lead 1 round the package. Two kinds of row are marked. A lead used only with the Wireless Module
fitted, which is not part of the stock instrument, is marked "(module)". A supply, ground, reset or boot lead is
marked "(supply)": no firmware line sets it, and where one supply has several leads, each lead has its own row.

{% set rows = [] %}
{% for p in board.inside.pins %}
{% for n in (p.lead if p.lead is not number else [p.lead]) %}
{% set _ = rows.append({"n": n, "p": p}) %}
{% endfor %}
{% endfor %}
| Lead | What it does on the board | Firmware name | Mode | Source |
| --- | --- | --- | --- | --- |
{% for r in rows | sort(attribute="n") %}| {{ r.n }} | {{ r.p.used_for }}{% if r.p.group == "wireless" %} (module){% elif r.p.group == "supply" %} (supply){% endif %} | {{ r.p.name }} | {{ r.p.mode }} | {% for s in r.p.source.split("; ") %}{{ s.split("/")[-1] }}{% if not loop.last %}; {% endif %}{% endfor %} |
{% endfor +%}
