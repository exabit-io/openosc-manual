{#! sources: board:inside, src:include/openosc/board/capabilities.hpp, src:src/ui/settings/information.cpp, openosc/boards/zt706s.json, platformio.ini, wiki:Mod-FPGA-and-Fast-ADC, wiki:Mod-Larger-NOR-Flash, wiki:Supported-Devices !#}
These are the parts whose marking was read on the photographs of one ZT-706S, taken apart in December 2026. That is one instrument: other units may differ. The board carries {{ board.inside.board.printed }} and is marked {{ board.inside.board.revision }}.

Left, right, above and below are as you see the battery side with the back cover off, the oscilloscope sockets at the top and the meter jacks at the bottom; for the display side, as you see it from the front with the sockets at the top.

Each row gives the marking as it is printed. What a part is, is given only where the firmware's source, the wiki, or the part's shape together with its marking says so; otherwise the table reads "not established".

| Marking as printed | Leads | Side | Where | Count | What it is |
| --- | --- | --- | --- | --- | --- |
{% for p in board.inside.parts %}| {% if p.marking %}{{ p.marking }}{% if p.also is defined %} (also {{ p.also }}){% endif %}{% elif p.also is defined %}{{ p.also }}{% else %}not printed{% endif %} | {{ p.leads | default("") }} | {{ p.side }} | {{ p.where }} | {{ p.count | default(1) }}{% if p.more is defined %} and more (see the notes){% endif %} | {% if p.what is defined %}{{ p.what }}{% if p.known_from is defined %} ({{ p.known_from }}){% endif %}{% else %}not established{% endif %} |
{% endfor +%}

Notes on the counts. {% for p in board.inside.parts if p.more is defined %}For {{ p.marking }}: {{ p.more }}. {% endfor +%}

{% if board.inside.not_read %}
These markings could not be read whole on any photograph, so they are not guessed.

| Leads | Side | Where | Read |
| --- | --- | --- | --- |
{% for n in board.inside.not_read %}| {{ n.leads | default("") }} | {{ n.side }} | {{ n.where }} | {{ n.read | default("not read") }} |
{% endfor +%}
{% endif +%}

{% if board.inside.no_marking %}
These parts have nothing printed on them. The photographs do not identify them, so they are not named here.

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

There are {{ board.inside.shields }} shields, one on each side of the board. Nobody has looked under them, and this manual does not send you under a shield. The pads on the battery side are {{ board.inside.pads.battery_side | join(", ") }}. The pads on the display side are {{ board.inside.pads.display_side | join(", ") }}. This manual does not use a probe on any pad.

The wiki names two parts that this board may carry. Neither was seen by its marking: {{ board.inside.named_by_wiki_not_seen | join(", ") }}. The firmware works with an ADC and reads a storage chip's ID, so an ADC and a storage chip are there; whether they are the parts the wiki names, and which package on the board each one is, is not known.

There are also many small parts, some printed with a value code and some blank. These photographs do not allow a full list of them.
