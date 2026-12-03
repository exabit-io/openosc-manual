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
import math
from pathlib import Path
import sys

import yaml

REPO = Path(__file__).resolve().parents[1]
INK, MUTED, CH1, CH2, GEN, RED = "#1c2430", "#566273", "#b88a00", "#1d74d0", "#1b7a43", "#b3261e"
FONT = "Atkinson Hyperlegible Next"


class Texts(dict):
    """Reference designator -> the short text printed beside the symbol; .polar names the capacitors that
    have a plus side (the electrolytic ones), which the drawing must show."""
    polar = frozenset()


def load():
    """(circuits, parts, kits, book) with every part of every circuit resolved against the catalogue."""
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
    return data["circuits"], parts, kits, data["book"]


def values(circuit, parts):
    """Reference designator -> number in ohms, farads, henries or volts, for the parts that have one.
    Other numbers of a part are found as <designator>_<name>, for example D1_forward."""
    found = {}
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

def rc_facts(v):
    """A resistor into a capacitor: the step response and the low-pass filter."""
    tau = v["R1"] * v["C1"]
    cutoff = 1 / (2 * math.pi * tau)

    def share(ratio):  # how much of the input a low-pass lets through at ratio times the cutoff frequency
        return percent(1 / math.sqrt(1 + ratio ** 2))

    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "rise": eng(2.2 * tau, "s", 2),
            "cutoff": eng(cutoff, "Hz"), "cutoff_hz": cutoff,
            "tenth": eng(cutoff / 10, "Hz", 2), "ten_times": eng(cutoff * 10, "Hz", 2),
            "share_tenth": share(0.1), "share_cutoff": share(1), "share_ten_times": share(10),
            "lag_cutoff": "45°", "bigger_r_cutoff": eng(cutoff / 10, "Hz"),
            # For the step: the fastest square wave whose half period still lasts five time constants,
            # the one the section uses, and how far the capacitor has got after one and after five.
            "square_max": eng(1 / (10 * tau), "Hz", 2), "square": eng(1 / (20 * tau), "Hz", 2),
            "one_tau_share": percent(1 - math.exp(-1)), "five_tau_share": percent(1 - math.exp(-5))}


def highpass_facts(v):
    """A capacitor into a resistor: what a high-pass filter lets through, and how far its output leads."""
    tau = v["R1"] * v["C1"]
    cutoff = 1 / (2 * math.pi * tau)

    def share(ratio):
        return percent(ratio / math.sqrt(1 + ratio ** 2))

    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "cutoff": eng(cutoff, "Hz"), "cutoff_hz": cutoff,
            "tenth": eng(cutoff / 10, "Hz", 2), "ten_times": eng(cutoff * 10, "Hz", 2),
            "share_tenth": share(0.1), "share_cutoff": share(1), "share_ten_times": share(10),
            "lead_cutoff": "45°", "bigger_r_cutoff": eng(cutoff / 10, "Hz")}


PWM_HZ = 1000.0  # the square wave the pwm section sets; on the ZT-703S a square wave is made by PWM from 1 kHz up


def pwm_facts(v):
    """Pulses smoothed by a resistor and a capacitor: the average, and the ripple left on it at half on."""
    tau = v["R1"] * v["C1"]
    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "cutoff": eng(1 / (2 * math.pi * tau), "Hz"),
            "pwm_hz": eng(PWM_HZ, "Hz", 2), "period_pwm": eng(1 / PWM_HZ, "s", 2),
            "ripple": percent(0.25 / (PWM_HZ * tau))}


def divider_facts(v):
    out = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    large = 1e6  # the variation with 1 MΩ in place of R1: a few millivolts to measure
    return {"out": volts(out, 2), "current": eng(v["BT1"] / (v["R1"] + v["R2"]), "A"),
            "thevenin": eng(v["R1"] * v["R2"] / (v["R1"] + v["R2"]), "Ω"),
            "mv_out": eng(v["BT1"] * v["R2"] / (large + v["R2"]), "V"), "mv_current": eng(v["BT1"] / (large + v["R2"]), "A", 2)}


def led_facts(v):
    return {"forward": volts(v["D1_forward"]), "current": eng((v["BT1"] - v["D1_forward"]) / v["R1"], "A", 2)}


FAST_HZ, SLOW_HZ = 1000.0, 100.0  # the two sine waves the rectifier section compares


def rectifier_facts(v):
    tau = v["R1"] * v["C1"]
    # Half-wave: the capacitor is filled once a cycle and empties through R1 for the rest of it.
    return {"tau": eng(tau, "s"), "decay_tau": percent(math.exp(-1)),
            "f_fast": eng(FAST_HZ, "Hz", 2), "period_fast": eng(1 / FAST_HZ, "s", 2),
            "f_slow": eng(SLOW_HZ, "Hz", 2), "period_slow": eng(1 / SLOW_HZ, "s", 2),
            "ripple_fast": percent(1 - math.exp(-1 / (FAST_HZ * tau))),
            "ripple_slow": percent(1 - math.exp(-1 / (SLOW_HZ * tau)))}


def astable_facts(v):
    high, low = 0.693 * (v["R1"] + v["R2"]) * v["C1"], 0.693 * v["R2"] * v["C1"]
    slow = 0.693 * (v["R1"] + 2 * v["R2"]) * 10e-6
    return {"frequency": eng(1 / (high + low), "Hz"), "period": eng(high + low, "s"), "high": eng(high, "s"),
            "low": eng(low, "s"), "duty": percent(high / (high + low)), "third": volts(v["BT1"] / 3, 0),
            "two_thirds": volts(2 * v["BT1"] / 3, 0), "blink": eng(1 / slow, "Hz", 2), "blink_period": eng(slow, "s", 2)}


def oneshot_facts(v):
    return {"pulse": eng(1.1 * v["R2"] * v["C1"], "s", 2), "two_thirds": volts(2 * v["BT1"] / 3, 0)}


DRIVE = 3.0  # volts: the high level the transistor-switch section tells the reader to set, and to check on channel 1


def switch_facts(v):
    return {"drive": volts(DRIVE), "base_current": eng((DRIVE - 0.65) / v["R1"], "A", 2),
            "led_current": eng((v["BT1"] - v["D1_forward"] - v["Q1_saturation"]) / v["R2"], "A", 2),
            "collector_on": volts(v["Q1_saturation"]),
            # Off, only the probe draws current, a few microamperes, and the LED still drops some voltage.
            "collector_off": volts(v["BT1"] - v["D1_forward_low"])}


def amplifier_facts(v):
    base = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    emitter = base - 0.65
    current = emitter / v["R4"]
    collector = v["BT1"] - current * v["R3"]
    return {"base": volts(base), "emitter": volts(emitter), "collector": volts(collector),
            "current": eng(current, "A", 2), "gain": f"{v['R3'] / v['R4']:.1f}",
            "reduction": f"{(v['R5'] + v['R6']) / v['R6']:.0f}"}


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
    return {"gain": f"{gain:.0f}", "bias": volts(v["BT1"] / 2), "bandwidth": eng(1e6 / gain, "Hz", 2),
            "low_cutoff": eng(low, "Hz", 2), "reduction": f"{(v['R5'] + v['R6']) / v['R6']:.0f}"}


def relaxation_facts(v):
    supply, top = v["BT1"], v["BT1"] - v["U1_high_drop"]  # an LM358's output does not reach its supply
    upper, lower = (supply + top) / 3, supply / 3  # three equal resistors: to the supply, to ground, to the output
    rising = v["R4"] * v["C1"] * math.log((top - lower) / (top - upper))
    falling = v["R4"] * v["C1"] * math.log(upper / lower)
    return {"frequency": eng(1 / (rising + falling), "Hz", 2), "lower": volts(lower), "upper": volts(upper),
            "top": volts(top), "ideal": eng(1 / (2 * math.log(2) * v["R4"] * v["C1"]), "Hz", 2)}


def tank_facts(v):
    resonance = 1 / (2 * math.pi * math.sqrt(v["L1"] * v["C1"]))
    quality = v["R1"] / (2 * math.pi * resonance * v["L1"])  # a coil without losses; a real one gives less
    return {"resonance": eng(resonance, "Hz"), "period": eng(1 / resonance, "s"), "q": f"{quality:.0f}",
            "bandwidth": eng(resonance / quality, "Hz", 2), "tenth": eng(resonance / 10, "Hz", 2),
            "ten_times": eng(resonance * 10, "Hz", 2)}


FACTS = {"divider": divider_facts, "led": led_facts, "rc-step": rc_facts, "rc-lowpass": rc_facts, "rc-highpass": highpass_facts,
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
    return schemdraw, elm


def tap(d, elm, name, where="right", colour=None, at=None):
    """A place to connect a probe, the generator or a meter lead."""
    colour = colour or {"CH1": CH1, "CH2": CH2, "GEN": GEN}.get(name, INK)
    dot = elm.Dot(open=True).color(colour).label(name, where, color=colour)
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


def battery(d, elm, t, at, decoupling=None):
    """The battery, drawn beside the circuit: plus to every +9 V symbol, minus to every ground symbol.
    `decoupling` names a small capacitor that sits across the supply, close to the chip."""
    d += (top := elm.Dot().at(at))
    supply(d, elm, top.center)
    d += elm.Battery().down().length(3).reverse().label(label(t, "BT1"))
    d += elm.Label().at((at[0] + 0.45, at[1] - 0.75)).label("+", fontsize=13)
    d += elm.Label().at((at[0] + 0.45, at[1] - 2.25)).label("−", fontsize=13)
    d += elm.Ground()
    if decoupling:
        d += elm.Line().at(top.center).right().length(2.2)
        d += elm.Capacitor().down().length(3).label(label(t, decoupling), "bottom")
        d += elm.Ground()


def draw_divider(d, elm, t):
    d += (cell := elm.Battery().up().length(6).reverse().label(label(t, "BT1")))
    d += elm.Label().at((cell.start[0] + 0.45, cell.start[1] + 3.75)).label("+", fontsize=13)
    d += elm.Label().at((cell.start[0] + 0.45, cell.start[1] + 2.25)).label("−", fontsize=13)
    d += elm.Line().right().length(3)
    d += elm.Resistor().down().label(label(t, "R1"))
    d += (middle := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R2"))
    d += (bottom := elm.Dot())
    d += elm.Line().left().tox(cell.start)
    d += elm.Line().at(middle.center).right().length(2)
    tap(d, elm, "red lead\n(VΩHz jack)", "right", RED)
    d += elm.Line().at(bottom.center).right().length(2)
    tap(d, elm, "black lead\n(COM jack)", "right")


def draw_led(d, elm, t):
    d += (cell := elm.Battery().up().length(4).reverse().label(label(t, "BT1")))
    d += elm.Label().at((cell.start[0] + 0.45, cell.start[1] + 2.75)).label("+", fontsize=13)
    d += elm.Label().at((cell.start[0] + 0.45, cell.start[1] + 1.25)).label("−", fontsize=13)
    d += elm.Line().right().length(1)
    d += elm.Resistor().right().label(label(t, "R1"))
    d += elm.Line().right().length(1.2)
    tap(d, elm, "red lead\n(mA jack)", "top", RED)
    d += elm.Gap().right().length(3.4)
    tap(d, elm, "black lead\n(COM jack)", "top")
    d += elm.Line().right().length(1.2)
    d += elm.LED().down().length(4).label(label(t, "D1"), "bottom")
    d += elm.Line().left().tox(cell.start)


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


def draw_rectifier(d, elm, t):
    source = _source(d, elm)
    d += elm.Schottky().at(source.center).right().label(label(t, "D1"))
    d += (out := elm.Dot())
    d += (resistor := elm.Resistor().down().label(label(t, "R1"), "bottom"))
    d += elm.Ground()
    clips(d, elm, resistor.end, where="left")
    d += elm.Line().at(out.center).right().length(2.6)
    d += (second := elm.Dot())
    d += elm.Capacitor(polar=True).down().label(label(t, "C1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH2", "right")


def draw_tank(d, elm, t):
    source = _source(d, elm)
    d += elm.Resistor().at(source.center).right().label(label(t, "R1"))
    d += (out := elm.Dot())
    d += (coil := elm.Inductor2().down().label(label(t, "L1"), "bottom"))
    d += elm.Ground()
    clips(d, elm, coil.end, where="left")
    d += elm.Line().at(out.center).right().length(2.6)
    d += (second := elm.Dot())
    d += elm.Capacitor().down().label(label(t, "C1"), "bottom")
    d += elm.Ground()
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
    battery(d, elm, t, (capacitor.end[0] - 6.4, rail.center[1] - 1.2), decoupling="C3")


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
    d += elm.Line().at(corner.center).left().length(4.4)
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
    d += elm.Ground()
    clips(d, elm, light.end, generator=False)
    battery(d, elm, t, (trigger.center[0] - 5.2, rail.center[1] - 1.2), decoupling="C2")


def draw_switch(d, elm, t):
    source = _source(d, elm)
    d += elm.Resistor().at(source.center).right().label(label(t, "R1"))
    d += (q := elm.BjtNpn(circle=True).right().label(label(t, "Q1"), "right", ofst=(0.3, -0.6)))
    d += (leg := elm.Line().at(q.emitter).down().length(1.2))
    d += elm.Ground()
    clips(d, elm, leg.end)
    d += elm.Line().at(q.collector).up().length(0.6)
    d += (collector := elm.Dot())
    d += elm.LED().up().length(2.4).reverse().label(label(t, "D1"))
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
        d += elm.Label().at(getattr(amp, anchor)).label(pin, ofst=offset, fontsize=9.5, color=MUTED)
    top, bottom = (amp.vd, amp.vs) if amp.vd[1] > amp.vs[1] else (amp.vs, amp.vd)
    d += elm.Line().at(top).up().length(0.5)
    d += elm.Vdd().label("+9 V  (pin 8)", fontsize=10.5, ofst=0.25)
    d += elm.Line().at(bottom).down().length(0.4)
    d += elm.Ground().label("pin 4", "right", fontsize=10.5, ofst=(0.25, 0.2))
    return amp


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
    battery(d, elm, t, (coupling.end[0] - 6.6, plus.center[1] + 3), decoupling="C3")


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
    battery(d, elm, t, (plus.center[0] - 5.6, plus.center[1] + 3), decoupling="C2")


def _board(d, elm, t, pins):
    """The small computer board with only the pins one drawing needs, powered through its USB socket."""
    made = [elm.IcPin(name=name, side="right", anchorname=anchor) for anchor, name in pins]
    made.append(elm.IcPin(name="USB", side="left", anchorname="usb"))
    d += (board := elm.Ic(pins=made, pinspacing=1.3, edgepadH=0.7, edgepadW=1.7, leadlen=0.8).label(t["A1"], "top"))
    d += elm.Line().at(board.usb).left().length(1.2)
    d += elm.Dot(open=True).label("USB power bank", "left")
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
    d += elm.Battery().at((10.4, y)).right().reverse().label("battery: the long\nline is plus", "bottom")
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


DRAWINGS = {"symbols": draw_symbols, "divider": draw_divider, "led": draw_led, "rc": draw_rc, "cr": draw_cr,
            "rectifier": draw_rectifier, "astable": draw_astable, "oneshot": draw_oneshot, "switch": draw_switch,
            "amplifier": draw_amplifier, "opamp": draw_opamp, "relaxation": draw_relaxation, "tank": draw_tank,
            "serial-uart": draw_serial_uart, "serial-i2c": draw_serial_i2c, "serial-spi": draw_serial_spi}


def svg(circuit, parts):
    """The circuit's drawing as SVG text, for putting into the page itself: there it takes the page's fonts."""
    schemdraw, elm = _elements()
    drawing = schemdraw.Drawing(show=False)
    drawing.config(unit=3, fontsize=12.5, font=FONT, lw=1.5, color=INK, margin=0.7)
    DRAWINGS[circuit["drawing"]](drawing, elm, texts(circuit, parts))
    return drawing.get_imagedata("svg").decode()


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
