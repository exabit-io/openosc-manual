#!/usr/bin/env python3
"""Worked examples and exercises of the part "Electronics from the beginning" (course/examples.yml).

  python3 tools/course.py            # prints every example with its numbers

Each example names parts of circuits/parts.yml and a kind; the kind's function below works the numbers out from the
parts' values, and a section prints them: {% set x = ex("ohm-loop") %} ... {{ x.current }}. Nothing a section prints
from here is typed: change a part, and the question and its answer change together.
"""
import math
from pathlib import Path
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuits import eng, percent  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def ohm(v, entry):
    """A source and a resistor: Ohm's law and the power in the resistor."""
    current = v["V"] / v["R"]
    return {"volts": eng(v["V"], "V"), "ohms": eng(v["R"], "Ω"), "current": eng(current, "A"),
            "power": eng(v["V"] * current, "W"), "current_value": current, "volts_value": v["V"]}


def rc(v, entry):
    """A resistor and a capacitor: the time constant, and how far a charge gets after one and after five."""
    tau = v["R"] * v["C"]
    return {"ohms": eng(v["R"], "Ω"), "farads": eng(v["C"], "F"), "tau": eng(tau, "s"), "five_tau": eng(5 * tau, "s"),
            "share_one": percent(1 - math.exp(-1)), "share_five": percent(1 - math.exp(-5)),
            "left_one": percent(math.exp(-1)), "left_five": percent(math.exp(-5)), "tau_value": tau}


def tolerance(v, entry):
    """A part's marked value and the band its tolerance allows."""
    share, unit = entry["tolerance"], entry["unit"]
    value = v["X"]
    return {"value": eng(value, unit), "tolerance": f"{share * 100:g}\u00a0%", "low": eng(value * (1 - share), unit, 4),
            "high": eng(value * (1 + share), unit, 4), "low_value": value * (1 - share), "high_value": value * (1 + share)}


def colour_code(v, entry):
    """The colour bands of a 1 % resistor of this value (five bands, IEC 60062), and the band of its tolerance."""
    from figures import bands
    colours = bands(v["R"], 0.01)
    return {"ohms": eng(v["R"], "Ω"), "bands": ", ".join(colours), "first": colours[0], "second": colours[1],
            "third": colours[2], "multiplier": colours[3], "tolerance_band": colours[4],
            "low": eng(v["R"] * 0.99, "Ω", 4), "high": eng(v["R"] * 1.01, "Ω", 4)}


def code3(v, entry):
    """A three-digit code: two digits and a number of zeros, in picofarads for a capacitor and ohms for a resistor."""
    code, unit = str(entry["code"]), entry["unit"]
    base = {"F": 1e-12, "Ω": 1.0}[unit]
    value = int(code[:2]) * 10 ** int(code[2]) * base
    return {"code": code, "digits": code[:2], "zeros": code[2], "value": eng(value, unit),
            "raw": f"{int(code[:2]) * 10 ** int(code[2])} {'pF' if unit == 'F' else 'Ω'}"}


def divider_pot(v, entry):
    """A potentiometer end to end, and the wiper at a share of the way along its track: the two readings from the
    wiper to each end add up to the whole."""
    share = entry["share"]
    return {"ohms": eng(v["R"], "Ω"), "one": eng(v["R"] * share, "Ω"), "other": eng(v["R"] * (1 - share), "Ω")}


def resistor_power(v, entry):
    """A resistor across the battery: the current, the power in it, and the share of its power rating that is."""
    current = v["V"] / v["R"]
    power = v["V"] * current
    return {"volts": eng(v["V"], "V"), "ohms": eng(v["R"], "Ω"), "current": eng(current, "A"), "power": eng(power, "W"),
            "rating": eng(entry["rating"], "W"), "share": percent(power / entry["rating"])}


def cells(v, entry):
    """Cells in series: their voltages add up."""
    return {"count": str(entry["count"]), "each": eng(entry["each"], "V"), "total": eng(entry["count"] * entry["each"], "V")}


def ppm(v, entry):
    """A frequency and a tolerance in parts per million: how far it may be off, in hertz."""
    hertz = entry["frequency"] * entry["ppm"] / 1e6
    return {"frequency": eng(entry["frequency"], "Hz"), "ppm": f"{entry['ppm']:g}", "off": eng(hertz, "Hz")}


def part(v, entry):
    """A part of the kit as circuits/parts.yml gives it: its value with its unit, and its wire resistance where the
    catalogue gives one (a typical figure, said so there)."""
    found = {"value": eng(v["X"], entry["unit"])}
    if "X_resistance" in v:
        found["resistance"] = eng(v["X_resistance"], "Ω")
    return found


def code4(v, entry):
    """A four-digit code: three digits and a number of zeros (the code of 1 % chip resistors), in ohms."""
    code, unit = str(entry["code"]), entry["unit"]
    value = int(code[:3]) * 10 ** int(code[3])
    return {"code": code, "digits": code[:3], "zeros": code[3], "value": eng(value, unit), "raw": f"{value} Ω"}


KINDS = {"ohm": ohm, "rc": rc, "tolerance": tolerance, "colour_code": colour_code, "code3": code3,
         "divider_pot": divider_pot, "resistor_power": resistor_power, "cells": cells, "ppm": ppm, "part": part, "code4": code4}


def load(parts):
    """{id: numbers} for every example, worked out from circuits/parts.yml."""
    data = yaml.safe_load((REPO / "course/examples.yml").read_text())["examples"]
    found = {}
    for ident, entry in data.items():
        if entry["kind"] not in KINDS:
            raise SystemExit(f"course: {ident}: no kind {entry['kind']!r} in tools/course.py")
        values = dict(entry.get("given", {}))  # a value that is not a part of the kit, said so in examples.yml
        for letter, name in entry.get("parts", {}).items():
            if name not in parts:
                raise SystemExit(f"course: {ident}: {letter} is {name!r}, which is not in circuits/parts.yml")
            values[letter] = parts[name]["value"]
            if "resistance" in parts[name]:
                values[f"{letter}_resistance"] = parts[name]["resistance"]
        found[ident] = KINDS[entry["kind"]](values, entry)
    return found


if __name__ == "__main__":
    catalogue = yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]
    for name, numbers in load(catalogue).items():
        print(name, {k: v for k, v in numbers.items() if not k.endswith("_value")})
