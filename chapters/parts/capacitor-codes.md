{#! sources: standard: IEC 60062:2016, Marking codes for resistors and capacitors, cited and not read by us; datasheet:Murata Manufacturing, "Reference Specification, Leaded MLCC for Consumer Electronics & Industrial Equipment, RDE Series", dated 20 March 2025, pages 3 and 4 (the part number and the marking, the tolerance code); datasheet:Murata Manufacturing, "Part Numbering", multilayer ceramic capacitor GRM188B11H102KA01D, presentation with no document number or date printed, page 4 (the three-character code, R as the point, the tolerance letters, J as ±5 %, K as ±10 %, M as ±20 %); datasheet:Nichicon, "Application Guidelines for Aluminum Electrolytic Capacitors", no number or date printed on the pages read, pages 1 and 3 (polarity and reverse voltage); circuits/parts.yml (the kit's ceramic and electrolytic capacitors and their pack notes); examples code-103, code-104, tol-103 and tol-104 (course/examples.yml); board:inside through onboard("226"); dmm-functions/capacitance !#}
{% set c3 = ex("code-103") %}
{% set c4 = ex("code-104") %}
{% set u = ex("tol-104") %}
{% set v = ex("tol-103") %}
A capacitor's value is printed on it in one of three ways: as a code of three digits, as a number with its unit, or as a value on the body with a stripe for the polarity. This section reads the first kind, the ceramic capacitor, and the third kind, the electrolytic capacitor.

### Three digits on a ceramic capacitor

A ceramic capacitor of 100 pF or more is printed with three digits, and they give its capacitance in picofarads. The first two digits are significant, and the third gives the number of zeros that follow them. The code {{ c3.code }} reads as the digits {{ c3.digits }} and {{ c3.zeros }} zeros, so its value is {{ c3.value }}. The code {{ c4.code }} reads as the digits {{ c4.digits }} and {{ c4.zeros }} zeros, so its value is {{ c4.value }}. The kit's pack note names the two ceramics it must contain: one marked 103 and one marked 104.

Smaller values are printed differently. The maker prints the number itself, and the letter R takes the place of the decimal point in the smallest of them, so that the value has its point where the R stands.

A tolerance letter follows the value. J means ±5 %, K means ±10 % and M means ±20 % (Murata's part-numbering guide for multilayer ceramic capacitors, page 4). A ceramic capacitor with no letter printed gives no tolerance on its marking, and the maker's sheet for that part gives it.

{{ figure("ceramic-code", "A ceramic capacitor printed 104, with the value its code gives. Drawn, not measured.") }}

A ceramic capacitor can be a fifth away from its marking. The kit's {{ u.value }} ceramic is therefore within {{ u.tolerance }}, and its band runs from {{ u.low }} to {{ u.high }}, as {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }} explains. A reading is checked against that band widened by the meter's own figure for its range, as in {{ ref("reference/specifications", "Reading an accuracy figure") }}.

### Voltage and the rest

Some ceramic capacitors also print a voltage code, a letter or two that the maker's table turns into a rated voltage. The kit's ceramics do not need one for the practice circuits, and a capacitor without a voltage code is not rated by its marking at all. Its rating must be read from the maker's sheet, as {{ ref("parts/capacitor", "The capacitor") }} explains.

### Electrolytic capacitors

An electrolytic capacitor prints its value in microfarads, often with its voltage beside it, and it has a plus side and a minus side. An aluminium electrolytic capacitor is polarised: no reverse voltage may be applied to it, and it must be connected the way round its marking shows. The minus side is usually the one a stripe marks on the can, and where the two leads are of unequal length the longer one is the plus. The stripe is the mark to trust first; the lead length depends on how the part was cut.

{{ figure("electrolytic-marks", "An electrolytic capacitor with its stripe on the minus side, its longer leg on the plus side, and its value and voltage printed on the body. Drawn, not measured.") }}

The kit's electrolytics have the values their pack note names, and each is rated at 16 V or more.

{% if board.inside is defined %}
### In the instrument

{% set o = onboard("226") %}
Our board has a part printed {{ o.marking }}, {{ o.where }}. What that part is has not been established. A three-digit code can be a capacitance code or the value of a coil, so the same three digits on two parts do not say that they are the same kind of part. Our photographs show many small parts, some printed with a value code and some blank, and we do not name any of them as capacitors from their print alone.
{% endif %}

### Measure it

You need the kit's ceramics, printed {{ c3.code }} and {{ c4.code }}, and the meter.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select capacitance as in {{ ref("dmm-functions/capacitance", "Capacitance") }}, and check the three things: the capacitor symbol at the top left, the unit beside the number, which is a farad unit (pF, nF or µF), and the hint, which reads {{ says("COM+V") }}.
2. Touch the black lead to one leg of the 104, then the red lead to the other. The way round does not matter for a ceramic. Wait until the reading settles, and read the number. Lift both leads.
3. Repeat step 2 for the 103, black lead first and then the red. Lift both leads after the reading.
4. Check the readings against the bands. The 104 must read inside the band from {{ u.low }} to {{ u.high }}, widened by the meter's own figure for its range, as in {{ ref("reference/specifications", "Reading an accuracy figure") }}. The 103 must read inside the band from {{ v.low }} to {{ v.high }}, widened in the same way, which is the same tolerance of a fifth for a ceramic capacitor of its kind. Each band is the check: a part whose marked value lies within its tolerance, measured with a meter whose error you know, as {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }} explains.

A capacitor taken out of a circuit must be discharged before you measure it, as {{ ref("bench/safe", "Stay safe while you build") }} says. The kit's new ceramics hold no charge, so these steps do not need it.

**Read more.** {{ book() }}.
