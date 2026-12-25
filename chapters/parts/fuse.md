{#! sources: datasheet:reomax_bfc (Reomax Electronics, BFC series 5 x 20 mm fast-acting ceramic tube fuse, specification, version 2013001: the table of ratings on pages 3 and 4, the marks and the size on page 5, the materials on page 6, the electrical tests on pages 7 and 8; every figure is the series', by its sheet, not a print on our fuses); board:inside.fuses (the printed marking of each fuse, its trade mark, its series and its maker, the body, the place, the size, the resistance read once each and the method; one ZT-706S, board V2.7); opening/fuse-choice (the series, and what to buy); opening/fuse and opening/fuse-choice (our notes of the take-apart, 2026-12-09); dmm-first/continuity ("Testing a fuse", "What the beep means"); inside/traced; IEC 60127 (the letters F, T, H and L for speed and breaking capacity; the standard text was not read by us); physics: heat in a conductor, P = I²R !#}
{% set ds = ex("ds-reomax-bfc") %}
### What it does

A fuse is a thin conductor made to melt and open a circuit when more current flows through it than its rating, for long enough. It is the weakest part of the circuit on purpose: it gives way before the wire, the part or the instrument does.

A wire heats as the square of the current through it and its resistance (physics: $P = I^2R$). When something is shorted, the current can rise far above what the wiring carries. The fuse melts first and leaves the circuit open. A blown fuse means something drew too much, so find the cause before you fit another one.

### What it looks like

A fuse is a small cylinder with a metal cap at each end. A common size is 5 mm across and 20 mm long, written 5 × 20 mm. The body is glass or ceramic. The maker's sheet for the BFC series gives its body as {{ ds.body }} ({{ ds.body_condition }}, page {{ ds.body_page }}). Its marking scheme has {{ ds.mark_speed }} for the speed, {{ ds.mark_current }} for the rated current and {{ ds.mark_voltage }} for the rated voltage ({{ ds.mark_speed_condition }}, page {{ ds.mark_speed_page }}).

{% if board.inside is defined %}
{% set f = board.inside.fuses %}
On our instrument there are two fuses, both with a white ceramic body. The one traced to the 10A jack is printed {{ f.a_jack.marking }}, and the one traced to the mA jack is printed {{ f.ma_jack.marking }}. Their caps name their series. The cap of the 10A fuse shows {{ f.series }}, the name of the series, with {{ f.a_jack.trade_mark }} before it and the approval mark after it. On the mA fuse our photographs show the end of the same name, {{ f.ma_jack.maker_marking_part }}, and the same approval mark; the rest of that cap is under its clip, so we take that fuse to be of the same series. The maker, {{ f.maker }}, calls {{ f.series }} {{ f.series_is }} ({{ f.series_is_from }}). We identified the 10A fuse from {{ f.identified_from }}. Ours measure {{ f.size_mm }}, read with a rule.

{{ photo("inside-fuse-places", "The two fuses of one ZT-706S, board " ~ board.inside.board.revision ~ ", in their clips on the battery side of the board, with the jacks along the bottom. Each fuse is named by what is printed on it.") }}
{% else %}
We have not examined the fuses of the ZT-703S, and no source gives their ratings. To find out on your own instrument, read the printed markings on the fuse, as {{ ref("safety/current-jacks", "If a fuse has blown") }} says. Until you have a fuse you can match, choose a replacement by the five ratings below.
{% endif %}

### Its symbol

{{ figure("fuse-pair", "A cylindrical fuse, drawn, beside its symbol. The current and the voltage are printed on its body.") }}

In a circuit drawing a fuse is a narrow rectangle with the line running through it, and one lead from each end to the circuit.

### How it is specified, and what may replace it

A fuse has five ratings: current, voltage, speed, size and breaking capacity. The replacement must match the old fuse in all five. The steps are in {% if board.inside is defined %}{{ ref("opening/fuse-choice", "Choose a fuse") }}{% else %}{{ ref("safety/current-jacks", "If a fuse has blown") }}{% endif %}; here is what each rating means.

- **Current.** The largest current the fuse carries for a long time without opening. The replacement is the same value, or the next lower one, never higher. A higher rating lets more current pass before the fuse opens, so the wire or the instrument can heat first. {% if board.inside is defined %}The sheet's table has no row for 600 mA, so no figure in this section is for a 600 mA fuse.{% endif +%}
- **Voltage.** The highest voltage at which the fuse can open the circuit without an arc carrying on across it. The replacement is the same or higher. The series is rated {{ ds.voltage }} ({{ ds.voltage_condition }}, page {{ ds.voltage_page }}).
- **Speed.** A quick-acting fuse, marked F, opens soon after its current is passed. A time-delay fuse, marked T, tolerates a short surge. {% if board.inside is defined %}Our caps name their series, {{ board.inside.fuses.series }}, and the title of the maker's sheet calls that series {{ ds.speed }} (page {{ ds.speed_page }}). So choose quick acting, as {{ ref("opening/fuse-choice", "Choose a fuse") }} says.{% else %}Read the letter on your own fuse, and choose the same speed.{% endif +%}
- **Size.** The same 5 × 20 mm, so that it fits its clips.
- **Breaking capacity.** The largest fault current the fuse can switch off without failing. Catalogues mark a high one H and a low one L. A fault can draw far more than the rating, and a fuse with a low breaking capacity can burst. Choose H. The series' figure is {{ ds.breaking }} ({{ ds.breaking_condition }}, page {{ ds.breaking_page }}).{% if board.inside is defined and board.inside.fuses.breaking_capacity_printed is sameas false %} No letter for it is printed on our caps; the figure is the series', from its sheet, not a print on ours.{% endif +%}

How fast a fuse opens, at each multiple of its rating, is in {{ ref("parts/fuse-speed", "How fast a fuse opens") }}.

### How it fails, and how the instrument shows it

- **It blows.** The element melts and the circuit is open. A continuity test shows {{ says("OL") }} and no beep.
- **A loose clip.** A loose clip makes a poor contact, and a poor contact heats up when the current is high. Press the fuse into its clips until both end caps snap in.

In a circuit that is running, a blown fuse shows as the whole voltage of the source across it, and a good fuse shows almost none ({{ ref("electricity/resistance", "The voltage across one part") }}). To check a fuse in a running circuit, measure across it with DC volts, as {{ ref("dmm-functions/dc-voltage", "DC voltage") }} shows. We have not tried a blown fuse this way on an instrument, and we never measure our instrument's fuses with the case open.

We have not tried what the current function shows with a blown fuse in a jack. Do not rely on a reading in that case: test the fuse itself.

### Where it sits in the instrument

{% if board.inside is defined %}
Both fuses are in clips on the battery side of the board. {% if board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true %}The 10A jack's fuse lies along the bottom edge, and the mA jack's stands along the right edge. Which jack each fuse serves we read on the board ({{ board.inside.measured.current_paths_how }}): each jack's tab is joined to a clip of its fuse. The readings are in {{ ref("faults/board-path", "The current path at the jack end") }}.{% else %}The fuse traced to the 10A jack lies along the bottom edge, and the one traced to the mA jack along the right edge; which jack each serves was traced on the photographs ({{ ref("inside/traced", "What can be followed on the photographs") }}).{% endif %} To change one, see {{ ref("opening/fuse", "Replace a fuse") }}.
{% else %}
We do not know where the ZT-703S fuses are. Find them on your own instrument, as {{ ref("safety/current-jacks", "If a fuse has blown") }} says, and choose a replacement by the five ratings above.
{% endif %}

### Measure it

Test a fuse out of its circuit, with every supply off, as {{ ref("bench/safe", "Stay safe while you build") }} says. Use the continuity test of {{ ref("dmm-first/continuity-tests", "Testing a fuse") }}, and touch the tips together before the fuse and again after: the meter must beep both times. Test a known good fuse of the same kind first, so that you know the test works.

{% if board.inside is defined %}
We read the fuses of ours once each, on ohms, with a second meter: {{ board.inside.fuses.a_jack.resistance_seen }} for the fuse of the 10A jack and {{ board.inside.fuses.ma_jack.resistance_seen }} for the fuse of the mA jack. Later the same day we noted a pair of leads at {{ board.inside.measured.leads_shorted_ohms }} touched together, and not whether it was the same meter and leads. These readings are not a specification.
{% endif %}

**Read more.** {{ book() }}.
