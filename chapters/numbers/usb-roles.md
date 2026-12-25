{#! sources: course/datasheets.yml (usb20: Universal Serial Bus Specification Revision 2.0, read from usb.org's own bundle: Sections 4.3.1 and 4.4, Table 7-7 in Section 7.3.2 with its Note 2, Sections 7.2.1.3 and 7.2.1.4, each with its printed page); src/usb/instrument/descriptors.cpp (the name of the running configuration, "USBTMC + SCPI serial"); src/usb/descriptors.cpp (the name of the Recovery configuration, "Recovery MSC"); computer/usb-modes (the USB controller setting and the 200/100 profile); scope-controls/performance (the profiles); install/recovery and install/firmware (Recovery starts with F2 and shows its storage as a drive); safety/usb-not-isolated (the cable's rule) !#}
{% set u = ex("ds-usb20") %}
### A host supplies power and starts every exchange

The specification says that {{ u.host_supplies }} (Section 4.3.1, Power Distribution, page {{ u.host_supplies_page }}). It also says that {{ u.host_initiates }} (Section 4.4, Bus Protocol, page {{ u.host_initiates_page }}). So the computer is the host: it starts each transfer, and the instrument answers when it is asked.

{{ figure("numbers-usb-roles", "The host and the device joined by the cable: the host's power on the cable, the host's request, the device's answer. A power bank below, which gives power only. Drawn from the specification's roles, not measured.") }}

A socket that can take either role chooses it by its ID lead, as the USB On-The-Go supplement describes, which this section does not read. The instrument's running firmware presents itself as a device: the name of its configuration, "USBTMC + SCPI serial", is in the firmware's source.

### A charger's port and a host's port

Both put power on the cable: a host's port and a charger's port are each a source of the cable's 5 V. They differ in what the port does with the data lines. The host starts every exchange; a charger has no exchange to start. The specification names no charger at all, so this section says nothing about a bank's data lines, and makes its point with the bank's 5 V alone.

### Measure it

The board and the instrument are never connected to the computer and the bank at once. Part A uses the board, and Part B the instrument.

**Part A: the 5 V on the bank.**

A1. Take the board off the computer. Connect a USB power bank to its USB socket. Set the meter to DC volts, put the black lead on GND and the red lead on the board's 5V pin, and read.

We have not done Part A: this is what it would show, not a measurement.

**Part B: what the instrument shows.**

B1. Take every probe and meter lead off the instrument. Set its USB controller to Enabled, and its performance profile to 200/100, as {{ ref("computer/usb-modes", "The three choices") }} and {{ ref("scope-controls/performance", "Performance profiles") }} say: USB data works only in that profile.

B2. Connect the instrument to the computer by its cable. The computer lists an instrument-control device and a serial port, as the running firmware's configuration says.

B3. To see its storage as a drive, start Recovery: hold {{ key("F2") }} while the instrument starts ({{ ref("install/recovery", "Start Recovery") }}). Only in Recovery is the storage listed as a drive.

We have not seen what a computer lists for the instrument: {{ ref("computer/usb-modes", "USB modes") }} does not say it, so the names in step B2 are the firmware's, not a listing we have read.

**Check.** Part A: the reading should lie within the low-power port band, {{ u.vbus_low_power_port }}. We take this band rather than the high-power one, {{ u.vbus_high_power_port }}, because it is the wider of the two: a reading outside it is outside both, so it is a fault whichever the bank offers. Both bands are for the port of a host or a hub, and the bank is not described, so they are a yardstick for the bank, not its rule. The reading is taken at the board's 5V pin, not at the receptacle the table names, so this checks the rail and not the plug. Part B: with the instrument running normally, the computer lists the instrument-control device and the serial port and no drive. A drive after step B2 means Recovery is running; restart the instrument and do step B2 again.

The cable's rule holds throughout: while the cable is in, every ground clip is a wire to the computer ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}), so no probe is clipped to the circuit while the cable is connected.

### In the instrument

{% if board.inside is defined %}The USB socket and its controller are the USB block of the drawing ({{ ref("inside/blocks", "How the parts work together") }}). The running firmware and Recovery present themselves under the two configuration names given above, and the choice of controller is the one in {{ ref("computer/usb-modes", "The three choices") }}.{% else %}We have not examined the inside of the ZT-703S.{% endif +%}

**Read more.** {{ book() }}.
