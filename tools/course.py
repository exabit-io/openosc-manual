#!/usr/bin/env python3
"""Worked examples and exercises of the part "Electronics from the beginning" (course/examples.yml).

  python3 tools/course.py            # prints every example with its numbers

Each example names parts of circuits/parts.yml and a kind; the kind's function below works the numbers out from the
parts' values, and a section prints them: {% set x = ex("ohm-loop") %} ... {{ x.current }}. Nothing a section prints
from here is typed: change a part, and the question and its answer change together.
"""
import math
from pathlib import Path
import re
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from circuits import eng, percent  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def ohm(v, entry):
    """A source and a resistor: Ohm's law and the power in the resistor. `digits` (default 3): the significant digits
    the current and the power are printed to, fewer where the figure they come from has fewer."""
    current, digits = v["V"] / v["R"], entry.get("digits", 3)
    return {"volts": eng(v["V"], "V"), "ohms": eng(v["R"], "Ω"), "current": eng(current, "A", digits),
            "power": eng(v["V"] * current, "W", digits), "current_value": current, "volts_value": v["V"]}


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
            "rating": eng(entry["rating"], "W"), "share": percent(power / entry["rating"]),
            "times": f"{power / entry['rating']:.1f}"}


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
    found = {"value": eng(v["X"], entry["unit"])} if "X" in v else {}
    if "X_resistance" in v:
        found["resistance"] = eng(v["X_resistance"], "Ω")
    if "X_forward" in v:  # a diode's or an LED's stated forward voltage (circuits/parts.yml: `forward`)
        found["forward"] = eng(v["X_forward"], "V")
    if "X_name" in v:  # the part as the parts list names it, for buying (circuits/parts.yml: `name`)
        found["name"] = v["X_name"]
    if "X_forward_current" in v:  # the current a diode's typical forward voltage is given at
        found["forward_current"] = eng(v["X_forward_current"], "A")
    if "X_forward_low" in v:
        found["forward_low"] = eng(v["X_forward_low"], "V")
    return found


def code4(v, entry):
    """A four-digit code: three digits and a number of zeros (the code of 1 % chip resistors), in ohms."""
    code, unit = str(entry["code"]), entry["unit"]
    value = int(code[:3]) * 10 ** int(code[3])
    return {"code": code, "digits": code[:3], "zeros": code[3], "value": eng(value, unit), "raw": f"{value} Ω"}


def series2(v, entry):
    """Two resistors in series across a source: the total, the one current, the voltage across each."""
    total = v["R1"] + v["R2"]
    i = v["V"] / total
    return {"volts": eng(v["V"], "V"), "r1": eng(v["R1"], "Ω"), "r2": eng(v["R2"], "Ω"), "total": eng(total, "Ω"),
            "current": eng(i, "A"), "v1": eng(i * v["R1"], "V"), "v2": eng(i * v["R2"], "V"),
            "share1": percent(v["R1"] / total), "share2": percent(v["R2"] / total)}


def parallel2(v, entry):
    """Two resistors in parallel across a source: the combined resistance and the current in each branch."""
    total = v["R1"] * v["R2"] / (v["R1"] + v["R2"])
    return {"volts": eng(v["V"], "V"), "r1": eng(v["R1"], "Ω"), "r2": eng(v["R2"], "Ω"), "total": eng(total, "Ω"),
            "i1": eng(v["V"] / v["R1"], "A"), "i2": eng(v["V"] / v["R2"], "A"), "current": eng(v["V"] / total, "A")}


def joint3(v, entry):
    """A source through R1 into a joint, and two branches R2 and R3 from the joint to minus."""
    branches = v["R2"] * v["R3"] / (v["R2"] + v["R3"])
    i_in = v["V"] / (v["R1"] + branches)
    v_joint = i_in * branches
    return {"volts": eng(v["V"], "V"), "i_in": eng(i_in, "A"), "v_joint": eng(v_joint, "V"),
            "v_r1": eng(i_in * v["R1"], "V"), "i_a": eng(v_joint / v["R2"], "A"), "i_b": eng(v_joint / v["R3"], "A")}


def loaded_divider(v, entry):
    """Two resistors as a divider, its output unloaded and with loads; the one source and one resistance it acts as."""
    r1, r2 = v["R1"], v["R2"]
    vth, rth = v["V"] * r2 / (r1 + r2), r1 * r2 / (r1 + r2)
    out = {"unloaded": eng(vth, "V"), "thevenin_v": eng(vth, "V"), "thevenin_r": eng(rth, "Ω"),
           "volts": eng(v["V"], "V"), "r1": eng(r1, "Ω"), "r2": eng(r2, "Ω")}
    for name, load in entry["loads"].items():
        out[f"loaded_{name}"] = eng(vth * load / (rth + load), "V")
        out[f"load_{name}"] = eng(load, "Ω")
    return out


def source_load(v, entry):
    """A source with a resistance of its own (Rs) and a load: the voltage the load gets, and the drop inside."""
    out = {"open": eng(v["V"], "V"), "rs": eng(v["Rs"], "Ω")}
    for name, load in entry["loads"].items():
        i = v["V"] / (v["Rs"] + load)
        out[f"v_{name}"] = eng(i * load, "V")
        out[f"i_{name}"] = eng(i, "A")
        out[f"drop_{name}"] = eng(i * v["Rs"], "V")
        out[f"ohms_{name}"] = eng(load, "Ω")
    return out


def wave(v, entry):
    """A wave's numbers worked from its peak: a sine's RMS and a square's average at a duty."""
    peak = entry["peak"]
    if "duty" in entry:  # a square from 0 V up to its peak, at a duty
        out = {"high": eng(peak, "V"), "peak_to_peak": eng(peak, "V"), "duty": percent(entry["duty"]),
               "average": eng(peak * entry["duty"], "V")}
    else:  # a sine centred on 0 V
        out = {"peak": eng(peak, "V"), "peak_to_peak": eng(2 * peak, "V"), "rms": eng(peak / 2 ** 0.5, "V")}
    if "frequency" in entry:
        out.update({"frequency": eng(entry["frequency"], "Hz"), "period": eng(1 / entry["frequency"], "s")})
    return out


def wave_seen(v, entry):
    """A sine as one instrument gave it, from boards/<board>.yml (observed: <name>): its peak to peak and its lowest
    point, both read as volts from the figure's first number. A sine's middle is its lowest point plus its peak; the
    AC RMS is the peak over the square root of two with the middle taken out; the RMS with the middle in is the
    square root of the middle squared plus half the peak squared."""
    seen = yaml.safe_load((REPO / "boards" / f"{entry['board']}.yml").read_text())["observed"][entry["observed"]]

    def volts(key):
        found = re.search(r"-?\d+(?:\.\d+)?", str(seen[key]))
        if found is None:
            raise SystemExit(f"course: boards/{entry['board']}.yml observed.{entry['observed']}.{key} holds no figure")
        return float(found.group())

    peak = volts("peak_to_peak") / 2
    level = volts("lowest") + peak
    # Two figures: the lowest point is read as "about 0 V", which supports no more.
    return {"peak_to_peak": eng(2 * peak, "V"), "level": eng(level, "V", 2), "ac_rms": eng(peak / 2 ** 0.5, "V", 2),
            "total_rms": eng((level ** 2 + peak ** 2 / 2) ** 0.5, "V", 2)}


def ladder2(v, entry):
    """The battery through R1 to node A; R2 from A to ground; R3 from A to node B; R4 from B to ground."""
    rb = v["R3"] + v["R4"]
    ra = v["R2"] * rb / (v["R2"] + rb)
    i1 = v["V"] / (v["R1"] + ra)
    va = i1 * ra
    vb = va * v["R4"] / rb
    return {"volts": eng(v["V"], "V"), "r1": eng(v["R1"], "Ω"), "r2": eng(v["R2"], "Ω"), "r3": eng(v["R3"], "Ω"),
            "r4": eng(v["R4"], "Ω"), "v_a": eng(va, "V", 4), "v_b": eng(vb, "V", 4), "i1": eng(i1, "A", 4),
            "i2": eng(va / v["R2"], "A", 4), "i3": eng(vb / v["R4"], "A", 4)}


def superposition_node(v, entry):
    """Two steady sources at one node N: the 9 V battery through R1, the small board's 5 V pin through R2, and R3 from
    N to ground. Each source by itself has the other's resistor taken from its source to ground (a wire stands for
    that source's own resistance, which is small beside the resistors and not established); both together are the
    sum. `pin` is the pin's nominal voltage and `pin_low` the lowest it may be (both given); the pin's currents
    are the most this circuit asks of it: the pin's own resistance and rating are not established, so none is
    counted. N stays below the pin while the battery is under pin * (1 + R1 / R3): `battery_limit` is that, at the
    pin's lowest, and the kind refuses a design whose limit is under twice the battery's nominal voltage; the same for a module
    set to `module_least` or more, at its output's tolerance `module_tolerance` below the setting."""
    r1, r2, r3, vb, vp = v["R1"], v["R2"], v["R3"], v["V"], entry["pin"]
    par = lambda a, b: a * b / (a + b)
    battery = vb * par(r2, r3) / (r1 + par(r2, r3))
    pin = vp * par(r1, r3) / (r2 + par(r1, r3))
    both = (vb / r1 + vp / r2) / (1 / r1 + 1 / r2 + 1 / r3)
    assert abs(battery + pin - both) < 1e-9 * both
    limit = entry["pin_low"] * (1 + r1 / r3)
    assert limit >= 2 * vb, "a fresh battery could lift N above the pin: current would run into it"
    # The step-down module in the pin's place, set to `module_least` volts or more, its output at the sheet's tolerance
    # below the setting (ds-lm2596 output_range): the same guard.
    module = entry["module_least"] * (1 - entry["module_tolerance"]) * (1 + r1 / r3)
    assert module >= 2 * vb, "a fresh battery could lift N above the module's output: current would run into it"
    vm = entry["module_least"]
    module_alone = vm * par(r1, r3) / (r2 + par(r1, r3))
    module_both = (vb / r1 + vm / r2) / (1 / r1 + 1 / r2 + 1 / r3)
    return {"volts": eng(vb, "V"), "pin_volts": eng(vp, "V"), "r1": eng(r1, "Ω"), "ohms": eng(r2, "Ω"),
            "battery_alone": eng(battery, "V"), "pin_alone": eng(pin, "V"), "both": eng(both, "V"),
            "pin_out_alone": eng((vp - pin) / r2, "A"), "pin_out_both": eng((vp - both) / r2, "A"),
            "highest": eng(max(battery, pin, both), "V"), "pin_low": eng(entry["pin_low"], "V"),
            "battery_limit": eng(limit, "V", 2), "module_least": eng(entry["module_least"], "V", 2),
            "module_limit": eng(module, "V", 2), "module_alone": eng(module_alone, "V"),
            "module_both": eng(module_both, "V")}


def sketch_time(v, entry):
    """A time a sketch sets, read out of its file by name (circuits.constant), in milliseconds there."""
    from circuits import constant
    ms = float(constant(entry["sketch"], entry["name"]))
    return {"time": eng(ms / 1000, "s")}


def datasheet(v, entry):
    """The figures of one part from course/datasheets.yml: each as written, with its page and its condition."""
    sheets = yaml.safe_load((REPO / "course/datasheets.yml").read_text())["datasheets"]
    sheet = sheets[entry["datasheet"]]
    found = {"document": sheet["document"]}
    for key, fig in sheet["figures"].items():
        found[key] = fig["text"]
        found[f"{key}_page"] = str(fig["page"])
        found[f"{key}_condition"] = fig.get("condition", "")
    return found


def base_current(v, entry):
    """The base current a bipolar transistor needs for a collector current, at the least gain its sheet gives."""
    return {"ic": eng(entry["ic"], "A"), "hfe": f"{entry['hfe']:g}", "ib": eng(entry["ic"] / entry["hfe"], "A")}


def logic_level(v, entry):
    """The input level a chip is sure to read as high, or low: a share of its supply, from its sheet."""
    return {"supply": eng(entry["supply"], "V"), "share": f"{entry['share']:g}",
            "level": eng(entry["supply"] * entry["share"], "V"),
            "supply_value": entry["supply"], "level_value": entry["supply"] * entry["share"]}


def pullup_current(v, entry):
    """The current through a chip's own pull-up when its pin is joined to ground, over the range its sheet gives."""
    return {"supply": eng(entry["supply"], "V"), "r_min": eng(entry["r_min"], "Ω"), "r_max": eng(entry["r_max"], "Ω"),
            "i_low": eng(entry["supply"] / entry["r_max"], "A"), "i_high": eng(entry["supply"] / entry["r_min"], "A")}


def bjt_switch(v, entry):
    """The 2N3904 switching the LED loop: the battery through a collector resistor and the LED to the collector, the
    emitter to minus, the base driven through a base resistor from plus (on) or from minus (off). vbe is given, the
    low end of the sheet's VBE(sat); the LED's and the transistor's drops are parts.yml's typical figures."""
    vbe = entry["vbe"]
    ib = (v["V"] - vbe) / v["A"]
    ic = (v["V"] - v["D_forward"] - v["Q_saturation"]) / v["B"]
    return {"volts": eng(v["V"], "V"), "base_ohms": eng(v["A"], "Ω"), "collector_ohms": eng(v["B"], "Ω"),
            "vbe": eng(vbe, "V"), "base_current": eng(ib, "A"), "collector_current": eng(ic, "A"),
            "ratio": f"{ic / ib:.1f}", "vce_on": eng(v["Q_saturation"], "V"), "vce_off": eng(v["V"] - v["D_forward_low"], "V")}


def fet_switch(v, entry):
    """The 2N7000 switching the LED loop: the battery through the drain resistor and the LED to the drain, the source
    to minus. rds_on is given, from the sheet (ds-2n7000); the LED's drops are parts.yml's
    typical figures. The LED current leaves out the transistor's own small drop."""
    i = (v["V"] - v["D_forward"]) / v["A"]
    return {"volts": eng(v["V"], "V"), "drain_ohms": eng(v["A"], "Ω"), "gate_ohms": eng(v["G"], "Ω"), "led_current": eng(i, "A"),
            "rds_on": eng(entry["rds_on"], "Ω"), "vds_on": eng(entry["rds_on"] * i, "V"),
            "vds_off": eng(v["V"] - v["D_forward_low"], "V")}


def regulator_loop(v, entry):
    """The 78L05 from the 9 V battery, with a light and a heavy load resistor on its output. vo is the sheet's typical
    output, iq its typical bias current to ground and rthja its junction-to-ambient figure (ds-mc78l05a). All the
    energy that does not reach the load is heat in the part: (input − output) × load current, plus input × its own
    current. The rise is above the room's temperature."""
    vo, i_l, i_h = entry["vo"], entry["vo"] / v["L"], entry["vo"] / v["H"]
    drop_heat, bias_heat = (v["V"] - vo) * i_h, v["V"] * entry["iq"]
    heat = drop_heat + bias_heat
    return {"volts": eng(v["V"], "V"), "vo": eng(vo, "V"), "light_ohms": eng(v["L"], "Ω"), "heavy_ohms": eng(v["H"], "Ω"),
            "light_current": eng(i_l, "A"), "heavy_current": eng(i_h, "A"), "heavy_power": eng(vo * i_h, "W"),
            "iq": eng(entry["iq"], "A"), "drop_heat": eng(drop_heat, "W"), "bias_heat": eng(bias_heat, "W"),
            "reg_heat": eng(heat, "W"), "reg_rise": f"{entry['rthja'] * heat:.0f} °C"}


def led_loop(v, entry):
    """An LED and its resistor across a given supply: the current and the resistor's heat (parts.yml's typical drop)."""
    i = (entry["volts"] - v["D_forward"]) / v["R"]
    return {"volts": eng(entry["volts"], "V"), "ohms": eng(v["R"], "Ω"), "current": eng(i, "A"), "power": eng(i * i * v["R"], "W")}


def coil_switch(v, entry):
    """switching/transistor-switch: the 2N7000, driven by the 555 of practice/timer-astable, switching the battery
    through R and the kit's coil, the 1N5817 across the coil. rds_on is the 2N7000's maximum at 10 V on the gate,
    vf the 1N5817's maximum at 0.1 A (the bound for the diode's drop), rating the resistor's quarter watt. The 555's
    duty and low time come from its timing parts A, B, C (the astable's own formulas)."""
    vs, r, l, rc = v["V"], v["R"], v["L"], v["L_resistance"]
    on = vs / (r + rc + entry["rds_on"])
    duty = (v["A"] + v["B"]) / (v["A"] + 2 * v["B"])
    off_time = 0.693 * v["B"] * v["C"]
    tau_off = l / rc
    return {"r_series": eng(r, "Ω"), "coil_l": eng(l, "H"), "coil_r": eng(rc, "Ω"), "on_current": eng(on, "A"),
            "duty": f"{100 * duty:.1f} %", "heat": eng(on * on * r * duty, "W"), "heat_rating": eng(entry["rating"], "W"),
            "drain_on": eng(on * entry["rds_on"], "V"), "tau_on": eng(l / (r + rc), "s"), "tau_off": eng(tau_off, "s"),
            "five_tau_off": eng(5 * tau_off, "s"), "off_time": eng(off_time, "s"), "on_time": eng(0.693 * (v["A"] + v["B"]) * v["C"], "s"),
            "margin": f"{off_time / (5 * tau_off):.1f}",
            "min_coil_r": eng(5 * l / off_time, "Ω"), "no_resistor_current": eng(vs / rc, "A"),
            "clamp": eng(vs + entry["vf"], "V"), "reversed_current": eng(vs / r, "A"),
            "average_low": eng((1 - duty) * vs, "V"), "average_high": eng((1 - duty) * (vs + entry["vf"]), "V")}


def comparator_levels(v, entry):
    """switching/comparator on a 5 V supply: the pot P with a series resistor S above it sets one input; a divider T
    over U ∥ W sets the reference, and F feeds the output back to it. The levels follow V = (Vref·F + Vout·Rth) /
    (Rth + F), with the output's high and low bounded by the sheet's swing rows at 5 V (vout_high_max, vout_low_max)."""
    vs = entry["supply"]
    bottom = v["U"] * v["W"] / (v["U"] + v["W"])
    ref, rth = vs * bottom / (v["T"] + bottom), v["T"] * bottom / (v["T"] + bottom)
    level = lambda vout: (ref * v["F"] + vout * rth) / (rth + v["F"])
    vh_lo, vh_hi, vl_lo, vl_hi = level(vs - entry["drop_max"]), level(vs), level(0.0), level(entry["vol_max"])
    return {"supply": eng(vs, "V"), "r_top": eng(v["S"], "Ω"), "r_fb": eng(v["F"], "Ω"), "r_th": eng(rth, "Ω"),
            "span_lo": eng(0.0, "V"), "span_hi": eng(vs * v["P"] / (v["S"] + v["P"]), "V"), "vcm_hi": eng(vs - entry["vcm_drop"], "V"),
            "ref": eng(ref, "V"), "vh": f"{vh_lo:.2f} V to {vh_hi:.2f} V", "vl": eng(vl_hi, "V") if abs(vl_hi - vl_lo) < 0.005 else f"{vl_lo:.2f} V to {vl_hi:.2f} V",
            "gap": f"{vh_lo - vl_hi:.2f} V to {vh_hi - vl_lo:.2f} V"}


def gain_ratio(v, entry):
    """A gain set by two resistors, as a ratio and in decibels, with the band their tolerance allows."""
    g, tol = v["A"] / v["B"], entry["tolerance"]
    low, high = g * (1 - tol) / (1 + tol), g * (1 + tol) / (1 - tol)
    return {"gain": f"{g:.1f}", "gain_db": f"{20 * math.log10(g):.1f} dB", "gain_low": f"{low:.2f}", "gain_high": f"{high:.2f}",
            "tolerance": f"{100 * tol:g} %"}


def coil_step(v, entry):
    """power/switching: the 555's own output switching the coil and R in series to the common, the 1N5817 a catch
    diode from the common to the output. The output's high level sits below the supply by a drop the NE555 sheet gives
    only at 100 mA (voh_5v and voh_15v: 1.7 V typical at both); a 555's output is not a resistance, so at the loop's few
    milliamperes the drop is somewhere between none and that: every level is a range. The coil's resistance is
    parts.yml's typical; the duty is the astable's own."""
    r = v["R"] + v["L_resistance"]
    hi, lo = v["V"] / r, (v["V"] - entry["drop"]) / r
    duty = (v["A"] + v["B"]) / (v["A"] + 2 * v["B"])
    rng = lambda a, b, unit: f"{eng(a, unit)} to {eng(b, unit)}"
    return {"volts": eng(v["V"], "V"), "coil_l": eng(v["L"], "H"), "coil_ohms": eng(v["L_resistance"], "Ω"),
            "series_ohms": eng(v["R"], "Ω"), "drop": eng(entry["drop"], "V"), "tau": eng(v["L"] / r, "s"),
            "end_current": rng(lo, hi, "A"), "end_voltage": rng(lo * v["R"], hi * v["R"], "V"),
            "level_63": rng(0.632 * lo * v["R"], 0.632 * hi * v["R"], "V"),
            "duty": f"{100 * duty:.1f} %", "r_heat_avg": eng(hi * hi * v["R"] * duty, "W"), "r_rating": eng(entry["rating"], "W"),
            "average": rng(duty * lo * v["R"], duty * hi * v["R"], "V")}


def feedback(v, entry):
    """switching/opamp: a non-inverting stage, gain 1 + B/A. The op-amp's own least gain (aol_min) sets the error;
    the resistors' tolerance sets the band; the gain-bandwidth figures (parts.yml's two, typical) set the corner and
    the gain at f_high; the slew rate (typical) the largest output there. ch1_pp is practice/opamp's input height."""
    a, b, tol = v["A"], v["B"], entry["tol"]
    g = 1 + b / a
    lo, hi = 1 + b * (1 - tol) / (a * (1 + tol)), 1 + b * (1 + tol) / (a * (1 - tol))
    f = entry["f_high"]
    slew = entry["sr"] / (2 * math.pi * f)
    ghf, ghf_b = entry["gbw"] / f, entry["gbw_b"] / f
    return {"r1": eng(a, "Ω"), "r2": eng(b, "Ω"), "gain": f"{g:g}", "error_min": f"{100 * g / entry['aol_min']:.3f} %", "gain_low": f"{lo:.1f}", "gain_high": f"{hi:.1f}",
            "corner": eng(entry["gbw"] / g, "Hz"), "corner_b": eng(entry["gbw_b"] / g, "Hz"), "f_high": eng(f, "Hz"),
            "slew_peak": eng(slew, "V"), "slew_pp": eng(2 * slew, "V"), "gain_hi_freq": f"{ghf:.1f}", "gain_hi_freq_b": f"{ghf_b:.1f}",
            "out_high": eng(ghf * entry["ch1_pp"], "V"), "out_high_b": eng(ghf_b * entry["ch1_pp"], "V"), "ch1_pp": eng(entry["ch1_pp"], "V")}


def divider_out(v, entry):
    """A source across two resistors, T on top and B below: the output, the ratio and the current."""
    s = v["T"] + v["B"]
    return {"volts": eng(v["V"], "V"), "top_ohms": eng(v["T"], "Ω"), "bottom_ohms": eng(v["B"], "Ω"),
            "out_volts": eng(v["V"] * v["B"] / s, "V"), "top_volts": eng(v["V"] * v["T"] / s, "V"),
            "ratio": f"{s / v['B']:g}", "current": eng(v["V"] / s, "A")}


def probe_split(v, entry):
    """switching/attenuator: the X10 probe as a divider, worked from two sources that each print one end of it: the
    probe's input resistance at X10 (its leaflet) and the oscilloscope's input resistance (the maker's manual)."""
    inside = entry["probe_x10"] - entry["scope_in"]
    return {"probe_x10": eng(entry["probe_x10"], "Ω"), "scope_in": eng(entry["scope_in"], "Ω"), "inside": eng(inside, "Ω"),
            "ratio": f"{entry['probe_x10'] / entry['scope_in']:g}"}


def astable_spread(v, entry):
    """time/timer: the 555 astable's frequency and duty by its sheet's equations (ds-ne555 astable_f), and the band
    the parts' tolerances give: the resistors at tol_r, the capacitor at tol_c."""
    a, b, c, tr, tc = v["A"], v["B"], v["C"], entry["tol_r"], entry["tol_c"]
    f = lambda a_, b_, c_: 1.44 / ((a_ + 2 * b_) * c_)
    d = lambda a_, b_: (a_ + b_) / (a_ + 2 * b_)
    corners = [(a * (1 + sa * tr), b * (1 + sb * tr), c * (1 + sc * tc)) for sa in (-1, 1) for sb in (-1, 1) for sc in (-1, 1)]
    fs, ds = [f(*k) for k in corners], [d(k[0], k[1]) for k in corners]
    return {"frequency": eng(f(a, b, c), "Hz"), "duty": f"{100 * d(a, b):.1f} %", "f_low": eng(min(fs), "Hz"), "f_high": eng(max(fs), "Hz"),
            "duty_low": f"{100 * min(ds):.1f} %", "duty_high": f"{100 * max(ds):.1f} %"}


def rc_clock(v, entry):
    """time/rc-clock: practice/relaxation's oscillator. R1, R2, R3 set the two levels (to the supply, to the common,
    to the output); R4 and C1 the timing. The output's high level stops short of the supply (parts.yml high_drop,
    typical). The band tries every corner of the four resistors at tol_r and C1 at tol_c."""
    vs, top = v["BT1"], v["BT1"] - v["U1_high_drop"]
    def run(r1, r2, r3, r4, c1):
        g = 1 / r1 + 1 / r2 + 1 / r3
        upper, lower = (vs / r1 + top / r3) / g, (vs / r1) / g
        rise = r4 * c1 * math.log((top - lower) / (top - upper))
        fall = r4 * c1 * math.log(upper / lower)
        return rise, fall
    nom = run(v["R1"], v["R2"], v["R3"], v["R4"], v["C1"])
    tr, tc = entry["tol_r"], entry["tol_c"]
    import itertools
    fs = []
    for s in itertools.product((-1, 1), repeat=5):
        r = [v[k] * (1 + s[i] * tr) for i, k in enumerate(("R1", "R2", "R3", "R4"))]
        rise, fall = run(*r, v["C1"] * (1 + s[4] * tc))
        fs.append(1 / (rise + fall))
    return {"resistor": eng(v["R4"], "Ω"), "capacitor": eng(v["C1"], "F"), "tau": eng(v["R4"] * v["C1"], "s"),
            "rise": eng(nom[0], "s"), "fall": eng(nom[1], "s"), "period": eng(sum(nom), "s"),
            # two figures, as practice/relaxation prints the same circuit's frequency
            "frequency": eng(1 / sum(nom), "Hz", 2), "low": eng(min(fs), "Hz", 2), "high": eng(max(fs), "Hz", 2)}


def gate_count(v, entry):
    """time/counting: a counter that counts a signal's edges for a gate time: the firmware's window between its least
    and its most, aimed at a target number of edges (src/acquisition/counter_window.hpp, read by course writer 1)."""
    f, n = entry["frequency"], entry.get("windows", 1)
    window = min(entry["maximum"], max(entry["minimum"], entry["target"] / f))
    gate = n * window  # a clean reading adds the windows at the unfiltered level (the senior's reading of the source)
    return {"frequency": eng(f, "Hz"), "minimum": eng(entry["minimum"], "s"), "maximum": eng(entry["maximum"], "s"),
            "target": f"{entry['target']:g}", "window": eng(window, "s"), "windows": f"{n:g}", "gate": eng(gate, "s"),
            "edges": f"{f * gate:g}", "step": eng(1 / gate, "Hz"), "relative": f"{100 / (f * gate):g} %"}


def reciprocal(v, entry):
    """time/counting: reciprocal counting, timing whole periods of the signal against the timer's clock over a window
    (the firmware's run-mode clock and window, read by course writer 1 from its source)."""
    clock, window, sig = entry["clock"], entry["window"], entry["signal"]
    ticks = clock * window
    return {"clock": eng(clock, "Hz"), "window": eng(window, "s"), "signal": eng(sig, "Hz"), "periods": f"{sig * window:g}",
            "ticks": f"{ticks / 1e6:g} million", "tick": eng(1 / clock, "s"), "tick_share": _power_of_ten(1 / ticks)}


def _power_of_ten(x):
    """2e-08 as the inline formula "$2 \\times 10^{-8}$" (MATH.md: a power of ten in running text is a short inline
    formula; a tool that prints a formula into a section's text prints the notation). The section prints it as it is,
    in a sentence, never inside another formula."""
    mantissa, exponent = f"{x:.0e}".split("e")
    return f"${mantissa} \\times 10^{{{int(exponent)}}}$"


def ppm_scale(v, entry):
    """time/oscillator: the square wave a sketch sets (its constant `name`, against the clock `nominal` its software
    assumes), and what 1, 100 and 1000 parts per million of it are in hertz."""
    import circuits
    num = lambda s: float(str(s).rstrip("UuLl"))
    f, clock = num(circuits.constant(entry["sketch"], entry["name"])), num(circuits.constant(entry["sketch"], entry["nominal"]))
    return {"set": eng(f, "Hz"), "nominal": eng(clock, "Hz"), "pin": entry["pin"],
            "one": eng(f * 1e-6, "Hz"), "hundred": eng(f * 1e-4, "Hz"), "thousand": eng(f * 1e-3, "Hz")}


def _firmware_table(path, name):
    """The numbers of `name[] = {...}` in one header of the pinned firmware: [20, 40, ...]. Like every constant of the
    reader, it is found exactly once, or the build stops; each entry is worked out as a C++ number (1'000, 5ULL, 2 * 5)."""
    import re
    import openosc
    text = (openosc.root() / path).read_text()
    hits = list(re.finditer(rf"\b{name}\[\]\s*=\s*\{{([^}}]*)\}}", text))
    if len(hits) != 1:
        raise SystemExit(f"course: firmware: {path}: the table {name}[] is found {len(hits)} times, not once: "
                         "read the firmware again and correct tools/course.py")
    body = re.sub(r"//[^\n]*|/\*.*?\*/", "", hits[0].group(1), flags=re.S)
    entries = [e for e in (e.strip() for e in body.split(",")) if e]  # a trailing comma leaves an empty entry
    return [float(_cpp_number(e)) for e in entries]


def _in_table(value, table, what):
    if not any(abs(value - n) < 1e-9 * max(1.0, n) for n in table):
        raise SystemExit(f"course: {what} {value:g} is not one of the firmware's: {', '.join(f'{n:g}' for n in table)}")


def _plan(entry, time):
    """between/*: the sample rate of the record at a time per division (seconds): the run mode's rate at the most, and
    otherwise the record's points, less one, spread over the screen's columns (src/acquisition/sample_plan.hpp)."""
    columns = entry["columns"]
    if abs(1e9 / entry["rate_factor"] - columns) > 1e-9:  # the rule `(points - 1) x 1e8 / timebase` is ten columns' worth
        raise SystemExit("course: sample_plan: sample_plan.hpp no longer spreads the record over the screen's columns")
    cap = entry["clock_0"] / entry["divider_0"]  # run mode 0, the default
    return min(cap, (entry["points"] - 1) / (columns * time)), cap


def resolved(ident):
    """The numbers of one example of course/examples.yml with its firmware keys read ({fw: key}): for a drawing that needs
    the figures a kind prints as text."""
    data = yaml.safe_load((REPO / "course/examples.yml").read_text())["examples"][ident]
    return {k: (_firmware_number(x["fw"]) if isinstance(x, dict) and set(x) == {"fw"} else x) for k, x in data.items()}


def sample_plan(v, entry):
    """between/sampling: the converters' rate in each run mode (the processor's clock over the converter divider,
    run_mode.hpp) and the rate the instrument uses at a time per division (the cap, or the record's points over the
    screen's columns times the time). The two times per division must be steps the firmware offers (timebases.hpp)."""
    times = [n * 1e-9 for n in _firmware_table("include/openosc/acquisition/timebases.hpp", "Values")]
    for key in ("fast", "slow"):
        _in_table(entry[key], times, f"sample_plan: the time per division {key}")
    rates = [entry[f"clock_{i}"] / entry[f"divider_{i}"] for i in range(3)]
    points, columns = entry["points"], entry["columns"]
    rate_fast, cap = _plan(entry, entry["fast"])
    rate_slow, _ = _plan(entry, entry["slow"])
    if not (rate_fast == cap and rate_slow < cap):
        raise SystemExit("course: sample_plan: the fast time per division must run at the cap and the slow one below it")
    cross = (points - 1) / (columns * cap)
    out = {f"{name}_{i}": text for i in range(3) for name, text in
           (("clock", eng(entry[f"clock_{i}"], "Hz")), ("divider", f"{entry[f'divider_{i}']:g}"), ("rate", eng(rates[i], "S/s")))}
    out.update({"points": f"{points:g}", "columns": f"{columns:g}", "fast": eng(entry["fast"], "s"), "slow": eng(entry["slow"], "s"),
                "rate_fast": eng(rate_fast, "S/s"), "rate_slow": eng(rate_slow, "S/s"), "cap": eng(cap, "S/s"),
                "gap_fast": eng(1 / rate_fast, "s"), "gap_slow": eng(1 / rate_slow, "s"),
                "crossover": eng(cross, "s", 2), "per_div": f"{round((points - 1) / columns, -1):.0f}",
                "signal": eng(entry["signal"], "Hz")})
    return out


def converter_codes(v, entry):
    """between/to-number: the oscilloscope's converter gives each sample a code between two limits (measurements.hpp), so the
    bits follow from their count. One code in volts is each unit's own, from its stored calibration: the firmware gives no
    figure, so none is worked here and the reader reads theirs off a saved record. The two ranges the section uses must be
    steps of ranges.hpp."""
    low, high = entry["low"], entry["high"]
    codes = high - low + 1
    bits = math.log2(codes)
    if bits != int(bits) or int(bits) != entry["bits"]:
        raise SystemExit(f"course: converter_codes: {codes:g} codes are not the {entry['bits']:g} bits the firmware states")
    ranges = _firmware_table("include/openosc/acquisition/ranges.hpp", "Values")  # mV per division
    for key in ("capture_mv", "view_mv"):
        _in_table(entry[key], ranges, f"converter_codes: the volts per division {key}")
    return {"codes": f"{codes:g}", "bits": f"{int(bits)}", "low": f"{low:g}".replace("-", "−"), "high": f"{high:g}",
            "capture": eng(entry["capture_mv"] / 1000, "V"), "view": eng(entry["view_mv"] / 1000, "V"),
            "zoom": f"{entry['capture_mv'] / entry['view_mv']:g}",
            "amplitude": eng(entry["amplitude"], "V")}


def alias(v, entry):
    """between/limits: a sine above half the sample rate of a slow time per division reads as a slower one: the sine's
    frequency less the nearest multiple of the rate. The frequency readout states it while it lies between the firmware's
    two limits of the rate (analysis.hpp: ToneEstimate Lowest and Highest)."""
    rate, _ = _plan(entry, entry["slow"])
    times = [n * 1e-9 for n in _firmware_table("include/openosc/acquisition/timebases.hpp", "Values")]
    _in_table(entry["slow"], times, "alias: the time per division")
    f = entry["signal"]
    multiple = round(f / rate)
    shown = abs(f - multiple * rate)
    if not f > rate / 2:
        raise SystemExit("course: alias: the sine is not above half the sample rate")
    if not entry["lowest"] * rate < shown < entry["highest"] * rate:
        raise SystemExit("course: alias: the alias lies outside the band in which the readout states a frequency")
    rate_fast, _ = _plan(entry, entry["fast"])
    return {"fast": eng(entry["fast"], "s"), "rate_fast": eng(rate_fast, "S/s"),
            "time": eng(entry["slow"], "s"), "rate": eng(rate, "S/s", 4), "half": eng(rate / 2, "Hz"), "signal": eng(f, "Hz"),  # 4 digits, so that 160 less 131.1 is the 28.9 printed
            "multiple": f"{multiple:g}", "alias": eng(shown, "Hz"), "per_cycle": f"{rate / shown:.1f}",
            "edges_below": eng(entry["lowest"] * rate, "Hz", 2), "edge_points": f"{1 / entry['lowest']:g}", "shows_up_to": eng(entry["highest"] * rate, "Hz", 2),
            "points": f"{entry['points']:g}"}


def dma_plan(v, entry):
    """numbers/moving: what the capture's DMA takes off the processor, and what the instrument shows of it. The converters' rate
    against the processor's clock (the divider is the clock ticks each sample gets), the four lanes that take turns, the block of
    at most `segment` transfers each stream counts (a power of two under the 16-bit count of a stream), Roll's ring and how often
    the instrument takes what the streams wrote, and the meter link's ring against the time a byte of the link takes. The time
    per division of the Roll measurement must be a step the firmware offers and one at which Roll starts."""
    clock, divider, lanes, segment = entry["clock"], entry["divider"], int(entry["lanes"]), int(entry["segment"])
    if segment >= 65536 or segment & (segment - 1):
        raise SystemExit("course: dma_plan: the longest block is no longer a power of two under a stream's 16-bit count")
    if entry["meter_dma"] != entry["meter_ring"]:
        raise SystemExit("course: dma_plan: the meter link's stream counts a different number of bytes than its buffer holds")
    times = [n * 1e-9 for n in _firmware_table("include/openosc/acquisition/timebases.hpp", "Values")]
    time = entry["roll_time"]
    _in_table(time, times, "dma_plan: the time per division")
    if time * 1e9 < entry["roll_from_ns"]:
        raise SystemExit("course: dma_plan: Roll does not start at that time per division")
    rate, byte = clock / divider, 10 / entry["baud"]  # a byte on the link: start, eight data bits, stop
    hz, columns = entry["hz"], entry["columns"]  # the generator's square wave: above both boards' least frequency
    if hz < max(entry["least_hz"], entry["least_hz_dac"]):
        raise SystemExit("course: dma_plan: the generator's frequency is below one of the boards' least")
    return {"clock": eng(clock, "Hz"), "rate": eng(rate, "S/s"), "ticks": f"{divider:g}", "lanes": f"{lanes}",
            "lane_rate": eng(rate / lanes, "S/s"), "lane_gap": eng(lanes / rate, "s"),
            "segment": f"{segment}", "block_points": f"{lanes * segment}", "block_time": eng(lanes * segment / rate, "s", 3),
            "roll_points": f"{entry['roll_points']:g}", "roll_lane": f"{entry['roll_points'] / lanes:g}",
            "publish": eng(entry["publish_ms"] * 1e-3, "s"), "publish_count": f"{1000 / entry['publish_ms']:g}",
            "roll_from": eng(entry["roll_from_ns"] * 1e-9, "s"), "roll_time": eng(time, "s"),
            "hz": eng(hz, "Hz"), "least_hz": eng(entry["least_hz"], "Hz"), "least_hz_dac": eng(entry["least_hz_dac"], "Hz"),
            "period": eng(1 / hz, "s"), "periods": f"{columns * time * hz:g}",
            "pixel": eng(time * columns / entry["plot"], "s", 2),
            "baud": f"{entry['baud']:g}", "bit": eng(1 / entry["baud"], "s", 3), "byte": eng(byte, "s", 3),
            "meter_bytes": f"{entry['meter_dma']:g}", "meter_time": eng(entry["meter_dma"] * byte, "s", 3)}


def ir_drop(v, entry):
    """A current through a resistor: the voltage it makes (a bound, when the current is a maker's at-most figure)."""
    return {"current": eng(entry["current"], "A"), "ohms": eng(v["R"], "Ω"), "volts": eng(entry["current"] * v["R"], "V")}


# ---- limits of the firmware ------------------------------------------------------------------------------------------
# A limit of the firmware that a section states is read from the pinned firmware, never typed (the project lead's
# ruling, 2026-12-10). course/firmware.yml names each one by its file and either the identifier it is assigned to
# (`Name = value` or `Name{value}`, found exactly once) or an anchored pattern (a regular expression whose groups are
# the values, matched exactly once). The build stops otherwise, so a limit cannot go stale without a sound when the
# firmware moves. The unit and the scale come from the data entry; shares, fractions and ranges are worked here.

FRACTIONS = {2: ("half", "halves"), 3: ("third", "thirds"), 4: ("quarter", "quarters"), 5: ("fifth", "fifths"),
             6: ("sixth", "sixths"), 8: ("eighth", "eighths"), 10: ("tenth", "tenths")}
SMALL = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def _fraction_words(numerator, denominator):
    """3, 4 -> 'three quarters'; 1, 8 -> 'one eighth'."""
    if denominator not in FRACTIONS or not 0 < numerator < min(denominator, 10) or numerator != int(numerator):
        raise SystemExit(f"course: firmware: no words for the fraction {numerator}/{denominator}")
    one, many = FRACTIONS[denominator]
    return f"{SMALL[int(numerator)]} {one if numerator == 1 else many}"


def _cpp_number(text):
    """The value of a C++ constant expression made of number literals: 250, 1'000, .3, 100000.0f, 0x10, 2 * 5."""
    import ast
    import re
    s = text.replace("'", "").strip()
    s = re.sub(r"\b0[xX]([0-9a-fA-F]+)[uUlL]*\b", lambda m: str(int(m.group(1), 16)), s)
    s = re.sub(r"(?<=[0-9.])([eE][+-]?[0-9]+)?[uUlLfF]+\b", lambda m: m.group(1) or "", s)

    def value(node):
        if isinstance(node, ast.Expression):
            return value(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            return -value(node.operand) if isinstance(node.op, ast.USub) else value(node.operand)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            a, b = value(node.left), value(node.right)
            return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.Div: a / b if b else math.nan}[type(node.op)]
        raise ValueError(text)
    try:
        return value(ast.parse(s, mode="eval"))
    except (SyntaxError, ValueError):
        raise SystemExit(f"course: firmware: {text!r} is not a number this reader can work out") from None


def _found(root, key, spec):
    """The text of each value of one constant, as the firmware has it: [value] for a name, the groups for a pattern."""
    import re
    path = root / spec["file"]
    if not path.exists():
        raise SystemExit(f"course: firmware: {key}: {spec['file']} is not in the firmware ({root})")
    source = path.read_text()
    if "name" in spec:
        pattern = rf"\b{re.escape(spec['name'])}\s*(?:=(?!=)|\{{)\s*([^;,{{}}]+?)\s*[;,}}]"
    else:
        pattern = spec["pattern"]
    hits = list(re.finditer(pattern, source))
    if len(hits) != 1:
        what = f"the name {spec['name']}" if "name" in spec else f"the pattern {spec['pattern']!r}"
        raise SystemExit(f"course: firmware: {key}: {what} is found {len(hits)} times in {spec['file']}, "
                         "not once: read the firmware again and correct course/firmware.yml")
    return [g for g in hits[0].groups() if g is not None]


def firmware_values():
    """{key: number} for every constant of course/firmware.yml, in its unit (after the entry's scale)."""
    global _FIRMWARE
    if _FIRMWARE is None:
        import openosc
        root = openosc.root()
        specs = yaml.safe_load((REPO / "course/firmware.yml").read_text())["constants"]
        _FIRMWARE = {}
        for key, spec in specs.items():
            if "count" in spec:  # how many times a token stands in the one match: the leads of a run of pins() calls
                import re
                groups = [len(re.findall(spec["count"], g)) for g in _found(root, key, spec)]
            else:
                groups = [_cpp_number(g) for g in _found(root, key, spec)]
            _FIRMWARE[key] = (spec, groups)
    return _FIRMWARE


_FIRMWARE = None


def _firmware_number(key):
    spec, groups = firmware_values()[key]
    value = groups[spec.get("group", 1) - 1]
    if "divide" in spec:  # a whole-number share of what the firmware writes ("BankBytes / 2"): it stays a whole number
        value, rest = divmod(value, spec["divide"])
        if rest:
            raise SystemExit(f"course: firmware: {key}: the value does not divide by {spec['divide']}")
    return value * spec.get("scale", 1)


def firmware(v, entry):
    """Every limit of course/firmware.yml as a section prints it: {{ ex("firmware").enter_hz }} -> '5 kHz'."""
    out = {}
    for key, (spec, groups) in firmware_values().items():
        shape = spec.get("as", "number")
        if shape == "ratio":  # two groups, the denominator first as the firmware writes `4 * agreeing < 3 * periods`
            out[key] = _fraction_words(groups[1], groups[0])
            continue
        if shape == "plusminus":  # two groups that must agree: `x >= -1000 && x <= 1000`
            if groups[0] != groups[1]:
                raise SystemExit(f"course: firmware: {key}: the two limits differ ({groups[0]}, {groups[1]})")
            out[key] = f"±{groups[0] * spec.get('scale', 1):g} {spec['unit']}".strip()
            continue
        value = _firmware_number(key)
        if shape == "percent":
            out[key] = percent(value)
        elif shape == "fraction":  # a divisor n, said as one n-th
            out[key] = _fraction_words(1, value)
        elif spec.get("unit"):
            out[key] = eng(value, spec["unit"])
        else:
            out[key] = f"{value:g}"
    return out



def meter_step(v, entry):
    """between/meter: the step of the meter's last digit on each DC range, two ways: the range's full scale over the
    meter's counts, and one unit of the last decimal the firmware gives that range (ranges.cpp). Where the two differ, the
    display's decimals rule: the 1000 V range shows fewer digits than the counts would allow."""
    out, counts = {"counts": f"{entry['counts']:g}"}, entry["counts"]
    for k in range(1, 5):
        full, decimals = entry[f"range_{k}"], int(entry[f"decimals_{k}"])
        by_counts, by_digit = full / counts, 10.0 ** -decimals
        out.update({f"range_{k}": eng(full, "V"), f"step_counts_{k}": eng(by_counts, "V"), f"step_digit_{k}": eng(by_digit, "V"),
                    f"decimals_{k}": f"{decimals}", f"agree_{k}": "yes" if abs(by_counts - by_digit) <= 1e-9 * full else "no"})
    return out


def duty(v, entry):
    """A PWM's duty from the firmware's compare value and its top: the counter runs 0 to top, top + 1 counts a period,
    and the output is high for compare of them (between/pulses: the front end's offsets, the ZT-703S's reference)."""
    period = entry["top"] + 1
    return {"duty": percent(entry["compare"] / period), "counts": f"{period:g}", "compare": f"{entry['compare']:g}"}


def ratio(v, entry):
    """A set output over the battery's voltage: the output, the input and their ratio (power/step-down)."""
    out = entry["out"]
    return {"vout": eng(out, "V"), "vin": eng(v["V"], "V"), "ratio": f"{out / v['V']:.2f}"}


def sketch_byte(v, entry):
    """numbers/binary: one byte a sketch sends, the byte at `index` of its text constant (circuits.constant): its character,
    its decimal and hex, its bits most significant first as a number is written, and the same bits as they leave the
    board, least significant first (a UART sends each byte that way)."""
    from circuits import constant
    text = constant(entry["sketch"], entry["name"]).strip('"')
    byte = text.encode("ascii")[int(entry.get("index", 0))]
    bits = format(byte, "08b")
    sent = bits[::-1]
    return {"char": chr(byte), "dec": f"{byte}", "hex": f"{byte:02X}", "bits": f"{bits[:4]} {bits[4:]}",
            "sent": f"{sent[:4]} {sent[4:]}", "reversed": f"{int(sent, 2):02X}"}


def bit_time(v, entry):
    """numbers/buses and numbers/binary: the time of one bit at a rate, and of a ten-bit byte (a start bit, eight data bits
    and a stop bit). The rate is a sketch's constant (circuits.number), the board's real rate (`real`: the Uno's UART
    divider as serial_uart_facts works it), or a firmware number ({fw: ...} arrives here as a number)."""
    import circuits
    if entry.get("real"):
        rate = float(circuits.serial_uart_facts(None)["uart_real"])
    else:
        rate = entry["rate"]
        if isinstance(rate, dict):
            rate = circuits.number(rate["sketch"], rate["name"])
    rate = float(rate)
    bit = 1.0 / rate
    from circuits import _firmware_time_bases  # the scope's settings: the smallest that holds the frame in ten divisions
    fit = min(base for base in _firmware_time_bases() if base >= bit * (1 - 1e-9))
    out = {"rate": f"{rate:g}", "bit": eng(bit, "s", 3), "four": eng(4 * bit, "s", 3), "byte": eng(10 * bit, "s", 3),
           "fit": eng(fit, "s", 3), "pixel": eng(fit * entry["columns"] / entry["plot"], "s", 2)}  # one pixel: the plot over the divisions
    if entry.get("real"):  # how far the board's real rate is above the sketch's rate
        out["fast"] = percent(rate / circuits.number("serial_uart", "BAUD") - 1)
    return out


def sketch_number(v, entry):
    """numbers/program: an integer constant a sketch sets (circuits.constant), in decimal, in hexadecimal bytes, and in
    bits as the program holds it in `bits` places (a 16-bit number is written as two bytes, the high one first)."""
    from circuits import constant
    value = int(str(constant(entry["sketch"], entry["name"])).rstrip("UuLl"))
    width = int(entry.get("bits", 16))
    bits, hexes = format(value, f"0{width}b"), format(value, f"0{width // 4}X")
    return {"dec": f"{value}", "hex": " ".join(hexes[i:i + 2] for i in range(0, len(hexes), 2)),
            "bits": " ".join(bits[i:i + 8] for i in range(0, width, 8))}


def sketch_period(v, entry):
    """numbers/program: the period of the square wave a loop makes when its wait at each level is a sketch's constant (in
    microseconds), and the period once that constant is `to` (the same unit). Two waits make a period, so the period moves by
    twice the change; the loop's own time is in neither."""
    from circuits import constant
    half = int(str(constant(entry["sketch"], entry["name"])).rstrip("UuLl"))
    period, after = 2 * half * 1e-6, 2 * int(entry["to"]) * 1e-6
    from circuits import _firmware_time_bases  # the scope's own settings, as timebases.hpp gives them
    division = max(base for base in _firmware_time_bases() if base <= period / 4 * (1 + 1e-9))  # four divisions a period
    return {"half": eng(half * 1e-6, "s", 3), "period": eng(period, "s", 3), "freq": eng(1 / period, "Hz", 3),
            "to": eng(int(entry["to"]) * 1e-6, "s", 3), "after": eng(after, "s", 3), "moved": eng(after - period, "s", 3),
            "division": eng(division, "s", 3), "pixel": eng(division * entry["columns"] / entry["plot"], "s", 2),
            "to_us": f"{int(entry['to'])}"}  # one pixel: the plot over the divisions


def module_steps(v, entry):
    """between/to-voltage, the ZT-706S: the module's frame for a sine at `hz`, the way ModuleWave::timing picks it
    (src/generator/module_wave.cpp): over the counts from least to most, the divisor just below or above clock / (hz x
    count); the least error in hertz first, then a sine's count on its peaks (a multiple of four), then more points. The
    clock is the factory's constant: nominal, as the file says. The steps per period are the count. The point limits
    are ModuleArbitraryLimits' (waveform.hpp: MinimumPoints 20, MaximumPoints 255; gen_module_points_least and most), which
    the static_assert at module_wave.hpp:70 ties to ModuleWave's own."""
    from fractions import Fraction
    from circuits import _firmware_time_bases
    clock, least, most, hz = int(entry["clock"]), int(entry["least"]), int(entry["most"]), float(entry["hz"])
    millihertz = round(hz * 1000)
    best = None
    for count in range(least, most + 1):
        floor = clock * 1000 // (millihertz * count)
        for divisor in (floor, floor + 1):
            if divisor < 1:
                continue
            error = abs(Fraction(clock, count * divisor) - Fraction(millihertz, 1000))
            key = (error, 0 if count % 4 == 0 else 1, -count)
            if best is None or key < best[0]:
                best = (key, count, divisor)
    _, count, divisor = best
    step = divisor / clock
    fit = min(base for base in _firmware_time_bases() if base >= step * (1 - 1e-9))
    return {"points": f"{count}", "divisor": f"{divisor}", "step": eng(step, "s", 3), "fit": eng(fit, "s", 3),
            "actual": eng(float(Fraction(clock, count * divisor)), "Hz", 6), "period": eng(1 / hz, "s", 3),
            "hz": eng(hz, "Hz", 3), "share": percent(math.sin(2 * math.pi / count) / 2),
            "pixel": eng(fit * entry["columns"] / entry["plot"], "s", 2),
            "period_fit": eng(min(base for base in _firmware_time_bases() if base >= (1 / hz) / 10 * (1 - 1e-9)), "s", 3)}


def dac_points(v, entry):
    """between/to-voltage, the ZT-703S: the count of points a period holds at `hz`, the one dacPoints picks
    (src/generator/waveform.cpp). The fastest update at the clock is the clock over minimumDivider (waveform.hpp): 32
    ticks on the 200 MHz run mode (slow_ticks), else the ceiling of the clock over the update ceiling (top), at least
    least_ticks. The count from the rate over the frequency is at most `most` (even for a triangle); from there down, the
    first count whose divider is a whole number of ticks with no error is taken, else the one of least error; the divider
    stays between the minimum and 65536. The point limits are DacCapabilities' MinimumPoints (least) and MaximumPoints
    (most).

    The firmware chooses only this count. TimerPlan::calculate then sets the timer from frequency x count, so the divider
    and the rate printed here are the firmware's only where the chosen count's error is zero, as it is at 10 kHz on both
    run modes. Anywhere else the build stops, naming the frequency, rather than print a rate the firmware may not use."""
    from circuits import _firmware_time_bases
    clock, hz, ref = float(entry["clock"]), float(entry["hz"]), float(entry["run_mode0"])
    slow, least_ticks, top = int(entry["slow_ticks"]), int(entry["least_ticks"]), float(entry["top"])
    least, most = int(entry["least"]), int(entry["most"])
    triangle = entry.get("shape") == "triangle"
    minimum = slow if clock == ref else max(-(-int(clock) // int(top)), least_ticks)
    rate = clock / minimum
    upper = most if hz <= rate / most else int(rate / hz)
    if triangle:
        upper &= ~1
    if upper < least:
        raise SystemExit(f"course: dac_points: no count of {least} or more points at {hz:g} Hz")
    selected = upper
    if clock / (hz * upper) <= 65536:
        best = float("inf")
        for count in range(upper, least - 1, -1):
            if triangle and count & 1:
                continue
            divider = int(math.floor(clock / (hz * count) + 0.5))  # lround: halves go up
            if divider < minimum or divider > 65536:
                continue
            error = abs(clock / (divider * count) - hz)
            if error >= best:
                continue
            best, selected = error, count
            if error == 0:
                break
    divider = int(math.floor(clock / (hz * selected) + 0.5))
    error = abs(clock / (divider * selected) - hz)
    if divider < minimum or divider > 65536 or error != 0:
        raise SystemExit(f"course: dac_points: at {hz:g} Hz the count {selected} has an error of {error:g} Hz "
                         f"(divider {divider}); its rate is not exact, so no rate is printed for this frequency")
    step = divider / clock
    fit = min(base for base in _firmware_time_bases() if base >= step * (1 - 1e-9))
    return {"steps": f"{selected}", "divider": f"{divider}", "rate": eng(clock / divider, "S/s", 3),
            "step": eng(step, "s", 3), "fit": eng(fit, "s", 3), "ceiling": eng(clock / minimum, "S/s", 3),
            "minimum": f"{minimum}", "period": eng(1 / hz, "s", 3),
            "hz": eng(hz, "Hz", 3), "share": percent(math.sin(2 * math.pi / selected) / 2),
            "pixel": eng(fit * entry["columns"] / entry["plot"], "s", 2),
            "period_fit": eng(min(base for base in _firmware_time_bases() if base >= (1 / hz) / 10 * (1 - 1e-9)), "s", 3)}

def loader_wait(v, entry):
    """numbers/starting: the Uno's loader wait, from the figures of course/datasheets.yml. `boot` is the loader's own source
    and Makefile (optiboot.c, the atmega328 target): its clock, its Timer 1 prescaler, and LED_START_FLASHES (each flash is
    two toggles of the LED, one Timer 1 overflow of F_CPU/(1024 x 16) whole ticks apart). With no host, the watchdog armed at
    its setting runs out after its time-out, which `chip` gives (typical at 5.0 V). Each reset that the chip makes, the
    external one and the watchdog's, is followed by the start-up delay of the fuses (`delay`, Table 9-4): so the wait from
    the release is two delays, the flashes and the watchdog's time-out. Nothing here is typed: each figure is the sheet's."""
    import re
    from circuits import _firmware_time_bases
    sheets = yaml.safe_load((REPO / "course/datasheets.yml").read_text())["datasheets"]
    boot = sheets[entry["boot"]]["figures"]
    chip = sheets[entry["chip"]]["figures"]

    def number(text):
        return float(re.match(r"\s*([0-9.]+)", text).group(1))

    f_cpu = number(boot["avr_freq"]["text"])
    prescaler_text = boot["timer_prescaler"]["text"]
    prescaler = int(number(prescaler_text))
    ticks = int(f_cpu) // (prescaler * 16)
    flash = ticks * prescaler / f_cpu
    flashes = int(number(boot["led_start_flashes"]["text"]))
    toggles = 2 * flashes
    start = toggles * flash
    watchdog = number(chip[entry["watchdog"]]["text"])
    delay_text = chip[entry["delay"]]["text"]
    delay = 14 / f_cpu + float(re.search(r"\+\s*([0-9.]+)\s*ms", delay_text).group(1)) / 1000
    total = delay + start + watchdog + delay
    span = min(base for base in _firmware_time_bases() if 10 * base >= 1.5 * total * (1 - 1e-9))
    return {"ticks": f"{ticks}", "toggles": f"{toggles}", "flashes": f"{flashes}", "prescaler": prescaler_text,
            "flash": eng(flash, "s", 3), "start": eng(start, "s", 3), "delay": eng(delay, "s", 3),
            "watchdog": eng(watchdog, "s", 2), "total": eng(total, "s", 4), "span": eng(span, "s", 3),
            "flashes_end": eng(delay + start, "s", 3), "reset_at": eng(delay + start + watchdog, "s", 4),
            "raw_delay": f"{delay:.6f}", "raw_flash": f"{flash:.6f}", "raw_start": f"{start:.6f}",
            "raw_watchdog": f"{watchdog:.6f}", "raw_total": f"{total:.6f}"}


KINDS = {"loader_wait": loader_wait, "dma_plan": dma_plan, "module_steps": module_steps, "dac_points": dac_points, "sketch_byte": sketch_byte, "bit_time": bit_time, "sketch_number": sketch_number, "sketch_period": sketch_period,"firmware": firmware, "meter_step": meter_step, "duty": duty,"ohm": ohm, "ratio": ratio, "rc": rc, "tolerance": tolerance, "colour_code": colour_code, "code3": code3,
         "divider_pot": divider_pot, "resistor_power": resistor_power, "cells": cells, "ppm": ppm, "part": part, "code4": code4, "series2": series2,
         "parallel2": parallel2, "joint3": joint3, "loaded_divider": loaded_divider, "source_load": source_load, "wave": wave, "wave_seen": wave_seen,
         "ladder2": ladder2, "superposition_node": superposition_node,
         "sketch_time": sketch_time, "datasheet": datasheet,
         "base_current": base_current, "logic_level": logic_level, "pullup_current": pullup_current, "bjt_switch": bjt_switch, "fet_switch": fet_switch, "regulator_loop": regulator_loop, "led_loop": led_loop, "coil_switch": coil_switch, "comparator_levels": comparator_levels, "gain_ratio": gain_ratio, "coil_step": coil_step, "feedback": feedback, "divider_out": divider_out, "probe_split": probe_split, "astable_spread": astable_spread, "rc_clock": rc_clock, "gate_count": gate_count, "reciprocal": reciprocal, "ppm_scale": ppm_scale, "ir_drop": ir_drop, "sample_plan": sample_plan, "converter_codes": converter_codes, "alias": alias}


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
            if "value" in parts[name]:
                values[letter] = parts[name]["value"]
            for extra in ("resistance", "forward", "forward_low", "saturation", "forward_current", "name", "high_drop"):
                if extra in parts[name]:
                    values[f"{letter}_{extra}"] = parts[name][extra]
        entry = {k: (_firmware_number(x["fw"]) if isinstance(x, dict) and set(x) == {"fw"} else x) for k, x in entry.items()}
        found[ident] = KINDS[entry["kind"]](values, entry)
    return found


if __name__ == "__main__":
    catalogue = yaml.safe_load((REPO / "circuits/parts.yml").read_text())["parts"]
    for name, numbers in load(catalogue).items():
        print(name, {k: v for k, v in numbers.items() if not k.endswith("_value")})
