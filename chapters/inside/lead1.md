{#! sources: board:inside (parts, processor: lead1_marks, lead1_where, lead1_count, lead1_not, lead1_agrees, lead1_measured); photograph 4086 (first set, read by the project lead); web:STMicroelectronics, STM32H7B0xB data sheet DS13196 Rev 7, Table 7 (pin/ball definition, LQFP100 column) !#}
{#! open: figure request for photograph 4086 with the white dot, the dent and the can marked (lead editor, R27). The drawing below is ours; the photograph is not yet a figure. !#}
The processor is the chip that runs the firmware. On our board it is the large square part on the display side, beside the
display's connector. Its package has 100 leads. A lead is one of the metal legs that come out of a package, and it is the
only place where a wire can touch the chip inside. The leads are numbered from 1 to 100 round the package. Lead 1 is the
one the numbering starts from, and it is called pin 1 in most data sheets. A data sheet is the maker's own document for a
part: for the processor it is ST's data sheet DS13196, and its Table 7 gives the number of each lead for each package.

We found lead 1 by its marks, and we have not checked any lead with a meter. This section says what we saw, how the count
goes from there, and what is still unchecked.

## The three marks

Lead 1 is at one corner of the package. Three things mark that corner. We saw the first two on photograph 4086, of the
side of the board where the processor sits, and again on the instrument. We saw the third on the instrument; it is not
clear on the photograph.

1. A white dot printed on the board, just outside one corner of the package. The dot is part of the board's print.
2. A small round dent in the face of the package at the same corner.
3. That corner of the package is cut off.

The dot and the dent are on the same corner. The corner that has them is the one the count starts from.

Not every round mark is the one. A larger, shallower round mark in the face of the package, at the opposite corner, is not
a pin-1 mark. Do not count from it.

## The count

Lead 1 is the first lead of the row of leads that faces the crystal in the metal can marked 25.000 MHZ. A crystal is a small
quartz part that sets the clock of the processor; the can is its metal housing, and the print on it is its frequency,
25 megahertz. Count from lead 1 along that row, away from the marked corner: leads 1 to 25 are that side of the package.

The count then goes on round the package, anticlockwise as you look down on it from above. So the next side starts with
lead 26, and the corners of the package are leads 25/26, 50/51, 75/76 and 100 (the last lead before lead 1).

{{ package("Drawing of the processor's package, seen from above and turned as in photograph 4086. Lead 1 is filled. The three marks at its corner are labelled, the larger mark at the opposite corner is marked as not lead 1, the corner numbers 1, 25, 26, 50, 51, 75, 76 and 100 are shown, and the arrow shows the count. The lead numbers are those of ST's data sheet DS13196 for the 100-lead package; the drawing is ours and is made from the marks. No lead was tied to anything by a meter, so lead 1 is found by its marks and is not checked with a meter.") }}

## Why we think the count is right

The can lies beside the middle of that first row. The data sheet puts the two leads of the 25 megahertz crystal at 12 and 13,
and those leads are in the middle of the first row. That agrees with the count. It does not prove it. The agreement is a
place that fits, not a track that we followed.

## What is not checked

No lead was confirmed with a meter. The lead numbers in this section, and in the table that follows, are the data sheet's
numbers for the 100-lead package. They are not numbers we have read from the chip on our board. The processor's top
carries no marking, so the count here depends on the three marks above. On the photographs the leads are close together. We counted
them by finding the bright tip of each lead, a method that failed on one photograph because of the angle, so a count from a
photograph can be wrong by a lead or two. This manual gives no method for checking a lead with a
meter. We have not made that check, so we cannot say what it would show.

## For a reader who has not seen a chip before

- A package is the plastic or ceramic body of a chip and the leads that come out of it.
- The numbers follow the leads, not the board. Lead 1 is a place on the package; it is not the first thing you see on the board.
- Anticlockwise, seen from above, is the direction in which a clock's hands do not turn.
- The processor's leads have names as well as numbers. The next section, "The processor's leads", gives each one's name and
  what it does on the board.
