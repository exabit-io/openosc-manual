{#! sources: board:inside (traced, fuses, board.revision; our photographs 4046, 4047 and 4077 of the first set and 4167, 4192 to 4196 of the second, of one ZT-706S, read by the lead editor, senior-b and the project lead, not in this manual) !#}
This section is about {{ board.inside.seen }}, board marked {{ board.inside.board.revision }}. On our photographs of it we could
follow a few joints at the jack end of the board by eye. They are the meter's current path as far as it can be seen,
and nothing more. What the firmware's source says about the connections is in
{{ ref("inside/blocks", "How the parts work together") }}. The measurements that would confirm the path, from each jack
to its fuse, are in work for a later edition.

These joints were {{ board.inside.traced.how }}. A copper area that looks joined may not be joined, and a joint that looks
sound may not carry current: we did not check any of them with a meter. Left and right are as seen from the back, with the
oscilloscope sockets at the top and the meter jacks at the bottom. We could follow three joints:

- The 10A jack: {{ board.inside.traced.a_jack_to_fuse }}.
- The fuse along the bottom edge: {{ board.inside.traced.fuse_to_bare_wire }}.
- The mAuA jack: {{ board.inside.traced.ma_jack_to_fuse }}.

What we did not follow, and so is neither in the list above nor in the drawing in
{{ ref("inside/blocks", "How the parts work together") }}:

{% for item in board.inside.traced.not_followed +%}
- {{ item }}
{% endfor %}

{{ photo("inside-jack-end-wire", "Traced on photographs of one board, not measured: the jack end of one ZT-706S, board marked " ~ board.inside.board.revision ~ ", seen from the battery side. Numbers 1 to 5 are explained below the picture.") }}

In this picture, mark 1 is the printed word COM. Mark 2 is the bare wire. Mark 3 is the copper under the left-hand clip of
the fuse, where the wire is soldered. Mark 4 is the fuse that lies along the bottom edge. Mark 5 is the copper under its
right-hand clip.

{{ photo("inside-ma-strip", "Traced on photographs of one board, not measured: the same board near the mAuA and 10A jacks. Numbers 1 to 4 are explained below the picture.") }}

In this picture, mark 1 is the hooked tab of the jack marked mAuA. Mark 2 is the strip of bare copper in a row of slots.
Mark 3 is the lower clip of the fuse that stands at the right edge. Mark 4 is the 10A jack's own tab, the fork that lies
under its screw, where it is soldered to the copper under the right-hand clip of the fuse that lies along the bottom edge.

So the copper joins the 10A jack to the fuse that lies along the bottom edge, and the mAuA jack to the fuse that stands at
the right edge. We read the fuses' markings on other photographs, of their end caps.
{% if board.inside.fuses.place_checked %}
We checked on the instrument itself which fuse sits where: the fuse along the bottom edge is the one marked
{{ board.inside.fuses.a_jack.marking }}, and the one at the right edge is marked {{ board.inside.fuses.ma_jack.marking }}.
We did not check the links from the jacks to them with a meter, so they stay as traced.
{% else %}
Going by the copper, the fuse along the bottom edge is the one marked {{ board.inside.fuses.a_jack.marking }} and the one
at the right edge is marked {{ board.inside.fuses.ma_jack.marking }}. We have not checked on the instrument itself which fuse sits
where, and {{ ref("opening/fuse", "Replace a fuse") }} does not depend on it.
{% endif +%}
