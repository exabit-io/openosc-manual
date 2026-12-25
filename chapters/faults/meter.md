{#! sources: src:src/acquisition/frontend.cpp (the functions multimeter and multimeterOff: the meter's supply is on only on the meter screen); src:include/openosc/measurement/dmm/link_watchdog.hpp (5 s of silence cuts the supply for 1 s; the silence then doubles up to 80 s); src:include/openosc/ui/format/meter.hpp and src:src/ui/screens/meter_screen.cpp (the status words); src:locales/en.json; board:inside.fuses (markings, places, and the two resistances, each read once on a second meter); board:inside.parts (the meter chip and its crystal); general: how hand-held meters show an over-range !#}
The multimeter part of the instrument has its own chip, the meter chip. It measures volts, ohms and current. It sends its readings to the processor over a serial link, a pair of wires that carry messages one bit at a time. The meter chip has its own supply: the electricity that feeds it, which the processor switches on for the meter screen and off for the oscilloscope screen. {% set meter = board.inside.parts | selectattr("id", "equalto", "meter-chip") | first %}{% set crystal = board.inside.parts | selectattr("id", "equalto", "crystal-4") | first %}Our meter chip is marked {{ meter.marking }}. The metal can marked {{ crystal.marking }} is {{ crystal.where }}: by its shape and its marking a crystal, a part that keeps time for a chip. Whether it is the meter chip's, nothing we have traced shows.

Each row names the place, the good instrument's result, and what the result means.

### No reading on the meter screen while the scope works

Press {{ key("MODE") }} to the meter screen. Read the status word at the top of the screen. It tells you what the processor has from the meter chip.

- {{ says("LIVE") }} means the meter is working. Stop here.
- {{ says("NO VALUE") }} means the chip has no number yet. It is normal for a moment after you change to the meter screen.
- {{ says("STALE") }} means the last reading is old, and no new reading has come for a while. Wait five seconds, and read the screen again.
- {{ says("NO DATA") }} means no message has come from the chip at all.
- {{ says("INVALID") }} means the chip sent digits that this firmware cannot read. It is not a link fault. If you see it, press the key again and note what you see.

For STALE and NO DATA, the firmware watches the chip. If no complete message comes for five seconds, it switches the chip's supply off for one second, then on again. If the chip answers after that, the reading comes back. If it does not, the firmware waits longer before the next cut: 10 seconds, then 20, 40 and 80 seconds. A reading that comes back after each cut, and then goes stale again, points to the supply to the chip or to the chip itself. Checking those needs the back off, as in {{ ref("faults/board", "On the open board") }}.

On the scope screen the supply to the meter chip is off by design, unless a program on a computer has switched parallel mode on with the command SYST:PAR ON. Without parallel mode, a blank meter reading on the scope screen is the normal state.

The known-good values are the firmware's: the status words, five seconds of silence, one second off, and waits of 10, 20, 40 and 80 seconds between further cuts. 

### Volts and ohms are right, but mA and A read nothing: a blown fuse

Each current jack has a fuse behind it. The fuse marked {{ board.inside.fuses.a_jack.marking }} is {{ board.inside.fuses.a_jack.place }}. The fuse marked {{ board.inside.fuses.ma_jack.marking }} is {{ board.inside.fuses.ma_jack.place }}. Each sits in a pair of clips, the two spring holders that grip its ends. You reach them with the back off and the cell out, as in {{ ref("opening/fuse", "Replace a fuse") }}.

1. Switch the instrument off. Take out the USB cable and the leads. Open the back and take the cell out, as the fuse section says.
2. Set the good meter to ohms. Ohms measure resistance: how hard a part makes a current pass. First check the meter: touch its two leads together. It should read next to nothing, which is the resistance of the leads. If it shows no reading, the meter or its leads are at fault, and the fuses cannot be judged yet. Then touch its two leads to the two end caps of one fuse, the metal ends of its {{ board.inside.fuses.a_jack.body }} body, one lead on each end. Read the number.
3. Do the same for the other fuse.

We read both fuses {{ board.inside.fuses.resistance_read }}. The first fuse read {{ board.inside.fuses.a_jack.resistance_seen }}, and the second {{ board.inside.fuses.ma_jack.resistance_seen }}. Those figures include the meter's own leads, so they are not the fuses' resistance alone.

What matters is the difference between a low reading and no reading at all. A fuse that is whole reads a low resistance, close to the leads' own reading, or a little above it. A fuse that has blown gives no reading: the meter shows that the resistance is beyond its range, which this instrument's meter screen shows as OL, and another meter as OL or a lone 1. A fuse that gives no reading is open, and it must be changed.

We have not measured how far two good fuses differ from each other, so a reading a little above ours is not, on its own, a fault.

### One function reads wrong, and the rest are right

Connect both meters to the same source, and read each function on both.

1. For DC volts, use a battery you have, such as a 1.5 V cell or a 9 V battery. Measure it with the good meter and with this meter, one after the other. Both should agree.
2. For frequency, switch on the good instrument's 1 kHz reference ({{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}): it is on that instrument's signal terminal while its oscilloscope is the instrument in use. Read it on AC volts: OpenOSC shows the frequency beside the reading ({{ ref("dmm-functions/ac-voltage", "The frequency of the signal") }}). It should read close to 1 kHz, the firmware's figure.
3. For ohms, use one resistor whose marked value you can read. Measure it with both meters. Both should read within its tolerance plus the meter's own allowance, about 1.2 % in all for a 1 % resistor ({{ ref("calibration/check", "Check the instrument against what you know") }}).

The good meter's reading is the known-good value for each row. If this meter disagrees with it, and the good meter agrees with what you expect, this meter's function is the suspect. We have not measured how far two good meters differ, so we cannot say how large a difference is too large. Compare the two readings by eye, on the same range.
