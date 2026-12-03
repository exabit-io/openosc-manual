#!/usr/bin/env python3
"""The practice circuits of the manual: their drawings, their numbers and their parts lists.

  python3 tools/circuits.py             # draw every circuit to build/circuits/*.svg and print the facts
  python3 tools/circuits.py rc timer    # only these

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
    return data["circuits"], parts, kits, data["book"]


def values(circuit, parts):
    """Reference designator -> number in ohms, farads, henries or volts, for the parts that have one."""
    return {reference: parts[name]["value"] for reference, name in circuit["parts"].items() if "value" in parts[name]}


def texts(circuit, parts):
    """Reference designator -> the short text printed beside the symbol."""
    return {reference: parts[name]["text"] for reference, name in circuit["parts"].items()}


def eng(value, unit, digits=3):
    """1590 Hz -> '1.59 kHz', 0.0001 s -> '100 µs'. A no-break space joins number and unit."""
    if value == 0:
        return f"0 {unit}"
    exponent = min(max(math.floor(math.log10(abs(value)) / 3), -4), 3)
    scaled = value / 10 ** (3 * exponent)
    text = f"{scaled:.{digits}g}"
    if "e" in text:
        text = f"{scaled:.0f}"
    return f"{text} {['p', 'n', 'µ', 'm', '', 'k', 'M', 'G'][exponent + 4]}{unit}"


# ---- the numbers ------------------------------------------------------------------------------------

def rc_facts(v):
    tau = v["R1"] * v["C1"]
    cutoff = 1 / (2 * math.pi * tau)

    def share(ratio):  # how much of the input a low-pass lets through at ratio times the cutoff frequency
        percent = 100 / math.sqrt(1 + ratio ** 2)
        return f"{percent:.1f}\u00a0%" if percent > 99 else f"{percent:.0f}\u00a0%"

    return {"tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"), "cutoff": eng(cutoff, "Hz"), "cutoff_hz": cutoff,
            "tenth": eng(cutoff / 10, "Hz", 2), "ten_times": eng(cutoff * 10, "Hz", 2),
            "share_tenth": share(0.1), "share_cutoff": share(1), "share_ten_times": share(10),
            "lag_cutoff": "45°", "bigger_r_cutoff": eng(cutoff / 10, "Hz")}


def divider_facts(v):
    out = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    return {"out": f"{out:.2f} V", "current": eng(v["BT1"] / (v["R1"] + v["R2"]), "A"),
            "thevenin": eng(v["R1"] * v["R2"] / (v["R1"] + v["R2"]), "Ω")}


def led_facts(v):
    forward = 1.9  # volts, a typical red LED; the section tells the reader to measure the real one
    return {"forward": f"{forward} V", "current": eng((v["BT1"] - forward) / v["R1"], "A", 2)}


def rectifier_facts(v):
    tau = v["R1"] * v["C1"]
    return {"tau": eng(tau, "s"), "ripple_1k": f"{100 * 0.001 / tau:.0f} %", "ripple_100": f"{100 * (1 - math.exp(-0.01 / tau)):.0f} %"}


def astable_facts(v):
    high, low = 0.693 * (v["R1"] + v["R2"]) * v["C1"], 0.693 * v["R2"] * v["C1"]
    slow = 0.693 * (v["R1"] + 2 * v["R2"]) * 10e-6
    return {"frequency": eng(1 / (high + low), "Hz"), "period": eng(high + low, "s"), "high": eng(high, "s"),
            "low": eng(low, "s"), "duty": f"{100 * high / (high + low):.0f} %", "third": f"{v['BT1'] / 3:.0f} V",
            "two_thirds": f"{2 * v['BT1'] / 3:.0f} V", "blink": eng(1 / slow, "Hz", 2), "blink_period": eng(slow, "s", 2)}


def oneshot_facts(v):
    return {"pulse": eng(1.1 * v["R2"] * v["C1"], "s", 2), "two_thirds": f"{2 * v['BT1'] / 3:.0f} V"}


def switch_facts(v):
    return {"base_current": eng((3.0 - 0.65) / v["R1"], "A", 2), "led_current": eng((v["BT1"] - 1.9 - 0.2) / v["R2"], "A", 2)}


def amplifier_facts(v):
    base = v["BT1"] * v["R2"] / (v["R1"] + v["R2"])
    emitter = base - 0.65
    current = emitter / v["R4"]
    collector = v["BT1"] - current * v["R3"]
    return {"base": f"{base:.1f} V", "emitter": f"{emitter:.1f} V", "collector": f"{collector:.1f} V",
            "current": eng(current, "A", 2), "gain": f"{v['R3'] / v['R4']:.1f}"}


def opamp_facts(v):
    gain = 1 + v["R2"] / v["R1"]
    return {"gain": f"{gain:.0f}", "bias": f"{v['BT1'] / 2:.1f} V", "bandwidth": eng(1e6 / gain, "Hz", 2),
            "low_cutoff": eng(1 / (2 * math.pi * v["R1"] * v["C2"]), "Hz", 2)}


def relaxation_facts(v):
    return {"frequency": eng(1 / (2 * math.log(2) * v["R4"] * v["C1"]), "Hz", 2), "third": f"{v['BT1'] / 3:.0f} V",
            "two_thirds": f"{2 * v['BT1'] / 3:.0f} V"}


def tank_facts(v):
    resonance = 1 / (2 * math.pi * math.sqrt(v["L1"] * v["C1"]))
    return {"resonance": eng(resonance, "Hz"), "period": eng(1 / resonance, "s")}


FACTS = {"divider": divider_facts, "led": led_facts, "rc-step": rc_facts, "rc-lowpass": rc_facts, "rc-highpass": rc_facts,
         "pwm": rc_facts, "rectifier": rectifier_facts, "timer-astable": astable_facts, "timer-oneshot": oneshot_facts,
         "transistor-switch": switch_facts, "amplifier": amplifier_facts, "opamp": opamp_facts,
         "relaxation": relaxation_facts, "tank": tank_facts}


# ---- the drawings -----------------------------------------------------------------------------------
# Every function gets a schemdraw Drawing and t, the texts of the parts ("R1" -> "1 kΩ"). Conventions:
# signals run left to right, the supply is at the top and ground at the bottom; an open circle with a
# coloured name is where a probe or a lead goes (CH1, CH2, GEN, the meter's leads).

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


def draw_divider(d, elm, t):
    d += (battery := elm.Battery().up().length(6).reverse().label(label(t, "BT1")))
    d += elm.Line().right().length(3)
    d += elm.Resistor().down().label(label(t, "R1"))
    d += (middle := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R2"))
    d += (bottom := elm.Dot())
    d += elm.Line().left().tox(battery.start)
    d += elm.Line().at(middle.center).right().length(2)
    tap(d, elm, "red lead", "right", RED)
    d += elm.Line().at(bottom.center).right().length(2)
    tap(d, elm, "black lead", "right")


def draw_led(d, elm, t):
    d += (battery := elm.Battery().up().length(4).reverse().label(label(t, "BT1")))
    d += elm.Line().right().length(1)
    d += elm.Resistor().right().label(label(t, "R1"))
    d += elm.Line().right().length(0.8)
    tap(d, elm, "red lead", "top", RED)
    d += elm.Gap().right().length(2.2)
    tap(d, elm, "black lead", "top")
    d += elm.Line().right().length(0.8)
    d += elm.LED().down().length(4).label(label(t, "D1"), "bottom")
    d += elm.Line().left().tox(battery.start)


def draw_rc(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (out := elm.Dot())
    d += elm.Capacitor().down().label(label(t, "C1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(out.center).right().length(1.5)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def draw_cr(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Capacitor().right().label(label(t, "C1"))
    d += (out := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(out.center).right().length(1.5)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def draw_rectifier(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Schottky().right().label(label(t, "D1"))
    d += (out := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(out.center).right().length(2.4)
    d += (second := elm.Dot())
    d += elm.Capacitor(polar=True).down().label(label(t, "C1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def _supply(d, elm, at, text="+9 V"):
    d += elm.Vdd().at(at).label(text, ofst=0.25)


def draw_astable(d, elm, t):
    d += (timer := elm.Ic555())
    # Supply and reset.
    d += elm.Line().at(timer.Vcc).up().length(1.2)
    d += (rail := elm.Dot())
    _supply(d, elm, rail.center)
    d += elm.Line().at(timer.RST).up().toy(rail.center)
    d += elm.Line().left().tox(rail.center)
    d += elm.Ground().at(timer.GND)
    # Timing chain on the left: R1 from the supply to DIS, R2 from DIS to THR and TRG, C1 to ground.
    d += elm.Line().at(rail.center).left().length(5.2)
    d += elm.Resistor().down().toy(timer.DIS).label(label(t, "R1"))
    d += (discharge := elm.Dot())
    d += elm.Line().right().tox(timer.DIS)
    d += elm.Resistor().at(discharge.center).down().toy(timer.THR).label(label(t, "R2"))
    d += (threshold := elm.Dot())
    d += elm.Line().right().tox(timer.THR)
    d += elm.Line().at(threshold.center).down().toy(timer.TRG)
    d += (trigger := elm.Dot())
    d += elm.Line().right().tox(timer.TRG)
    d += elm.Capacitor().at(trigger.center).down().length(2.4).label(label(t, "C1"))
    d += elm.Ground()
    d += elm.Line().at(trigger.center).left().length(1.6)
    tap(d, elm, "CH2", "left")
    # Output and the control pin's capacitor.
    d += elm.Line().at(timer.OUT).right().length(1.6)
    tap(d, elm, "CH1", "right")
    d += elm.Capacitor().at(timer.CTL).right().length(1.8).label(label(t, "C2"))
    d += elm.Line().down().length(1.2)
    d += elm.Ground()


def draw_oneshot(d, elm, t):
    d += (timer := elm.Ic555())
    d += elm.Line().at(timer.Vcc).up().length(1.2)
    d += (rail := elm.Dot())
    _supply(d, elm, rail.center)
    d += elm.Line().at(timer.RST).up().toy(rail.center)
    d += elm.Line().left().tox(rail.center)
    d += elm.Ground().at(timer.GND)
    # Timing, next to the chip: R2 from the supply to DIS and THR, C1 from there to ground.
    d += elm.Line().at(rail.center).left().length(4.2)
    d += (corner := elm.Dot())
    d += elm.Resistor().down().toy(timer.DIS).label(label(t, "R2"), "bottom")
    d += (timing := elm.Dot())
    d += elm.Line().right().tox(timer.DIS)
    d += elm.Line().at(timing.center).down().toy(timer.THR)
    d += elm.Line().right().tox(timer.THR)
    d += elm.Capacitor(polar=True).at(timing.center).left().length(2.2).label(label(t, "C1"))
    d += elm.Line().down().length(0.5)
    d += elm.Ground()
    # The button, further left: R1 holds TRG high, SW1 pulls it to ground.
    d += elm.Line().at(corner.center).left().length(4.4)
    d += elm.Resistor().down().toy(timer.TRG).label(label(t, "R1"))
    d += (trigger := elm.Dot())
    d += elm.Line().right().tox(timer.TRG)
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
    d += elm.LED().down().length(2.2).label(label(t, "D1"), "bottom")
    d += elm.Ground()


def draw_switch(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (q := elm.BjtNpn(circle=True).right().label(label(t, "Q1"), "right", ofst=(0.3, -0.6)))
    d += elm.Line().at(q.emitter).down().length(1.2)
    d += elm.Ground()
    d += elm.Line().at(q.collector).up().length(0.6)
    d += (collector := elm.Dot())
    d += elm.LED().up().length(2.4).reverse().label(label(t, "D1"))
    d += elm.Resistor().up().length(2.4).label(label(t, "R2"))
    _supply(d, elm, d.here)
    d += elm.Line().at(collector.center).right().length(2.6)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def draw_amplifier(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Capacitor(polar=True).right().reverse().label(label(t, "C1"))
    d += (base := elm.Dot())
    d += elm.Line().right().length(2.2)
    d += (q := elm.BjtNpn(circle=True).right().label(label(t, "Q1"), "right", ofst=(0.3, -0.6)))
    d += elm.Resistor().at(q.emitter).down().label(label(t, "R4"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(q.collector).up().length(0.5)
    d += (collector := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R3"), "bottom")
    d += (rail := elm.Dot())
    _supply(d, elm, rail.center)
    d += elm.Resistor().at(base.center).up().toy(rail.center).label(label(t, "R1"))
    d += elm.Line().right().tox(rail.center)
    d += elm.Resistor().at(base.center).down().label(label(t, "R2"))
    d += elm.Ground()
    d += elm.Line().at(collector.center).right().length(2.6)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def _opamp(d, elm, t):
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
    amp = _opamp(d, elm, t)
    # The plus input: held at half the supply by R3 and R4, fed through C1 from the divider R5 and R6.
    d += elm.Line().at(amp.in2).left().length(2.6)
    d += (plus := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R3"))
    _supply(d, elm, d.here)
    d += elm.Resistor().at(plus.center).down().label(label(t, "R4"))
    d += elm.Ground()
    d += elm.Capacitor(polar=True).at(plus.center).left().label(label(t, "C1"))
    d += (reduced := elm.Dot())
    d += elm.Resistor().down().label(label(t, "R6"))
    d += elm.Ground()
    d += elm.Resistor().at(reduced.center).left().label(label(t, "R5"))
    tap(d, elm, "GEN", "left")
    d += elm.Line().at(reduced.center).up().length(1)
    tap(d, elm, "CH1", "top")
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


def draw_relaxation(d, elm, t):
    amp = _opamp(d, elm, t)
    # The plus input: R1 to the supply, R2 to ground and R3 to the output set the two switching levels.
    d += elm.Line().at(amp.in2).left().length(1.0)
    d += (tee := elm.Dot())
    d += elm.Line().left().length(2.2)
    d += (plus := elm.Dot())
    d += elm.Resistor().up().label(label(t, "R1"))
    _supply(d, elm, d.here)
    d += elm.Resistor().at(plus.center).down().label(label(t, "R2"))
    d += elm.Ground()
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


def draw_tank(d, elm, t):
    tap(d, elm, "GEN", "left")
    d += elm.Line().right().length(1)
    d += (source := elm.Dot())
    d += elm.Resistor().right().label(label(t, "R1"))
    d += (out := elm.Dot())
    d += elm.Inductor2().down().label(label(t, "L1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(out.center).right().length(2.4)
    d += (second := elm.Dot())
    d += elm.Capacitor().down().label(label(t, "C1"), "bottom")
    d += elm.Ground()
    d += elm.Line().at(second.center).right().length(1.5)
    tap(d, elm, "CH2", "right")
    d += elm.Line().at(source.center).up().length(1)
    tap(d, elm, "CH1", "top")


def draw_serial(d, elm, t):
    pins = [elm.IcPin(name="TX (D1)", side="right", anchorname="tx"), elm.IcPin(name="SDA (A4)", side="right", anchorname="sda"),
            elm.IcPin(name="SCL (A5)", side="right", anchorname="scl"), elm.IcPin(name="MOSI (D11)", side="right", anchorname="mosi"),
            elm.IcPin(name="SCK (D13)", side="right", anchorname="sck"), elm.IcPin(name="GND", side="right", anchorname="gnd"),
            elm.IcPin(name="USB", side="left", anchorname="usb")]
    d += (board := elm.Ic(pins=pins, pinspacing=1.0, edgepadH=0.6, edgepadW=1.6, leadlen=0.8).label(t["A1"], "top"))
    d += elm.Line().at(board.usb).left().length(1.2)
    d += elm.Dot(open=True).label("USB power", "left")
    for anchor, text in (("tx", "UART: CH1"), ("sda", "I2C: CH1"), ("scl", "I2C: CH2"), ("mosi", "SPI: CH1"), ("sck", "SPI: CH2")):
        d += elm.Line().at(getattr(board, anchor)).right().length(1.6)
        colour = CH1 if text.endswith("CH1") else CH2
        d += elm.Dot(open=True).color(colour).label(text, "right", color=colour)
    d += elm.Line().at(board.gnd).right().length(1.6)
    d += elm.Dot(open=True).label("ground clips", "right")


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
    d += elm.Battery().at((10.4, y)).right().reverse().label("battery", "bottom")
    y = -8.6
    d += elm.Vdd().at((1.2, y - 0.6)).label("+9 V", ofst=0.25)
    d += elm.Label().at((1.2, y - 1.2)).label("to the battery's\nred wire", "bottom")
    d += elm.Ground().at((6.4, y))
    d += elm.Label().at((6.4, y - 1.2)).label("ground: to the\nbattery's black wire", "bottom")
    d += elm.Line().at((10.2, y)).right().length(1.2)
    d += elm.Dot()
    d += elm.Line().right().length(1.2)
    d += elm.Dot(open=True).color(CH2).label("CH2", "right", color=CH2)
    d += elm.Label().at((11.4, y - 1.2)).label("a joint, and a place\nfor a probe", "bottom")


DRAWINGS = {"symbols": draw_symbols, "divider": draw_divider, "led": draw_led, "rc": draw_rc, "cr": draw_cr, "rectifier": draw_rectifier,
            "astable": draw_astable, "oneshot": draw_oneshot, "switch": draw_switch, "amplifier": draw_amplifier,
            "opamp": draw_opamp, "relaxation": draw_relaxation, "tank": draw_tank, "serial": draw_serial}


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
