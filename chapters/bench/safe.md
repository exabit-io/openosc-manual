{#! sources: DECISIONS.md R8, R9, R20, R22; zoyi:the ZT-706S manual, Operating Instructions, the signal generator's Notes (PDF p. 25; the ZT-703S manual, pp. 24-25, does not mention it); this manual: dmm-first/battery, settings/device/power/generator-reference, safety/battery, safety/usb-not-isolated, computer/usb-modes. Moved from practice/building (job 9). !#}
Every circuit in this manual is built and changed the same way. These rules come first, and every circuit refers back to the numbered steps below.

- Use only the 9 V battery, a USB power bank for the small computer board, or the instrument's own generator. No circuit here needs mains, and nothing from a wall socket
  belongs on a breadboard. See {{ ref("safety/battery", "Battery and charging") }}.
- The instrument's USB port is not isolated from its measurement inputs. Before you connect a computer, read
  {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} and {{ ref("computer/usb-modes", "USB modes") }}.
- Some parts have a side that matters: an electrolytic capacitor and an LED do not work if they are the wrong way round.

Where the generator's signal lead is on a circuit, it goes on last and comes off first: clip it on only after the
battery or the power bank is connected, and unclip it before either comes off. The manufacturer's manual for the ZT-706S says:
"Do not apply any external voltage to the signal generator output port." The ZT-703S's manual does not mention it.
With this order the output is never joined to the circuit while the battery or the power bank goes on or comes off.

Follow these steps before you take out or put in a part, move a
wire, or test a circuit that has been powered with continuity, resistance, diode or capacitance:

1. Disconnect every supply the drawing shows: first unclip the generator's signal lead from the circuit, then take the
   battery off and unplug the small computer board's USB cable from the power bank or the computer. Switching
   the generator's output off is not enough. While the output is off, the instrument puts a 1 kHz square on the signal
   terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both meter leads in the air, select DC
   volts and check it as in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Hold the meter leads across
   each capacitor in the circuit, the red one on the leg marked + if it has one, and then across the supply rails. Each
   reading must be close to 0 V.
3. If a reading is not close to 0 V, wait a minute and measure again. Where a circuit's own steps tell you to hold a
   resistor across a capacitor, do that, for the time they give, and measure again. If it still does not read close
   to 0 V, change nothing: check that every supply is really off, and stop if you cannot find why.
4. Lift both meter leads. Only now change the part or the wire, or select continuity, resistance, diode or
   capacitance.
5. When you have finished, put every part back with the supplies still off, lift the meter leads, and check the
   circuit against the drawing. Then connect the supplies as in steps 6 to 8 of {{ ref("practice/building", "Build it") }}: the battery or the
   power bank, and the generator's signal lead last. Repeat the measurement that sent you here. If it was on the
   oscilloscope, lift the meter leads and press {{ key("MODE") }} to go back to the scope first.

**Read more.** {{ book() }}.
