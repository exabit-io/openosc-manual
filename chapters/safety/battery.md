{#! sources: zoyi:battery charging, storage and replacement, fuse replacement (ZT-703S manual, PDF p33-34; ZT-706S manual, PDF p33-34), safety instructions (both manuals, PDF p6), specifications (both manuals, PDF p35); wiki:Settings-Menu (Battery display); wiki:FAQ (CHG); wiki:Mod-Battery-Charger (the two versions of the charger part and their charge voltages); src:include/openosc/power/battery.hpp; src:src/application/power_policy.cpp; src:src/ui/components/battery_indicator.cpp; web:US EPA, "Used Lithium-Ion Batteries", https://www.epa.gov/recycle/used-lithium-ion-batteries; web:US EPA, "Tip Sheet: End-of-Life Household Small Format Damaged and Defective Batteries" (EPA 530-F-26-004, June 2026), https://www.epa.gov/system/files/documents/2026-05/collecting_household_small_format_damaged_and_defective_batteries.pdf; web:NT Police, Fire and Emergency Services (Northern Territory Fire and Rescue Service), "What should I do if my device or battery is smoking or on fire?", https://pfes.nt.gov.au/node/41924, no date shown, read 2026-12-10 (a device that is hot: move it outside away from what can burn; smoke: a fire, get out, call, even when no smoke is seen); web:Scottish Fire and Rescue Service, "Lithium-ion batteries", https://www.firescotland.gov.uk/at-home/lithium-ion-batteries, last updated 28 October 2026, read 2026-12-10 (smoke or flames: a fire has started, get out, stay out, call); ours, at the owner's ruling: no water on this instrument (a closed case), and in the ZT-703S branch the cold-to-the-touch test; board:inside (the branch of step 2: a board with an inside part points to its section) !#}
The instrument runs on a rechargeable lithium battery. Charge it before your first session, look at
the indicator now and then, and read this page before you put the instrument away for months.

It takes one **18650** lithium battery (manufacturer's manual, page 31).

### Reading the indicator

The battery indicator sits at the right of the top bar. Choose how it is shown with
{{ menu("Settings", "Display", "Status bar", "Battery") }}:

Icon
:   A small battery whose bars show the level. A **+** means charging, **?** that the level is not
    known yet, and a red outline that the battery is low.

Volts or Percent
:   An estimated voltage or charge, in place of the icon. It normally reads {{ says("CHG") }} while charging
    and turns red when the battery is low. In Percent, the number replaces {{ says("CHG") }} when the charge reads 100 %.
    Both figures are estimates worked out from the voltage.

Battery color
:   The colour of the figure in Volts or Percent, chosen from {{ choices("settings/display/status-bar/battery-color") }}.
    The icon and the low warning keep their own colours.

### Charge it

1. Plug the USB-C cable into the instrument.
2. Plug the other end into a 5 V USB adapter, or into a USB port of a computer.
3. Watch the indicator: it shows charging.

The manufacturer also says that the red light in the power key is on while charging, and flashes or
goes out when the battery is full (page 29).

::: {.callout .safety}
While the USB cable is connected for charging, the probe's ground wire must never touch high voltage.
It may damage the instrument or injure you. See
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### When the battery runs low

Recharge as soon as the indicator shows low: a low battery can make readings less accurate.

If you carry on, the instrument switches itself off. Once the voltage has stayed below about 3.4 V
for a few seconds, it waits about 40 seconds and then shows
{{ says("Low battery: power off in 20 seconds") }}. After those 20 seconds it switches off in the
same orderly way as when you hold the power key, so your settings are saved. Plugging in the charger
stops the countdown at once.

::: {.callout .tip}
The **Battery gain** and **Battery offset** settings change the figure you see, not the point at
which the instrument switches itself off.
:::

### Putting it away

If you will not use it for a long time, such as more than six months:

1. Charge it to between 50 % and 70 %.
2. Store it somewhere cool and dry.
3. Keep the storage temperature between -20 °C and 60 °C, and the humidity below 80 % (manufacturer's
   manual, pages 30 and 31).

::: {.callout .safety}
{% if board.inside is defined %}{{ place("damaged") }}{% endif %}**A damaged battery comes out.** That is a battery that is swollen, leaks, shows rust, smells, or gets hot when
nothing is asking much of it.

1. Stop charging it and stop using the instrument: take out the USB cable and switch off.
2. If it is hot now, carry the instrument outdoors if you can, away from anything that can burn, and keep out of its
   fumes. If it smokes, hisses or vents, the fire services we read say that a fire has started, and to get out and call
   them, even if the smoke stops. We do not put water on this instrument: its case is closed, and water inside it damages
   it. {% if board.inside is defined %}{{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }} says what we do instead, and when to touch it again.{% else %}If it has started indoors, leave the room, keep the door shut, and let it finish. Leave it until it is cold to the touch and stays cold before you touch it: that test is ours, and no fire service we read gives one.{% endif +%}
3. Take the battery out.{% if board.inside is defined %} {{ ref("opening/cell-damaged", "A damaged cell") }} says how, and what to have ready.{% else %} Wear safety glasses and gloves. Open the back as for a fuse
   ({{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}), and lift the battery out with a plastic tool. Never
   pierce it, bend it or squeeze it: a pierced or crushed lithium cell can catch fire at once.{% endif +%}
4. Put tape over both of its ends, put it into a plastic bag by itself, and keep it in a plastic container of dry sand
   or cat litter, away from anything that burns.
5. Take it to a household hazardous waste site, or to a collection point that accepts damaged lithium batteries. Ask
   before you go. It never goes into household waste or a recycling bin.

The manufacturer's manual says that such a battery should be removed at once and disposed of (page 30). If it is hot
now, do not take it out yet: step 2 comes first. The tape, the bag, the sand and the place to take it follow the advice of the US
Environmental Protection Agency for damaged lithium batteries.
:::

### Replacing the battery

{% if board.inside is defined %}
A lithium battery wears out. If the time it lasts has dropped noticeably, replace it. The manufacturer says to use the
same model of 18650 lithium battery (page 30) and names no model. On the {{ board.label }},
{{ ref("opening/cell", "Replace the cell") }} shows how the cell comes out and goes in, and
{{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says what the new one has to match. Both say
what to do with the old one. Do not use the instrument with the front or back cover open: the board and the cell are
then open to a tool or a loose wire, which can short the cell. That is also the manufacturer's instruction. The one
time this manual has the instrument run with its back off is a reading on the board to find a fault, and
{{ ref("opening/live", "Measure on the open board while it runs") }} gives its rules.
{% else %}
A lithium battery wears out. If the time it lasts has dropped noticeably, the manufacturer says to
replace it with the same model of 18650 lithium battery (page 30), and names no model. We have not opened a
{{ board.label }}, so what follows is the general way.

The data sheet of a cell gives the voltage it may be charged to, and the instrument's charger must not charge higher
than that. We do not know what the charger of a {{ board.label }} charges to; the OpenOSC wiki's page "Mod Battery
Charger" names charger parts for 4.20 V and for 4.35 V. A cell whose data sheet allows up to 4.393 V is not charged above its
rating by either part: that is the top of the 4.35 V part's range at 25 °C (the charger part's sheet, Micro One's "ME4086", version V03, page 6). If you want a cell made for 4.20 V, find out first what your charger does: charge the old battery until the
instrument no longer shows charging, then go through steps 1 to 3 at once, and measure the old battery with a meter
set to DC volts as soon as it is out. We take a reading above 4.25 V to mean that the charger is the 4.35 V kind. A reading at or below it does not show the 4.20 V
kind: the charge may have ended early, or the cell may have rested. Until you know, charge a cell made for 4.20 V outside the
instrument.

1. Switch the instrument off and remove the USB cable, the test leads, the probes and the generator leads.
2. Open the back as for a fuse ({{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}).
3. See which way round the old battery lies, and read what is printed on it. Lift it out with a plastic tool: a metal
   tool that slips at the plus end can short it.
4. Choose the new one by the old one: a rechargeable lithium-ion cell of the same size, with the same kind of plus end
   and the same nominal voltage, and a charge voltage that suits your charger, as said above.
5. Fit it the same way round as the old one lay, and close the back.
6. Put tape over both ends of the old battery and take it to a battery collection point. It never goes into household
   waste, where it can be crushed and start a fire.

Do not use the instrument with the front or back cover open: the board and the battery are then open to a tool or a
loose wire, which can short the battery.
{% endif %}

::: {.callout .try}
Change {{ menu("Settings", "Display", "Status bar", "Battery") }} to **Volts** and note the number. Charge for ten
minutes, unplug, and look again. Switch back to **Icon** if you prefer it.
:::
