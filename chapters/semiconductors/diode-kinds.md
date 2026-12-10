{#! sources: datasheet:Vishay Semiconductors, Small Signal Fast Switching Diodes, 1N4148, document 81857, Rev. 1.6, 07-Nov-2024, p1 (applications: extreme fast switches), p2 (forward voltage); datasheet:onsemi, Axial-Lead Glass Passivated Standard Recovery Rectifiers, 1N4001 to 1N4007, 1N4001/D, Rev. 18, June 2024, p1 (general-purpose low-power rectifiers, case 59-10, cathode band), p2 (maximum ratings, forward voltage); datasheet:onsemi, Axial Lead Rectifiers, Schottky Barrier Rectifiers, 1N5817, 1N5818, 1N5819, 1N5817/D, Rev. 11, August 2021, p1 (applications, cathode band), p2 (maximum ratings, forward voltage); datasheet:onsemi, Zener Diodes 1N4728A to 1N4758A, 1N4736AT/D, Rev. 10, August 2021, p1 (power, case), p2 (electrical characteristics, 1N4733A row); circuits/parts.yml (d-signal, d-schottky: typical forward voltages); course/examples.yml (diode-1n4148, diode-1n5817, ds-1n4148, ds-1n4001, ds-1n5817, ds-1n4733a); physics: a Zener diode holds a steady voltage in reverse breakdown; this manual: semiconductors/diode !#}
{% set d = ex("ds-1n4148") %}
{% set r = ex("ds-1n4001") %}
{% set s = ex("ds-1n5817") %}
{% set z = ex("ds-1n4733a") %}
{% set k4 = ex("diode-1n4148") %}
{% set k5 = ex("diode-1n5817") %}
Diodes come in kinds, and each kind is chosen for a different figure: the forward voltage for a signal diode, the reverse voltage and current for a rectifier, and the Schottky's low forward voltage. A Zener is chosen for its voltage in reverse.

{{ figure("diode-kinds", "The symbols of a signal or rectifier diode, a Schottky diode, a Zener diode, an LED and a photodiode, each named.") }}

### The kinds, and the figure that decides each

| Kind | Part | Typical forward voltage, in the kit's parts list | The figure that decides it | What it is for |
| --- | --- | --- | --- | --- |
| Signal | 1N4148, in the kit | {{ k4.forward }} | Forward voltage {{ d.vf }}, {{ d.vf_condition }} (p. {{ d.vf_page }}) | {{ d.use | capitalize }} (p. {{ d.use_page }}) |
| Schottky | 1N5817, in the kit (1N5818 and 1N5819 will do) | {{ k5.forward }} | Forward voltage {{ s.vf_01 }}, {{ s.vf_01_condition }}; {{ s.vf_1 }}, {{ s.vf_1_condition }}; {{ s.vf_3 }}, {{ s.vf_3_condition }} (p. {{ s.vf_01_page }}) | {{ s.use | capitalize }} (p. {{ s.use_page }}) |
| Rectifier | 1N4001 to 1N4007, not in the kit | — | Reverse voltage {{ r.vrrm }}, {{ r.vrrm_condition }}, and current {{ r.io }}, {{ r.io_condition }} (p. {{ r.vrrm_page }}) | {{ r.use | capitalize }} (p. {{ r.use_page }}) |
| Zener | 1N4733A, not in the kit | — | Zener voltage {{ z.vz }}, {{ z.vz_condition }} (p. {{ z.vz_page }}) | A steady voltage in reverse breakdown |

The page numbers are in the makers' sheets: {{ d.document }}; {{ r.document }}; {{ s.document }}; and, for the Zener, {{ z.document }}.

The kit's 1N4148 is a signal diode, and the 1N5817 is a Schottky; both are in the kit's diode pack. The Schottky's forward voltage is {{ s.vf_1 }}, {{ s.vf_1_condition }}, and the rectifier's is {{ r.vf }}, {{ r.vf_condition }} (p. {{ r.vf_page }}). The LED is in {{ ref("semiconductors/led", "The light-emitting diode") }}, and the photodiode is in {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}.

A suppressor diode is built to clamp a short, large voltage spike on a line; the kit does not have one, and no figure for one is given here.

### Measure it

You need the test leads, the kit's 1N4148 and 1N5817, and the diode test, as in {{ ref("dmm-functions/continuity-diode", "The diode test") }}.

1. Lift both leads. Put the black lead in **COM** and the red lead in **VΩHz**, select the diode test, and check the three things: the symbol, the unit {{ says("V") }}, and the hint {{ says("COM+V") }}.
2. Touch the black lead to the cathode of the 1N4148 first, the end with the band, and then the red lead to its anode. Write the reading down. Lift both leads.
3. Turn the 1N4148 round, and read it again the other way. Write that reading down. Lift both leads.
4. Repeat steps 2 and 3 with the 1N5817.

**Check.** The 1N5817 reads lower than the 1N4148 in the forward direction, as the kit's typical figures say: {{ k5.forward }} for the 1N5817 and {{ k4.forward }} for the 1N4148. The makers' figures in the table are maximums at different currents, so they are not compared here. Each diode reads {{ says("OL") }} the other way round, which is the pattern of a working diode.

### In the instrument

{% if board.inside is defined %}
One part on our board, printed {{ onboard("ss34").marking }}, read as a diode once, as {{ ref("semiconductors/diode", "Where it sits in the instrument") }} says. We do not know more of it than its print.
{% else %}
We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
