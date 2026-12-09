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


KINDS = {"ohm": ohm, "rc": rc, "tolerance": tolerance}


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
        found[ident] = KINDS[entry["kind"]](values, entry)
    return found


if __name__ == "__main__":
    catalogue = yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]
    for name, numbers in load(catalogue).items():
        print(name, {k: v for k, v in numbers.items() if not k.endswith("_value")})
