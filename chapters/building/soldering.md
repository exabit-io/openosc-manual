{#! sources: datasheet:Kester, Leaded Solid Solder Wire for High Reliability Soldering, technical data sheet, issue 18 May 2021 (the melting points, page 2), read through course/datasheets.yml (kester_sn63pb37, as ds-sn63pb37); datasheet:Kester, SAC305 Technical Data Sheet, issue 23 June 2023 (the melting point, page 2), read through course/datasheets.yml (kester_sac305, as ds-sac305); datasheet:Texas Instruments, NE555 and family, SLFS022K, revised March 2026 (the absolute maximum ratings, page 4: the lead temperature of the JG package only), read through course/datasheets.yml (ds-ne555: lead_temp_jg); board:inside (the instrument's board, which we have not soldered by these steps); mods/wireless-fit (the first team's hand steps of a joint on our instrument, referred to and not repeated); dmm-first/continuity; dmm-tools/relative (the REL step, as practice/divider's step 4 uses it); dmm-functions/resistance; bench/kit (the shopping list, with the soldering tools as an optional entry); book citations are printed by book() from the manual's data !#}
{% set tin = ex("ds-sn63pb37") %}
{% set lead = ex("ds-sac305") %}
{% set ne = ex("ds-ne555") %}
Solder is a metal that melts below the parts it joins. It wets both surfaces when flux and heat let it flow onto them, and a
joint that has wetted both conducts and holds. Heat held too long on a part can harm it. **Nobody on the team has made these
joints.** What follows is what the sheets give, the steps a reader would follow to make a practice joint, and what the meter
should show.

### The melting points

The tin-lead solder Sn63Pb37 melts at {{ tin.melting }}; the figure is from {{ tin.melting_condition }}, page {{ tin.melting_page }}.
The lead-free alloy SAC305 melts at {{ lead.melting }}; the figure is from {{ lead.melting_condition }}, page {{ lead.melting_page }}.

{{ figure("solder-joint", "A joint in section, as it should look once the solder has wetted both the lead and the pad: the hollow sides show that it has. Drawn, not seen; the melting points are the makers' own figures.") }}

### A part's limit

The NE555 sheet gives one lead temperature, {{ ne.lead_temp_jg }}; the figure is from {{ ne.lead_temp_jg_condition }}, page
{{ ne.lead_temp_jg_page }}. The kit's part is not stated as a JG package, so we give no hand-soldering limit for it, and no time
limit for a joint on it.

### Hazards

The tip is hotter than the solder's melting point ({{ tin.melting }} for Sn63Pb37), and it burns, so put the iron back in its stand after
each joint. Sn63Pb37 has lead in it (the Pb of its name), so wash your hands after soldering, and do not eat while you work.
Flux gives off fumes when it is heated, so keep the air moving.

### Measure it

You need an iron with a set temperature, solder, flux, a board to practise on, and braid or a pump. The shopping list gives these
as an optional entry, needed for no earlier chapter ({{ ref("bench/kit", "What to buy") }}); the kit has none of them.

1. Clean the pad and the lead with a dry cloth or an alcohol wipe. Dirt and oxide stop the solder from wetting the surfaces, and
   an unwetted joint looks dull and balled.
2. Put a little solder on the iron's tip. A tinned tip carries heat into the joint better than a bare one.
3. Hold the tip against the pad and the lead together, until the solder flows onto both of them.
4. Feed the solder into the joint, not onto the iron. Use enough solder to wet the pad and the lead, and no more.
5. Take the solder away, then the iron, and keep the joint still until it is solid. A joint moved while it cools goes grainy.

**Check.** Let the joint cool, then check it with the meter. It should beep on continuity across the joint, as
{{ ref("dmm-first/continuity", "Testing a fuse") }} shows, and read a resistance near zero on the lowest ohm range, as
{{ ref("dmm-functions/resistance", "Resistance") }} shows. Two leads touching give the leads' own resistance: press
{{ key("REL") }} with them touching, as {{ ref("dmm-tools/relative", "Relative measurement") }} explains, and the joint should then
read near zero. A joint that does not beep, or does not read near zero, is remade.

### In the instrument

{% if board.id == "zt706s" %}We have not soldered the instrument's board by these steps. The hand steps of a joint on the instrument are
in {{ ref("mods/wireless-fit", "Solder the module in, and check it") }}, and we do not repeat them here.{% else %}We have not soldered
the ZT-703S board, so we give no hand steps for it.{% endif +%}

**Read more.** {{ book() }}.
