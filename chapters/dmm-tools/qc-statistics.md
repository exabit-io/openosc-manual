{#! sources: docs/DMM_QC_CHECK.md; src:include/openosc/measurement/dmm/qc_statistics.hpp; src:src/measurement/dmm/qc_statistics.cpp; src:src/ui/editors/qc_statistics_view.cpp; src:src/application/instruments/meter_qc_statistics.cpp; src:src/application/instruments/meter_qc_files.cpp; src:src/application/instruments/meter_qc.cpp; src:src/application/qc_file_browser.cpp; src:locales/en.json; screenshots dmm-qc-statistics !#}
{#! open: We have not tried the QC statistics or the QC log files on an instrument. They are described from the firmware's source; the picture is drawn by its screen test. The worked numbers are our own example. !#}
While a {{ ref("dmm-tools/qc-check", "QC check") }} runs, a page sums up the parts it has counted: how many passed,
where they lie and how much they differ. It tells you whether a batch sits in the middle of your limits, and how
much room it has. We have not tried it on an instrument: it is described from the firmware's source.

With the check on, press {{ key("MENU") }}, move to {{ says("QC check") }} and press {{ key("MENU") }}, then move to
{{ says("Statistics") }} and press {{ key("MENU") }}. The check goes on while this page is open, so you can watch it
as you test.

{{ shot("dmm-qc-statistics", "Fifty 1 kΩ parts checked at 5 %: figures, a line that judges them, and a histogram.") }}

### What the page says

The first line counts the parts, the passes (with their share) and the fails. A check of voltage, current or
temperature says {{ says("Readings") }} instead of {{ says("Parts") }}. Then:

- {{ says("Mean") }}: the average. Add all the values and divide by how many there are.
- {{ says("σ") }} (sigma, the **standard deviation**): how far the values typically lie from the mean. Small means
  they are bunched together.
- {{ says("Min") }} and {{ says("Max") }}: the smallest and the largest.
- The **histogram**: taller bars mean more parts near that value. It shows your limits and a quarter of the distance
  between them on each side; parts outside the limits are red. {{ says("<") }} or {{ says(">") }} marks values
  beyond its end. With a nominal value and a tolerance, a dotted line marks the nominal value.

The {{ key("F1") }} card picks the parts used: all of them, or the last 25, 50, 100 or 200, and the foot of the page
says which, such as {{ says("All parts") }}. {{ key("F4") }} goes back. When a limit changes, the figures start again,
but the pass and fail counts on the meter screen go on. Ending the check clears both.

### Cp and Cpk

The {{ key("F2") }} card shows **Cp** and the {{ key("F3") }} card **Cpk**; pressing them does nothing. Both compare
the room between your limits with the spread of the parts. With $U$ for the upper limit, $L$ for the lower one and $\bar{x}$ for the mean:

$$C_p = \frac{U - L}{6\sigma}$$

$$C_{pk} = \frac{\min(U - \bar{x},\, \bar{x} - L)}{3\sigma}$$

Here $\min$ means "the smaller of the two". Cp asks only whether the spread is narrow enough. Cpk also asks whether
it is centred, because it uses the distance to the nearer limit. Bigger is better. A card is green from 1.33,
amber from 1.0 and red below.

Take limits of 9.9 and 10.1 kΩ, and five parts: 9.98, 10.00, 10.01, 10.02 and 10.04 kΩ. The mean is 10.01 kΩ. The
parts lie 30, 10, 0, 10 and 30 Ω from it. Square these, add them, divide by one less than the number of parts, and
take the square root: that is σ.

$$\sigma = \sqrt{\frac{900 + 100 + 0 + 100 + 900}{4}} \approx 22.4\,\Omega$$

The limits are 200 Ω apart, and the nearer one, 10.1 kΩ, is 90 Ω above the mean:

$$C_p = \frac{200}{6 \times 22.4} \approx 1.49$$

$$C_{pk} = \frac{90}{3 \times 22.4} \approx 1.34$$

Now suppose every part read 50 Ω more. The spread is the same, so Cp stays 1.49. But the mean is only 40 Ω below
the upper limit, so Cpk falls to 0.60.

Five parts are far too few to trust these figures. Below 30, the foot of the page says
{{ says("Under 30 parts: Cp/Cpk approximate") }}.

::: {.callout .why}
**A good Cpk does not say your limits are right.** It only measures your parts against the limits you gave. With a
wrong reference, every part can be wrong and Cpk still high. Widen the tolerance from 1 % to 5 % and the Cpk of the
five parts above rises from 1.34 to about 7, though the parts are no better.
:::

The line under the figures puts the two together. In a check of voltage, current or temperature, "parts will fail"
reads "readings out of limits".

| The line | What it means |
|:--|:--|
| {{ says("Narrow and centred: very good") }} | Cpk is 1.33 or more. |
| {{ says("Spread OK, but close to the upper limit") }} (or lower) | Cp is 1.33 or more, Cpk from 1.0 to 1.33. |
| {{ says("Spread OK, too near the upper limit: parts will fail") }} (or lower) | Cp is 1.33 or more, Cpk below 1.0. |
| {{ says("Spread just fits: little margin") }} | Cp from 1.0, under 1.33; Cpk at least 1.0. |
| {{ says("Spread just fits and off-centre: parts will fail") }} | Cp as above; Cpk below 1.0. |
| {{ says("Spread too wide: parts will fail") }} | Cp is below 1.0. |
| {{ says("Not enough spread for Cp/Cpk yet") }} | Fewer than two parts, or all read the same: both cards show {{ says("--") }}. |

{{ says("Cpk on DMM") }}, a row of the QC check list, shows Cpk beside the counts on the meter screen.

### The log files

When a check that counted something ends, it is saved in `/openosc/LOGS` as `QC00001.CSV`, then `QC00002.CSV`, and
so on. Each part is written to the drive as it is counted. If the instrument is switched off first, the file is made
from them at the next start. A very long series is saved in several files, with a notice that says {{ says("Saved") }} and the name.

The {{ says("Log files") }} row opens {{ says("QC log files") }}, a list of the newest 200. Move with {{ key("↑") }} and {{ key("↓") }}; {{ key("MENU") }}
opens a file, {{ key("F1") }} shows its statistics (over the parts after its last change of limits), {{ key("F3") }}
deletes it and {{ key("F2") }} deletes **all** QC logs, unlisted ones too. Both ask first, with
{{ says("Cancel") }} selected. {{ key("F4") }} goes back.

In an open file, {{ key("↑") }} and {{ key("↓") }} move by one row, {{ key("F1") }} and {{ key("F2") }} by a page,
{{ key("F3") }} jumps to the end and back, and {{ key("F4") }} returns. On a file's statistics page, {{ key("F1") }}
picks the parts, and the arrows show the next or the previous file.

A spreadsheet can open the file. A line numbered 0 records the limits, at the start and after each change; every
other line is one counted part. Values are in volts,
amperes, ohms, farads or °C, whatever the screen showed. After a first line that says what the file is, it looks like this:

```{.wide}
number,function,result,value,low,high,unit,method
0,resistance,SETUP,10000,9900,10100,Ohm,tolerance 1.0%
1,resistance,PASS,10012,9900,10100,Ohm,
2,resistance,FAIL,9654,9900,10100,Ohm,
```

### What can go wrong {.checks}

- {{ says("No parts checked yet") }} (or {{ says("No readings checked yet") }}): nothing has been counted since the limits were set. Close the lists and test a
  part.
- {{ says("No QC log files") }}: no check that counted something has been ended yet.
- {{ says("QC log files deleted") }}: {{ key("F2") }} has done its work.
- {{ says("Cannot delete log") }}: a computer or the Wireless Module is reading a file, so let it finish and delete
  again; or the drive is read-only
  ({{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}).
- {{ says("Invalid DMM CSV") }} or {{ says("Cannot open session") }}: the file is not a readable QC log. Copy it to a
  computer and look.
- {{ says("File read failed") }}, {{ says("Cannot read the LOGS directory") }} or
  {{ says("LOGS directory read failed") }}: restart, and check the drive on a computer.
- {{ says("Not enough memory for the session list") }}: close the list, restart and try again.
