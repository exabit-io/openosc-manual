{#! sources: circuits/circuits.yml (infrared); circuits/parts.yml (a-nano, u-irrx, c-100n); course/datasheets.yml (ds-tsop382: the leg order, from the Vishay sheet); tools/circuits.py (infrared_facts, draw_infrared); openosc/src/decode/protocols/ir.cpp and openosc/include/openosc/decode/protocols/ir.hpp (NEC, RC-5 and RC-6 of mode 0 are decoded; other formats give fragment rows; docs/SCPI_DESKTOP.md (RC-6 at 20 kS/s); the frame periods of 108 and 110 ms are given there); safety/usb-not-isolated; this manual: practice/building, scope-decode/what-decoding, scope-decode/others, scope-trigger/modes, scope-trigger/advanced, scope-trigger/pretrigger, scope-controls/horizontal, scope-first/probe, scope-first/auto-setup, scope-measure/cursors, files/screenshots !#}
{% set c = circuits["infrared"].facts %}
{% set d = ex("ds-tsop382") %}
A remote control sends each key as short bursts of infrared light, switched on and off at about {{ c.carrier }}. A
receiver on the breadboard turns those bursts into a signal you can see. The receiver's output stays high when there is
no light and drops low during each burst. Each key sends its own pattern of bursts, and the pattern can be decoded.

**What it teaches.** What a remote control's code looks like as a signal, how a receiver module is wired, and how the
instrument decodes infrared codes into an address and a command. This exercise uses NEC, the format its timing comes from;
the decoder also reads RC-5 and RC-6.

{{ circuit("infrared", "An infrared receiver for remote controls, powered from the supply and ground pins of an Arduino Uno or Nano board. The board runs from a USB power bank. A capacitor sits across the receiver's supply. Channel 1 looks at the receiver's output, and the ground clip goes to the ground wire.") }}

### What you need

{{ bom("infrared") }}

You also need a remote control that sends the NEC format, both probes and the ground clips, as in
{{ ref("practice/building", "How to build a circuit") }}. A short through the instrument and the computer can damage both,
and it is dangerous. The instrument's USB port is not isolated: read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before you connect a computer to anything here.

### Build it

Before you fit a part, follow {{ ref("bench/safe", "Stay safe while you build") }}: the board unplugged from
the computer and from the power bank.

1. Find the receiver's three legs. The data sheet we have is for {{ d.pins_condition }}. Its legs, in order, are
   {{ d.pins }} ({{ d.document }}, page {{ d.pins_page }}). Those are that type's legs, by name, and not necessarily yours:
   the drawing uses the order of the TSOP38238 and the VS1838B, out, ground, supply. A receiver with another print needs
   its own maker's data sheet before you push it in, and this manual does not have that sheet. Do not push it in until
   you know which leg is which.
2. Push the receiver into the breadboard with its legs in three different rows: one for the output, one for the ground
   and one for the supply.
3. Put the board in place, as {{ ref("practice/building#board", "How to build a circuit") }} describes. Join its 5V pin to the
   supply row and its GND pin to the ground row.
4. Lift both meter leads. Select {{ says("DC voltage") }}, and check the three things in {{ ref("dmm-first/battery#check", "Measure a battery") }}. Check that
   the supply row and the ground row read close to 0 V. Then put **C1** between the supply row and the ground row, close to the receiver.
5. If the board is plugged into a computer, unplug it now. No probe goes on while a computer is connected.
6. Clip the channel 1 probe to the output row. Clip the ground clip to the ground row.
7. Connect the USB power bank to the board with its cable. The board's program does not matter for this circuit: it only
   supplies power.

### Measure it

If the meter is still on the screen, lift its leads and press {{ key("MODE") }} to go back to the scope.

1. Set the channel 1 probe to X10, as in {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}. With no remote
   pointed at the receiver, the line is flat, and Auto Setup has nothing to fit. Set the volts per division by hand so
   that the {{ c.supply }} level is on the screen, because Auto Setup needs a moving picture to fit. The output stays high,
   near the supply.
2. Set the time per division to {{ c.division }}, as in {{ ref("scope-controls/horizontal", "Time per division") }}, and the pretrigger
   to {{ c.pretrigger }}, so that the leader is a quarter of the way across the screen and the repeats follow it on the right. A frame takes about {{ c.frame }}. A held key sends the next frame
   {{ c.period_early }} to {{ c.period_late }} after the first one starts. A short repeat is over at {{ c.repeat_end_early }} to
   {{ c.repeat_end_late }} from the first leader; a remote that sends the whole code again is over by {{ c.two_frames }}. One record
   must hold both: {{ c.after_trigger }} lie after the leader. Set the mode to {{ says("Single") }}, as in
   {{ ref("scope-trigger/modes", "Auto, Normal and Single") }}. Set the trigger to channel 1 on the falling edge, at the
   middle of the swing, halfway between the high and low levels. The pretrigger is set in step 2: {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}. To catch the leader alone, a pulse-width
   trigger does the job: polarity negative, time more than {{ c.leader_limit }}, as in
   {{ ref("scope-trigger/advanced", "Pulse width, runt, rise time and video") }}.
3. Read the top line before you make the event. If it reads {{ says("SGL WAIT") }}, the scope is armed. If it reads {{ says("SINGLE") }}
   or {{ says("STOP") }}, press {{ key("HOLD") }} to arm it, and wait until the top line reads {{ says("SGL WAIT") }}. Then point the remote
   at the receiver, press one key and hold it until the repeats show. The scope catches the first
   frame, and the first repeat is in the same record. Zoom in on the captured record to read each frame, as in
   {{ ref("scope-controls/zoom-pan", "Open Zoom & Pan") }}, but skip its first step. The record is already still, and HOLD would arm the scope again, so that the next repeat would replace the capture. Each whole frame starts with a leader: a low burst
   of about {{ c.leader_low }}, then a high space of about {{ c.leader_high }}. These leader and repeat times are NEC's. A short repeat has a shorter space. A remote that sends the whole frame again keeps the ordinary leader. Each bit starts with a burst of about
   {{ c.bit_low }}. Use two cursors on the leader, as in {{ ref("scope-measure/cursors", "Cursors") }}, to read it. Check:
   the leader you measure is close to {{ c.leader_low }} low and {{ c.leader_high }} high. The leader is in the first figure below.
4. Decode the frame. Open the decoder, set the protocol to {{ says("IR remote") }}, and set the channel to channel 1. The same
   setting also reads RC-5 and RC-6 frames, and an RC-5 or mode-0 RC-6 row shows its own address and command: see
   {{ ref("scope-decode/what-decoding", "Open the decoder") }} and {{ ref("scope-decode/others", "The other decoders") }}.
   Each whole frame row shows the address and the command, in hexadecimal. The rows of one held key are in the second figure below. A short repeat shows as a row marked
   repeat, with no bytes. A remote that sends the whole code again shows another whole frame, with the same address
   and command.
5. Save the picture with the decoded rows as a screenshot: {{ ref("files/screenshots", "Screenshots") }}.

{{ figure("ir-leader", "Expected: one frame of a remote's key on channel 1: the leader, a low burst then a high space, then the first bits, with the burst and the space of the first bit marked. Drawn from the NEC timing the section gives, not measured.") }}

{{ figure("ir-rows", "Expected: the decoder's rows for one key held: a whole frame with its address and command in hexadecimal, then repeat rows marked with no bytes. Drawn from the NEC format, not measured.") }}

### When it goes wrong

- **The output never drops low.** The line stays high. Check, in this order: the receiver's supply, that the supply
  row is at {{ c.supply }} and the ground row at zero, and its pins, against the receiver's data sheet; before you
  touch a leg, disconnect every supply the drawing shows, as in {{ ref("bench/safe", "Stay safe while you build") }}.
  Then the line of sight: point a known working NEC remote straight at the receiver from close by, and look for low
  pulses on channel 1. Then the remote: try a second known working one. A line that stays high can have any of these
  causes, and the checks take them one at a time.
- **The decoder shows nothing, although the bursts are on the screen.** Check that the protocol is the infrared one and that
  its channel is channel 1. The decoder reads NEC, RC-5 (and extended RC-5), and RC-6 of mode 0. A remote in another format
  shows only fragment rows, with no address or command, and an RC-6 frame of another mode shows its data as bytes. This
  exercise and its timing are NEC's, so use an NEC remote for it. The decoder's own documentation gives 20 kS/s for RC-6.
- **Only one frame shows, although the key is held.** The record is too short for the next frame, which starts {{ c.period_early }} to {{ c.period_late }}
  after the first. Set the time per division to {{ c.division }}, as in step 2.
- **Decoded rows show a check failure, or the frames do not line up.** The light is too strong or too weak, or the remote's
  batteries are low. Point the remote straight at the receiver, and move the receiver away from lamps and sunlight.
- **The output is noisy even with no remote.** C1 is missing. Before you fit it, disconnect every supply the drawing shows, as in
  {{ ref("bench/safe", "Stay safe while you build") }}. Then put it across the supply, as close to the receiver as you can.

::: {.callout .try}
Hold a key and count the rows in the record. Does your remote send a short repeat, or the whole code again? Why might
a remote choose one or the other?
:::

This circuit has no book citation. For the format and the other decoders, see
{{ ref("scope-decode/others", "The other decoders") }}.
