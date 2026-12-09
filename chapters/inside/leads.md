{#! sources: board:inside.pins (91 rows, typed from the firmware's pin configuration); src:src/platform/input.cpp; src:src/platform/power.cpp; src:src/platform/board.cpp; src:src/platform/control_latch.cpp; src:src/platform/battery_monitor.cpp; src:src/platform/clocks.cpp; src:src/acquisition/frontend.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/capture.cpp; src:src/acquisition/pulse_counters.cpp; src:src/acquisition/trigger_gate.cpp; src:src/display/panel.cpp; src:src/storage/spi_bus.cpp; src:src/measurement/dmm/uart_dma.cpp; src:src/generator/module_output.cpp; src:src/usb/pcd_init.cpp; src:src/application/companion/uart.cpp; src:boards/zt706s.json; src:platformio.ini; web:STMicroelectronics, STM32H7B0xB data sheet DS13196 Rev 7, Table 7 (pin/ball definition, LQFP100 column) !#}
This is every lead of the processor, in lead order, so that a reader with a probe can follow the package round from lead 1. Find
lead 1 first, in {{ ref("inside/lead1", "Find lead 1 of the processor") }}. The drawing there shows the count.

## What the columns say

A lead is one metal leg of the package. Each lead has a name in the firmware, such as PB12: the letter is a port, a group of
sixteen leads, and the number is the lead's place in that port.

- **Mode, in words.** The mode is what the firmware sets the lead to. **Input** means the processor reads the lead. **Output**
  means the processor drives it. **Push-pull** means an output that drives the lead both high and low itself. **Pull-up** is a weak connection inside the chip to its supply, which holds an input high when
  nothing else drives it. **No pull** means no such connection is set. **Very high** or **low speed** is the drive strength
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
- **Backup domain.** Some leads belong to a part of the chip that keeps running on a battery when the main supply is off.
  The supply table below says so where it applies. A **regulator** holds a supply at a set voltage. A **reference voltage** is
  a fixed voltage that other voltages are compared with.
- **Reset and boot select.** **Reset** (NRST) is the input that starts the chip again from the beginning. **Boot select**
  (BOOT0) chooses where the chip starts from. Both are in the supply table below, and no firmware line sets them.

## Caption

The names are the firmware's, and the last column gives the firmware's file and line for each lead. The lead numbers are those of
ST's data sheet DS13196 Rev 7 for the 100-lead package, Table 7. Lead 1 is found by its marks, as {{ ref("inside/lead1", "Find lead 1 of the processor") }} explains, and it is still not
checked with a meter. No lead in this table was tied to anything by a meter.

{% if board.inside.pins is defined %}
### The firmware's leads

| Lead | What it does on the board | Firmware name | Mode | Source |
| --- | --- | --- | --- | --- |
{% for p in board.inside.pins if p.group == "firmware" %}| {{ p.lead }} | {{ p.used_for }} | {{ p.name }} | {{ p.mode }} | {{ p.source }} |
{% endfor +%}

### Leads not used by the firmware

These leads are on the package and the firmware does not use them. Their numbers are ST's, from the same table.

| Lead | What it does on the board | Name | Mode | Source |
| --- | --- | --- | --- | --- |
{% for p in board.inside.pins if p.group == "unused" %}| {{ p.lead }} | {{ p.used_for }} | {{ p.name }} | {{ p.mode }} | {{ p.source }} |
{% endfor +%}

### Only with the Wireless Module fitted

The module is not part of the stock instrument. Its two leads are listed here because the firmware configures them.

| Lead | What it does on the board | Firmware name | Mode | Source |
| --- | --- | --- | --- | --- |
{% for p in board.inside.pins if p.group == "wireless" %}| {{ p.lead }} | {{ p.used_for }} | {{ p.name }} | {{ p.mode }} | {{ p.source }} |
{% endfor +%}

### The supply and ground leads

These leads are not configured by any source. They are listed by their numbers, because a fault finder needs them. Their
numbers are ST's, from the same table. Where a supply has several leads, the numbers are all listed.

| Lead | What it does on the board | Name | Mode | Source |
| --- | --- | --- | --- | --- |
{% for p in board.inside.pins if p.group == "supply" %}| {% if p.lead is iterable and p.lead is not string %}{{ p.lead | join(", ") }}{% else %}{{ p.lead }}{% endif %} | {{ p.used_for }} | {{ p.name }} | {{ p.mode }} | {{ p.source }} |
{% endfor +%}
{% else %}
{#! open: this table prints from board.inside.pins, which is committed in job8/inside (91 rows). !#}
{% endif +%}
