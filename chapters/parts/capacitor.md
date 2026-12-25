{#! sources: physics: a capacitor holds charge Q = C × V, the voltage across it follows the charge and cannot jump, and a capacitor emptied through a resistor R falls in a time set by R × C; this manual: dmm-functions/capacitance, practice/building ("Stay safe while you build"), practice/slow-rc, practice/pwm, scope-first/probe, safety/mains; board:inside.parts (no capacitor identified by its marking; the part printed 226 is not established), board:probe (compensation_range, input_capacitance: the probe leaflet), board:box (capacitance); circuits/parts.yml (the kit's capacitors: kinds, polarity); course/examples.yml (drain-100u, tol-104, tol-1u); figure capacitor-pair !#}
{% set drain = ex("drain-100u") %}
{% set t104 = ex("tol-104") %}
{% set t1u = ex("tol-1u") %}
### What it does

A **capacitor** stores electric charge between two plates and gives it back. The charge it holds for each volt across it is
its **capacitance**, in farads (F). A farad is huge, so the parts are marked in
microfarads (µF), nanofarads (nF) and picofarads (pF) ({{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}).

The voltage across a capacitor follows the charge and cannot jump. Three things follow, each shown elsewhere in this
manual. A steady voltage does not pass: the capacitor charges to it, and then no current flows
({{ ref("practice/rc-highpass", "A high-pass filter") }} shows a steady level disappear). A change does pass, because charge
flows in or out while the voltage moves ({{ ref("parts/capacitor-time", "A capacitor and time") }},
{{ ref("practice/rc-step", "A capacitor charging through a resistor") }}). And a capacitor evens out a wobble: it takes
charge at the peaks and gives it back in the dips, so the small wobble left after a rectifier, the **ripple**, shrinks
({{ ref("practice/rectifier", "A rectifier and its smoothing capacitor") }}).

### What it looks like

{{ figure("capacitor-pair", "A ceramic and an electrolytic capacitor, each drawn beside its symbol.") }}

A **ceramic** capacitor is a small disc or block with two legs and a printed code, and it has no polarity
({{ ref("parts/capacitor-codes", "Reading a capacitor's value") }}). An **electrolytic** one is a small can with a stripe
down the minus side, a longer plus leg, and its value and voltage printed. **Film** capacitors are boxes. All three are
two plates with an insulator between them, the **dielectric**; the kind is the dielectric.

### Its symbol

Two short parallel plates. A polarised capacitor has a + beside one plate. The meter's capacitance function draws the
same plates at the top left of its screen. Drawings are read in
{{ ref("electricity/drawings", "How a circuit drawing is read") }}.

### How it is specified, and what may replace it

A capacitor is specified by its capacitance, its voltage rating, its tolerance and its kind. A replacement needs:

- **The same capacitance**, within what the circuit tolerates.
- **The same or a higher voltage rating.** A higher one only adds margin; a lower one can be exceeded, and the part fails.
- **The same or a tighter tolerance.**
- **The same kind**, where the circuit relies on it: an electrolytic for a large capacitance, a ceramic for a fast one.
  An electrolytic goes in the right way round.
- **The same size and leg spacing**, or it will not fit.

### How it fails, and how the instrument shows it

- **Short:** the plates touch. On resistance it stays low instead of climbing.
- **Open:** a leg has parted. On capacitance it reads almost nothing.
- **Lost value:** it reads below its marking by more than its tolerance. Old electrolytics do this.
- **A bulging, leaking or hot electrolytic:** supplies off first, empty it, then replace it
  ({{ ref("bench/safe", "Stay safe while you build") }}).

We have not tried these readings on a ZT-706S. The capacitance function, the checks and the units are in
{{ ref("dmm-functions/capacitance", "Capacitance") }}.

### A charged capacitor and the meter

With the power off, a capacitor can stay charged, and then it acts like a battery. On resistance the meter's own small current
charges it, so the reading climbs from low towards {{ says("OL") }} instead of settling. A voltage it already holds adds
to what the meter reads, and the manufacturer forbids applying voltage in that function. So a board that has been on is
checked with DC volts before ohms, and a large capacitor can take a long time to empty through the circuit.

### Emptying a capacitor

Through a resistor, never with metal across its legs. A wire or a screwdriver dumps the charge in one spark that pits the
legs and can damage the part; a resistor lets it out gently, in a time set by resistance times capacitance
({{ ref("parts/capacitor-time", "A capacitor and time") }}). {{ drain.farads }} through {{ drain.ohms }} has a time
constant of {{ drain.tau }}, and five of them take {{ drain.five_tau }}. Then read DC volts across it: close to 0 V.
{{ ref("bench/safe", "Stay safe while you build") }} has the steps for a circuit; this is why they are there. Nothing
here involves mains ({{ ref("safety/mains", "Mains electricity") }}).

### Where it sits in the instrument

{% if board.inside is defined %}We cannot name a capacitor on our board by its marking. It carries many small parts, some printed
with a value code and some blank, and one printed {{ onboard("226").marking }} that we have not established
({{ ref("inside/parts", "What is on the board") }}). {% endif %}{% if board.probe is defined %}The probe has one you can touch: the trimmer in its
plug, which the leaflet gives a compensation range of {{ board.probe.compensation_range }}
({{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}). {% endif %}The meter measures capacitance itself.

### Measure it

You need the test leads, the kit's ceramic capacitor of {{ t104.value }} (marked 104), its electrolytics of
{{ t1u.value }} and {{ drain.farads }}, and a {{ drain.ohms }} resistor.

1. Check each capacitor is empty: both leads lifted, DC volts selected as in
   {{ ref("dmm-first/battery#check", "Measure a battery") }}, black lead on its minus leg first (either leg of a ceramic),
   then red. Close to 0 V. Lift both leads.
2. Select capacitance as in {{ ref("dmm-functions/capacitance", "Capacitance") }}: the two plates at the top left, a farad
   unit, the hint {{ says("COM+V") }}. Read the ceramic, then the {{ t1u.value }} electrolytic with the black lead on its minus leg. Lift both leads.
3. Select resistance (the zigzag, an Ω unit, {{ says("COM+V") }}). Put the black lead on the minus leg of the {{ drain.farads }} one, then
   the red lead on the plus leg, and watch the reading climb towards {{ says("OL") }}. Lift both leads.
4. With both leads lifted, select DC volts and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. With the
   capacitor in the breadboard, push the black tip into the row of its minus leg first, then the red tip into the row of its
   plus leg. It may now read a small voltage: the capacitor holds what the ohms function put on it. Bridge its two rows with
   the resistor for {{ drain.five_tau }}, and read again. Lift both leads.

**Check.** The ceramic reads between {{ t104.low }} and {{ t104.high }}, within {{ t104.tolerance }} of its
{{ t104.value }}, and the {{ t1u.value }} electrolytic between {{ t1u.low }} and {{ t1u.high }}. The emptied capacitor reads close to 0 V.

**Read more.** {{ book() }}.
