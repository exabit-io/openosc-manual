{#! sources: datasheet:Kester, Leaded Solid Solder Wire for High Reliability Soldering, technical data sheet, issue 18 May 2021 (the melting points, page 2), read through course/datasheets.yml (kester_sn63pb37, as ds-sn63pb37); datasheet:Kester, SAC305 Technical Data Sheet, issue 23 June 2023 (the melting point, page 2), read through course/datasheets.yml (kester_sac305, as ds-sac305); datasheet:Texas Instruments, NE555 and family, SLFS022K, revised March 2026 (the absolute maximum ratings, page 4: the lead temperature of the JG package only), read through course/datasheets.yml (ds-ne555: lead_temp_jg); board:inside (the instrument's board, which we have not soldered by these steps); mods/wireless-fit (the first team's hand steps of a joint on our instrument, referred to and not repeated); dmm-first/continuity; dmm-functions/resistance; bench/kit (the shopping list, with the soldering tools as an optional entry); book citations are printed by book() from the manual's data !#}
{% set tin = ex("ds-sn63pb37") %}
{% set lead = ex("ds-sac305") %}
{% set ne = ex("ds-ne555") %}
Solder is a metal that melts below the parts it joins. It wets both surfaces when flux and heat let it flow onto them, and a
joint that has wetted both conducts and holds. Heat held too long on a part can harm it. **Nobody on the team has made these
joints.** What follows is what the sheets give, the steps a reader would follow to make a practice joint, and what the meter
should show.

### The melting points

The tin-lead solder Sn63Pb37 melts at {{ tin.melting }} ({{ tin.melting_condition }}, page {{ tin.melting_page }}). The lead-free alloy
SAC305 melts at {{ lead.melting }} ({{ lead.melting_condition }}, page {{ lead.melting_page }}).

### A part's limit

The NE555 sheet gives one lead temperature, {{ ne.lead_temp_jg }} ({{ ne.lead_temp_jg_condition }}, page {{ ne.lead_temp_jg_page }}).
That row is for the ceramic JG package, and the sheet gives no such row for another package. The kit's part is not stated as a JG
package, so we give no hand-soldering limit for it. Keep each joint short, and let the part cool between joints.

### Steps for a practice joint

You need an iron with a set temperature, solder, flux, a board to practise on, and braid or a pump. The shopping list gives these
as an optional entry, needed for no earlier chapter ({{ ref("bench/kit", "What to buy") }}); the kit has none of them.

1. Clean the pad and the lead with a dry cloth or an alcohol wipe. Dirt and oxide stop the solder from wetting the surfaces, and
   an unwetted joint looks dull and balled.
2. Put a little solder on the iron's tip. A tinned tip carries heat into the joint better than a bare one.
3. Hold the tip against the pad and the lead together for a second or two. Both must reach the solder's temperature, or the solder
   will not flow onto both.
4. Feed the solder into the joint, not onto the iron. The solder flows onto the hot surfaces, so use enough to wet the pad and the
   lead, and no more.
5. Take the solder away, then the iron, and keep the joint still until it is solid. A joint moved while it cools goes grainy.
6. Let the joint cool, then check it with the meter. It should beep on continuity across the joint, as
   {{ ref("dmm-first/continuity", "Testing a fuse") }} shows, and read a resistance near zero on the lowest ohm range, as
   {{ ref("dmm-functions/resistance", "Resistance") }} shows. A joint that does not beep, or reads a resistance that is not near
   zero, is a fault: remake it.

**Measure it.** Make one practice joint with the steps, then the check of step 6, and write down what the meter showed. We have
not made one, so the readings are not yet ours.

### In the instrument

We have not soldered the instrument's board by these steps. The hand steps of a joint on the instrument are in
{{ ref("mods/wireless-fit", "Solder the module in, and check it") }}, and we do not repeat them here.

**Read more.** {{ book() }}.
