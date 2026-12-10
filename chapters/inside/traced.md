{#! sources: board:inside (traced, fuses, board.revision; our photographs 4046, 4047 and 4077 of the first set and 4167, 4192 to 4196 of the second, of one ZT-706S, read by the lead editor, senior-b and the project lead, not in this manual) !#}
This section is about {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}. On our photographs of it we could
follow a few joints at the jack end of the board by eye. They are the meter's current path as far as it can be seen,
and nothing more. What the firmware's source says about the connections is in
{{ ref("inside/blocks", "How the parts work together") }}. {% if (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) %}We have since measured the path with a second meter, with the cell out: the readings are at the
end of this section.{% else %}The measurements that would confirm the path, from each jack to its fuse, are in work for a
later edition.{% endif +%}

These joints were {{ board.inside.traced.how }}. A copper area that looks joined may not be joined, and a joint that looks
sound may not carry current: a photograph alone cannot tell.{% if not (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) %} No meter reading joins all of them.{% endif %} Left and right are as seen from the back, with the
oscilloscope sockets at the top and the meter jacks at the bottom. We could follow three joints:

- The 10A jack: {{ board.inside.traced.a_jack_to_fuse }}.
- The fuse along the bottom edge: {{ board.inside.traced.fuse_to_bare_wire }}.
- The mAuA jack: {{ board.inside.traced.ma_jack_to_fuse }}.

What we did not follow, and so is neither in the list above nor in the drawing in
{{ ref("inside/blocks", "How the parts work together") }}:

{% for item in board.inside.traced.not_followed +%}
- {{ item }}
{% endfor %}

{{ photo("inside-jack-end-wire", "Traced on photographs of one board" ~ (", and measured since with a second meter" if (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) else ", not measured") ~ ": the jack end of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", seen from the battery side. Numbers 1 to 5 are explained below the picture.") }}

In this picture, mark 1 is the printed word COM. Mark 2 is the bare wire. Mark 3 is the copper under the left-hand clip of
the fuse, where the wire is soldered. Mark 4 is the fuse that lies along the bottom edge. Mark 5 is the copper under its
right-hand clip.

{{ photo("inside-ma-strip", "Traced on photographs of one board" ~ (", and measured since with a second meter" if (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) else ", not measured") ~ ": the same board near the mAuA and 10A jacks. Numbers 1 to 4 are explained below the picture.") }}

In this picture, mark 1 is the hooked tab of the jack marked mAuA. Mark 2 is the strip of bare copper in a row of slots.
Mark 3 is the lower clip of the fuse that stands at the right edge. Mark 4 is the 10A jack's own tab, the fork that lies
under its screw, where it is soldered to the copper under the right-hand clip of the fuse that lies along the bottom edge.

So the copper joins the 10A jack to the fuse that lies along the bottom edge, and the mAuA jack to the fuse that stands at
the right edge. We read the fuses' markings on other photographs, of their end caps.
{% if board.inside.fuses.place_checked %}
We checked on the instrument itself which fuse sits where: the fuse along the bottom edge is the one marked
{{ board.inside.fuses.a_jack.marking }}, and the one at the right edge is marked {{ board.inside.fuses.ma_jack.marking }}.
{% if not (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) %}The links from the jacks to them are not both joined by a meter reading, so they stay as traced.{% endif %}
{% else %}
Going by the copper, the fuse along the bottom edge is the one marked {{ board.inside.fuses.a_jack.marking }} and the one
at the right edge is marked {{ board.inside.fuses.ma_jack.marking }}. We have no check on the instrument itself of which fuse sits
where, and {{ ref("opening/fuse", "Replace a fuse") }} does not depend on it.
{% endif +%}

{% set mm = board.inside.measured %}
{% if (board.inside.measured.a_tab_to_fuse_clip is sameas true and board.inside.measured.ma_tab_to_fuse_clip is sameas true) %}
### Measured since

With the cell out, a second meter on ohms read each joint once{% if mm.leads_shorted_ohms %}, its own leads reading {{ mm.leads_shorted_ohms }} touched together{% endif %}:

- The 10A jack's tab to the right-hand clip of the fuse along the bottom edge: {{ mm.a_tab_to_fuse_clip_ohms }}.
- The COM jack's tab to the bare wire's upper end, the pad between COM and mAuA: {{ mm.wire_end_to_com_tab_ohms }}.
- The mAuA jack's tab to the lower clip of the fuse at the right edge: {{ mm.ma_tab_to_fuse_clip_ohms }}.
{% if mm.ma_fuse_to_com_ohms %}- The upper clip of the fuse at the right edge to the COM jack's tab: {{ mm.ma_fuse_to_com_ohms }}.
{% endif %}

The first three are next to nothing beside the leads' own reading: those joints are joined, as the copper showed. They
also answer two of the places we could not follow: the pad between COM and mAuA leads to the COM jack{% if mm.ma_fuse_to_com_ohms %}, and so does
the upper clip of the fuse at the right edge, through about an ohm more than the leads read: something of about one ohm
lies between that clip and COM. We do not know what, and name no part for it{% endif %}. A hand-held meter's tips on
solder add resistance of their own, which we did not measure, so nothing is read into the small differences between
these figures.
{% endif +%}
