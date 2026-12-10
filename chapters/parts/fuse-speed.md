{#! sources: datasheet:reomax_bfc (Reomax Electronics, BFC series specification, version 2013001: page 7, section 8.4, the operating characteristics, the 500 mA to 3.15 A column and the 4 A to 6.3 A column; page 8, the time-current curves), read through course/datasheets.yml (ds-reomax-bfc: multiple_*, open_*, open_275_large, curves); course/examples.yml (ohm-loop); dmm-functions/current (the loop); parts/fuse (the five ratings, and the series); the sheet's points only in the figure, not a reading of ours; book citations are printed by book() from the manual's data !#}
{% set ds = ex("ds-reomax-bfc") %}
{% set x = ex("ohm-loop") %}
A fuse does not open at once at any current above its rating. The further above the rating the current is, the sooner it
opens. The maker's sheet gives the time at four multiples of the rating, and those four points are all the sheet gives.

{{ figure("fuse-speed", "The maker's sheet, not a reading of ours: the time a fuse of the 500 mA to 3.15 A ratings takes to open, at four multiples of its rating, on a logarithmic scale. A bar is a range of times; a tick is a limit, with the sheet's words beside it.") }}

The sheet's times, for the ratings 500 mA to 3.15 A, are these:

- At {{ ds.multiple_210 }} of its rating, a fuse opens in {{ ds.open_210 }} ({{ ds.open_210_condition }}, page {{ ds.open_210_page }}).
- At {{ ds.multiple_275 }}, in {{ ds.open_275 }} ({{ ds.open_275_condition }}, page {{ ds.open_275_page }}).
- At {{ ds.multiple_400 }}, in {{ ds.open_400 }} ({{ ds.open_400_condition }}, page {{ ds.open_400_page }}).
- At {{ ds.multiple_1000 }}, in {{ ds.open_1000 }} ({{ ds.open_1000_condition }}, page {{ ds.open_1000_page }}).

The sheet's second column, for the ratings 4 A to 6.3 A, differs at one multiple. At {{ ds.multiple_275 }} it gives {{ ds.open_275_large }} ({{ ds.open_275_large_condition }}, page {{ ds.open_275_large_page }}).

The sheet's curves are {{ ds.curves }}: {{ ds.curves_condition }} (page {{ ds.curves_page }}).

The loop in {{ ref("dmm-functions/current", "Current") }}, a battery of {{ x.volts }} and a resistor of {{ x.ohms }}, draws {{ x.current }}.
That is below the smallest rating in the sheet's table ({{ ds.table_range }}), so none of the four multiples applies to it.

### What we have not timed

We have not timed a fuse opening: that would take a fuse of a known rating, a source that drives it to one of the multiples above, and a probe across the fuse to see its voltage change as it opens.

**Read more.** {{ book() }}.
