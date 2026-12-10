{#! sources: datasheet:reomax_bfc (Reomax Electronics, BFC series 5 x 20 mm fast-acting ceramic tube fuse, specification, version 2013001: the table of ratings on pages 3 and 4, the marks and the size on page 5, the materials on page 6, the electrical tests on pages 7 and 8; every figure is the series', by its sheet, not a print on our fuses); board:inside.fuses (the printed marking of each fuse, the body, the place, the size, the resistance read once each and the method; one ZT-706S, board V2.7); opening/fuse and opening/fuse-choice (our notes of the take-apart, 2026-12-09); dmm-first/continuity ("Testing a fuse", "What the beep means"); inside/traced; dmm-functions/current (the loop); course/examples.yml (ohm-loop); IEC 60127 (the letters F, T, H and L for speed and breaking capacity; the standard text was not read by us); physics: heat in a conductor, P = I²R !#}
{% set ds = ex("ds-reomax-bfc") %}
### What it does

A fuse is a thin conductor made to melt and open a circuit when more current flows through it than its rating, for long enough. It is the weakest part of the circuit on purpose: it gives way before the wire, the part or the instrument does.

A wire heats as the square of the current through it and its resistance (physics: P = I²R). When something is shorted, the current can rise far above what the wiring carries. The fuse melts first and leaves the circuit open. It does not limit normal current. A blown fuse means something drew too much, so find the cause before you fit another one.

### What it looks like

A fuse is a small cylinder with a metal cap at each end. A common size is 5 mm across and 20 mm long, written 5 × 20 mm. The body is glass or ceramic. Reomax's BFC series is the one whose name is stamped on ours; no maker's name is printed on them. The series has caps of {{ ds.cap }}, a body of {{ ds.body }}, an element of {{ ds.element }} and {{ ds.filler }} as its filler ({{ ds.cap_condition }}, page {{ ds.cap_page }}). Its table of ratings runs from {{ ds.table_range }} ({{ ds.table_range_condition }}, page {{ ds.table_range_page }}), and its agency certification covers {{ ds.cert_range }} ({{ ds.cert_range_condition }}, page {{ ds.cert_range_page }}). The sheet's marking scheme has {{ ds.mark_speed }} for the speed ({{ ds.mark_speed_condition }}, page {{ ds.mark_speed_page }}), {{ ds.mark_current }} for the rated current ({{ ds.mark_current_condition }}, page {{ ds.mark_current_page }}), {{ ds.mark_voltage }} for the rated voltage ({{ ds.mark_voltage_condition }}, page {{ ds.mark_voltage_page }}), and {{ ds.mark_breaking }} as its letter for the breaking capacity ({{ ds.mark_breaking_condition }}, page {{ ds.mark_breaking_page }}); the size and position of the marks are {{ ds.mark_place }} ({{ ds.mark_place_condition }}, page {{ ds.mark_place_page }}).

{% if board.inside is defined %}
On our instrument there are two fuses, both with a white ceramic body. The one traced to the 10A jack is printed {{ board.inside.fuses.a_jack.marking }}, and the one traced to the mA jack is printed {{ board.inside.fuses.ma_jack.marking }}. The 10A fuse shows {{ board.inside.fuses.a_jack.maker_marking }}; of the maker's marking on the mA fuse, {{ board.inside.fuses.ma_jack.maker_marking_part }} shows, and the rest of its stamp is hidden. Ours measure {{ board.inside.fuses.size_mm }}, read with a rule.

{{ photo("inside-fuse-places", "The two fuses of one ZT-706S, board " ~ board.inside.board.revision ~ ", in their clips on the battery side of the board, with the jacks along the bottom. Each fuse is named by what is printed on it.") }}
{% else %}
We have not examined the fuses of the ZT-703S, and no source gives their ratings. To find out on your own instrument, read the printed markings on the fuse, as {{ ref("safety/current-jacks", "If a fuse has blown") }} says. Until you have a fuse you can match, choose a replacement by the five ratings below.
{% endif %}

### Its symbol

{{ figure("fuse-pair", "A cylindrical fuse, drawn, beside its symbol. The current and the voltage are printed on its body.") }}

In a circuit drawing a fuse is a narrow rectangle with the line running through it, and one lead from each end to the circuit.

### How it is specified, and what may replace it

A fuse has five ratings: current, voltage, speed, size and breaking capacity. The replacement must match the old fuse in all five. The steps are in {% if board.inside is defined %}{{ ref("opening/fuse-choice", "Choose a fuse") }}{% else %}{{ ref("safety/current-jacks", "If a fuse has blown") }}{% endif %}; here is what each rating means.

- **Current.** The largest current the fuse carries for a long time without opening. The replacement is the same value, or the next lower one, never higher. A higher rating lets more current pass before the fuse opens, so the wire or the instrument can heat first. The sheet's table has a row for 500 mA and one for 630 mA, and none for 600 mA, so no figure in this section is for a 600 mA fuse. The sheet gives the maximum voltage drop of its 500 mA row as {{ ds.drop_500 }} ({{ ds.drop_500_condition }}, page {{ ds.drop_500_page }}), and of its 630 mA row as {{ ds.drop_630 }} ({{ ds.drop_630_condition }}, page {{ ds.drop_630_page }}).
- **Voltage.** The highest voltage at which the fuse can open the circuit without an arc carrying on across it. The replacement is the same or higher. The series is rated {{ ds.voltage }} ({{ ds.voltage_condition }}, page {{ ds.voltage_page }}).
- **Speed.** A quick-acting fuse, marked F, opens soon after its current is passed. A time-delay fuse, marked T, tolerates a short surge. {% if board.inside is defined %}Where the series' name shows on ours, as on the 10A fuse, it names a fast-acting series, so choose quick acting, as {{ ref("opening/fuse-choice", "Choose a fuse") }} says; it opens sooner on an overload.{% else %}Read the letter on your own fuse, and choose the same speed.{% endif %}
- **Size.** The same 5 × 20 mm, so that it fits its clips. The sheet gives the body as {{ ds.size }} ({{ ds.size_condition }}, page {{ ds.size_page }}).
- **Breaking capacity.** The largest fault current the fuse can switch off without failing. Catalogues mark a high one H and a low one L. A fault can draw far more than the rating, and a low-breaking fuse can burst. Choose H. The series' figure is {{ ds.breaking }} ({{ ds.breaking_condition }}, page {{ ds.breaking_page }}).

### How fast it opens

These figures are the series', by its sheet, not a print on our fuses:

- at 210 % of its rating, a fuse opens in {{ ds.open_210 }} ({{ ds.open_210_condition }}, page {{ ds.open_210_page }});
- at 275 %, in {{ ds.open_275 }} ({{ ds.open_275_condition }}, page {{ ds.open_275_page }});
- at 400 %, in {{ ds.open_400 }} ({{ ds.open_400_condition }}, page {{ ds.open_400_page }});
- at 1000 %, in {{ ds.open_1000 }} ({{ ds.open_1000_condition }}, page {{ ds.open_1000_page }}).

The sheet's curves are {{ ds.curves }}: {{ ds.curves_condition }} (page {{ ds.curves_page }}).

{% set x = ex("ohm-loop") %}
The loop in {{ ref("dmm-functions/current", "Current") }}, a battery of {{ x.volts }} and a resistor of {{ x.ohms }}, draws {{ x.current }}.

### How it fails, and how the instrument shows it

- **It blows.** The element melts and the circuit is open. A continuity test shows {{ says("OL") }} and no beep.
- **A loose clip.** A loose clip makes a poor contact, and a poor contact heats up when the current is high. Press the fuse into its clips until both end caps snap in.

In a circuit that is running, a blown fuse shows as the whole voltage of the source across it, and a good fuse shows almost none ({{ ref("electricity/resistance", "The voltage across one part") }}). To check a fuse on the breadboard, with the supply on: lift both leads; put the black lead in **COM** and the red lead in **VΩHz**; select DC volts and check the three things; touch the black lead to one end of the fuse first, then the red lead to the other. We have not tried a blown fuse this way on an instrument, and we never measure our instrument's fuses this way with the case open.

We have not tried what the current function shows with a blown fuse in a jack. Do not rely on a reading in that case: test the fuse itself.

### Where it sits in the instrument

{% if board.inside is defined %}
Both fuses are in clips on the battery side of the board, beside the meter jacks. The fuse traced to the 10A jack lies along the bottom edge; the one traced to the mA jack stands along the right edge. As far as the photographs show, each lies in the current path of its jack. Which jack each serves was traced on photographs, not tested with a meter: see {{ ref("inside/traced", "What can be followed on the photographs") }}. To change one, see {{ ref("opening/fuse", "Replace a fuse") }}.
{% else %}
We do not know where the ZT-703S fuses are. Find them on your own instrument, as {{ ref("safety/current-jacks", "If a fuse has blown") }} says, and choose a replacement by the five ratings above.
{% endif %}

### Measure it

Test a fuse out of its circuit, with every supply off, as {{ ref("bench/safe", "Stay safe while you build") }} says. Use the continuity test of {{ ref("dmm-first/continuity", "Testing a fuse") }}, and touch the tips together before the fuse and again after: the meter must beep both times. An intact fuse beeps; a blown one does not. Test a known good fuse of the same kind first, so that you know the test works.

{% if board.inside is defined %}
We read the fuses of ours on ohms, {{ board.inside.fuses.resistance_read }}: {{ board.inside.fuses.a_jack.resistance_seen }} for the fuse of the 10A jack and {{ board.inside.fuses.ma_jack.resistance_seen }} for the fuse of the mA jack. These readings are not a specification.
{% endif %}

**Read more.** {{ book() }}.
