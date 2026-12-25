{#! sources: jargon boxes of every chapter; board:inside !#}
Every term this manual explains in a box, in alphabetical order. Each term links to the section where it is explained.

{% if board.inside is defined %}
18650
:   A size code printed on a cylindrical cell. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}
{% endif %}

4-20 mA loop
:   A current loop in which a transmitter reports its reading as a current between 4 and 20 mA, where 4 mA is the bottom of its span and 20 mA the top; the meter shows that current as a percentage or a value in units you choose. {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}

Absolute maximum
:   The highest figure a maker gives for a part, beyond which the part may be damaged. It is not a range to work in. {{ ref("chips/inside", "What is inside a chip") }}

AC
:   Short for alternating current: a current that changes direction many times a second, like the mains. An AC voltage changes its polarity in the same way. {{ ref("dmm-first/battery", "Measure a battery") }}

AC coupling
:   The coupling mode that blocks the steady part of a signal, so only the part that changes is drawn. {{ ref("scope-controls/vertical", "Volts per division") }}

AC peak
:   In the manufacturer's input limits, written DC+AC peak: the voltage at its farthest from zero, at any instant. Take the highest and the lowest voltage the signal reaches, spikes included, leave off the minus sign, and use the larger. It is never less than the number a multimeter shows for the same AC voltage, its RMS, and for a sine wave it is larger. {{ ref("safety/limits", "What the inputs can take") }}

{% if board.inside is defined %}
Access point
:   A Wi-Fi network that a device makes itself, so that other devices join it directly. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

Accuracy
:   A figure written ±(0.5%+3) means the true value is within 0.5 % of the number you see, plus 3 steps of its last digit. {{ ref("reference/specifications", "Specifications") }}

{% if board.inside is defined %}
acknowledge
:   A reply that says a message was received. Without it, the sender cannot tell whether it arrived. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Across
:   Between two points, with the meter's leads on them. Across a part means across its two ends. {{ ref("electricity/series-parallel", "Series and parallel") }}

ADC
:   The analog-to-digital converter: the part of the instrument that turns a voltage into a number. Each converter takes its own samples, and interleave merges them. {{ ref("settings/device/performance/interleave-ch1", "Interleave CH1") }}

ADC code
:   One step of the converter's number scale. The converter turns the voltage into a number, and the number is counted in codes. {{ ref("settings/device/scope-calibration/gain/expected-span", "Expected span") }}

{% if board.inside is defined %}
alternate function
:   A second use of a processor pin, chosen by a setting. The same pin can carry a serial link, a timer or a converter's signal, instead of plain input or output. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Ampere
:   The unit of current, written A. One ampere is one coulomb of charge passing a point each second. {{ ref("electricity/current", "Charge and current") }}

Amplifier
:   A circuit whose output is a bigger copy of its input, with the extra power taken from its supply. {{ ref("switching/amplifier", "What gain is") }}

{% if board.id == "zt706s" %}
Amplitude
:   The height of the wave, from its lowest point to its highest, set in volts. The amplitude on the screen is the module's nominal figure.{% if board.observed is defined and board.observed.generator_sine is defined %} A 1 kHz sine from one ZT-706S, set to {{ board.observed.generator_sine.setting }}, read {{ board.observed.generator_sine.peak_to_peak }} peak to peak on a second ZT-706S, with only that instrument's probe as the load: what one instrument showed, not a specification.{% endif %} {{ ref("generator/level-module", "Output level") }}
{% endif %}

{% if board.inside is defined %}
analog
:   A lead setting: the lead is connected to an analog block of the processor, not to its digital input and output. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Anode
:   The lead of a diode at the end without the stripe. The name stays with the lead whichever way the diode is connected. Current flows through the diode from the anode to the cathode, when the anode is the more positive. {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}

Armature
:   The movable iron part of a relay. The coil pulls it, and it moves the contacts. {{ ref("parts/relay", "The relay") }}

Astable
:   Said of a circuit that switches back and forth by itself, with no outside trigger, such as the 555's connection that runs freely. {{ ref("time/timer", "The 555 timer") }}

Auto Setup
:   The oscilloscope's one-press setting that fits the picture to the signal. {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}

{% if board.inside is defined %}
backup domain
:   The part of the processor that keeps running from a small backup supply when the main supply is off, so that it can keep a few values. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Base
:   The leg of a bipolar transistor that a small current goes into to control a larger one between the collector and the emitter. {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Baseband
:   The pulses alone, as a receiver module gives them. {{ ref("scope-decode/dcf77", "The DCF77 time signal") }}

Battery
:   Several cells joined to give more voltage or more current; a 9 V block is a battery. In everyday speech, a single cell too. {{ ref("parts/cell", "Cells and batteries") }}. Six AA or AAA cells in series are a battery in the same sense, and this manual's 9 V battery is either six such cells or a 9 V block: {{ ref("bench/supply", "Power for a circuit") }}.

Baud
:   The speed of a serial line: how many signal steps it sends per second. On a UART line each step is one bit. Each character also has a start bit and a stop bit, so a character takes more steps than its data bits. The usual values include 9600 and 115200. {{ ref("scope-decode/uart", "Serial (UART)") }}

Bias
:   The steady voltage at a transistor's input that holds it between fully on and fully off, so that a wave can swing both ways around it. {{ ref("switching/amplifier", "What gain is") }}

Bipolar transistor
:   A transistor of two junctions back to back with three legs, the base, the collector and the emitter. A small base current lets a larger collector current pass. {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Block diagram
:   A drawing of boxes and lines: each box is a group of parts that does one job, and each line is a signal that passes between them. {{ ref("chips/inside", "What is inside a chip") }}

Bluetooth LE
:   A short-range radio standard for low-power links. The module offers it for remote control, next to Wi-Fi. {{ ref("mods/wireless", "What it is and what it gives") }}

BMP
:   An older picture format that the viewer can still open. {{ ref("files/screenshots", "Screenshots") }}

Bond wire
:   A fine wire that joins a pad on a chip's die to a lead of its frame. {{ ref("chips/inside", "What is inside a chip") }}

{% if board.inside is defined %}
boot select
:   The setting that tells the processor where to start on power-up: from its own program memory, or from the bootloader. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Bootloader
:   A small program that runs first when you switch something on, and decides what runs next. {{ ref("install/recovery", "Step 1: install Recovery") }}

Break (SDI-12)
:   A long pulse, at least 12 ms on SDI-12, that wakes the sensors. {{ ref("scope-decode/sdi-12", "SDI-12") }}

{% if board.inside is defined %}
Breaking capacity
:   The largest current a fuse can interrupt at its rated voltage. Catalogues mark a high one H and a low one L. {{ ref("opening/fuse-choice", "Choose a fuse") }}
{% endif %}

Breakpoint
:   A place in a program at which a debugger stops the processor, so that its state can be looked at. {{ ref("mods/wireless-pins", "Job two: the programmer") }}

Build (a program)
:   To turn source code into the files a chip runs. {{ ref("mods/gd32", "Another processor: the GD32H737") }}

{% if board.id == "zt703s" %}
Burst
:   A few cycles of a wave followed by a pause, repeated as a group. {{ ref("generator/sweep-burst", "Sweeps and bursts") }}
{% endif %}

Bus
:   The wire, or set of wires, that carries the data. {{ ref("scope-decode/what-decoding", "What a decoder does") }}

{% if board.inside is defined %}
Button top
:   An 18650 cell with a raised button on its plus end, like the one in our instrument. A flat top has no button and is shorter. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}
{% endif %}

Buzzer
:   A part that makes a tone from an electrical signal. An active buzzer has its own oscillator and needs a steady voltage; a passive one needs a signal that pulses or oscillates. {{ ref("parts/sound", "Buzzers, speakers and microphones") }}

Capacitance
:   How much charge a capacitor holds for each volt across it, measured in farads. {{ ref("parts/capacitor", "The capacitor") }}

Capacitor
:   A part that stores electric charge between two plates and gives it back. It passes a change and blocks a steady voltage. {{ ref("parts/capacitor", "The capacitor") }}

Capacity
:   How much charge a cell delivers before its voltage falls to a stated end voltage, measured in milliamp-hours (mAh) or amp-hours. It depends on the load. {{ ref("parts/cell", "Cells and batteries") }}

Carrier (infrared)
:   The frequency at which a remote control switches its infrared light on and off. A receiver listens for one carrier and ignores the rest. {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}

Carrier (radio)
:   A steady high-frequency wave that a transmitter switches or weakens to send data. {{ ref("scope-decode/dcf77", "The DCF77 time signal") }}

Cathode
:   The lead of a diode at the end with the stripe. The name stays with the lead whichever way the diode is connected. {{ ref("dmm-functions/continuity-diode", "Continuity and diode test") }}

CCC (common command code)
:   Common command code, a command every I3C device understands. {{ ref("scope-decode/i3c", "I3C") }}

{% if board.inside is defined %}
Cell
:   One electrochemical unit that stores charge. A battery is one cell or several cells in a case. {{ ref("opening/cell", "Replace the cell") }}
{% endif %}

Ceramic resonator
:   A part that sets a clock's frequency in the same circuit as a crystal, with a looser tolerance than a crystal's. {{ ref("time/crystal", "The crystal and the ceramic resonator") }}

Charge
:   A property of matter. Electrons carry negative charge, and atoms that lack electrons carry positive charge. Charges of one sign repel each other. {{ ref("electricity/current", "Charge and current") }}

{% if board.inside is defined %}
Charge voltage
:   The voltage a charger holds a lithium cell at when the cell is full. Each cell has its own figure, given in its data sheet, and the charger has to match it. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}
{% endif %}

{% if board.inside is defined %}
checksum byte
:   A byte added to a message, computed from the other bytes, so that the receiver can tell whether the message arrived unchanged. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

{% if board.inside is defined %}
Chip
:   In this manual, a part in a package with leads, such as the parts listed in {{ ref("inside/parts", "What is on the board") }}.
{% endif %}

{% if board.inside is defined %}
chip select
:   A lead that selects one chip on a shared bus. Each chip has its own: a chip listens while its chip select is held low, and ignores the bus while it is high. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Circuit drawing
:   A drawing of how the parts of a circuit are joined, with a symbol for each part and a line for each wire; also called a schematic. It does not show where the parts sit. {{ ref("electricity/drawings", "How a circuit drawing is read") }}

cJTAG
:   Compact JTAG, the two-wire form of the JTAG test port, TCKC and TMSC. {{ ref("scope-decode/debug-ports", "SWD and cJTAG") }}

Clipping
:   The flattening of a wave's tops or bottoms where a circuit cannot follow it any further, such as an amplifier's output at its supply. {{ ref("switching/amplifier", "What gain is") }}

CMSIS-DAP
:   The standard language that many debugging probes speak to a computer. OpenOCD can speak it. {{ ref("mods/wireless-pins", "Job two: the programmer") }}

Coil
:   A length of wire wound into turns, which opposes a change in the current through it and stores energy in a magnetic field; also called an inductor. {{ ref("parts/coil", "The coil") }}

Cold junction
:   The place where the probe's wires meet the instrument's own terminals. That point is also a junction of two metals, and it has a temperature too. {{ ref("dmm-functions/temperature", "Temperature") }}

Collector
:   The leg of a bipolar transistor that the larger current enters (for an NPN). {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Colour code
:   The bands on a leaded resistor, each colour a digit, a multiplier or a tolerance. {{ ref("parts/resistor-codes", "Reading a resistor's value") }}

Common point
:   The point in a circuit that voltages are counted from, and the one the black lead stays on. It is also called ground or 0 V. {{ ref("electricity/voltage", "Voltage: a difference between two points") }}

Comparator
:   A circuit that compares two voltages and says which is higher: its output is high on one side of the level and low on the other. {{ ref("switching/comparator", "Switching levels, and hysteresis") }}{% if board.inside is defined %} The instrument's processor has comparators among its built-in blocks: {{ ref("inside/leads", "The processor's leads") }}.{% endif +%}

Conductor
:   A material, usually metal, that lets current pass through it with little resistance. {{ ref("parts/wire", "Wire, cable and connectors") }}

Connector
:   A part that joins wires to a circuit or to another wire, and parts them again. {{ ref("parts/wire", "Wire, cable and connectors") }}

Contact bounce
:   The open and close of a switch's contacts several times when they are pressed or released, before they settle. {{ ref("parts/switch", "Switches and push buttons") }}

Continuity
:   A path of low resistance between two points, and the meter's test for one: it beeps when the resistance between its tips is below a threshold, so a beep means a path and silence means a break or a resistance too high to beep, and its ohms show the resistance. {{ ref("electricity/resistance", "Resistance and Ohm's law") }} {{ ref("dmm-functions/continuity-diode", "Continuity") }}

{% if board.inside is defined %}
control word
:   A group of bits that the firmware writes to set the meter's range and channels, the supplies and the generator bit, and to hold the power on. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

{% if board.inside is defined %}
core clock
:   The clock of the processor's main core. The other clocks are divided from it. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Coulomb
:   The unit of charge, written C. One coulomb is the charge that one ampere carries past a point in one second. {{ ref("electricity/current", "Charge and current") }}

Counter
:   A circuit, or a part of a chip, that counts edges. Counted over a known time, the edges give a frequency. {{ ref("time/counting", "Counting and dividing") }}

Cp
:   The room between two limits divided by six standard deviations. It says whether the spread of the parts is narrow enough, wherever its middle lies. {{ ref("dmm-tools/qc-statistics", "The statistics of a check, and its files") }}

Cpk
:   The distance from the mean to the nearer limit divided by three standard deviations: like Cp, but lower when the parts are off centre. {{ ref("dmm-tools/qc-statistics", "The statistics of a check, and its files") }}

CRC32
:   A checksum: a short number computed from a file, so that a copy which differs from the original shows up. Recovery uses it to see that the file is complete. {{ ref("install/firmware", "Step 2: install the firmware") }}

{% if board.inside is defined %}
Cross-head
:   A screw head with a cross-shaped recess; Phillips is one kind. All the screws of the ZT-706S we took apart are {{ board.inside.case.screw_head }}. {{ ref("opening/before", "Before you open it") }}
{% endif %}

{% if board.inside is defined %}
Crystal
:   A quartz part that vibrates at the frequency printed on it, and is used as a clock reference. Its marking gives the frequency. {{ ref("inside/parts", "What is on the board") }}
{% endif %}

Current
:   Charge that moves. The current through a point is the charge that passes that point each second, written I. {{ ref("electricity/current", "Charge and current") }}

Current clamp
:   A tool whose jaws close around one wire and sense the current in it without touching the metal. {{ ref("dmm-functions/clamp", "Current with a clamp") }}

Current divider
:   Two resistors in parallel share a current in inverse proportion to their resistances: the smaller resistor takes the larger share. {{ ref("analysis/dividers", "The divider for voltage and for current") }}

Cutoff
:   On a low-pass filter, the point where the gain has fallen by 3 dB, also called the −3 dB point. Below it the filter passes most of the signal. {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}

{% if board.inside is defined %}
DAC
:   Digital-to-analog converter: a circuit that turns a number into a voltage. Here it sets the trigger level. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

{% if board.id == "zt703s" %}
DAC code
:   A step number for the digital-to-analog converter that makes the output. Code 0 is the lowest step and code 4095 the highest. {{ ref("generator/level-dac", "Output level") }}
{% endif %}

{% if board.id == "zt703s" %}
DAC min and DAC max
:   The lowest and the highest code of a Custom level, which set the range the output moves over. {{ ref("generator/level-dac", "Output level") }}
{% endif %}

Data recorder
:   On SDI-12, the box that wakes the sensors and asks them. {{ ref("scope-decode/sdi-12", "SDI-12") }}

Data sheet
:   The maker's document for a part. It gives the ratings and figures, each with the conditions it holds under and its page. {{ ref("chips/datasheet", "How a data sheet is read") }}

dBFS
:   A scale of strength measured downwards from the largest signal the instrument can record, which is 0. {{ ref("scope-measure/math-fft", "MATH and FFT") }}

dBm
:   A power level in decibels, compared with one milliwatt. The meter shows the level of an AC voltage across a 50 Ω reference. {{ ref("dmm-functions/ac-voltage#dbm", "The level in dBm") }}

dBu
:   A level in decibels measured against 0.775 V RMS. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

dBV
:   A level in decibels measured against 1 V RMS. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

DC
:   Short for direct current: a current that flows in one direction only. A DC voltage keeps the same polarity, like a battery's, and DC volts is the meter function that measures it. Batteries, USB power and most electronics give or use DC. {{ ref("dmm-first/battery", "Measure a battery") }}

DC coupling
:   The coupling mode that shows all of a signal, including any steady voltage it sits on. {{ ref("scope-controls/vertical", "Volts per division") }}

DC offset (DC component)
:   The average voltage of a wave over one whole cycle, above or below 0 V: the steady part the wave rides on, and the part that AC coupling takes away. For a wave that has the same shape above and below its middle, such as a sine, it is halfway between the lowest and the highest point. For a pulse it is not. {{ ref("practice/pwm#average", "A voltage made from pulses") }}

DCF77
:   The German radio time signal on 77.5 kHz that European radio clocks set themselves by. {{ ref("scope-decode/dcf77", "The DCF77 time signal") }}

Debug port
:   A few pins through which a programmer loads, stops and reads a processor. {{ ref("scope-decode/debug-ports", "SWD and cJTAG") }}

Decibel (dB)
:   A way of writing a ratio of two voltages: twenty times the logarithm of the ratio. 0 dB means the two are the same size. {{ ref("switching/amplifier", "What gain is") }}

Decompress
:   Unpacking a compressed file so its original contents come back. {{ ref("files/captures", "Saving waveforms") }}

Delay label (D)
:   The time from the trigger, shown on the plot while the view is moved away from the trigger. {{ ref("scope-controls/zoom-pan", "Zoom and pan") }}

Demodulator
:   The part of an infrared receiver that takes the burst out of the carrier, so that the output follows the remote control's bursts. {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}

Density
:   How often each place on the grid was reached in recent records, drawn as shading on the trace (off by default). {{ ref("scope-controls/trace", "How the trace is drawn") }}

Derivative
:   How fast a signal rises or falls: the slope of its trace, in volts per second. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

Die
:   The small square of silicon inside a chip's package, on which its parts are made. {{ ref("chips/inside", "What is inside a chip") }}

Dielectric
:   The insulator between the two plates of a capacitor. The kinds of capacitor, ceramic, film and electrolytic, are named after it. {{ ref("parts/capacitor", "The capacitor") }}

Digits
:   The units of the last digit the screen shows. On a reading of 12.345 V the last digit is thousandths of a volt. {{ ref("dmm-tools/hold", "The four HOLD modes") }}

Diode
:   A part that passes current in one direction only. Current goes in at its anode and out at its cathode. {{ ref("semiconductors/diode", "The diode") }}{% if board.inside is defined %} What one in the instrument's supply does to a reading: {{ ref("mods/wireless-supply", "Check the reading a second way") }}.{% endif +%}

DIP
:   A dual in-line package: a chip with two rows of leads, one along each long side, that fits a breadboard. The DIP-8 has eight leads. {{ ref("chips/pins", "How the leads of a chip are counted") }}, {{ ref("chips/packages", "Packages") }}

Discharge
:   Letting the charge a capacitor holds leave it, so it is no longer charged. {{ ref("dmm-functions/capacitance", "Capacitance") }}

{% if board.inside is defined %}
DMA
:   Direct memory access: a circuit that copies data between a peripheral and memory, so that the processor does not handle each item. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

{% if board.inside is defined %}
DMA unit
:   A block of the processor that copies data between memory and a peripheral while the program does other work. {{ ref("mods/wireless-pins", "Job one: the link") }}
{% endif %}

Doping
:   Adding a trace of another element to silicon, so that it carries current by electrons (n-type) or by holes (p-type). {{ ref("semiconductors/what", "What a semiconductor is") }}

Drain
:   The leg of an N-channel field-effect transistor that the current enters, through the channel to the source. {{ ref("semiconductors/fet", "The field-effect transistor") }}

{% if board.inside is defined %}
drive strength
:   A pin setting for how much current the output can supply, and how fast it changes. The speed settings run from low to very high. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Drop-out
:   The least that a linear regulator's input must stay above its output for the output to be held. {{ ref("power/regulator", "The linear regulator") }}

Duty
:   The width of a pulse as a share of its period: the width divided by the period. {{ ref("signals/pulses", "A pulse and its four numbers") }}

Dynamic address
:   An address the bus controller gives a device after power-up, instead of one fixed in the chip. {{ ref("scope-decode/i3c", "I3C") }}

E series
:   The standard series of values in which resistors are made: E12 has twelve values in each power of ten, E24 has twenty-four, E96 ninety-six. {{ ref("parts/resistor-codes", "Reading a resistor's value") }}

Earth
:   The protective wire of a building's mains wiring. It is not the common point of a circuit. {{ ref("electricity/ground", "Ground, common and earth") }}

Electrolytic
:   A capacitor in a small can, with a stripe on its minus side and a longer plus leg, made for a large capacitance. It must be fitted the right way round. {{ ref("parts/capacitor", "The capacitor") }}

Electron
:   A particle that carries negative charge. In a metal wire the electrons carry the charge, and they move from minus to plus. {{ ref("electricity/current", "Charge and current") }}

Emitter
:   The leg of a bipolar transistor that the larger current leaves (for an NPN). {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Envelope (of a carrier)
:   The outline of a carrier's strength, the pulses with the carrier taken out. {{ ref("scope-decode/dcf77", "The DCF77 time signal") }}

Envelope (trace style)
:   A trace style that draws the highest and the lowest sample in each column of the grid as a band. {{ ref("scope-controls/trace", "How the trace is drawn") }}

{% if board.inside is defined %}
ESP32
:   A family of processors with Wi-Fi and Bluetooth built in. The Wireless Module carries one of two of them. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

{% if board.inside is defined %}
esptool
:   The program that writes a firmware file into a module's flash memory, over its USB serial port. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

Event band
:   The percentage a reading may move from its reference before event mode writes a new row. {{ ref("dmm-tools/logging", "Logging to a file") }}

Event mode (session log)
:   A session mode in which a row is written only when the reading moves beyond the event band, and nothing while it stays inside. {{ ref("dmm-tools/logging", "Logging to a file") }}

exposed-pad package
:   A chip package with a flat metal pad under its body. The pad is soldered to the board to carry heat and to connect to ground. {{ ref("mods/charger", "A charger that stops at 4.2 V") }}

{% if board.inside is defined %}
EXTI
:   External interrupt: a lead set so that a change on it makes the processor stop what it is doing and run a short routine at once. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Eye diagram
:   A picture of a digital line in which thousands of bits are laid over each other. An open space in the middle means that a receiver can tell high from low. {{ ref("scope-measure/eye", "The eye diagram") }}

F2 priority
:   A setting that makes a press of F2 from another group start on a chosen function of the resistance group, even when Remember function is on. {{ ref("dmm-tools/function-keys", "What F2 and F4 offer") }}

Factory block
:   The first 128 KiB of the processor's own memory. It holds the factory bootloader and this unit's calibration and settings. {{ ref("install/back-to-stock", "Going back to the factory firmware") }}

Factory firmware
:   The firmware the instrument came with. {{ ref("install/before", "Before you start") }}

Fall time
:   The time an edge takes to fall from nine tenths of the height back to a tenth of it. {{ ref("signals/pulses", "A pulse and its four numbers") }}

FAT
:   The kind of file system this instrument uses. {{ ref("install/empty-drive", "If the drive looks empty") }}

FFT
:   The calculation that finds the frequencies in a waveform. {{ ref("scope-measure/math-fft", "MATH and FFT") }}

Field-effect transistor
:   A transistor with an insulated gate: a voltage on the gate relative to the source makes a channel between the drain and the source conduct. {{ ref("semiconductors/fet", "The field-effect transistor") }}

File system
:   The bookkeeping on a drive that says which files are where. {{ ref("install/empty-drive", "If the drive looks empty") }}

Firmware
:   The program stored inside an instrument that makes it work. {{ ref("install/before", "Before you start") }}

{% if board.inside is defined %}
Flash
:   A kind of memory that keeps its contents when the power is off. Its contents are written and erased in blocks. {{ ref("mods/wireless-wires", "What you need") }}
{% endif %}

Flat cable
:   Several wires side by side in one flat sheath. {{ ref("parts/wire", "Wire, cable and connectors") }}

{% if board.inside is defined %}
Flat top
:   A cylindrical cell whose plus end has no raised button. It is shorter than a button top of the same size code. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}
{% endif %}

Floating
:   Said of an input that nothing drives or holds. It is neither high nor low, and its level can change from one moment to the next. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}

Flux
:   A substance that cleans metal and helps solder flow onto it. {{ ref("mods/wireless-wires", "What you need") }}

Forward current
:   The current through a diode or an LED in the direction it lets pass. {{ ref("semiconductors/led", "The light-emitting diode") }}

Forward voltage
:   The voltage a diode needs across it in order to conduct, with the current passing the way the diode allows. {{ ref("semiconductors/diode", "The diode") }}

FPS
:   Frames per second: how many times the screen is redrawn each second. {{ ref("settings/display/status-bar/top-bar-counter", "Top bar counter") }}

{% if board.inside is defined %}
frame buffer
:   A part of memory that holds one whole picture, which the display controller reads out line by line. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Frequency
:   How many complete waves happen in one second. It is one divided by the period. {{ ref("scope-first/what-it-shows", "What the grid means") }}

Frequency divider
:   A counter that gives one output edge for every so many input edges, so its output's frequency is the input's divided by that number. {{ ref("time/counting", "Counting and dividing") }}

{% if board.id == "zt703s" %}
Full scale
:   The voltage that the ZT-703S DAC gives at code 4095, set by you from a measurement; the volts on the screen follow from it and are estimates until then. {{ ref("generator/level-dac", "Output level") }}
{% endif %}

Fundamental
:   The lowest frequency of a repeating signal; its harmonics are two, three and more times that frequency. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

Fuse
:   A part that melts and opens the path when too much current flows. {{ ref("safety/current-jacks", "The current jacks") }}

Gain
:   How much bigger or smaller the output is than the input. The plot measures it in decibels (dB), and 0 dB means the output is the same size as the input. {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}

Gain (calibration)
:   How the instrument turns the converter's numbers into volts. A gain correction makes one range read a known voltage correctly. {{ ref("settings/device/scope-calibration/gain/channel", "Channel") }}

Gain (transistor)
:   The ratio of a bipolar transistor's collector current to its base current. {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Gate
:   The control leg of a field-effect transistor. A voltage on it, measured from the source, opens or closes the channel between the drain and the source. {{ ref("semiconductors/fet", "The field-effect transistor") }} Also the control leg of a thyristor or a triac, where a small voltage or pulse switches the part on. {{ ref("semiconductors/older", "Older switching parts") }}

{% if board.inside is defined %}
good instrument
:   The ZT-706S that is known to work, used to compare readings with the unit. {{ ref("faults/order", "Two instruments, and the order of work") }}
{% endif %}

{% if board.inside is defined %}
GPIO
:   General-purpose input and output: a chip pin that the program switches on or off, or reads. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

Ground
:   The point that voltages in a circuit are measured from. On this instrument it is the ground clip of each probe and the generator's ground terminal, all joined inside. It is not the same as earth, the protective wire of a building's mains wiring. {{ ref("safety/mains", "Mains electricity") }}

Gzip
:   The compression used for .GZ files. Most computers can unpack one with a standard tool. {{ ref("files/captures", "Saving waveforms") }}

Harmonic
:   A tone at two, three, four or more times the frequency of the fundamental. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

Henry
:   The unit of inductance, written H. A coil of one henry has one volt across it when the current through it changes at one ampere each second. {{ ref("parts/coil", "The coil") }}

HEX file
:   A file holding programs together with the addresses they go to. {{ ref("mods/gd32", "Another processor: the GD32H737") }}

Hexadecimal
:   A way of writing a byte with two characters, from 00 to FF. 41 in hex stands for the letter A in the common ASCII code. {{ ref("scope-decode/what-decoding", "What a decoder does") }}

High-pass filter
:   A filter that lets fast changes through and weakens the steady level and slow drift. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

Histogram
:   A bar chart of how many values fall in each of a row of narrow intervals. {{ ref("dmm-tools/qc-statistics", "The statistics of a check, and its files") }}

Hold time
:   How long the data stays steady after the clock edge that reads it. {{ ref("scope-measure/eye-settings", "Eye diagram: the clock, the window and the masks") }}

Hole
:   A gap in silicon where an electron is missing. A neighbouring electron can step into it, so the hole moves the other way, as if it were a positive charge. {{ ref("semiconductors/what", "What a semiconductor is") }}

Hostname
:   The name a device goes by on a network. The Wireless Module's is `openosc` until you change it. {{ ref("settings/wireless-module", "Wireless Module") }}

Hot-Join
:   A device announcing that it has just joined the bus. {{ ref("scope-decode/i3c", "I3C") }}

{% if board.inside is defined %}
HSE
:   High-speed external clock: the clock made from the crystal or oscillator outside the processor. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Hysteresis
:   Two switching levels instead of one, one for a rising input and one for a falling one, so that noise near the level does not make the output chatter. {{ ref("switching/comparator", "Switching levels, and hysteresis") }}{% if board.inside is defined %} The instrument's battery gauge has one: {{ ref("faults/power", "Power, start and charging") }}.{% endif +%}

I3C
:   The newer two-wire sensor bus (SDA, SCL), faster than I2C, with addresses handed out at start-up. {{ ref("scope-decode/i3c", "I3C") }}

Impedance
:   The opposition a part gives to a signal that changes, measured in ohms. A speaker's impedance is written in ohms. {{ ref("parts/sound", "Buzzers, speakers and microphones") }}

In-band interrupt
:   A device asking for attention over the data line. {{ ref("scope-decode/i3c", "I3C") }}

Inductance
:   How strongly a coil opposes a change in its current, measured in henries. {{ ref("parts/coil", "The coil") }}

Inductor
:   Another name for a coil. {{ ref("parts/coil", "The coil") }}

Infrared receiver
:   A module with a photodiode, an amplifier and a demodulator in one case. Its output is low while a burst of a remote control's carrier arrives, and high between bursts. {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}

Inner resistance
:   The resistance inside a source, which the current passes through whatever you connect to it. It is why a battery's voltage sags when it delivers a large current. {{ ref("electricity/short-open", "A short circuit and an open circuit") }}

Input
:   A pin the chip reads. It takes almost no current, and it reads the voltage on it as high or low. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}

Insulator
:   A material that does not let current pass. It keeps the current on its way in a wire. {{ ref("parts/wire", "Wire, cable and connectors") }}

Integral
:   The running total of a signal over time: the area under its trace, in volt-seconds. MATH counts it from the left edge of the screen. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

Interval mode (session log)
:   A session mode in which each row covers a fixed period, such as one second, and holds the count, first, last, minimum, maximum and average of the readings in it. {{ ref("dmm-tools/logging", "Logging to a file") }}

Isolated
:   Two things are isolated when no current can pass directly between them. This instrument's measurement side and its USB side are not. {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}

{% if board.inside is defined %}
JEDEC ID
:   The three bytes that a memory chip gives when asked: its maker's code, its kind and its size. {{ ref("mods/flash", "A larger storage chip") }}
{% endif %}

Jitter
:   How far the edges of a signal come from the moment they should come. {{ ref("scope-measure/eye", "The eye diagram") }}

Joint
:   {% if board.inside is defined %}\(1) {% endif %}A dot in a circuit drawing where lines meet: the lines are joined there. Lines that cross with no dot are not joined. {{ ref("electricity/drawings", "How a circuit drawing is read") }}{% if board.inside is defined %} (2) The place where a part's lead is soldered to a pad or a track, so that the two are electrically joined. {{ ref("mods/wireless-fit", "Make the joints") }}{% endif +%}

Joule
:   The unit of energy, written J. One joule is the energy of one watt used for one second. {{ ref("electricity/power", "Power in a resistor") }}

Kirchhoff's first law
:   The currents flowing into a joint add up to the currents flowing out of it. {{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}

Kirchhoff's second law
:   Round any loop, the voltages add up to zero: the drops across the parts add up to the voltage of the source. {{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}

{% if board.inside is defined %}
latch pulse
:   A short pulse on a line that tells a latch to copy its inputs and hold them. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Latching
:   Said of a relay that stays in its last position after its coil current stops. A set signal sets it and a reset signal resets it. {{ ref("parts/relay", "The relay") }}

Lead
:   A metal wire on a package or a part, which carries the signal to or from the part; on a chip it is also called a pin. {{ ref("chips/packages", "Packages") }}{% if board.inside is defined %} The leads of the instrument's chips: {{ ref("inside/blocks", "How the parts work together") }}.{% endif +%}

Lead 1
:   The first lead of a chip, found from its mark. The other leads are numbered from it, anticlockwise seen from above. {{ ref("chips/pins", "How the leads of a chip are counted") }}

Lead frame
:   The metal strip inside a package that carries a chip's die and joins its bond wires to the leads. {{ ref("chips/inside", "What is inside a chip") }}

LED
:   A light-emitting diode: a diode that gives light when current passes through it in its forward direction. {{ ref("semiconductors/led", "The light-emitting diode") }}

Linear
:   A taper in which the wiper's resistance changes in step with the turn of the knob. The kit's potentiometer is linear. {{ ref("parts/potentiometer", "The potentiometer") }}

Linear regulator
:   A part that holds its output at one voltage by dropping the difference between its input and its output across itself, as heat. {{ ref("power/regulator", "The linear regulator") }}

Lithium-ion
:   The chemistry of the rechargeable cell in the instrument and of most rechargeable cells in portable equipment, with a nominal voltage of 3.6 V or 3.7 V. It must be charged to the voltage its maker states. {{ ref("parts/cell", "Cells and batteries") }}

Live
:   A point that has a voltage on it, measured from ground. {{ ref("safety/mains", "Mains electricity") }}

Load
:   Anything connected to two points that takes current from them: a resistor, a circuit, a meter. {{ ref("analysis/thevenin", "One source and one resistance in place of a network") }}

Logarithmic
:   A taper in which the resistance changes unevenly with the turn, as a volume control needs. {{ ref("parts/potentiometer", "The potentiometer") }}

{% if board.id == "zt703s" %}
Logarithmic sweep
:   A sweep in which the frequency rises by the same ratio each moment, not by the same amount. {{ ref("generator/sweep-burst", "Sweeps and bursts") }}
{% endif %}

Low-pass filter
:   A filter that lets slow changes through and weakens fast ones. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

LQFP100
:   A flat square chip package with 100 leads, 25 on each side. {{ ref("mods/gd32", "Another processor: the GD32H737") }}

{% if board.inside is defined %}
LTDC
:   The processor's display controller: the block that sends picture data to a colour display. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

{% if board.inside is defined %}
MAC address
:   The hardware address that a network card carries, unique to that card. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

mAh
:   Milliamp-hour: the charge a current of one milliamp carries in one hour. The unit of a cell's capacity. {{ ref("parts/cell", "Cells and batteries") }}

Mains hum
:   Unwanted 50 Hz or 60 Hz from the mains, picked up by wires and probes. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

{% if board.inside is defined %}
Marking
:   The text printed on a part. This manual writes a marking as it is printed, and says what the part is beyond its marking only with its source. {{ ref("inside/parts", "What is on the board") }}
{% endif %}

Mask (eye diagram)
:   A shape in the middle of an eye diagram that no trace should enter. {{ ref("scope-measure/eye-settings", "Eye diagram: the clock, the window and the masks") }}

{% if board.inside is defined %}
MiB
:   A mebibyte: $1024 \times 1024$ bytes. Memory sizes are given in MiB. {{ ref("mods/flash", "A larger storage chip") }}
{% endif %}

Micro
:   The prefix µ, a millionth: 1 µF is a millionth of a farad. {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}

Microphone
:   A part that turns sound into a small voltage. The electret kind needs a small supply. {{ ref("parts/sound", "Buzzers, speakers and microphones") }}

Milli
:   One thousandth: 1 V is 1000 mV, and 0.1234 V is 123.4 mV. {{ ref("dmm-functions/millivolts", "Millivolts") }}

Momentary
:   Said of a switch that returns to its open position when it is released. {{ ref("parts/switch", "Switches and push buttons") }}

Monostable
:   Said of a circuit that gives one pulse of a set length each time it is triggered, and then waits; also called a one-shot. {{ ref("time/timer", "The 555 timer") }}

MOSFET
:   The common kind of field-effect transistor, with an insulating oxide layer under its gate. {{ ref("semiconductors/fet", "The field-effect transistor") }}

Moving average
:   Each point replaced by the mean of the samples around it, which smooths noise and flattens short pulses. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

MS/s
:   Millions of samples per second. {{ ref("scope-controls/performance", "Performance profiles") }}

N-channel
:   Said of a field-effect transistor whose channel carries current by electrons; it conducts when its gate is more positive than its source, above its threshold. {{ ref("semiconductors/fet", "The field-effect transistor") }}

Notch filter
:   A filter that takes out one narrow group of frequencies and leaves the rest. MATH has one for mains hum. {{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }}

n-type
:   Silicon doped to carry current by spare electrons. {{ ref("semiconductors/what", "What a semiconductor is") }}

NAMUR NE43
:   A set of current limits for fault indication in a 4-20 mA loop; with NAMUR on, the meter shows FAULT LO and FAULT HI outside its normal band. {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}

Nano
:   The prefix n, $10^{-9}$, a thousandth of a micro: 1000 nF is 1 µF. {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}

Network
:   Several resistors in one body, with four terminals on each long side on our board. {{ ref("parts/resistor", "The resistor") }}

{% if board.inside is defined %}
no pull
:   A pin setting with no built-in pull-up or pull-down. The pin floats unless something else holds it. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Node
:   A point of a circuit, with everything joined to it by wire. It carries one voltage. {{ ref("electricity/drawings", "How a circuit drawing is read") }}

Noise
:   The part of a signal that nobody put there: the small, random wobble that every measurement carries. {{ ref("signals/noise", "Where noise comes from") }}

Nominal voltage
:   The voltage a maker names a cell by, such as 1.5 V for an alkaline cell. The real voltage moves with charge and load. {{ ref("parts/cell", "Cells and batteries") }}

{% if board.inside is defined %}
NOR flash
:   A kind of flash memory that keeps its contents with the power off, and is written and erased in blocks. {{ ref("mods/flash", "A larger storage chip") }}
{% endif %}

Normally closed
:   Said of contacts that are closed when the coil of a relay is off. {{ ref("parts/relay", "The relay") }}

Normally open
:   Said of contacts that are open when the coil of a relay is off. {{ ref("parts/relay", "The relay") }}

Notch
:   A cut in one end of a chip's package, which marks the end where lead 1 is. {{ ref("chips/pins", "How the leads of a chip are counted") }}

NPN
:   A bipolar transistor that turns on when its base is more positive than its emitter. The mirror kind is PNP. {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

NRST
:   The processor's reset lead. A low level on it restarts the processor. {{ ref("mods/wireless-programmer", "The module's other wires") }}

Null
:   The point where a value is zero. {{ ref("dmm-tools/analog", "The analog dial") }}

{% if board.id == "zt706s" %}
Offset
:   A fixed difference added to a reading. Here it is the amount by which one converter reads higher than the other, counted in ADC codes. {{ ref("settings/device/scope-calibration/interleave-offset/offset", "Offset") }}
{% endif %}

Ohm
:   The unit of resistance, written Ω (the Greek letter omega). {{ ref("dmm-first/resistor", "Measure a resistor") }}

Ohm's law
:   For a resistor, the voltage across it is the current through it times its resistance: $V = IR$, which also reads $I = \frac{V}{R}$ and $R = \frac{V}{I}$. {{ ref("electricity/resistance", "Resistance and Ohm's law") }}

Open
:   A break: no path for the current to follow. An open circuit is a circuit with a break in it. {{ ref("dmm-first/continuity", "Find a broken wire") }} {{ ref("electricity/short-open", "A short circuit and an open circuit") }}

Open drain
:   An output that can only pull its pin down to ground. A pull-up resistor raises the pin when the output lets go. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}{% if board.inside is defined %} {{ ref("mods/wireless-programmer", "The module's other wires") }}{% endif +%}

{% if board.inside is defined %}
OpenOCD
:   A free program for a computer that talks to a processor's programming interface through a probe: it can stop the processor, read and write its memory, set breakpoints, reset it, and program its flash. {{ ref("mods/wireless-pins", "Job two: the programmer") }}
{% endif %}

OpenOSC Panel
:   A page, served by the Wireless Module, that controls the instrument. {{ ref("mods/wireless-first", "The module's first start, on its own") }}

Oscillator
:   A circuit that keeps itself ringing at a frequency. A chip's clock is one, and a crystal often sets its frequency. {{ ref("parts/crystal", "The crystal") }}

Output
:   A pin the chip sets and drives, high or low. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}

p-n junction
:   The place where p-type silicon meets n-type in one crystal. It passes current from p to n once its forward voltage is reached, and almost none the other way. {{ ref("semiconductors/what", "What a semiconductor is") }}

p-type
:   Silicon doped to carry current by holes. {{ ref("semiconductors/what", "What a semiconductor is") }}

Package
:   The case a chip or a part comes in, with its leads. Its leads and their pitch decide how it is put on a board. {{ ref("chips/inside", "What is inside a chip") }}, {{ ref("chips/packages", "Packages") }}

{% if board.inside is defined %}
Pad
:   A bare metal contact on a board, for a connection or a test. Some pads carry a printed label. {{ ref("mods/wireless-wires", "The four connections, and what you need") }}
{% endif %}

Panel
:   The menu that opens with a short press of {{ key("MENU") }} on a screen. Settings is the menu for the whole instrument, and you open it by holding {{ key("MENU") }} on the oscilloscope, the multimeter or the generator screen. {{ ref("tour/panels", "How every menu works") }}

Parallel
:   Two parts that join the same two points, so that each has the same voltage across it. {{ ref("electricity/series-parallel", "Series and parallel") }}

Parts per million (ppm)
:   A share of a million, used for how far a frequency may be off: 1 ppm of 1 MHz is 1 Hz. {{ ref("time/crystal", "The crystal and the ceramic resonator") }}

Peak
:   The highest value in a run of values. {{ ref("dmm-tools/analog", "The analog dial") }}

Peak to peak (Vpp)
:   The height of a wave: the distance from its lowest point to its highest. {{ ref("scope-first/what-it-shows", "What the grid means") }}

PEC (packet error code)
:   Packet error code, one extra byte at the end of an SMBus message, a CRC-8 worked out from the bytes before it. {{ ref("scope-decode/smbus", "SMBus") }}

Per-packet CSV file
:   A file in which the meter writes one line for every reading it sends, started by a computer over the remote commands; its name is DMM with a number. {{ ref("dmm-tools/logging", "Logging to a file") }}

Period
:   The time one complete wave takes. {{ ref("scope-first/what-it-shows", "What the grid means") }}

{% if board.inside is defined %}
peripheral
:   A block of the processor that does one job of its own, such as a timer or a serial block, with leads of its own. {{ ref("inside/blocks", "How the parts work together") }}
{% endif %}

Phase
:   How far the output is shifted from the input in time, given in degrees of one cycle. The output can lag, coming later, or lead, coming earlier. {{ ref("scope-bode/what-for", "What a Bode plot tells you") }}

Phase-locked loop (PLL)
:   A circuit that makes a clock at a set multiple of a steady input's frequency, such as a crystal's. The clock is off by the same share as its input. {{ ref("time/oscillator", "A clock from a crystal") }}

Phosphor
:   A Density mode that brightens the trace where more samples landed in the same acquisition, as a phosphor screen glows where the beam lands most. {{ ref("scope-controls/trace", "How the trace is drawn") }}

Photodiode
:   A diode whose junction is open to light, so that the light gives it a current which rises with the light. {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}

Phototransistor
:   A transistor with a light-sensitive junction, which gives a collector current set by the light. {{ ref("semiconductors/light-sensing", "Diodes that answer to light") }}

Pico
:   The prefix p, $10^{-12}$, a millionth of a millionth: 1 pF is a millionth of a millionth of a farad. {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}

Piezo
:   Short for piezoelectric: a material that bends when a voltage is applied, and makes a voltage when it is bent. A piezo buzzer uses that bending. {{ ref("parts/sound", "Buzzers, speakers and microphones") }}

Pillow
:   A free add-on for Python that reads and writes pictures. {{ ref("files/startup-picture", "A startup picture of your own") }}

{% if board.inside is defined %}
Pin
:   One of a chip's connections. The program uses its name, such as PA13, and the package carries its number. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

Pitch
:   The distance from one lead of a package to the next. {{ ref("chips/packages", "Packages") }}

{% if board.inside is defined %}
Plated hole
:   A hole in a board whose wall is coated with metal, so that copper on one side connects to copper on the other. {{ ref("mods/wireless-holes", "Where they are") }}
{% endif %}

PlatformIO
:   The program that builds the firmware from its source code. {{ ref("mods/gd32", "Another processor: the GD32H737") }}

PNG
:   A picture format that keeps every pixel exactly, so a screenshot is never blurred by saving. {{ ref("files/screenshots", "Screenshots") }}

PNP
:   A bipolar transistor whose emitter is its most positive leg, and whose base current leaves the base. The mirror kind is NPN. {{ ref("semiconductors/bipolar", "The bipolar transistor") }}

Points (trace style)
:   A trace style that draws one dot for each sample, with gaps between them at fast time per division or high zoom. {{ ref("scope-controls/trace", "How the trace is drawn") }}

Polarised
:   Having a plus side and a minus side that matter: a polarised part works only one way round. {{ ref("parts/capacitor", "The capacitor") }}

Polarity
:   The direction of a difference: which of two points is the higher. Reverse the leads of a voltage reading and the size stays the same while the sign changes. {{ ref("electricity/voltage", "Voltage: a difference between two points") }}

Pole
:   One separate circuit that a switch opens and closes. {{ ref("parts/switch", "Switches and push buttons") }}

Potentiometer
:   A resistor with a third terminal, the wiper, that slides along the resistor as the knob turns. {{ ref("parts/potentiometer", "The potentiometer") }}

Power
:   How fast energy is used, or turned into another form, written P. Its unit is the watt. {{ ref("electricity/power", "Power in a resistor") }}

Power of ten
:   A ten multiplied by itself a number of times: $10^3$ is a thousand. A negative power divides instead: $10^{-3}$ is one over $10^3$, a thousandth. Each prefix names one power of ten. {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}

Power rating
:   The most heat, in watts, that a resistor can take without harm. The kit's resistors are rated for a quarter watt. {{ ref("parts/resistor", "The resistor") }}

ppm
:   See Parts per million (ppm). {{ ref("scope-measure/counter", "The frequency counter") }}

Prefix
:   The letter put in front of a unit to multiply or divide it: k for a thousand, M for a million, m for a thousandth. {{ ref("dmm-first/resistor", "Measure a resistor") }}

Pretrigger
:   The share of the picture recorded before the trigger, from 0 % to 100 %. {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}

{% if board.inside is defined %}
Programming interface
:   A pair of wires built into the processor, by which a programmer joined to them can stop it, read and write its memory and start it again. In this processor it is SWD: SWDIO carries data and SWCLK the clock. {{ ref("mods/wireless-pins", "What the module does with the two leads") }}
{% endif %}

{% if board.inside is defined %}
Protected cell
:   A cell with a small circuit under its sleeve that cuts the cell off when it is shorted, overcharged or run flat. It is usually a little longer than a bare cell of the same size code. {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}
{% endif %}

Protocol
:   The set of rules for what the wiggles mean. {{ ref("scope-decode/what-decoding", "What a decoder does") }}

Pull-down resistor
:   A resistor from a pin to ground, which holds the pin low when nothing drives it. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}

{% if board.inside is defined %}
pull-up
:   A resistor, or a setting that acts like one, that holds a pin high when nothing else drives it low. A pull-down holds a pin low in the same way. {{ ref("inside/blocks", "How the parts work together") }}
{% endif %}

Pull-up resistor
:   A resistor from a pin to the supply, which holds the pin high when nothing drives it. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}

Pulse
:   A voltage that steps up, stays up for a time, and steps down again. {{ ref("signals/pulses", "A pulse and its four numbers") }}

Pulse train
:   A run of pulses at a steady rate. {{ ref("signals/pulses", "A pulse and its four numbers") }}

Pulse width
:   The time a pulse stays high. {{ ref("signals/pulses", "A pulse and its four numbers") }}

Push button
:   A switch that is closed while it is pressed and opens when released: a momentary switch. {{ ref("parts/switch", "Switches and push buttons") }}

Push-pull
:   An output with a switch to the supply and a switch to ground, closing one at a time, so it pulls its pin up and pulls it down. {{ ref("chips/inputs-outputs", "Inputs and outputs of a chip") }}{% if board.inside is defined %} The processor's leads that work this way: {{ ref("inside/leads", "The processor's leads") }}.{% endif +%}

PWM
:   Pulse-width modulation: a train of pulses whose on-time is set by a number. Filtered, it gives a steady voltage. Here the offsets and the backlight are set this way. {{ ref("settings/device/scope-calibration/hardware-zero-pwm", "Hardware zero (PWM)") }}

Python
:   A free programming language; the reader only runs a program already written in it. {{ ref("files/startup-picture", "A startup picture of your own") }}

QC check
:   The multimeter's pass or fail test of each part against limits you set. It counts the parts that settle and saves them in a file. {{ ref("dmm-tools/qc-check", "Sort parts with a pass/fail check") }}

Quartz
:   A mineral that is piezoelectric: it bends when a voltage is applied, and makes a voltage when it is bent. A slice of it rings at a frequency set by its size. {{ ref("parts/crystal", "The crystal") }}

{% if board.inside is defined %}
Quick acting
:   A fuse that opens soon after its rated current is passed. The speed is part of a fuse's rating: catalogues mark a quick-acting fuse F and a slow one T. {{ ref("opening/fuse-choice", "Choose a fuse") }}
{% endif %}

Rail
:   A point held at one voltage, with every part that needs that voltage joined to it; on a breadboard, one of the long rows along the edge. {{ ref("power/rails", "A supply rail") }}

Read-only drive
:   A drive that can still be read but takes no new writing. {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}

Readout protection
:   A setting kept in the processor that decides what a programmer may read or change in its memory. At level 0 (RDP0) nothing is restricted. At level 1 (RDP1) the processor restricts it. {{ ref("mods/wireless-pins", "Job two: the programmer") }}

Recommended operating range
:   The supply and the other figures within which a maker states that a part works as its data sheet describes. {{ ref("chips/inside", "What is inside a chip") }}

Record
:   One capture: the block of samples the instrument took in one go. The picture on the screen is a record drawn as a wave. {{ ref("scope-first/run-stop", "Freeze and look") }}

Recorder
:   A full-screen plot of one measurement over time, which can also be written to a file on the instrument. {{ ref("recorder/what-for", "What the Recorder is for") }}

Rectifier
:   A diode made to pass current one way, for turning alternating current into direct current. {{ ref("semiconductors/diode-kinds", "Kinds of diode") }}

Reference voltage
:   A fixed voltage that other voltages are compared with: in a regulator the output, in a converter or a comparator the signal. {{ ref("power/regulator", "The linear regulator") }}{% if board.inside is defined %} The processor has one among its blocks: {{ ref("inside/leads", "The processor's leads") }}.{% endif +%}

regulation voltage
:   The voltage that a charger or a regulator holds its output at. {{ ref("mods/charger", "A charger that stops at 4.2 V") }}

{% if board.inside is defined %}
regulator
:   A circuit that holds an output voltage at a set level while the input or the load changes. {{ ref("mods/wireless-supply", "Check the reading a second way") }}
{% endif %}

REL
:   Short for relative: the reading on the screen becomes the zero point, and the meter then shows how each new reading differs from it. Press {{ key("REL") }} again to clear it. {{ ref("tour/keys", "The keys") }}

Relay
:   A switch worked by an electromagnet: a small current in a coil opens or closes separate contacts. {{ ref("parts/relay", "The relay") }}

Remember function
:   The multimeter setting that makes each of the F1 to F4 groups return to the function you last used in it, until the instrument is switched off. {{ ref("settings/keys-and-tips/dmm-function-keys", "DMM function keys") }}

Repetition frequency
:   The sample rate of the generator divided by the number of points: the shape repeats that many times a second. {{ ref("generator/awg", "Your own waveforms") }}

{% if board.inside is defined %}
reset
:   A signal that puts the processor back to its start state. The processor's lead for it is NRST. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Resistance
:   How hard a path makes it for current to flow, measured in ohms. {{ ref("electricity/resistance", "Resistance and Ohm's law") }}

Resistor
:   A part that makes it harder for current to pass, with a resistance in ohms. {{ ref("parts/resistor", "The resistor") }}

Reverse voltage
:   The voltage across a diode the other way round, when it should pass no current. Each diode has a highest reverse voltage on its maker's sheet. {{ ref("semiconductors/diode", "The diode") }}

{% if board.inside is defined %}
RGB565
:   A way of storing one pixel's colour in 16 bits: five for red, six for green and five for blue. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Rise time
:   The time an edge takes to climb from a tenth of the height to nine tenths. {{ ref("signals/pulses", "A pulse and its four numbers") }}

RMS
:   Root mean square. For a steady DC voltage it is the size of the voltage, without its sign. For an AC voltage it is the steady voltage that heats the same resistor just as much. {{ ref("dmm-functions/ac-voltage", "AC voltage") }}

Roaming
:   A Wi-Fi device moving by itself from one access point of a network to a stronger one. {{ ref("settings/wireless-module", "Wireless Module") }}

Root directory
:   The list at the top of the drive, from which every folder is found. {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}

Sample
:   One point of the shape. {{ ref("generator/awg", "Your own waveforms") }}

{% if board.inside is defined %}
sample clock
:   The clock that sets when each sample of the input is taken. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Sample rate
:   How many voltage readings the instrument takes each second. {{ ref("scope-controls/horizontal", "Time per division") }}

Sample rate (generator)
:   How many points of the waveform the generator moves through each second. {{ ref("generator/awg", "Your own waveforms") }}

Saturation
:   The point at which a coil's core can hold no more magnetic field, so that the coil's inductance falls away. {{ ref("parts/coil", "The coil") }}

Schottky diode
:   A diode with a low forward voltage at a given current, such as the kit's 1N5817. {{ ref("semiconductors/diode-kinds", "Kinds of diode") }}

SCPI
:   The command language that a computer uses to send commands to the instrument over USB. {{ ref("computer/remote", "Remote control") }}

SDI-12
:   A slow one-wire bus for field sensors, 1200 baud, idling low. {{ ref("scope-decode/sdi-12", "SDI-12") }}

{% if board.inside is defined %}
Sector
:   The smallest part of a flash chip that can be erased at once. The chip in the instrument erases 4 KiB at a time. {{ ref("mods/flash", "A larger storage chip") }}
{% endif %}

Semiconductor
:   A material that carries less current than a conductor and more than an insulator, and whose current can be controlled. Silicon is the one in diodes, transistors and chips. {{ ref("semiconductors/what", "What a semiconductor is") }}

{% if board.inside is defined %}
serial link
:   A connection that carries data one bit after another, over one or two wires. {{ ref("inside/blocks", "How the parts work together") }}
{% endif %}

{% if board.inside is defined %}
Serial port
:   The name a computer gives to a USB link that sends data one bit after another. On Linux a name such as /dev/ttyACM0, on Windows COM3. {{ ref("mods/wireless-load", "Load the module before it is wired") }}
{% endif %}

Series
:   Measuring in series means the meter sits in the path of the current, like a link added to a chain. {{ ref("safety/current-jacks", "The current jacks") }}

SES file
:   The file a session log writes on the instrument, kept in the LOGS folder; an unfinished session has no end line. {{ ref("dmm-tools/saved-logs", "Read and delete saved readings") }}

Session log
:   A timed run that the meter records on the instrument itself, into one SES file, from a start to a stop, a duration or a mode change. {{ ref("dmm-tools/logging", "Logging to a file") }}

Setup time
:   How long the data was steady before the clock edge that reads it. {{ ref("scope-measure/eye-settings", "Eye diagram: the clock, the window and the masks") }}

{% if board.inside is defined %}
SFDP
:   Serial Flash Discoverable Parameters: a table inside a flash chip that gives the chip's own size and commands. {{ ref("mods/flash", "A larger storage chip") }}
{% endif %}

SHA-256
:   A checksum like CRC32: a short number computed from a file, so that a copy which differs from the original shows up. {{ ref("troubleshooting/recovery-screens", "Recovery") }}

{% if board.inside is defined %}
Shield
:   A metal cover soldered over part of a board, to screen the parts under it. {{ ref("inside/parts", "What is on the board") }}
{% endif %}

{% if board.inside is defined %}
shift clock
:   The clock line of a serial bus. It sets the moment at which each bit is moved. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

Short
:   A path with almost no resistance, often one that should not be there. The continuity beep does not prove one: it means only that the resistance between the tips is below the meter's threshold. {{ ref("dmm-first/continuity", "Find a broken wire") }} {{ ref("electricity/short-open", "A short circuit and an open circuit") }}

SINAD
:   THD+N written in decibels; a larger number is a cleaner signal. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

{% if board.inside is defined %}
sleeved tip
:   A probe tip with its insulating sleeve on, so that only the very end touches the point under test. {{ ref("opening/live", "Measure on the open board while it runs") }}
{% endif %}

SMBus
:   The bus of battery packs, chargers and power boards; I2C wiring with named messages, a time limit and an optional check byte. {{ ref("scope-decode/smbus", "SMBus") }}

SOIC
:   A surface-mounted package with two rows of leads. SOIC-8 has eight leads. {{ ref("chips/packages", "Packages") }}

{% if board.inside is defined %}
Solder bridge
:   An unwanted thin link of solder between two pads or leads, which joins them electrically. {{ ref("mods/wireless-fit", "Make the joints") }}
{% endif %}

Solder wick
:   Copper braid that soaks up solder. {{ ref("mods/gd32", "Another processor: the GD32H737") }}

{% if board.inside is defined %}
Soldering
:   Joining two metal parts with solder, a metal alloy that melts when heated with a soldering iron. {{ ref("mods/wireless-wires", "What you need") }}
{% endif %}

SOT-23
:   A small surface-mounted package with three leads. {{ ref("chips/packages", "Packages") }}

Source (transistor)
:   The leg of an N-channel field-effect transistor that the current leaves; the gate voltage is measured from it. {{ ref("semiconductors/fet", "The field-effect transistor") }}

Span (of a transmitter)
:   The range of readings a transmitter reports; the default span runs from 4 mA at 0 % to 20 mA at 100 %. {{ ref("dmm-functions/current-loop", "A 4-20 mA current loop") }}

Speaker
:   A part that turns a signal into sound by moving a cone in the field of a magnet. {{ ref("parts/sound", "Buzzers, speakers and microphones") }}

{% if board.inside is defined %}
SPI
:   Serial Peripheral Interface: a bus that connects a processor to a memory chip over a few wires, one bit at a time. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

{% if board.inside is defined %}
Spudger
:   A flat lever of plastic, for prising parts apart. Plastic does not conduct, so its tip cannot short what it touches, and it does not scratch. {{ ref("opening/before", "Before you open it") }}
{% endif %}

{% if board.id == "zt703s" %}
Spur
:   A small unwanted peak in a spectrum or a trace. {{ ref("settings/device/scope-calibration/interleave-gain-and-timing", "Interleave gain & timing") }}
{% endif %}

{% if board.inside is defined %}
square wave
:   A wave that stays at one level, then jumps to another, at a regular rate. {{ ref("faults/order", "Two instruments, and the order of work") }}
{% endif %}

Standard deviation
:   A figure, written σ, for how far a set of values typically lie from their mean. The smaller it is, the closer together they are. {{ ref("dmm-tools/qc-statistics", "The statistics of a check, and its files") }}

Step-down converter
:   A switching converter whose output is lower than its input: the switch joins the supply to the coil, and a diode carries the coil's current on when the switch opens. {{ ref("power/switching", "The switching converter") }}

Step-up converter
:   A switching converter whose output is higher than its input: the switch joins the coil to the common, and when it opens the coil's voltage adds to the supply's. {{ ref("power/switching", "The switching converter") }}

Stranded
:   Said of a wire made of many fine strands twisted together, which bends more easily than a solid one. {{ ref("parts/wire", "Wire, cable and connectors") }}

{% if board.inside is defined %}
SuperMini
:   A small board with an ESP32 chip, the board the Wireless Module is built on. It is not part of the instrument. {{ ref("mods/wireless", "The Wireless Module: what it takes") }}
{% endif %}

Suppressor diode
:   A diode made to clamp a short, large voltage spike. {{ ref("semiconductors/diode-kinds", "Kinds of diode") }}

Surface-mounted
:   Soldered to the surface of a board, with no hole for its leads. {{ ref("chips/packages", "Packages") }}

SWD
:   Serial Wire Debug, Arm's two-wire debug port, SWCLK and SWDIO. {{ ref("scope-decode/debug-ports", "SWD and cJTAG") }}

{% if board.id == "zt703s" %}
Sweep
:   A steady change of frequency from one value to another over a time you set. {{ ref("generator/sweep-burst", "Sweeps and bursts") }}
{% endif %}

Switch
:   A part that opens and closes a path for current by hand. {{ ref("parts/switch", "Switches and push buttons") }}

Switching converter
:   A supply that moves energy in pulses through a coil, switched on and off, instead of burning the difference as heat. {{ ref("power/switching", "The switching converter") }}

Symbol
:   The short picture of a part that every circuit drawing shares. It shows the kind of part, not its size or make. {{ ref("electricity/drawings", "How a circuit drawing is read") }}

TCP
:   Transmission Control Protocol: the network protocol that carries a connection between two computers, in order and without loss. The module's SCPI port is a TCP connection. {{ ref("mods/wireless", "What it costs") }}

THD (total harmonic distortion)
:   The size of a tone's harmonics, taken together, as a percentage of the tone. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

THD+N
:   Total harmonic distortion plus noise: everything in the band except the tone, as a percentage of the tone. {{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}

Theme
:   A set of twelve colours for the instrument's screens. {{ ref("settings/display/appearance/theme", "Theme") }}

Threshold voltage
:   The gate voltage, measured from the source, at which a field-effect transistor starts to conduct. {{ ref("semiconductors/fet", "The field-effect transistor") }}

Through-hole
:   Leads that go through holes in the board and are soldered on the other side. {{ ref("chips/packages", "Packages") }}

Throw
:   One position that a pole of a switch can connect to. {{ ref("parts/switch", "Switches and push buttons") }}

Thyristor
:   A switch for current with a gate. A short pulse on the gate turns it on, and it stays on until the current through it falls almost to nothing. {{ ref("semiconductors/older", "Older switching parts") }}

Thévenin equivalent
:   The one voltage source and one resistance in series that a network of sources and resistors behaves as, seen from two points. {{ ref("analysis/thevenin", "One source and one resistance in place of a network") }}

Time constant
:   The resistance times the capacitance, $\tau = RC$, in seconds. A capacitor charged or emptied through that resistor covers about 63 % of the way in one time constant, and is full or empty for practical purposes after five. {{ ref("parts/capacitor-time", "A capacitor and time") }}

Time delay
:   A fuse that tolerates a short surge, such as a motor starting, before it opens. Catalogues mark its speed T. {{ ref("parts/fuse", "The fuse") }}

Timer
:   A chip, or a part of a chip, that marks moments in time: from a resistor and a capacitor, as the 555 does, or by counting a clock. {{ ref("time/timer", "The 555 timer") }}{% if board.inside is defined %} In the instrument's processor, a timer is a counter that counts clock steps by itself and can change a pin or raise an interrupt at a set count; TIM1, TIM8 and TIM15 are three of its timers. {{ ref("inside/blocks-leads", "The leads of each block") }}{% endif +%}

TO-92
:   A three-leg package for small transistors and sensors. {{ ref("chips/packages", "Packages") }}

Tolerance
:   The allowed distance of a part from its marked value, written as a percentage. A reading inside the band that the tolerance gives is within tolerance. {{ ref("electricity/numbers", "Numbers, units and how exact a reading is") }}

Tolerance letter
:   A letter printed after a capacitor's value to give its tolerance: J is ±5 %, K is ±10 % and M is ±20 %. {{ ref("parts/capacitor-codes", "Reading a capacitor's value") }}

TQFP
:   A thin square package, surface-mounted, with leads on all four sides. {{ ref("chips/packages", "Packages") }}

{% if board.inside is defined %}
Track
:   A thin strip of copper on a board, which carries a signal or a current from one point to another. {{ ref("mods/wireless-holes", "Where they are") }}
{% endif %}

Transformer
:   Two windings on one core, which pass an alternating voltage from one to the other in the ratio of their turns, and pass no steady voltage. {{ ref("parts/transformer", "The transformer") }}

Trend
:   Direction over time. A trend chart is a picture of how a value has moved, so a slow drop or a sudden step shows at a glance. {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}

Trend window
:   The time span that the trend chart shows, from 10 seconds to 24 hours, with one minute as the default. {{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}

Triac
:   A switch for alternating current in both directions, with a gate. {{ ref("semiconductors/older", "Older switching parts") }}

Trigger
:   The rule that picks the moment each picture is lined up on. Where that moment sits in the picture is set by the pretrigger. {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}

Trigger level
:   The voltage in the trigger rule. A small triangle at the right edge of the grid shows it. {{ ref("scope-trigger", "Making the picture stand still") }}

Trimmer
:   A small preset potentiometer, set once with a screwdriver and not turned in use. {{ ref("parts/potentiometer", "The potentiometer") }}

Turns ratio
:   The number of turns on the secondary winding divided by the number on the primary. For an ideal transformer it sets the ratio of the two voltages. {{ ref("parts/transformer", "The transformer") }}

Typical
:   On a data sheet, what a part usually does in the maker's test: a guide, not a limit. The minimum and the maximum are the limits the maker states. {{ ref("chips/datasheet", "How a data sheet is read") }}

{% if board.inside is defined %}
UART
:   Universal asynchronous receiver-transmitter: a serial link that sends each character with a start bit and a stop bit, and has no shared clock line. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

{% if board.inside is defined %}
UART5
:   The processor's fifth serial block, set up as a UART. On our board it carries the link to the meter chip. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

{% if board.inside is defined %}
unit
:   The instrument that is faulty, which the good instrument is used to check. {{ ref("faults/order", "Two instruments, and the order of work") }}
{% endif %}

Unit interval (UI)
:   The length of one bit on a line. At 1 Mb/s it is 1 µs. {{ ref("scope-measure/eye", "The eye diagram") }}

{% if board.inside is defined %}
Unmarked
:   A part with no marking that could be read. This manual describes it by its leads and where it sits, and names it only with a source. {{ ref("inside/parts", "What is on the board") }}
{% endif %}

{% if board.inside is defined %}
USART
:   A serial block of the processor that works as a UART, or as a serial link with a clock line. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

{% if board.inside is defined %}
USART3
:   The processor's third serial block. It can work as a UART or as a clocked serial link. On our board it carries the link to the generator. {{ ref("inside/leads", "The processor's leads") }}
{% endif %}

{% if board.inside is defined %}
USB OTG HS
:   The processor's USB block, with On-The-Go and High Speed: it can work as a device or as a host, at high speed. {{ ref("inside/blocks-leads", "The leads of each block") }}
{% endif %}

Value code
:   The digits and the letter or multiplier printed on a part to give its value, such as 202 for 2 kΩ on a chip resistor. {{ ref("parts/resistor-codes", "Reading a resistor's value") }}

Valve
:   An older electronic part: a glass tube with a hot cathode in a vacuum, which passes current one way. {{ ref("semiconductors/older", "Older switching parts") }}

Volt
:   The unit of voltage. {{ ref("dmm-functions/millivolts", "Millivolts") }}

Voltage
:   The push that drives a current between two points. It exists only between two points, and it is measured as their difference, in volts. {{ ref("electricity/voltage", "Voltage: a difference between two points") }}

Voltage divider
:   Two resistors in series share the voltage of a source, each in proportion to its resistance. {{ ref("analysis/dividers", "The divider for voltage and for current") }}

Voltage drop
:   The voltage across a part that a current passes through, counted in the direction of the current. {{ ref("analysis/kirchhoff", "Kirchhoff's two laws") }}

Waterfall
:   The FFT over time, one coloured row for each record, written from the top down until the plot is full. {{ ref("scope-measure/waterfall", "The FFT waterfall") }}

Watt
:   The unit of power, written W. One watt is one joule of energy each second. {{ ref("electricity/power", "Power in a resistor") }}

Waveform clone
:   Making a captured piece of a signal into a repeating wave for the generator. {{ ref("scope-measure/waveform-clone", "Waveform clone: replay a captured signal") }}

Wi-Fi
:   A radio standard for wireless computer networks. The module uses it to make a network of its own, or to join yours. {{ ref("mods/wireless", "What it is and what it gives") }}

Winding
:   The coil of insulated wire of a transformer or an inductor, wound on a core. {{ ref("parts/transformer", "The transformer") }}

Wiper
:   The third terminal of a potentiometer: the contact that slides along the track and divides its resistance. {{ ref("parts/potentiometer", "The potentiometer") }}

X1 and X10
:   The two positions of the probe's switch. In X1 the probe passes the signal as it is. In X10 it makes the signal one tenth as large before it reaches the input. {{ ref("scope-first/probe", "The probe and its x1 / x10 switch") }}

Zener diode
:   A diode that holds a steady voltage when it is reverse-biased past its breakdown. {{ ref("semiconductors/diode-kinds", "Kinds of diode") }}
