{#! sources: standard: IEC 60062:2016, Marking codes for resistors and capacitors (the colour code and the printed codes), cited by the Panasonic pages below and not read by us; standard: IEC 60063, Preferred number series for resistors and capacitors, cited by the Panasonic pages below and not read by us; datasheet:Panasonic, "Resistor Color Codes: Thorough Explanations of How to Interpret, Calculate, and Remember Them!", technical page b27, 24 October 2025, section 2 (the colour table) and section 3 (the orientation), read by us; datasheet:Panasonic, "Complete Guide to Interpreting Chip Resistor Resistance Values!", technical page b28, 25 November 2025, sections 2, 3, 4 and 5 (the printed codes, the zero and R, the series), read by us; circuits/parts.yml (the kit's resistors and the pack note); examples bands-1k, bands-10k, bands-100k, code-472 and code-4702 (course/examples.yml), tol-10k; board:inside through onboard("networks"); photograph part-networks !#}
{% set b1 = ex("bands-1k") %}
{% set b10 = ex("bands-10k") %}
{% set b100 = ex("bands-100k") %}
{% set c3 = ex("code-472") %}
{% set c4 = ex("code-4702") %}
{% set t = ex("tol-10k") %}
A resistor's value is printed on it in one of two ways. A leaded resistor carries coloured bands, and a chip resistor carries digits. Both say the same things: the digits of the value, how many zeros follow them, and how exact the value is.

### The colour code

Each band is a colour, and each colour stands for one entry of this table. The colour code of IEC 60062 is set out in the table below.

| Colour | Digit | Multiplier | Tolerance |
| --- | --- | --- | --- |
| Black | 0 | $10^0$ | |
| Brown | 1 | $10^1$ | ±1 % |
| Red | 2 | $10^2$ | ±2 % |
| Orange | 3 | $10^3$ | |
| Yellow | 4 | $10^4$ | |
| Green | 5 | $10^5$ | ±0.5 % |
| Blue | 6 | $10^6$ | ±0.25 % |
| Violet | 7 | $10^7$ | ±0.1 % |
| Grey | 8 | $10^8$ | ±0.05 % |
| White | 9 | $10^9$ | |
| Gold | | $10^{-1}$ | ±5 % |
| Silver | | $10^{-2}$ | ±10 % |

The rules that the table does not show are these. No tolerance band means ±20 %. A four-band resistor has two digits, a multiplier and a tolerance; a five-band resistor, such as the kit's 1 % resistors, has three digits, a multiplier and a tolerance, so the kit's tolerance band is brown. A gold or silver band at the end is the tolerance; in the multiplier place it is a tenth or a hundredth. Read from the end where the bands stand close together: the tolerance band stands apart from the others, or is wider. When in doubt, measure the resistor and see which reading fits the bands.

The three figures show the bands of three kit resistors. The first three bands are the digits: for the {{ b1.ohms }} resistor they are {{ b1.first }}, {{ b1.second }} and {{ b1.third }}, and for the {{ b100.ohms }} resistor they are {{ b100.first }}, {{ b100.second }} and {{ b100.third }}. Only the multiplier band changes, as the value does. The bands of the {{ b1.ohms }} resistor are {{ b1.bands }}, those of the {{ b10.ohms }} resistor are {{ b10.bands }}, and those of the {{ b100.ohms }} resistor are {{ b100.bands }}. The tolerance band is {{ b1.tolerance_band }} in each, the kit's 1 %.

{{ figure("bands-1k", "The five bands of a " ~ b1.ohms ~ " resistor of the kit at 1 %, worked out from its value. Drawn from the value, not measured.") }}

{{ figure("bands-10k", "The five bands of a " ~ b10.ohms ~ " resistor of the kit at 1 %, worked out from its value. Drawn from the value, not measured.") }}

{{ figure("bands-100k", "The five bands of a " ~ b100.ohms ~ " resistor of the kit at 1 %, worked out from its value. Drawn from the value, not measured.") }}

### Printed codes on chip parts

A chip resistor is too small for bands, so its value is printed as digits.

- **Three digits.** The first two digits are significant, and the third gives the number of zeros, in ohms. The code {{ c3.code }} reads as the digits {{ c3.digits }} and {{ c3.zeros }} zeros, so its value is {{ c3.value }}.
- **Four digits.** The first three are significant, and the fourth gives the number of zeros. The code {{ c4.code }} reads as {{ c4.digits }} and {{ c4.zeros }} zeros, so its value is {{ c4.value }}.
- **The letter R** takes the place of the decimal point. A code with an R in it has its value in ohms with the point where the R stands.
- **Zero.** A code of 0, or 000, is a plain link: a piece of metal with no resistance worth measuring.

{{ figure("chip-codes", "Chip resistors printed with a three-digit code, a code with R, and a zero-ohm link, each beside its value. Drawn, not measured.") }}

The EIA-96 code is a different system: a three-character marking of two digits and a letter, used on some fine-tolerance chip resistors. Its table has 96 codes, one for each value of the E96 series. IEC 60062 tabulates it, and so do the makers' catalogues. The table is where it is read.

### The values themselves

Resistors are made in standard series, named E12, E24 and E96 in IEC 60063. The E12 series has these twelve values in each decade: 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68 and 82, and the same values repeat in every decade multiplied by ten or a tenth. E24 has twice as many, with twelve more values between these, and E96 has ninety-six. The values used in our kit belong to E12. A coded value that is not in the series you expect means that you are reading a different part.

{% if board.inside is defined %}
### In the instrument

{% set p = onboard("networks") %}
On our board the networks are read by the rule above, as the board file has it: {{ p.what }}. Its photograph and the other parts of the board are in {{ ref("parts/resistor", "Where it sits in the instrument") }}.
{% endif %}

### Measure it

You need one resistor from the kit that has bands, and the meter.

1. Read from the end where the bands stand close together: the tolerance band stands apart from the others, or is wider. Write down the colour of each band, the digits, the multiplier and the tolerance, and work out the value.
2. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select resistance, and check the three things: the resistor symbol at the top left, the unit beside the number, and the hint, which reads {{ says("COM+V") }}, as in {{ ref("dmm-functions/resistance", "Resistance") }}.
3. Touch the black lead to one end of the resistor and the red lead to the other. Read the number. Lift both leads.
4. Check the value you read against the one from the bands. They must agree inside the band of the tolerance, widened by the meter's own figure for its range, as in {{ ref("reference/specifications", "Reading an accuracy figure") }}. Use the {{ t.value }} resistor for this check, whose band runs from {{ t.low }} to {{ t.high }}, as {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }} shows. If the reading lies outside that band, read the bands again before you suspect the part.

**Read more.** {{ book() }}.
