{#! sources: course/examples.yml (q-vih, q-pullup, ds-ne555, ds-lm358); this manual: the chapter Chips as parts !#}
{% set h = ex("q-vih") %}{% set u = ex("q-pullup") %}{% set n = ex("ds-ne555") %}{% set l = ex("ds-lm358") %}
The questions are in {{ ref("chips/try", "Things to try and to work out") }}.

### Work it out

1. **Lead 6.** The leads are counted anticlockwise from lead 1, down one side and back up the other, so the leads
   straight across from each other add up to one more than the number of leads.
2. **By its pin table:** {{ n.pins }} (page {{ n.pins_page }} of its sheet).
3. **Yes.** The recommended range is where the maker promises the figures of the sheet; the absolute maximum is a
   limit never to reach, where the part may be damaged, and no figure is promised near it.
4. **From {{ h.level }}.** The sheet ensures a high from {{ h.share }} of the supply upwards.
5. **From {{ u.i_low }} to {{ u.i_high }},** the supply divided by the highest and the lowest pull-up the sheet allows.
   The sheet gives no typical value, so no single current can be named.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

6. Lead 1 is beside the notch or the dot. Lead 8 is straight across from it, at the same end of the case.
