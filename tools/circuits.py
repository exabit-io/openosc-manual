#!/usr/bin/env python3
"""The practice circuits of the manual: their drawings, their numbers and their parts lists.

  python3 tools/circuits.py             # draw every circuit to build/circuits/*.svg and print the facts
  python3 tools/circuits.py rc-step     # only these

circuits/circuits.yml says what each circuit is made of, which pages of The Art of Electronics teach it
and which sections of this manual it exercises. circuits/parts.yml describes every part so that it can
be bought. Nothing else is kept by hand:

- the drawing of a circuit is a function in this file (drawn with schemdraw, written to SVG);
- the numbers a section quotes (a cutoff frequency, a period, a gain) are computed here from the values
  of the parts, so text, drawing and parts list cannot disagree;
- the shopping list and the table of which circuit exercises which feature are derived from the data.

The drawings are this project's own. No figure of any book is copied: a book is cited by section and page.
"""
import itertools
import math
from pathlib import Path
import re
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openosc  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
INK, MUTED, CH1, CH2, GEN, RED = "#1c2430", "#566273", "#b88a00", "#1d74d0", "#1b7a43", "#b3261e"
# The lettering beside a channel's marker: small text needs a contrast of 4.5:1 against white (WCAG 2.2, 1.4.3).
# CH1's yellow is 3.15:1, so its name is set in a darker yellow of the same hue (5.85:1); the dot and the line keep
# the yellow. CH2 (4.71:1) and GEN (5.37:1) already pass and keep their colour for the lettering.
LETTERING = {"CH1": "#806000"}
FONT = "Atkinson Hyperlegible Next"


class Texts(dict):
    """Reference designator -> the short text printed beside the symbol; .polar names the capacitors that
    have a plus side (the electrolytic ones), which the drawing must show."""
    polar = frozenset()


def load():
    """(circuits, parts, kits, books) with every part of every circuit resolved against the catalogue."""
    data = yaml.safe_load((REPO / "circuits/circuits.yml").read_text())
    catalogue = yaml.safe_load((REPO / "circuits/parts.yml").read_text())
    parts, kits = catalogue["parts"], catalogue["kits"]
    for ident, part in parts.items():
        if part["buy"] not in kits:
            raise SystemExit(f"circuits: parts.yml: {ident} is bought as {part['buy']!r}, which is not a kit")
    for ident, circuit in data["circuits"].items():
        circuit["id"] = ident
        for reference, name in circuit["parts"].items():
            if name not in parts:
                raise SystemExit(f"circuits: {ident}: {reference} is {name!r}, which is not in circuits/parts.yml")
        if circuit["drawing"] not in DRAWINGS:
            raise SystemExit(f"circuits: {ident}: no drawing function {circuit['drawing']!r} in tools/circuits.py")
        circuit["facts"] = FACTS.get(ident, lambda v: {})(values(circuit, parts))
        # The description for readers who cannot see the drawing names the parts by their values: {R1}.
        circuit["alt"] = circuit["alt"].format(**texts(circuit, parts))
    books = data["books"]
    for ident, circuit in data["circuits"].items():
        for item in circuit["book"]:
            if item.get("book", "aoe") not in books:
                raise SystemExit(f"circuits: {ident}: cites the book {item['book']!r}, which is not in books:")
    return data["circuits"], parts, kits, books


def values(circuit, parts):
    """Reference designator -> number in ohms, farads, henries or volts, for the parts that have one.
    Other numbers of a part are found as <designator>_<name>, for example D1_forward; those of a part a
    variation swaps in (`also`) under its id, for example d-schottky_forward."""
    found = {f"{name}_{key}": number for name in circuit.get("also", {}) for key, number in parts[name].items()
             if isinstance(number, (int, float)) and not isinstance(number, bool)}
    for reference, name in circuit["parts"].items():
        for key, number in parts[name].items():
            if isinstance(number, (int, float)) and not isinstance(number, bool):
                found[reference if key == "value" else f"{reference}_{key}"] = number
    return found


def texts(circuit, parts):
    found = Texts({reference: parts[name]["text"] for reference, name in circuit["parts"].items()})
    found.polar = frozenset(reference for reference, name in circuit["parts"].items() if parts[name].get("polar"))
    return found


def eng(value, unit, digits=3):
    """1590 Hz -> '1.59 kHz', 0.0001 s -> '100 µs', to `digits` significant digits. A no-break space joins
    number and unit."""
    if value == 0:
        return f"0 {unit}"
    exponent = min(max(math.floor(math.log10(abs(value)) / 3), -4), 3)
    scaled = value / 10 ** (3 * exponent)
    places = digits - 1 - math.floor(math.log10(abs(scaled)))
    rounded = round(scaled, places)
    text = f"{rounded:.{max(places, 0)}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return f"{text} {['p', 'n', 'µ', 'm', '', 'k', 'M', 'G'][exponent + 4]}{unit}"


def percent(share):
    """0.707 -> '71 %'. One decimal where a whole number would say too little: below 9.9 % and above 99 %."""
    value = 100 * share
    return f"{value:.1f} %" if value > 99 or value < 9.9 else f"{value:.0f} %"


def volts(value, places=1):
    return f"{value:.{places}f} V"


# ---- the numbers ------------------------------------------------------------------------------------

def constant(sketch, name):
    """The value of the constant `name` in circuits/sketches/<sketch>/<sketch>.ino, as written there: the
    numbers a section quotes about a board are the ones its sketch uses, looked up by name. A sketch
    without exactly one `const ... name = ...;` stops the build."""
    path = REPO / "circuits/sketches" / sketch / f"{sketch}.ino"
    if not path.is_file():
        raise SystemExit(f"circuits: {path} is missing: its numbers are read from it")
    code = re.sub(r"//[^\n]*", "", path.read_text())
    found = re.findall(rf"\bconst\s+[\w ]+?\s{name}\s*(?:\[\])?\s*=\s*([^;]+);", code)
    if len(found) != 1:
        raise SystemExit(f"circuits: {path}: {len(found)} constants named {name}, and a fact needs exactly one")
    return found[0].strip()


def number(sketch, name):
    """A constant that is a number, decimal or 0x hexadecimal."""
    return int(constant(sketch, name), 0)


def decoder_seconds(protocol, name):
    """The limit `name` (in ns) that the firmware's own decoder uses, from the pinned checkout, in seconds: a
    new release that changes it changes the manual. A header without exactly one `name = number` stops the build."""
    path = openosc.root() / f"include/openosc/decode/protocols/{protocol}.hpp"
    found = re.findall(rf"\b{name} = (\d+)\b", path.read_text())
    if len(found) != 1:
        raise SystemExit(f"circuits: {path}: {len(found)} values named {name}, and a fact needs exactly one")
    return int(found[0]) * 1e-9


def drain(resistor, capacitor):
    """For a capacitor that would stay charged once every source is disconnected: the resistor to put across it
    (drain_r) and five time constants (drain), after which under 1 % of the voltage is left. The probes' own
    resistance is not counted: they may be off the circuit. drain_wait is the same time rounded up to whole
    seconds, one at least, for a person who holds the resistor and counts."""
    seconds = max(1, math.ceil(5 * resistor * capacitor))
    return {"drain": eng(5 * resistor * capacitor, "s", 2), "drain_r": eng(resistor, "Ω"),
            "drain_wait": f"{seconds} second{'s' if seconds > 1 else ''}"}


TEN_TIMES = 10  # ten times the cutoff: the try setting's square wave, and the facts that name it


def rc_facts(v):
    """A resistor into a capacitor: the step response and the low-pass filter."""
    tau = v["R1"] * v["C1"]
    cutoff = 1 / (2 * math.pi * tau)

    def share(ratio):  # how much of the input a low-pass lets through at ratio times the cutoff frequency
        return percent(1 / math.sqrt(1 + ratio ** 2))

    square_hz = 1 / (20 * tau)  # the rc-lowpass square wave, a twentieth of a period per time constant
    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "rise": eng(2.2 * tau, "s", 2),
            "cutoff": eng(cutoff, "Hz"), "cutoff_hz": cutoff, "square_hz": square_hz,
            "tenth": eng(cutoff / 10, "Hz", 2), "ten_times": eng(cutoff * TEN_TIMES, "Hz", 2),
            "share_tenth": share(0.1), "share_cutoff": share(1), "share_ten_times": share(TEN_TIMES),
            "lag_cutoff": "45°", "bigger_r_cutoff": eng(cutoff / 10, "Hz"),
            # For the step: the fastest square wave whose half period still lasts five time constants,
            # the one the section uses, and how far the capacitor has got after one and after five.
            "square_max": eng(1 / (10 * tau), "Hz", 2), "square": eng(square_hz, "Hz", 2),
            "one_tau_share": percent(1 - math.exp(-1)), "five_tau_share": percent(1 - math.exp(-5)),
            **drain(v["R1"], v["C1"])}  # C1: with the generator off the circuit, nothing empties it


EDGES_PRETRIGGER, EDGES_DUTY = 0.25, 0.5  # for the view that holds a rising and a falling edge


def time_per_division(seconds):
    """The shortest time per division of the instrument's 1-2-5 steps that is at least `seconds`."""
    return min(step * 10.0 ** power for power in range(-9, 3) for step in (1, 2, 5)
               if step * 10.0 ** power >= seconds * (1 - 1e-9))


def highpass_facts(v):
    """A capacitor into a resistor: what a high-pass filter lets through, and how far its output leads."""
    tau = v["R1"] * v["C1"]
    cutoff = 1 / (2 * math.pi * tau)

    def share(ratio):
        return percent(ratio / math.sqrt(1 + ratio ** 2))

    # The square wave of the edge exercise, as the reader sets it (frequency to two figures, and the duty,
    # which the generator remembers): a rising edge, the falling one `apart` later, the next rising one `rest`
    # after that. The wide view starts before one edge and holds the next one and its spike dying away; the
    # close view, about a time constant per division, holds the one spike at the trigger.
    square = float(f"{cutoff / 10:.2g}")
    apart, rest = EDGES_DUTY / square, (1 - EDGES_DUTY) / square
    after = (1 - EDGES_PRETRIGGER) * SCREEN_DIVISIONS  # divisions after the trigger point
    wide, close = time_per_division((apart + 5 * tau) / after), time_per_division(tau)
    if not (min(apart, rest) > 5 * tau and apart + 5 * tau <= after * wide and 5 * tau <= after * close and close < wide):
        raise SystemExit("circuits: rc-highpass: the two views no longer show the spikes of these parts at this frequency")

    ten = TEN_TIMES * cutoff  # the try setting's square wave: the try figure takes it, and the droop is worked at it
    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "cutoff": eng(cutoff, "Hz"), "cutoff_hz": cutoff, "square_hz": square, "ten_times_hz": ten,
            "droop": percent(math.tanh(math.pi * cutoff / (2 * ten))),  # a square at the try frequency, 50 % duty
            "tenth": eng(cutoff / 10, "Hz", 2), "ten_times": eng(ten, "Hz", 2),
            "share_tenth": share(0.1), "share_cutoff": share(1), "share_ten_times": share(TEN_TIMES),
            "lead_cutoff": "45°", "bigger_r_cutoff": eng(cutoff / 10, "Hz"),
            "edges_duty": percent(EDGES_DUTY), "edges_apart": eng(apart, "s", 2), "edges_division": eng(wide, "s", 2),
            "edges_pretrigger": percent(EDGES_PRETRIGGER), "close_division": eng(close, "s", 2), **drain(v["R1"], v["C1"])}


PWM_HZ = 1000.0  # the square wave the pwm section sets; on the ZT-703S a square wave is made by PWM from 1 kHz up


def pwm_facts(v):
    """Pulses smoothed by a resistor and a capacitor: the average, and the ripple left on it at half on."""
    tau = v["R1"] * v["C1"]
    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "cutoff": eng(1 / (2 * math.pi * tau), "Hz"),
            "pwm_hz": eng(PWM_HZ, "Hz", 2), "period_pwm": eng(1 / PWM_HZ, "s", 2),
            "ripple": percent(0.25 / (PWM_HZ * tau)), **drain(v["R1"], v["C1"])}


def divider_facts(v):
    out = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    large = 1e6  # the variation with 1 MΩ in place of R1: a few millivolts to measure
    return {"out": volts(out, 2), "current": eng(v["BT1"] / (v["R1"] + v["R2"]), "A"),
            "thevenin": eng(v["R1"] * v["R2"] / (v["R1"] + v["R2"]), "Ω"),
            "mv_out": eng(v["BT1"] * v["R2"] / (large + v["R2"]), "V"), "mv_current": eng(v["BT1"] / (large + v["R2"]), "A", 2)}


def led_facts(v):
    drop = v["BT1"] - v["D1_forward"]  # what R1 takes: the battery less the LED's forward drop
    return {"forward": volts(v["D1_forward"]), "current": eng(drop / v["R1"], "A", 2),
            "battery": volts(v["BT1"], 0), "resistor": eng(v["R1"], "Ω"), "resistor_drop": volts(drop),
            # An open R1 read with the meter across it: the meter's own tiny current still passes through the LED, which keeps most of its drop.
            "forward_low": volts(v["D1_forward_low"]), "open_reading": volts(v["BT1"] - v["D1_forward_low"])}


FAST_HZ, SLOW_HZ = 1000.0, 100.0  # the two sine waves the rectifier section compares


def observed(board, name, value):
    """A figure measured on one instrument, from boards/<board>.yml (observed:), as a number of volts."""
    path = REPO / "boards" / f"{board}.yml"
    try:
        text = yaml.safe_load(path.read_text())["observed"][name][value]
        return float(str(text).split()[0])
    except (KeyError, TypeError, ValueError):
        raise SystemExit(f"circuits: {path}: observed.{name}.{value} is missing or is not a figure")


def rectifier_facts(v):
    tau = v["R1"] * v["C1"]
    # C2 takes away the steady part of the generator's wave, so the diode's input swings about half the height
    # each way. It sits a little below the middle: all the current the diode passes comes back through R2, so the
    # middle drops by R2/R1 of the output. The seen_* figures are computed for the height seen on one ZT-706S
    # (board data) and belong in that edition only.
    seen = observed("zt706s", "generator_sine", "peak_to_peak")
    # R3 and R2 divide the wave on its way in: C2 is a short at the signal's frequency (its reactance at 1 kHz is a
    # few ohms against R2's kilohms), so the diode's input swings R2 / (R2 + R3) of what it would without R3.
    into = seen / 2 * v["R2"] / (v["R2"] + v["R3"])
    output = (into - v["D1_forward"]) / (1 + v["R2"] / v["R1"])
    shift = output * v["R2"] / v["R1"]
    # Half-wave: the capacitor is filled once a cycle and empties through R1 for the rest of it.
    return {"series_ohms": eng(v["R3"], "Ω"),
            # No data of ours gives the generator's highest level: the bound is per volt of it, over R3.
            "gen_bound_per_volt": eng(1.0 / v["R3"], "A"),
            "seen_pp": volts(seen, 2), "seen_input_peak": volts(into - shift), "seen_output_peak": volts(output),
            "seen_shift": volts(shift), "diode_drop": volts(v["D1_forward"]), "schottky_drop": volts(v["d-schottky_forward"]),
            # Which way C2 goes: the input row sits below zero by the shift (the diode's current comes back through R2),
            # so C2's R3 side is the more positive one until the generator's average is below minus the shift. On one
            # ZT-706S that is turn_avg; on any board, the shift is shift_ratio (R2 / R1) times the output.
            "turn_avg": volts(-shift), "shift_ratio": f"{v['R2'] / v['R1']:g}",
            # The variation: a Schottky diode needs less voltage, so the peaks come that much higher.
            "schottky_rise": volts(v["D1_forward"] - v["d-schottky_forward"]),
            "tau": eng(tau, "s"), "decay_tau": percent(math.exp(-1)),
            "f_fast": eng(FAST_HZ, "Hz", 2), "period_fast": eng(1 / FAST_HZ, "s", 2),
            "f_slow": eng(SLOW_HZ, "Hz", 2), "period_slow": eng(1 / SLOW_HZ, "s", 2),
            "ripple_fast": percent(1 - math.exp(-1 / (FAST_HZ * tau))),
            "ripple_slow": percent(1 - math.exp(-1 / (SLOW_HZ * tau))),
            **drain(v["R2"], v["C2"])}  # C2; R1 stays across C1 and empties that one


def astable_facts(v):
    high, low = 0.693 * (v["R1"] + v["R2"]) * v["C1"], 0.693 * v["R2"] * v["C1"]
    slow = 0.693 * (v["R1"] + 2 * v["R2"]) * 10e-6
    return {"frequency": eng(1 / (high + low), "Hz"), "period": eng(high + low, "s"), "high": eng(high, "s"),
            "low": eng(low, "s"), "duty": percent(high / (high + low)), "supply": volts(v["BT1"], 0),
            "third": volts(v["BT1"] / 3, 0),
            "two_thirds": volts(2 * v["BT1"] / 3, 0), "blink": eng(1 / slow, "Hz", 2), "blink_period": eng(slow, "s", 2)}


ONESHOT_PRETRIGGER = 0.25   # the capture that triggers on the pulse's first edge: the pulse follows the point
CAPACITOR_ABOVE = 0.2       # how far above its mark an electrolytic capacitor can be, as the section says


def oneshot_facts(v):
    pulse = 1.1 * v["R2"] * v["C1"]
    # What lies after the trigger point holds the longest pulse these parts may give. The pulse-width trigger
    # fires at the pulse's end, so it takes the same share of the screen before the point.
    longest = pulse * (1 + CAPACITOR_ABOVE)
    division = time_per_division(longest / ((1 - ONESHOT_PRETRIGGER) * SCREEN_DIVISIONS))
    return {"pulse": eng(pulse, "s", 2), "two_thirds": volts(2 * v["BT1"] / 3, 0),
            "pulse_limit": eng(pulse / 2, "s", 2),  # a pulse-width trigger's "longer than", well inside the pulse
            "longest": eng(longest, "s", 2), "division": eng(division, "s", 2),
            "level": volts(v["BT1"] / 2),  # for the edge trigger: the button's pin and the output both cross it
            "pretrigger": percent(ONESHOT_PRETRIGGER), "pretrigger_end": percent(1 - ONESHOT_PRETRIGGER)}


BASE_EMITTER = 0.65  # volts: a silicon transistor's base-emitter voltage when it conducts, typical
DRIVE = 3.0  # volts: the high level the transistor-switch section tells the reader to set, and to check on channel 1
# The same on the ZT-703S, whose slow square is made from DAC codes 0 to 4000 (Dedicated): by the firmware's default scale,
# 2.54 V at code 4095 (course/firmware.yml, gen_dac_full_scale), that is 2.48 V. An estimate, not measured.
DRIVE_DAC = 2.5
BLINK_HZ, SWITCH_SCOPE_HZ = 2.0, 1000.0  # its square wave: slow enough to see the LED blink, then for the scope


def switch_facts(v):
    return {"drive": volts(DRIVE), "base_current": eng((DRIVE - BASE_EMITTER) / v["R1"], "A", 2),
            "drive_dac": volts(DRIVE_DAC), "base_current_dac": eng((DRIVE_DAC - BASE_EMITTER) / v["R1"], "A", 2),
            "base_emitter": volts(BASE_EMITTER, 2),
            "blink": eng(BLINK_HZ, "Hz", 2), "scope_rate": eng(SWITCH_SCOPE_HZ, "Hz", 2),
            "led_current": eng((v["BT1"] - v["D1_forward"] - v["Q1_saturation"]) / v["R2"], "A", 2),
            "collector_on": volts(v["Q1_saturation"]),
            # Off, only the probe draws current, a few microamperes, and the LED still drops some voltage.
            "collector_off": volts(v["BT1"] - v["D1_forward_low"])}


# The two amplifiers' sine test: the frequency, and the peak-to-peak height to set on channel 1 (the reduced
# signal at the amplifier's input). Small enough that neither output comes near clipping.
TEST_HZ, AMPLIFIER_CH1, OPAMP_CH1 = 1000.0, 0.1, 0.05


SINE_DIVISIONS = 6  # the most of the grid's height that each wave of the sine test takes


def volts_per_division(volts):
    """The smallest of the instrument's volts per division, with the probe at X1, that is at least `volts`: the
    steps are the firmware's own, from the pinned checkout. A header without exactly one list stops the build."""
    path = openosc.root() / "include/openosc/acquisition/ranges.hpp"
    found = re.findall(r"\bValues\[\] = \{([\d, ]+)\}", path.read_text())
    if len(found) != 1:
        raise SystemExit(f"circuits: {path}: {len(found)} lists of ranges, and a fact needs exactly one")
    return min(int(step) / 1000 for step in found[0].split(",") if int(step) / 1000 >= volts)


def sine_test(ch1_target, gain, out_limit, reduction):
    """The facts both amplifier sections quote, all peak-to-peak. `reduction` is how many times the resistors at
    the input make the generator's signal smaller."""
    return {"f_test": eng(TEST_HZ, "Hz", 2), "ch1_target": eng(ch1_target, "V", 2),
            "out_expected": eng(ch1_target * gain, "V", 2), "out_limit": eng(out_limit, "V", 2),
            "ch1_division": eng(volts_per_division(ch1_target / SINE_DIVISIONS), "V", 2),
            "out_division": eng(volts_per_division(ch1_target * gain / SINE_DIVISIONS), "V", 2),
            "reduction": f"{reduction:.0f}", "gen_start": volts(ch1_target * reduction)}


def generator_output(held, charge_r, empty_r, r5, r6, c, emitter=None, reference=None):
    """What C1's charge asks of the generator's output in the two coupled circuits (R5 to the generator, R6 to ground,
    C1 into a bias node held at `held` volts), with the output at rest and its own resistance left out (not
    established). Charging, battery on and C1 empty, the lead going on first: `held` behind `charge_r` (the bias
    Thevenin resistance) into R5 with R6 side by side. Emptying, the battery off and the lead on: C1's charge goes
    through `empty_r` (the bias resistor still joined to ground) and R5 with R6. Of the whole current only R6's share
    of R5 and R6 passes through R5, and so through the output.
    If `emitter` (the amplifier's R4) is given, the transistor's base junction also carries current while the base is
    above BASE_EMITTER: the current through R5 starts at `junction_peak` (the junction's and the resistors' together)
    and the junction stops after `junction_time`, when C1 has fallen to BASE_EMITTER * (1 + par / empty_r) and the
    resistors alone carry `junction_end`. `empty_peak` and `empty_five` are the resistors alone from the start.
    If `reference` is given (the height of the instrument's own 1 kHz square, which is on the terminal while the
    output is off), `reference_peak` is the current through R5 while the square is high: it falls on R5 and on R6
    side by side with the bias resistance behind C1 (C1 passes only the change, so the bias voltage on its far plate
    does not enter). Checked by stepping the amplifier's equations with the transistor as an Ebers-Moll junction
    (beta 100, a 0 to 3.16 V square at 1 kHz, 1 µs steps, from the DC operating point): 289 µA at the peak, against
    290 µA here."""
    par = r5 * r6 / (r5 + r6)
    share = r6 / (r5 + r6)
    out = {"charge_peak": eng(held / (charge_r + par) * share, "A", 2), "charge_five": eng(5 * (charge_r + par) * c, "s", 2),
           "empty_peak": eng(held / (empty_r + par) * share, "A", 2), "empty_tau": eng((empty_r + par) * c, "s", 2),
           "empty_five": eng(5 * (empty_r + par) * c, "s", 2)}
    if emitter is not None:
        # While the junction conducts, the base voltage is (Vc + k) / d and the whole current a * Vc + b, linear in
        # C1's voltage Vc; it stops conducting at Vc = BASE_EMITTER * (1 + par / empty_r).
        k, d = par * BASE_EMITTER / emitter, 1 + par / empty_r + par / emitter
        a = (1 / empty_r + 1 / emitter) / d
        b = k * (1 / empty_r + 1 / emitter) / d - BASE_EMITTER / emitter
        stop = BASE_EMITTER * (1 + par / empty_r)
        if held > stop:
            out["junction_peak"] = eng((a * held + b) * share, "A", 2)
            rest = -b / a
            out["junction_time"] = eng(c / a * math.log((held - rest) / (stop - rest)), "s", 2)
            out["junction_end"] = eng(stop / (empty_r + par) * share, "A", 2)
    if reference is not None:
        out["reference_peak"] = eng(reference / (r5 + r6 * charge_r / (r6 + charge_r)), "A", 2)
    return out


def amplifier_facts(v):
    base = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    emitter = base - BASE_EMITTER
    current = emitter / v["R4"]
    collector = v["BT1"] - current * v["R3"]
    gain = v["R3"] / v["R4"]
    # Clipping starts where the collector meets the rising emitter (the transistor fully on) or the supply
    # (the transistor off), whichever comes first; the swing is symmetric until then.
    fully_on = (collector - emitter - v["Q1_saturation"]) / (1 + 1 / gain)
    off = v["BT1"] - collector
    # The band the resistors' 1 % alone gives: each level at its least and its most over all sixteen corners of the four resistors
    # (each at its low or its high end). The collector's two ends are not the two corners that give the base's: the collector
    # is lowest with the divider high and R3 high and R4 low, and highest with the opposite, so every corner is tried.
    t = 0.01

    def levels(r1, r2, r3, r4):
        b_ = v["BT1"] * r2 / (r1 + r2); e_ = b_ - BASE_EMITTER
        return b_, e_, v["BT1"] - e_ / r4 * r3
    corners = [levels(*(v[k] * (1 + t * s) for k, s in zip(("R1", "R2", "R3", "R4"), signs)))
               for signs in itertools.product((-1, 1), repeat=4)]
    band = {}
    for k, name in enumerate(("base", "emitter", "collector")):
        band[f"{name}_low"] = volts(min(c[k] for c in corners), 2)
        band[f"{name}_high"] = volts(max(c[k] for c in corners), 2)
    return {**sine_test(AMPLIFIER_CH1, gain, 2 * min(fully_on, off), (v["R5"] + v["R6"]) / v["R6"]), **band,
            "base": volts(base), "emitter": volts(emitter), "collector": volts(collector),
            "current": eng(current, "A", 2), "gain": f"{v['R3'] / v['R4']:.1f}",
            **generator_output(base, v["R1"] * v["R2"] / (v["R1"] + v["R2"]), v["R2"], v["R5"], v["R6"], v["C1"], v["R4"],
                               observed("zt706s", "probe_reference", "peak_to_peak"))}


def opamp_facts(v):
    gain = 1 + v["R2"] / v["R1"]
    entry = 1 / (2 * math.pi * (v["R3"] * v["R4"] / (v["R3"] + v["R4"])) * v["C1"])  # C1 into the two bias resistors
    zero, pole = 1 / (2 * math.pi * (v["R1"] + v["R2"]) * v["C2"]), 1 / (2 * math.pi * v["R1"] * v["C2"])

    def response(frequency):  # the whole amplifier, as a share of its gain in the middle of its range
        through = 1 / math.sqrt(1 + (entry / frequency) ** 2)
        feedback = math.sqrt(1 + (frequency / zero) ** 2) / math.sqrt(1 + (frequency / pole) ** 2)
        return through * feedback / gain

    low, high = 0.1, 100.0
    for _ in range(60):  # where the response has fallen to 71 %
        middle = math.sqrt(low * high)
        low, high = (middle, high) if response(middle) < 1 / math.sqrt(2) else (low, middle)
    # The LM358's output reaches ground, but not its supply: the half nearer a limit clips first.
    out_limit = 2 * min(v["BT1"] - v["U1_high_drop"] - v["BT1"] / 2, v["BT1"] / 2)
    return {**sine_test(OPAMP_CH1, gain, out_limit, (v["R5"] + v["R6"]) / v["R6"]),
            "gain": f"{gain:.0f}", "bias": volts(v["BT1"] / 2),
            "gbw": eng(v["U1_gbw"], "Hz", 2), "gbw_b": eng(v["U1_gbw_b"], "Hz", 2),  # the two LM358 kinds
            "bandwidth": eng(v["U1_gbw"] / gain, "Hz", 2), "bandwidth_b": eng(v["U1_gbw_b"] / gain, "Hz", 2),
            "low_cutoff": eng(low, "Hz", 2),
            **generator_output(v["BT1"] / 2, v["R3"] * v["R4"] / (v["R3"] + v["R4"]), v["R4"], v["R5"], v["R6"], v["C1"],
                               reference=observed("zt706s", "probe_reference", "peak_to_peak")),
            **drain(v["R1"], v["C2"])}  # C2: its only other path is through the unpowered chip


def relaxation_facts(v):
    supply, top = v["BT1"], v["BT1"] - v["U1_high_drop"]  # an LM358's output does not reach its supply
    upper, lower = (supply + top) / 3, supply / 3  # three equal resistors: to the supply, to ground, to the output
    rising = v["R4"] * v["C1"] * math.log((top - lower) / (top - upper))
    falling = v["R4"] * v["C1"] * math.log(upper / lower)
    return {"frequency": eng(1 / (rising + falling), "Hz", 2), "lower": volts(lower), "upper": volts(upper),
            "top": volts(top), "ideal": eng(1 / (2 * math.log(2) * v["R4"] * v["C1"]), "Hz", 2)}


def tank_facts(v):
    # The generator is the only source (the project lead's case iii): R1 bounds every current through its output, and
    # the steady part of its wave flows through R1 and the coil's wire. No data gives the generator's levels, so both
    # are per volt: of its average level, and of its largest.
    per_volt = {"dc_current_per_volt": eng(1.0 / (v["R1"] + v["L1_resistance"]), "A"),
                "gen_bound_per_volt": eng(1.0 / v["R1"], "A")}
    resonance = 1 / (2 * math.pi * math.sqrt(v["L1"] * v["C1"]))
    ideal = v["R1"] / (2 * math.pi * resonance * v["L1"])  # a coil without losses
    wire = v["L1_resistance"]

    def share(frequency, r1=v["R1"]):  # channel 2 as a share of channel 1: R1 into C1 beside the coil and its wire
        w = 2j * math.pi * frequency
        both = 1 / (1 / (wire + w * v["L1"]) + w * v["C1"])
        return abs(both / (r1 + both))

    def peak_of(r1):
        return max((resonance * (0.5 + step / 2000) for step in range(2000)), key=lambda f: share(f, r1))  # 0.5 to 1.5 times

    def width_of(r1):
        top = peak_of(r1)

        def edge(inside, outside):  # where the response has fallen to 71 % of its peak
            for _ in range(60):
                middle = (inside + outside) / 2
                inside, outside = (middle, outside) if share(middle, r1) > share(top, r1) / math.sqrt(2) else (inside, middle)
            return inside
        return top, edge(top, top * 4) - edge(top, top / 4)

    def step125(x, up):  # the 1-2-5 step at or beyond x, the way the sweep's ends are set
        k = math.floor(math.log10(x))
        steps = [m * 10 ** e for e in (k - 1, k, k + 1) for m in (1, 2, 5)]
        return min(s for s in steps if s >= x * 0.999) if up else max(s for s in steps if s <= x * 1.001)

    peak, width = width_of(v["R1"])
    swap = {}
    for name, ident in (("big", "r-4k7"), ("small", "r-100")):  # the swap: a bigger and a smaller R1 from the pack
        r1 = v[f"{ident}_value"]
        top, wide = width_of(r1)
        swap.update({f"{name}_r1": eng(r1, "Ω"), f"{name}_peak_share": percent(share(top, r1)), f"{name}_q": f"{top / wide:.1f}"})
    return {**per_volt, **swap, "resonance": eng(resonance, "Hz"), "period": eng(1 / resonance, "s"), "tenth": eng(resonance / 10, "Hz", 2),
            "ten_times": eng(resonance * 10, "Hz", 2), "q_ideal": f"{ideal:.0f}",
            "bandwidth_ideal": eng(resonance / ideal, "Hz", 2), "coil_resistance": eng(wire, "Ω", 2),
            "q_real": f"{peak / width:.1f}", "bandwidth_real": eng(width, "Hz", 2), "peak_share": percent(share(peak)),
            "tenth_share": percent(share(resonance / 10)), "ten_times_share": percent(share(resonance * 10)),
            "sweep_start": eng(step125(0.63 * resonance, False), "Hz"), "sweep_stop": eng(step125(1.25 * resonance, True), "Hz"),
            "sweep_wide": eng(step125(3 * resonance, True), "Hz")}


def bounce_facts(v):
    """A button and its resistor, and the capacitor added to tame the bounces."""
    tau = v["R1"] * v["C1"]
    return {"pressed_current": eng(v["BT1"] / v["R1"], "A", 2), "half": volts(v["BT1"] / 2), "tau": eng(tau, "s", 2),
            "rise": eng(2.2 * tau, "s", 2),  # from a tenth to nine tenths of the way, with the capacitor
            "low_level": volts(0.1 * v["BT1"]), "high_level": volts(0.9 * v["BT1"]), "rise_limit": eng(tau, "s", 2),
            **drain(v["R1"], v["C1"])}


BOARD_VOLTS = 5.0  # what the small computer board's pins and its 5V pin give


def glitch_facts(v):
    width, short = number("glitch", "NORMAL_US") * 1e-6, number("glitch", "SHORT_US") * 1e-6
    period, pulses = number("glitch", "PERIOD_US") * 1e-6, number("glitch", "PULSES")
    return {"full": volts(BOARD_VOLTS, 0), "runt": volts(BOARD_VOLTS * v["R2"] / (v["R1"] + v["R2"])),
            "width": eng(width, "s", 2), "short": eng(short, "s", 2), "period": eng(period, "s", 2),
            "every": f"{pulses}", "fault_every": eng(pulses * period, "s", 2),
            "width_limit": eng(width / 2, "s", 2),  # "shorter than": between the short pulse and the normal one
            "runt_low": volts(0.2 * BOARD_VOLTS), "runt_high": volts(0.8 * BOARD_VOLTS),
            "current": eng(BOARD_VOLTS / (v["R1"] + v["R2"]), "A", 2)}


def slow_rc_facts(v):
    """The same charging as rc-step, slow enough for the multimeter. The meter's own draw is not counted: no
    source gives its input resistance, so the real voltage ends a little lower and gets there a little sooner.
    R2 keeps the button from shorting a charged C1 directly; while it is held, R1 and R2 divide the battery."""
    tau = v["R1"] * v["C1"]
    return {"tau": eng(tau, "s", 2), "five_tau": eng(5 * tau, "s", 2), "half": volts(v["BT1"] / 2),
            "half_time": eng(math.log(2) * tau, "s", 2), "one_tau_voltage": volts(v["BT1"] * (1 - math.exp(-1))),
            "start_current": eng(v["BT1"] / v["R1"], "A", 2),
            "discharge_current": eng(v["BT1"] / v["R2"], "A", 2), "discharge_tau": eng(v["R2"] * v["C1"], "s", 2),
            "pressed_voltage": volts(v["BT1"] * v["R2"] / (v["R1"] + v["R2"]), 2),
            **drain(v["R2"], v["C1"])}  # with SW1 held, once the battery is off


def pot_facts(v):
    top = v["BT1"] * v["RV1"] / (v["R1"] + v["RV1"])  # R1 keeps a wrong connection from shorting the battery
    return {"top": volts(top), "middle": volts(top / 2), "current": eng(v["BT1"] / (v["R1"] + v["RV1"]), "A", 2)}


RESET_LIMIT = 400e-6  # "longer than": above the sensor's longest answer (240 µs) and below the board's reset
# What the OneWire library's code spends, from its source (Paul Stoffregen, OneWire.cpp): a reset is 480 µs low and
# 480 µs released; a bit's slot is 65 to 70 µs. Computed from the code, not measured.
ONEWIRE_RESET, ONEWIRE_BIT = 960e-6, 68e-6
SCRATCHPAD = 9  # bytes the sketch reads back


SCREEN_DIVISIONS = 10  # across the picture, and so across the record behind it


def sketch_wait(sketch, comment, call="delay"):
    """The one delay() (or delayMicroseconds()) in a sketch whose comment starts with `comment`, in seconds."""
    path = REPO / "circuits/sketches" / sketch / f"{sketch}.ino"
    found = re.findall(rf"\b{call}\((\d+)\);\s*// {comment}", path.read_text())
    if len(found) != 1:
        raise SystemExit(f"circuits: {path}: {len(found)} {call}() commented {comment!r}, and a fact needs exactly one")
    return int(found[0]) * {"delay": 1e-3, "delayMicroseconds": 1e-6}[call]


def onewire_facts(v):
    # The decoder's limits are the sensor's data sheet's (onewire.hpp, the comment above the class).
    presence_max = decoder_seconds("onewire", "PresenceLowMaxNs")
    presence_end = decoder_seconds("onewire", "PresenceHighMaxNs") + presence_max  # the latest start, then the longest low
    return {"supply": volts(BOARD_VOLTS, 0), "pull_current": eng(BOARD_VOLTS / v["R1"], "A", 2),
            "monitor_baud": f"{number('onewire', 'MONITOR_BAUD')}",
            "reset": eng(decoder_seconds("onewire", "ResetLowMinNs"), "s", 2), "reset_limit": eng(RESET_LIMIT, "s", 2),
            "presence_max": eng(presence_max, "s", 2), "presence_end": eng(presence_end, "s", 2),
            # What the sketch sends, as the decoder shows it: the library's "skip ROM" (CC), then these two.
            "skip": "CC", "convert": f"{number('onewire', 'CONVERT_COMMAND'):02X}",
            # On the wire: the two command bytes after a reset; then the sketch waits; then the two command bytes
            # and the sensor's memory, and the next conversion follows at once.
            "convert_time": eng(ONEWIRE_RESET + 2 * 8 * ONEWIRE_BIT, "s", 1),
            "read_time": eng(ONEWIRE_RESET + (2 + SCRATCHPAD) * 8 * ONEWIRE_BIT, "s", 1),
            "wait": eng(sketch_wait("onewire", "the sensor needs"), "s", 2),
            "read": f"{number('onewire', 'READ_COMMAND'):02X}", "scratchpad": f"{SCRATCHPAD}"}


# The NEC remote-control format the decoder reads: the receiver's output is low during a burst of the carrier.
LEADER_LOW, LEADER_HIGH, BIT_BURST = 9e-3, 4.5e-3, 560e-6
REPEAT_HIGH = 2.25e-3             # the shorter space of the repeat frame
REPEAT_EARLY, REPEAT_LATE = 108e-3, 110e-3  # from one frame's start to the next: the two data sheets differ (ir.hpp)


IR_DIVISION, IR_PRETRIGGER = 50e-3, 0.25  # the practice section's time per division and pretrigger


def infrared_facts(v):
    # One data frame: the leader, 32 bits, and a closing burst. A standard frame sends the address and the
    # command each followed by its opposite, so it always holds 16 zeros and 16 ones. A zero is a burst and
    # a pause as long as the burst; a one is a burst and a pause three times as long. What a remote sends
    # next, while the key is held, starts one period after the first frame starts: a short repeat frame, or
    # the whole frame again.
    frame = LEADER_LOW + LEADER_HIGH + 16 * 2 * BIT_BURST + 16 * 4 * BIT_BURST + BIT_BURST
    repeat = LEADER_LOW + REPEAT_HIGH + BIT_BURST
    after = (1 - IR_PRETRIGGER) * SCREEN_DIVISIONS * IR_DIVISION  # of the record, from the first leader on
    if not REPEAT_LATE + frame < after:
        raise SystemExit("circuits: infrared: the record after the trigger no longer holds the second frame")
    return {"frame": eng(frame, "s", 2), "repeat_frame": eng(repeat, "s", 2),
            "period_early": eng(REPEAT_EARLY, "s", 3), "period_late": eng(REPEAT_LATE, "s", 3),
            # Both from the first leader's start: when a short repeat is over, and when a whole second frame is.
            "repeat_end_early": eng(REPEAT_EARLY + repeat, "s", 3), "repeat_end_late": eng(REPEAT_LATE + repeat, "s", 3),
            "two_frames": eng(REPEAT_LATE + frame, "s", 2),
            "division": eng(IR_DIVISION, "s", 2), "pretrigger": percent(IR_PRETRIGGER), "after_trigger": eng(after, "s", 3),
            "supply": volts(BOARD_VOLTS, 0), "carrier": eng(v["U1_carrier"], "Hz", 2),
            "leader_low": eng(LEADER_LOW, "s", 2), "leader_high": eng(LEADER_HIGH, "s", 2),
            "bit_low": eng(BIT_BURST, "s", 2), "leader_limit": eng(LEADER_LOW - 1e-3, "s", 2)}


BOARD_CLOCK = 16_000_000  # the ATmega328P board's crystal
UART_IDLE_LIMIT = 100e-6  # "high for longer than": more than any high inside the burst, so only the idle line passes
UART_DIVISION = 100e-6    # the time per division that holds one burst, as the serial section sets it


def _firmware_time_bases():
    """The time per division the firmware can set, in seconds: the table Values[] of timebases.hpp, in nanoseconds."""
    path = openosc.root() / "include/openosc/acquisition/timebases.hpp"
    table = re.search(r"Values\[\]\s*=\s*\{([^}]*)\}", path.read_text())
    if not table:
        raise SystemExit(f"circuits: {path}: the table Values[] is not found")
    return [int(n) * 1e-9 for n in re.findall(r"\d+", table.group(1))]


def serial_uart_facts(v):
    baud = number("serial_uart", "BAUD")
    text = constant("serial_uart", "MESSAGE").strip('"')
    # What the board really sends: Arduino's divider in double-speed mode, in whole numbers as it does it.
    divider = (BOARD_CLOCK // 4 // baud - 1) // 2
    real = BOARD_CLOCK / (8 * (divider + 1))
    sent = (text + "\r\n").encode("ascii")  # println adds the two line-ending bytes
    burst = len(sent) * 10 / real            # a start bit, eight data bits and a stop bit each (Serial's default)
    line = "".join("0" + format(byte, "08b")[::-1] + "1" for byte in sent)  # the bits as they leave, low bit first
    longest_high = max(len(run) for run in line.split("0")) / real
    if not 2 * longest_high < UART_IDLE_LIMIT < number("serial_uart", "LINE_MS") / 1000 - burst:
        raise SystemExit("circuits: serial_uart: UART_IDLE_LIMIT no longer tells the idle line from the burst")
    if burst > (1 - BURST_PRETRIGGER) * 10 * UART_DIVISION:
        raise SystemExit("circuits: serial_uart: the burst does not fit after the trigger point in ten divisions: "
                         "UART_DIVISION is too short")
    if not any(abs(base - UART_DIVISION) < 1e-12 for base in _firmware_time_bases()):
        raise SystemExit("circuits: serial_uart: UART_DIVISION is not one of the firmware's time bases (timebases.hpp)")
    return {"uart_burst": f"{burst * 1000:.1f} ms",
            "uart_high": eng(longest_high, "s", 2), "uart_idle_limit": eng(UART_IDLE_LIMIT, "s", 2),
            "uart_baud": f"{baud}", "uart_real": f"{round(real, -2):.0f}",
            "uart_line": eng(number("serial_uart", "LINE_MS") / 1000, "s", 2),
            "uart_text": text, "uart_bytes": " ".join(f"{byte:02X}" for byte in sent),
            "uart_division": eng(UART_DIVISION, "s", 2), "uart_pretrigger": percent(BURST_PRETRIGGER)}


# A clocked bus: a pulse-width trigger, "more than" the idle limit at the clock's idle level, so that only the
# long pause before a burst passes it; then the time per division and pretrigger that hold that burst. The
# library times are allowances for what the board spends beyond the sketch's own waits, not measurements.
BURST_PRETRIGGER = 0.25
I2C_IDLE_LIMIT, I2C_DIVISION, I2C_LIBRARY_TIME = 1e-3, 500e-6, 50e-6
SPI_IDLE_LIMIT, SPI_DIVISION, SPI_LIBRARY_TIME = 200e-6, 100e-6, 20e-6


def burst_history(sketch, limit, division, longest_inside, burst, pause):
    """Returns the time of the record before the trigger point. The build stops when a sketch has changed so far
    that the settings no longer pick out a burst's start (`longest_inside`: the clock's longest stay at its idle
    level within a burst; `pause`: its stay between bursts) or no longer hold the whole `burst` after it."""
    window = SCREEN_DIVISIONS * division
    history = BURST_PRETRIGGER * window  # it must be longer than the limit, or the long pause cannot be proved
    if not (1.5 * longest_inside < limit < pause / 2 and limit < history and burst < window - history):
        raise SystemExit(f"circuits: {sketch}: the idle limit, time per division and pretrigger no longer catch one burst "
                         "from its start")
    return history


def serial_i2c_facts(v):
    clock = number("serial_i2c", "CLOCK_HZ")
    text = (REPO / "circuits/sketches/serial_i2c/serial_i2c.ino").read_text()
    calls = len(re.findall(r"^\s+callAddress\(", text, re.M))
    if calls != 2:
        raise SystemExit(f"circuits: serial_i2c: {calls} calls in loop(), and the practice section is written for two")
    gap = sketch_wait("serial_i2c", "a short gap", "delayMicroseconds")
    pause = sketch_wait("serial_i2c", "a long pause")
    call = 11 / clock  # a start, the address with its answer bit, and a stop
    history = burst_history("serial_i2c", I2C_IDLE_LIMIT, I2C_DIVISION, gap + I2C_LIBRARY_TIME,
                            calls * call + (calls - 1) * (gap + I2C_LIBRARY_TIME), pause)
    return {"i2c_clock": eng(clock, "Hz"),
            "i2c_first": f"{number('serial_i2c', 'FIRST_ADDRESS'):02X}",
            "i2c_second": f"{number('serial_i2c', 'SECOND_ADDRESS'):02X}",
            "i2c_gap": eng(gap, "s", 2), "i2c_rest": eng(pause, "s", 2),
            "i2c_idle_limit": eng(I2C_IDLE_LIMIT, "s", 2), "i2c_division": eng(I2C_DIVISION, "s", 2),
            "i2c_pretrigger": percent(BURST_PRETRIGGER), "i2c_history": eng(history, "s", 3)}


def serial_spi_facts(v):
    clock = number("serial_spi", "CLOCK_HZ")
    message = constant("serial_spi", "MESSAGE").strip("{}").split(",")
    byte_pause = number("serial_spi", "BYTE_PAUSE_US") * 1e-6
    history = burst_history("serial_spi", SPI_IDLE_LIMIT, SPI_DIVISION,
                            byte_pause + 0.5 / clock + SPI_LIBRARY_TIME,  # the last low half of a byte, then the pause
                            len(message) * 8 / clock + (len(message) - 1) * (byte_pause + SPI_LIBRARY_TIME),
                            sketch_wait("serial_spi", "a long pause"))
    return {"spi_clock": eng(clock, "Hz"), "spi_pause": eng(byte_pause, "s", 2),
            "spi_message": " ".join(f"{int(byte, 0):02X}" for byte in message),
            "spi_rest": eng(sketch_wait("serial_spi", "a long pause"), "s", 2),
            "spi_idle_limit": eng(SPI_IDLE_LIMIT, "s", 2), "spi_division": eng(SPI_DIVISION, "s", 2),
            "spi_pretrigger": percent(BURST_PRETRIGGER), "spi_history": eng(history, "s", 3)}


FACTS = {"serial-uart": serial_uart_facts, "serial-i2c": serial_i2c_facts, "serial-spi": serial_spi_facts,
         "bounce": bounce_facts, "glitch": glitch_facts, "slow-rc": slow_rc_facts, "pot": pot_facts,
         "onewire": onewire_facts, "infrared": infrared_facts,
         "divider": divider_facts, "led": led_facts, "rc-step": rc_facts, "rc-lowpass": rc_facts, "rc-highpass": highpass_facts,
         "pwm": pwm_facts, "rectifier": rectifier_facts, "timer-astable": astable_facts, "timer-oneshot": oneshot_facts,
         "transistor-switch": switch_facts, "amplifier": amplifier_facts, "opamp": opamp_facts,
         "relaxation": relaxation_facts, "tank": tank_facts}


# ---- the drawings -----------------------------------------------------------------------------------
# Every function gets a schemdraw Drawing and t, the texts of the parts ("R1" -> "1 kΩ"). Conventions:
# signals run left to right, the supply is at the top and ground at the bottom; an open circle with a
# coloured name is where a probe, the generator or a lead goes; every drawing shows where the ground
# clips go, and every battery circuit shows its battery.

def _elements():
    import schemdraw
    import schemdraw.elements as elm
    schemdraw.use("svg")
    # Lettering is text, in the page's own face, and a drawing is the same on every machine. schemdraw looks for the
    # package ziamath when it is imported, and with it present it draws lettering as outlines in a face of its own
    # and measures every label with that package, so each drawing's size changes by a few points. tools/maths.py
    # needs the package: so schemdraw is told here that it is not there, and what the machine happens to have
    # installed changes no drawing (found on 10 December 2026, when a candidate build came out with every circuit's
    # lettering as outlines and the web page nearly twice its size).
    import schemdraw.backends.svg as backend
    backend.ziamath = None
    schemdraw.svgconfig.text = "text"
    # A chip's pin numbers stand clear of the leads they number, and a polarised capacitor's plus sign stands above
    # the wire beside the plate: the library's own places for both put the sign on the line once the lettering is
    # real text in the page's face (found by the owner in two figures of 0.23.20-7, then in every drawing that
    # has one).
    elm.Ic.defaults["plblofst"] = 0.13
    for kind in (elm.Capacitor, elm.Capacitor2):
        if getattr(kind, "_plus_moved", False):
            continue
        original = kind.__init__

        def moved(self, *args, _original=original, **kwargs):
            _original(self, *args, **kwargs)
            if self.params.get("polar"):
                plus = self.segments[-1]
                plus.xy = (-0.34, 0.40)
                plus.fontsize = 12
        kind.__init__ = moved
        kind._plus_moved = True
    # A chip's pin numbers print at the drawing's own size, not schemdraw's 11: a drawing scaled to the width of an A4
    # page would take them under 8 pt (the project lead's finding of 2026-12-10).
    elm.Ic.defaults["plblsize"] = 12.5
    return schemdraw, elm


def tap(d, elm, name, where="right", colour=None, at=None):
    """A place to connect a probe, the generator or a meter lead."""
    colour = colour or {"CH1": CH1, "CH2": CH2, "GEN": GEN}.get(name, INK)
    dot = elm.Dot(open=True).color(colour).label(name, where, color=LETTERING.get(name, colour))
    if at is not None:
        dot = dot.at(at)
    d += dot
    return dot


def label(t, reference):
    return f"{reference}\n{t[reference]}"


def clips(d, elm, at, generator=True, where="right"):
    """Where the ground clips of both probes go, and the generator's ground wire with them."""
    text = "ground clips,\nGEN ground" if generator else "ground clips"
    line = elm.Line().at(at)
    d += (line.right() if where == "right" else line.left()).length(1.3)
    d += elm.Dot(open=True).label(text, where)


def supply(d, elm, at, text="+9 V"):
    d += elm.Vdd().at(at).label(text, ofst=0.25)


def _outer_plates(part):
    """The middles of a drawn battery's two outer plates, the long one first, read from the lines that were drawn."""
    plates = []
    for segment in part.segments:
        if len(getattr(segment, "path", ())) != 2:  # a plate is one straight line; the leads have a gap in them
            continue
        (ax, ay), (bx, by) = (part.transform.transform(point) for point in segment.path)
        plates.append((math.hypot(bx - ax, by - ay), ((ax + bx) / 2, (ay + by) / 2)))
    if len(plates) != 4:
        raise SystemExit("circuits: the battery symbol is no longer four plates: read _outer_plates again")
    def distance(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
    first = min(plates, key=lambda plate: distance(plate[1], part.start))
    last = min(plates, key=lambda plate: distance(plate[1], part.end))
    if abs(first[0] - last[0]) < 1e-6:
        raise SystemExit("circuits: the battery symbol's outer plates are the same length: plus cannot be told from minus")
    return (first[1], last[1]) if first[0] > last[0] else (last[1], first[1])


def cell(d, elm, t, heading, length, plus, at=None, text=None, signs=True):
    """BT1. Every battery in every drawing comes from here, so that they cannot disagree: the long outer plate
    is the plus terminal. `heading` is the way it is drawn ("up", "down", "right"), and `plus` is the end that
    the circuit uses as plus: "start" or "end". The plus and minus signs are put beside the plates that were
    drawn, the plus beside the long one, and the build stops if that is not the end the circuit asked for."""
    part = elm.Battery()
    if at is not None:
        part = part.at(at)
    part = getattr(part, heading)().length(length)
    if plus == "end":  # the symbol's own long plate is at its start
        part = part.reverse()
    d += part.label(text or label(t, "BT1"), **({"loc": "bottom"} if text else {}))
    long_plate, short_plate = _outer_plates(part)
    wanted = part.start if plus == "start" else part.end
    other = part.end if plus == "start" else part.start
    if math.hypot(long_plate[0] - wanted[0], long_plate[1] - wanted[1]) > math.hypot(long_plate[0] - other[0], long_plate[1] - other[1]):
        raise SystemExit(f"circuits: a battery is drawn with its long plate away from its plus end (heading {heading}, plus at its {plus})")
    if signs:
        middle = ((part.start[0] + part.end[0]) / 2, (part.start[1] + part.end[1]) / 2)
        span = math.hypot(long_plate[0] - short_plate[0], long_plate[1] - short_plate[1])
        ux, uy = (long_plate[0] - short_plate[0]) / span, (long_plate[1] - short_plate[1]) / span  # towards plus
        sx, sy = (0.45, 0) if abs(uy) > abs(ux) else (0, 0.5)  # beside an upright battery, above a lying one
        d += elm.Label().at((middle[0] + 0.75 * ux + sx, middle[1] + 0.75 * uy + sy)).label("+", fontsize=13)
        d += elm.Label().at((middle[0] - 0.75 * ux + sx, middle[1] - 0.75 * uy + sy)).label("−", fontsize=13)
    return part


def battery(d, elm, t, at, decoupling=None):
    """The battery, drawn beside the circuit: plus to every +9 V symbol, minus to every ground symbol.
    `decoupling` names a small capacitor that sits across the supply, close to the chip."""
    d += (top := elm.Dot().at(at))
    supply(d, elm, top.center)
    cell(d, elm, t, "down", 3, plus="start")  # it starts at the +9 V symbol
    d += elm.Ground()
    if decoupling:
        d += elm.Line().at(top.center).right().length(2.2)
        d += elm.Capacitor().down().length(3).label(label(t, decoupling), "bottom")
        d += elm.Ground()


def draw_divider(d, elm, t):
    source = cell(d, elm, t, "up", 6, plus="end")
    d += elm.Line().right().length(3)
    d += elm.Resistor().down().label(label(t, "R1"))
    d += (middle := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R2"))
    d += (bottom := elm.Dot())
    d += elm.Line().left().tox(source.start)
    d += elm.Line().at(middle.center).right().length(2)
    tap(d, elm, "red lead\n(VΩHz jack)", "right", RED)
    d += elm.Line().at(bottom.center).right().length(2)
    tap(d, elm, "black lead\n(COM jack)", "right")


def _long_leg(d, elm, plus_end, dx, dy):
    """Marks which side of an LED is plus: the end its long leg goes to."""
    d += elm.Label().at((plus_end[0] + dx, plus_end[1] + dy)).label("+ long leg", fontsize=12.5, color=MUTED)


def draw_led(d, elm, t):
    source = cell(d, elm, t, "up", 4, plus="end")
    d += elm.Line().right().length(1)
    d += elm.Resistor().right().label(label(t, "R1"))
    d += elm.Line().right().length(1.2)
    tap(d, elm, "red lead\n(mA jack)", "top", RED)
    d += elm.Gap().right().length(3.4)
    tap(d, elm, "black lead\n(COM jack)", "top")
    d += elm.Line().right().length(1.2)
    d += (light := elm.LED().down().length(4).label(label(t, "D1"), "bottom"))
    _long_leg(d, elm, light.start, -1.2, -1.3)
    d += elm.Line().left().tox(source.start)


def _source(d, elm):
    """The generator at the left, with channel 1 looking at what it gives."""
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")
    return source


def draw_rc(d, elm, t):
    source = _source(d, elm)
    d += elm.Resistor().at(source.center).right().label(label(t, "R1"))
    d += (out := elm.Dot())
    d += (capacitor := elm.Capacitor(polar="C1" in t.polar).down().label(label(t, "C1"), "bottom"))
    d += elm.Ground()
    clips(d, elm, capacitor.end, where="left")
    d += elm.Line().at(out.center).right().length(1.5)
    tap(d, elm, "CH2", "right")


def draw_cr(d, elm, t):
    source = _source(d, elm)
    d += elm.Capacitor().at(source.center).right().label(label(t, "C1"))
    d += (out := elm.Dot())
    d += (resistor := elm.Resistor().down().label(label(t, "R1"), "bottom"))
    d += elm.Ground()
    clips(d, elm, resistor.end, where="left")
    d += elm.Line().at(out.center).right().length(1.5)
    tap(d, elm, "CH2", "right")


def _shared_ground(d, elm, first, second):
    """Two parts' ends joined by one wire to one ground symbol, where the ground clips go."""
    d += elm.Line().at(second).to(first)
    d += elm.Dot().at(first)
    d += elm.Ground().at(first)
    clips(d, elm, first, where="left")


def draw_rectifier(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(0.6)
    # R3 bounds every current through the generator's output (the project lead's rule (i)): the path C2, D1, C1 to
    # ground has no other resistor. C2, plus toward the generator, takes away the steady part of its wave; R2 holds
    # the diode's input at ground.
    d += elm.Resistor().right().label(label(t, "R3"))
    d += elm.Capacitor(polar=True).right().label(label(t, "C2"))
    d += (source := elm.Dot())
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")
    d += (hold := elm.Resistor().at(source.center).down().label(label(t, "R2"), "bottom"))
    d += elm.Diode().at(source.center).right().length(3.6).label(label(t, "D1"))
    d += (out := elm.Dot())
    d += (resistor := elm.Resistor().down().label(label(t, "R1"), "bottom"))
    d += elm.Line().at(out.center).right().length(2.6)
    d += (second := elm.Dot())
    d += (capacitor := elm.Capacitor(polar="C1" in t.polar).down().toy(resistor.end).label(label(t, "C1"), "bottom"))
    # One ground wire under R2, R1 and C1, where the ground clips go.
    d += elm.Line().at(capacitor.end).to(resistor.end)
    d += elm.Line().at(resistor.end).to(hold.end)
    d += elm.Dot().at(resistor.end)
    d += elm.Dot().at(hold.end)
    d += elm.Ground().at(hold.end)
    clips(d, elm, hold.end, where="left")
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH2", "right")


def draw_tank(d, elm, t):
    source = _source(d, elm)
    d += elm.Resistor().at(source.center).right().label(label(t, "R1"))
    d += (out := elm.Dot())
    d += (coil := elm.Inductor2().down().label(label(t, "L1"), "bottom"))
    d += elm.Line().at(out.center).right().length(2.6)
    d += (second := elm.Dot())
    d += (capacitor := elm.Capacitor().down().toy(coil.end).label(label(t, "C1"), "bottom"))
    _shared_ground(d, elm, coil.end, capacitor.end)
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH2", "right")


def _timer(d, elm):
    """A 555 with its supply, reset and ground connected. Returns the chip and the two joints on the supply."""
    d += (timer := elm.Ic555())
    d += elm.Line().at(timer.Vcc).up().length(1.2)
    d += (rail := elm.Dot())
    supply(d, elm, rail.center)
    d += elm.Line().at(timer.RST).up().toy(rail.center)
    d += (reset := elm.Dot())
    d += elm.Line().at(reset.center).to(rail.center)
    d += elm.Ground().at(timer.GND)
    return timer, rail, reset


def draw_astable(d, elm, t):
    timer, rail, reset = _timer(d, elm)
    # Timing chain on the left: R1 from the supply to DIS, R2 from DIS to THR and TRG, C1 to ground.
    d += elm.Line().at(reset.center).left().length(4.4)
    d += elm.Resistor().down().toy(timer.DIS).label(label(t, "R1"))
    d += (discharge := elm.Dot())
    d += elm.Line().at(discharge.center).to(timer.DIS)
    d += elm.Resistor().at(discharge.center).down().toy(timer.THR).label(label(t, "R2"))
    d += (threshold := elm.Dot())
    d += elm.Line().at(threshold.center).to(timer.THR)
    d += elm.Line().at(threshold.center).down().toy(timer.TRG)
    d += (trigger := elm.Dot())
    d += elm.Line().at(trigger.center).to(timer.TRG)
    d += (capacitor := elm.Capacitor().at(trigger.center).down().length(2.4).label(label(t, "C1")))
    d += elm.Ground()
    d += elm.Line().at(trigger.center).left().length(1.6)
    tap(d, elm, "CH2", "left")
    # Output and the control pin's capacitor.
    d += elm.Line().at(timer.OUT).right().length(1.6)
    tap(d, elm, "CH1", "right")
    d += elm.Capacitor().at(timer.CTL).right().length(1.8).label(label(t, "C2"))
    d += (corner := elm.Line().down().length(1.2))
    d += elm.Ground()
    clips(d, elm, corner.end, generator=False)
    battery_below(d, elm, t, decoupling="C3")


def draw_oneshot(d, elm, t):
    timer, rail, reset = _timer(d, elm)
    # Timing, next to the chip: R2 from the supply to DIS and THR, C1 from there to ground.
    d += elm.Line().at(reset.center).left().length(3.0)
    d += (corner := elm.Dot())
    d += elm.Resistor().down().toy(timer.DIS).label(label(t, "R2"), "bottom")
    d += (timing := elm.Dot())
    d += elm.Line().at(timing.center).to(timer.DIS)
    d += elm.Line().at(timing.center).down().toy(timer.THR)
    d += elm.Line().to(timer.THR)
    d += elm.Capacitor(polar=True).at(timing.center).left().length(2.2).label(label(t, "C1"))
    d += elm.Line().down().length(0.5)
    d += elm.Ground()
    # The button, further left: R1 holds TRG high, SW1 pulls it to ground.
    d += elm.Line().at(corner.center).left().length(3.8)
    d += elm.Resistor().down().toy(timer.TRG).label(label(t, "R1"))
    d += (trigger := elm.Dot())
    d += elm.Line().at(trigger.center).to(timer.TRG)
    d += elm.Button().at(trigger.center).down().length(2.4).label("SW1")
    d += elm.Ground()
    d += elm.Line().at(trigger.center).left().length(1.4)
    tap(d, elm, "CH2", "left")
    # Output with its light.
    d += elm.Line().at(timer.OUT).right().length(1.6)
    d += (out := elm.Dot())
    d += elm.Line().right().length(1.2)
    tap(d, elm, "CH1", "right")
    d += elm.Resistor().at(out.center).down().length(2.2).label(label(t, "R3"), "bottom")
    d += (light := elm.LED().down().length(2.2).label(label(t, "D1"), "bottom"))
    _long_leg(d, elm, light.start, -1.25, -0.4)
    d += elm.Ground()
    clips(d, elm, light.end, generator=False)
    battery_below(d, elm, t, decoupling="C2")


def draw_switch(d, elm, t):
    source = _source(d, elm)
    d += elm.Resistor().at(source.center).right().label(label(t, "R1"))
    d += (q := elm.BjtNpn(circle=True).right().label(label(t, "Q1"), "right", ofst=(0.3, -0.6)))
    d += (leg := elm.Line().at(q.emitter).down().length(1.2))
    d += elm.Ground()
    clips(d, elm, leg.end)
    d += elm.Line().at(q.collector).up().length(0.6)
    d += (collector := elm.Dot())
    d += (light := elm.LED().up().length(2.4).reverse().label(label(t, "D1")))
    _long_leg(d, elm, light.end, -0.9, -0.75)
    d += elm.Resistor().up().length(2.4).label(label(t, "R2"))
    supply(d, elm, d.here)
    d += elm.Line().at(collector.center).right().length(2.6)
    tap(d, elm, "CH2", "right")
    battery(d, elm, t, (source.center[0] - 3.4, collector.center[1] + 4.2))


def _reduced(d, elm, t, at, upper, lower):
    """The generator's signal made smaller by two resistors, going left from `at`. Channel 1 looks at the
    reduced signal, so the two traces show what goes into the amplifier and what comes out."""
    d += (reduced := elm.Dot().at(at))
    d += (resistor := elm.Resistor().down().label(label(t, lower)))
    d += elm.Ground()
    clips(d, elm, resistor.end, where="left")
    d += elm.Resistor().at(reduced.center).left().label(label(t, upper))
    tap(d, elm, "GEN", "left")
    d += elm.Line().at(reduced.center).up().length(1)
    tap(d, elm, "CH1", "top")


def draw_amplifier(d, elm, t):
    d += (base := elm.Dot())
    d += elm.Line().right().length(2.2)
    d += (q := elm.BjtNpn(circle=True).right().label(label(t, "Q1"), "right", ofst=(0.3, -0.6)))
    d += elm.Resistor().at(q.emitter).down().label(label(t, "R4"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(q.collector).up().length(0.5)
    d += (collector := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R3"), "bottom")
    d += (rail := elm.Dot())
    supply(d, elm, rail.center)
    d += elm.Resistor().at(base.center).up().toy(rail.center).label(label(t, "R1"))
    d += elm.Line().to(rail.center)
    d += elm.Resistor().at(base.center).down().label(label(t, "R2"))
    d += elm.Ground()
    d += elm.Line().at(collector.center).right().length(2.6)
    tap(d, elm, "CH2", "right")
    d += (coupling := elm.Capacitor(polar=True).at(base.center).left().label(label(t, "C1")))
    _reduced(d, elm, t, coupling.end, "R5", "R6")
    battery(d, elm, t, (coupling.end[0] - 6.6, rail.center[1]))


def _opamp(d, elm):
    """An op-amp with its plus input on top, numbered as the first half of an LM358, and its supply."""
    d += (amp := elm.Opamp(leads=True).flip())
    for anchor, pin, offset in (("in2", "3", (-0.5, 0.35)), ("in1", "2", (-0.5, 0.35)), ("out", "1", (0.45, 0.35))):
        d += elm.Label().at(getattr(amp, anchor)).label(pin, ofst=offset, fontsize=12.5, color=MUTED)
    top, bottom = (amp.vd, amp.vs) if amp.vd[1] > amp.vs[1] else (amp.vs, amp.vd)
    d += elm.Line().at(top).up().length(0.5)
    d += elm.Vdd().label("+9 V  (pin 8)", fontsize=12.5, ofst=0.25)
    d += elm.Line().at(bottom).down().length(0.4)
    d += elm.Ground().label("pin 4", "right", fontsize=12.5, ofst=(0.25, 0.2))
    return amp


def battery_below(d, elm, t, decoupling=None, gap=0.6):
    """The battery as battery() draws it, set under the circuit at its left edge rather than beside it: a drawing
    of a chip with the battery beside it is wide, and the page then scales its type under 8 pt."""
    box = d.get_bbox()
    battery(d, elm, t, (box.xmin + 0.8, box.ymin - gap - 1.0), decoupling=decoupling)


def draw_opamp(d, elm, t):
    amp = _opamp(d, elm)
    # The plus input: held at half the supply by R3 and R4, fed through C1 from the divider R5 and R6.
    d += elm.Line().at(amp.in2).left().length(2.6)
    d += (plus := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R3"))
    supply(d, elm, d.here)
    d += elm.Resistor().at(plus.center).down().label(label(t, "R4"))
    d += elm.Ground()
    d += (coupling := elm.Capacitor(polar=True).at(plus.center).left().label(label(t, "C1")))
    _reduced(d, elm, t, coupling.end, "R5", "R6")
    # Feedback: R2 from the output to the minus input, R1 and C2 from the minus input to ground.
    d += elm.Line().at(amp.out).right().length(1.2)
    d += (out := elm.Dot())
    d += elm.Line().right().length(1.4)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(amp.in1).left().length(0.5)
    d += elm.Line().down().length(2.4)
    d += (corner := elm.Dot())
    d += elm.Resistor().right().tox(out.center).label(label(t, "R2"), "bottom")
    d += elm.Line().up().toy(out.center)
    d += elm.Resistor().at(corner.center).down().length(2.4).label(label(t, "R1"))
    d += elm.Capacitor(polar=True).down().length(2.2).label(label(t, "C2"))
    d += elm.Ground()
    battery_below(d, elm, t, decoupling="C3")


def draw_relaxation(d, elm, t):
    amp = _opamp(d, elm)
    # The plus input: R1 to the supply, R2 to ground and R3 to the output set the two switching levels.
    d += elm.Line().at(amp.in2).left().length(1.0)
    d += (tee := elm.Dot())
    d += elm.Line().left().length(2.2)
    d += (plus := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R1"))
    supply(d, elm, d.here)
    d += (lower := elm.Resistor().at(plus.center).down().label(label(t, "R2")))
    d += elm.Ground()
    clips(d, elm, lower.end, generator=False, where="left")
    d += elm.Line().at(amp.out).right().length(1.4)
    d += (out := elm.Dot())
    d += elm.Line().right().length(1.4)
    tap(d, elm, "CH1", "right")
    d += elm.Line().at(tee.center).up().length(3.4)
    d += elm.Resistor().right().tox(out.center).label(label(t, "R3"))
    d += elm.Line().down().toy(out.center)
    # The minus input: C1 charges and discharges through R4.
    d += elm.Line().at(amp.in1).left().length(0.5)
    d += elm.Line().down().length(2.6)
    d += (minus := elm.Dot())
    d += elm.Resistor().right().tox(out.center).label(label(t, "R4"), "bottom")
    d += elm.Line().up().toy(out.center)
    d += elm.Capacitor().at(minus.center).down().length(2.2).label(label(t, "C1"))
    d += elm.Ground()
    d += elm.Line().at(minus.center).left().length(1.6)
    tap(d, elm, "CH2", "left")
    battery_below(d, elm, t, decoupling="C2")


def _board(d, elm, t, pins, grounds=True, spacing=1.3):
    """The small computer board with only the pins one drawing needs, powered through its USB socket."""
    made = [elm.IcPin(name=name, side="right", anchorname=anchor) for anchor, name in pins]
    made.append(elm.IcPin(name="USB", side="left", anchorname="usb"))
    d += (board := elm.Ic(pins=made, pinspacing=spacing, edgepadH=0.7, edgepadW=1.7, leadlen=0.8).label(t["A1"], "top", ofst=0.15))
    # The power bank's lead goes down, under the board: beside it, its label made the drawings wide.
    d += elm.Line().at(board.usb).left().length(0.6)
    d += elm.Line().down().length(2.6)
    d += elm.Dot(open=True).label("USB power bank", "bottom")
    if grounds:
        d += elm.Line().at(board.gnd).right().length(2.2)
        d += elm.Dot(open=True).label("ground clips", "right")
    return board


def draw_serial_uart(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("tx", "TX (D1)")])
    d += elm.Line().at(board.tx).right().length(2.2)
    tap(d, elm, "CH1", "right")


def draw_serial_spi(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("sck", "SCK (D13)"), ("mosi", "MOSI (D11)")])
    d += elm.Line().at(board.mosi).right().length(2.2)
    tap(d, elm, "CH1", "right")
    d += elm.Line().at(board.sck).right().length(2.2)
    tap(d, elm, "CH2", "right")


def draw_serial_i2c(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("scl", "SCL (A5)"), ("sda", "SDA (A4)"), ("five", "5V")])
    # Two resistors hold both lines at 5 V; the board only ever pulls them low.
    d += elm.Line().at(board.five).right().length(6.0)
    d += (rail := elm.Dot())
    d += elm.Line().at(board.sda).right().length(3.4)
    d += (data := elm.Dot())
    d += elm.Resistor().at((data.center[0], rail.center[1])).down().toy(data.center).label(label(t, "R1"))
    d += elm.Dot().at((data.center[0], rail.center[1]))
    d += elm.Line().at(data.center).right().length(1.0)  # ends before R2, so that no wires cross
    tap(d, elm, "CH1", "right")
    d += elm.Line().at(board.scl).right().length(6.0)
    d += (clock := elm.Dot())
    d += elm.Resistor().at(rail.center).down().toy(clock.center).label(label(t, "R2"), "bottom")
    d += elm.Line().at(clock.center).right().length(1.4)
    tap(d, elm, "CH2", "right")


def _clip(d, elm, at, where="right"):
    """Where the ground clip goes when only one probe is used."""
    line = elm.Line().at(at)
    d += (line.right() if where == "right" else line.left()).length(1.3)
    d += elm.Dot(open=True).label("ground clip", where)


def draw_bounce(d, elm, t):
    d += (rail := elm.Dot().at((0, 0)))
    supply(d, elm, rail.center)
    d += (resistor := elm.Resistor().at(rail.center).down().label(label(t, "R1")))
    d += (node := elm.Dot())
    d += (button := elm.Button().down().length(3).label("SW1"))
    d += elm.Ground()
    _clip(d, elm, button.end, "left")
    d += elm.Line().at(node.center).right().length(2.6)
    d += (second := elm.Dot())
    # Added for the second part: drawn dashed, so that the first part is built without it.
    d += elm.Capacitor().down().length(3).label(label(t, "C1") + "\n(second part)", "bottom").linestyle("--")
    d += elm.Ground()
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH1", "right")
    battery(d, elm, t, (resistor.end[0] - 4.6, rail.center[1]))


def draw_glitch(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("d3", "D3"), ("d2", "D2")], grounds=False)
    _clip(d, elm, board.gnd)
    d += elm.Line().at(board.d2).right().length(1.2)
    d += (upper := elm.Resistor().right().label(label(t, "R1")))
    d += elm.Line().at(board.d3).right().length(1.2)
    d += (lower := elm.Resistor().right().label(label(t, "R2"), "bottom"))
    d += elm.Line().at(upper.end).toy(lower.end)
    d += (joint := elm.Dot().at(((upper.end[0]), (upper.end[1] + lower.end[1]) / 2)))
    d += elm.Line().at(joint.center).right().length(1.8)
    tap(d, elm, "CH1", "right")


def draw_slow_rc(d, elm, t):
    source = cell(d, elm, t, "up", 4, plus="end")
    d += elm.Line().right().length(1)
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (node := elm.Dot())
    d += elm.Capacitor(polar=True).down().length(4).label(label(t, "C1"), "bottom", ofst=0.35)
    d += (foot := elm.Dot())
    d += elm.Line().left().tox(source.start)
    # The button across the capacitor empties it, through R2.
    d += elm.Line().at(node.center).right().length(3.2)
    d += (second := elm.Dot())
    d += elm.Resistor().down().length(2).label(label(t, "R2"), "bottom")
    d += elm.Button().down().toy(foot.center).label("SW1")
    d += elm.Line().left().tox(foot.center)
    d += elm.Line().at(second.center).right().length(2.0)
    tap(d, elm, "red lead\n(VΩHz jack)", "right", RED)
    d += elm.Line().at(foot.center).down().length(1.0)
    d += elm.Line().right().length(5.2)
    tap(d, elm, "black lead\n(COM jack)", "right")


def draw_pot(d, elm, t):
    source = cell(d, elm, t, "up", 5, plus="end")
    d += elm.Line().right().length(0.6)
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (pot := elm.Potentiometer().down().length(5).label(label(t, "RV1"), "top"))
    d += (foot := elm.Dot())
    d += elm.Line().left().tox(source.start)
    d += elm.Line().at(pot.tap).right().length(1.6)
    tap(d, elm, "red lead\n(VΩHz jack)", "right", RED)
    d += elm.Line().at(foot.center).right().length(2.6)
    tap(d, elm, "black lead\n(COM jack)", "right")


def draw_onewire(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("d2", "D2"), ("five", "5V")], grounds=False)
    pins = [elm.IcPin(name="GND", side="left", anchorname="gnd", pin="1"), elm.IcPin(name="DQ", side="left", anchorname="dq", pin="2"),
            elm.IcPin(name="VDD", side="left", anchorname="vdd", pin="3")]
    d += (sensor := elm.Ic(pins=pins, pinspacing=1.3, edgepadH=0.7, edgepadW=0.9, leadlen=0.8).right()
          .at((board.d2[0] + 6.4, board.d2[1])).anchor("dq").label(t["U1"], "top", ofst=0.15))
    for from_pin, to_pin in (("five", "vdd"), ("d2", "dq"), ("gnd", "gnd")):
        d += elm.Line().at(getattr(board, from_pin)).to(getattr(sensor, to_pin))
    # R1 holds the data wire at 5 V; the board and the sensor only ever pull it low.
    d += (top := elm.Dot().at((board.five[0] + 2.2, board.five[1])))
    d += elm.Resistor().at(top.center).down().toy(board.d2).label(label(t, "R1"))
    d += elm.Dot()
    d += (data := elm.Dot().at((board.d2[0] + 4.8, board.d2[1])))
    d += elm.Line().at(data.center).up().length(0.55)
    tap(d, elm, "CH1", "right")
    d += (ground := elm.Dot().at((board.gnd[0] + 3.4, board.gnd[1])))
    d += elm.Line().at(ground.center).down().length(0.9)
    d += elm.Dot(open=True).label("ground clip", "bottom")


def draw_infrared(d, elm, t):
    board = _board(d, elm, t, [("gnd", "GND"), ("five", "5V")], grounds=False, spacing=2.6)
    pins = [elm.IcPin(name="GND", side="left", anchorname="gnd", pin="2"), elm.IcPin(name="OUT", side="left", anchorname="out", pin="1"),
            elm.IcPin(name="VS", side="left", anchorname="vs", pin="3")]
    d += (sensor := elm.Ic(pins=pins, pinspacing=1.3, edgepadH=0.7, edgepadW=0.9, leadlen=0.8).right()
          .at((board.five[0] + 7.0, (board.five[1] + board.gnd[1]) / 2)).anchor("out").label(t["U1"], "top", ofst=0.15))
    d += elm.Line().at(board.five).to(sensor.vs)
    d += elm.Line().at(board.gnd).to(sensor.gnd)
    d += (top := elm.Dot().at((board.five[0] + 2.2, board.five[1])))
    d += elm.Capacitor().at(top.center).down().toy(board.gnd).label(label(t, "C1"), "bottom")
    d += elm.Dot()
    d += elm.Line().at(sensor.out).left().length(2.2)
    tap(d, elm, "CH1", "left")
    d += (ground := elm.Dot().at((board.gnd[0] + 4.6, board.gnd[1])))
    d += elm.Line().at(ground.center).down().length(0.9)
    d += elm.Dot(open=True).label("ground clip", "bottom")


def draw_symbols(d, elm, t):
    """A legend: every symbol the drawings use, with its name."""
    row = [(elm.Resistor, {}, "resistor"), (elm.Capacitor, {}, "capacitor"), (elm.Capacitor, {"polar": True}, "capacitor with\na plus side"),
           (elm.Inductor2, {}, "coil (inductor)"), (elm.Diode, {}, "diode"), (elm.LED, {}, "LED")]
    for index, (element, options, name) in enumerate(row):
        x, y = (index % 3) * 5.2, -(index // 3) * 2.6
        d += element(**options).at((x, y)).right().label(name, "bottom")
    y = -5.6
    d += elm.BjtNpn(circle=True).at((0.6, y)).right().label("transistor", "bottom", ofst=(0, -0.5))
    d += elm.Button().at((5.2, y)).right().label("push button", "bottom")
    cell(d, elm, t, "right", 3, plus="end", at=(10.4, y), text="battery: the long\nline is plus")
    y = -8.8
    d += elm.Vdd().at((1.2, y - 0.6)).label("+9 V", ofst=0.25)
    d += elm.Label().at((1.2, y - 1.2)).label("to the battery's\nred wire", "bottom")
    d += elm.Ground().at((6.4, y))
    d += elm.Label().at((6.4, y - 1.2)).label("ground: to the\nbattery's black wire", "bottom")
    d += elm.Line().at((10.2, y)).right().length(1.2)
    d += elm.Dot()
    d += elm.Line().right().length(1.2)
    d += elm.Dot(open=True).color(CH2).label("CH2", "right", color=CH2)
    d += elm.Label().at((11.4, y - 1.2)).label("a joint, and a place\nfor a probe", "bottom")
    d += elm.Potentiometer().at((0.6, -12.4)).right().label("potentiometer: the\narrow is its middle leg", "bottom")


DRAWINGS = {"bounce": draw_bounce, "glitch": draw_glitch, "slow-rc": draw_slow_rc, "pot": draw_pot,
            "onewire": draw_onewire, "infrared": draw_infrared,
            "symbols": draw_symbols, "divider": draw_divider, "led": draw_led, "rc": draw_rc, "cr": draw_cr,
            "rectifier": draw_rectifier, "astable": draw_astable, "oneshot": draw_oneshot, "switch": draw_switch,
            "amplifier": draw_amplifier, "opamp": draw_opamp, "relaxation": draw_relaxation, "tank": draw_tank,
            "serial-uart": draw_serial_uart, "serial-i2c": draw_serial_i2c, "serial-spi": draw_serial_spi}


def svg(circuit, parts):
    """The circuit's drawing as SVG text, for putting into the page itself: there it takes the page's fonts."""
    schemdraw, elm = _elements()
    drawing = schemdraw.Drawing(show=False)
    drawing.config(unit=3, fontsize=12.5, font=FONT, lw=1.5, color=INK, margin=0.7)
    DRAWINGS[circuit["drawing"]](drawing, elm, texts(circuit, parts))
    text = drawing.get_imagedata("svg").decode()
    # font-family on the root as well as on each text: WeasyPrint does not read the stylesheet's var(--sans) for an SVG,
    # and a text that carries no face of its own (a label added later) would be set in DejaVu Sans in the PDF.
    if text.startswith("<svg ") and "font-family=" not in text[:text.index(">")]:
        text = f'<svg font-family="{FONT}, sans-serif" ' + text[len("<svg "):]
    # The face has the Greek mu (U+03BC) and not the micro sign (U+00B5), which the PDF would set in DejaVu Sans, one letter at a
    # time; the two look the same, so the drawing names the one the face has.
    text = text.replace("\u00b5", "\u03bc")
    if "<text" not in text:
        raise SystemExit(f"circuits: the drawing {circuit['drawing']!r} holds no text element: its lettering was drawn as "
                         "outlines (schemdraw.svgconfig.text), and it must be text in the page's own face")
    return text


# ---- The first team's, for dmm-functions/across -----------------------------------------------------------------------
# The LED circuit with the multimeter's two leads across R1, the loop closed by a jumper wire. New, in front of main() so that it is
# registered before the command line runs; nothing above it is changed, and it shares only the helpers that every drawing uses.

def draw_led_across(d, elm, t):
    source = cell(d, elm, t, "up", 4, plus="end")
    d += elm.Line().right().length(1)
    d += (battery_end := elm.Dot())  # the end of R1 toward the battery, where the red lead goes
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (led_end := elm.Dot())  # the end of R1 toward the LED, where the black lead goes
    d += elm.Line().right().length(3.4).label("jumper wire", "bottom", color=MUTED)
    d += elm.Line().right().length(1.2)
    d += (light := elm.LED().down().length(4).label(label(t, "D1"), "bottom"))
    _long_leg(d, elm, light.start, -1.2, -1.3)
    d += elm.Line().left().tox(source.start)
    d += elm.Line().at(battery_end.center).up().length(1.4)
    tap(d, elm, "red lead\n(V\u03a9Hz jack)", "top", RED)
    d += elm.Line().at(led_end.center).up().length(1.4)
    tap(d, elm, "black lead\n(COM jack)", "top")


DRAWINGS["led-across"] = draw_led_across


def main(argv):
    circuits, parts, kits, book = load()
    out = REPO / "build/circuits"
    out.mkdir(parents=True, exist_ok=True)
    for ident, circuit in circuits.items():
        if argv and ident not in argv:
            continue
        (out / f"{ident}.svg").write_text(svg(circuit, parts))
        facts = ", ".join(f"{name} {value}" for name, value in circuit["facts"].items() if not name.endswith("_hz"))
        print(f"{ident}: {facts}")


if __name__ == "__main__":
    main(sys.argv[1:])
