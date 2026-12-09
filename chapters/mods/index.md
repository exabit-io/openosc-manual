{#! sources: wiki:Hardware-Mods (the four modifications and the state of each); wiki:Mod-ESP32-C3-Wireless-Module; wiki:Mod-Larger-NOR-Flash; wiki:Mod-Battery-Charger; wiki:Mod-FPGA-and-Fast-ADC (the converter that is fitted now, and what the change would put in its place); the wiki's pinned commit (openosc.lock, "wiki"), whose date prints as wiki_date; board:inside (the shield we did not lift) !#}
To modify an instrument is to change its hardware: to add a part to the board, or to put one part in place of
another. The OpenOSC project describes four modifications in its wiki, the project's own pages of notes. This
edition follows the copy of those pages dated {{ wiki_date }}. The table gives what each modification does and what
the project said of its state on that day, in the project's own words.

| Modification | What it gives | The project's word on its state | In this manual |
|---|---|---|---|
| The Wireless Module: a small add-on board with an ESP32 chip, wired to the instrument | Remote control over Wi-Fi or Bluetooth LE, a file manager for the instrument's files in a web browser, and the time of day from a network | "ZT703S hardware tested, ZT706S build checked" | {{ ref("mods/wireless", "The Wireless Module: what it takes") }} and the sections after it |
| A larger storage chip, in place of the 16 MiB chip that holds the instrument's files | Room for more settings, screenshots, captures and logs | "Testing a 64 MB version" | {{ ref("mods/flash", "A larger storage chip") }} |
| A charger that stops at 4.2 V, in place of one that stops at 4.35 V | A charge that suits a cell made for 4.20 V | "Work in progress" | {{ ref("mods/charger", "A charger that stops at 4.2 V") }} |
| An FPGA and a fast converter, on an add-on board | Faster sampling for the oscilloscope | "Early stage" | Not described: there is nothing to work from yet |

Some words in the table. A **converter** here is the part that turns the voltage at a probe into numbers the
processor can store; the oscilloscope has one. An **FPGA** is a chip whose inner connections are set by a file loaded
into it, so that one chip can be made into many different circuits. **Build checked** means that the firmware for
that model was compiled and tested on a computer, not on an instrument.

**The fourth modification.** The project's page says that the oscilloscope samples with one converter, which it
names MXT2088, and that the change would replace it with a faster converter and an FPGA on a board of their own,
with new firmware to read them. On {{ wiki_date }} the page said that this was being designed, and it gave no board
and no steps.{% if board.inside is defined %} Inside the {{ board.label }} we opened, that converter would be under
one of the two shields, the soldered metal covers, that we did not lift: we have not seen it.{% endif +%}

**We have done none of the four.** Each section says which of its steps come from the project's pages alone. What
we read on our own instrument, and what we measured, is said as such.{% if board.inside is defined %} We have opened
one {{ board.label }}, and the steps that rest on its board are given for it alone.{% else %} We have not opened a
{{ board.label }}: the sections below give what the project's pages say, for this model, and no step inside the case.{% endif +%}

**What every modification has in common.** All four are done with a soldering iron, on a board that is out of
its case and has no power: a soldering iron's tip runs at a few hundred degrees Celsius, hot enough to burn skin at a
touch and to melt the plastic of the case.
{% if board.inside is defined %}
The cell comes out before the iron is switched on, and stays out until the work has been checked: a lithium cell
that is heated, or whose two ends are joined by a slip of the iron or a drop of solder, can burst into flame. How it
comes out is in {{ ref("opening/cell", "Replace the cell") }}, and how the case opens is in
{{ ref("opening/back", "Open the back, and close it again") }}.
{% else %}
The cell comes out before the iron is switched on, and stays out until the work has been checked: a lithium cell
that is heated, or whose two ends are joined by a slip of the iron or a drop of solder, can burst into flame. The
manufacturer's manual for the {{ board.label }} says how its battery is reached.
{% endif %}
Work where the air moves, because the smoke of the flux in solder irritates the eyes and the lungs, and wash your
hands after handling solder that contains lead. Before power goes back on, look at every new joint against a light:
a **solder bridge**, a thread of solder joining two neighbouring joints, makes a connection that the circuit does not
have.
