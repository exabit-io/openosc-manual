{#! sources: board:inside, src:include/openosc/board/capabilities.hpp, src:src/ui/settings/information.cpp, openosc/boards/zt706s.json, platformio.ini, wiki:Mod-FPGA-and-Fast-ADC, wiki:Mod-Larger-NOR-Flash, wiki:Supported-Devices; board:inside (connectors; parts: leads as the form, does and does_from; editor-3's bill-of-materials rows of job 8; the two fuses: maker and series, from the print on their caps and the maker's data sheet, inside.fuses) !#}
These are the parts whose markings we read on our photographs of {{ board.inside.seen }}. That is one instrument: other units may differ. The board carries {{ board.inside.board.printed }} and is marked {{ board.inside.board.revision }}.

Left, right, above and below are as you see the battery side with the back cover off, the oscilloscope sockets at the top and the meter jacks at the bottom; for the display side, as you see it from the front with the sockets at the top.

Each row gives the marking as it is printed. What a part is, is given only where the firmware's source, the wiki, the part's shape together with its marking, or a series' name printed on the part together with the maker's data sheet for that series says so; otherwise the table reads "not established".

| Marking as printed | Form and leads | Side | Where | Count | What it is |
| --- | --- | --- | --- | --- | --- |
{% for p in board.inside.parts %}| {% if p.marking %}{{ p.marking }}{% if p.also is defined %} (also {{ p.also }}){% endif %}{% elif p.also is defined %}{{ p.also }}{% else %}not printed{% endif %} | {{ p.leads | default("") }} | {{ p.side }} | {{ p.where }} | {{ p.count | default(1) }}{% if p.more is defined %} and more (see the notes){% endif %} | {% if p.what is defined %}{{ p.what }}{% if p.known_from is defined %} ({{ p.known_from }}){% endif %}{% else %}not established{% endif %} |
{% endfor +%}

**What a part does.** For six of the parts, the firmware's source says what the processor does with them, or a
photograph shows a cable or a joint. The table gives that and how far it goes: a line in the source is not a track
that anyone followed.

| Part | What it does | Ground for it |
| --- | --- | --- |
{% for p in board.inside.parts if p.does is defined %}| {% if p.marking %}marked {{ p.marking }}{% else %}{{ p.what | default(p.id) }}, no marking{% endif %} | {{ p.does }} | {{ p.does_from }} |
{% endfor +%}

**What a marking usually stands for, not confirmed on our board.** A short code or a type number that no source of
the project names is looked up in a maker's own document. Where one shows the same marking on a part of the same form,
the table names that part and the document. It is not a finding: the same print can stand for parts of other makers,
and nothing on our board was measured to tell them apart. A marking with no row here has no such document yet.

| Marking | A part that carries it (not confirmed on our board) | The maker's document |
| --- | --- | --- |
{% for p in board.inside.parts if p.candidate is defined %}| {{ p.marking }} | {{ p.candidate }} | {{ p.candidate_basis }} |
{% endfor +%}

**The connectors and the cell holder.** These are named as what they are. The board's own print beside a connector
is given as print.

| Side | What it looks like | Where | Print beside it |
| --- | --- | --- | --- |
{% for c in board.inside.connectors %}| {{ c.side }} | {{ c.look }}{% if c.what_known is defined and not c.what_known %}; what it serves is not established{% endif %} | {{ c.where }} | {{ c.print | default("none") }} |
{% endfor +%}

Notes on the counts. {% for p in board.inside.parts if p.more is defined %}For {{ p.marking }}: {{ p.more }}. {% endfor +%}

{% if board.inside.not_read %}
We could not read these markings whole on any photograph, so we do not guess them.

| Leads | Side | Where | Read |
| --- | --- | --- | --- |
{% for n in board.inside.not_read %}| {{ n.leads | default("") }} | {{ n.side }} | {{ n.where }} | {{ n.read | default("not read") }} |
{% endfor +%}
{% endif +%}

{% if board.inside.no_marking %}
These parts have nothing printed on them. Our photographs do not identify them, so we do not name them.

| Side | Where | What it looks like |
| --- | --- | --- |
{% for n in board.inside.no_marking %}| {{ n.side }} | {{ n.where }} | {{ n.look }} |
{% endfor +%}
{% endif +%}

Besides the large square part with no marking, {{ board.inside.unmarked | length }} more chips have no marking on their top side. Each is listed with its leads and where it sits.

| Leads | Side | Where |
| --- | --- | --- |
{% for u in board.inside.unmarked %}| {{ u.leads }} | {{ u.side }} | {{ u.where }} |
{% endfor +%}

The external storage chip, on the processor's SPI4 bus, has a JEDEC ID. {{ menu("Settings", "Device", "Storage") }} shows it as six digits (see {{ ref("settings/device/storage", "Storage") }}), and Recovery's main menu shows the same ID after "NOR:". On one ZT-706S it read "JEDEC: {{ board.observed.storage_page.jedec }}". The ID names the chip, not the package on the board that holds it, so the unmarked chips above stay unmarked.

There are {{ board.inside.shields }} shields, one on each side of the board. We did not look under them: they are soldered to the board, and nothing in this edition needs one off. The pads on the battery side are {{ board.inside.pads.battery_side | join(", ") }}. The pads on the display side are {{ board.inside.pads.display_side | join(", ") }}. We have not yet measured on any pad. The way to take a reading on the open board while it runs is in {{ ref("opening/live", "Measure on the open board while it runs") }}.

The wiki names two parts that this board may carry. We did not see either by its marking: {{ board.inside.named_by_wiki_not_seen | join(" and ") }}. The firmware works with an ADC and reads a storage chip's ID, so an ADC and a storage chip are there; whether they are the parts the wiki names, and which package on the board each one is, is not known.

There are also many small parts, some printed with a value code and some blank. Our photographs do not allow a full list of them.
