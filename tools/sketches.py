#!/usr/bin/env python3
"""Compile the sketches of the practice part on this computer and run them against stand-ins.

  python3 tools/sketches.py             # every sketch in circuits/sketches
  python3 tools/sketches.py onewire     # only these

This is not a build for a board. Nobody on this manual has compiled a sketch with the Arduino program or run
one on a board yet, and every sketch says so in its first lines. What this does is less, and it is what can be
done without a board or the Arduino program: each sketch is compiled as C++ against tools/sketch_host (a few
dozen lines that declare what the sketches use of the Arduino core and of the Wire, SPI and OneWire
libraries), with every warning an error, and then run for a few rounds of loop(). That finds a misspelt
name, a missing bracket and a wrong argument. It does not find anything that depends on the real core: the
size of an `int`, timing, or a library that differs from the stand-in.

A sketch that reads something is also run against the faults its text describes (TRIALS): the 1-Wire sketch
must print a temperature for a sensor that answers, and must not print one when the wire is held low or the
sensor is gone. The build runs this (tools/build.py), so a sketch that stops compiling stops the build.
"""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[1]
SKETCHES = REPO / "circuits/sketches"
HOST = REPO / "tools/sketch_host"
ROUNDS = 3  # how often loop() runs
# The Arduino program writes a declaration for every function of a sketch above it, so a sketch may call a
# function that is defined further down. The same is done here.
FUNCTION = re.compile(r"^((?:unsigned |const )*[A-Za-z_]\w*[ *&]+)(\w+)\(([^)]*)\)\s*\{", re.M)

# sketch -> [(the trial's arguments, what one round of loop() must print)]
TRIALS = {
    "onewire": [
        (["sensor", "0x78", "0x01"], "23.50"),      # 0x0178 sixteenths of a degree
        (["sensor", "0x00", "0x00"], "0.00"),       # a real 0 °C: the rest of the memory is not zero
        (["sensor", "0x58", "0xFF"], "-10.50"),
        (["absent"], "No sensor found. Check the wiring."),
        (["low-after-first-reset"], "No sensor found. Check the wiring."),
        (["low-before-read"], "Read error"),        # nine zero bytes pass the check byte's test
        (["gone-before-read"], "Read error"),
    ],
    "serial_uart": [([], "Hello")],
}

MAIN = """
int main(int count, char **arguments) {
#ifdef HOST_TRIALS
    if (count > 1) host::trial = arguments[1];
    if (count > 3) {
        host::temperature[0] = static_cast<uint8_t>(std::strtol(arguments[2], nullptr, 0));
        host::temperature[1] = static_cast<uint8_t>(std::strtol(arguments[3], nullptr, 0));
    }
#else
    (void)count; (void)arguments;
#endif
    setup();
    for (int round = 0; round < %d; round++) loop();
    return 0;
}
"""


def program(path):
    """The sketch as one C++ file, the way the Arduino program would hand it to the compiler."""
    text = path.read_text()
    last_include = max((match.end() for match in re.finditer(r"^#include .*$", text, re.M)), default=0)
    line = text.count("\n", 0, last_include) + 1
    declarations = "".join(f"{kind}{name}({arguments});\n" for kind, name, arguments in FUNCTION.findall(text))
    trials = "#define HOST_TRIALS\n" if "OneWire.h" in text else ""
    return (f'#include "Arduino.h"\n#line 1 "{path.name}"\n{text[:last_include]}\n{trials}{declarations}'
            f'#line {line + 1} "{path.name}"\n{text[last_include:]}\n{MAIN % ROUNDS}')


def check(name, work):
    path = SKETCHES / name / f"{name}.ino"
    source, binary = work / f"{name}.cpp", work / name
    source.write_text(program(path))
    compiled = subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-I", str(HOST), "-o", str(binary), str(source)],
                              capture_output=True, text=True)
    if compiled.returncode:
        raise SystemExit(f"sketches: {path.relative_to(REPO)} does not compile on this computer:\n{compiled.stderr}")
    trials = TRIALS.get(name, [([], None)])
    for arguments, expected in trials:
        ran = subprocess.run([str(binary), *arguments], capture_output=True, text=True, timeout=20)
        if ran.returncode:
            raise SystemExit(f"sketches: {name} {' '.join(arguments)}: stopped with status {ran.returncode}")
        printed = ran.stdout.splitlines()
        if expected is not None and printed != [expected] * ROUNDS:
            raise SystemExit(f"sketches: {name} {' '.join(arguments)}: expected {ROUNDS} lines {expected!r}, it printed {printed!r}")
    return len(trials)


def run(names=()):
    """Compile and run the named sketches (all of them without names). Returns {sketch: number of trials}."""
    names = list(names) or sorted(path.name for path in SKETCHES.iterdir() if path.is_dir())
    with tempfile.TemporaryDirectory() as work:
        return {name: check(name, Path(work)) for name in names}


if __name__ == "__main__":
    for sketch, trials in run(sys.argv[1:]).items():
        print(f"{sketch}: compiles against the stand-ins, {trials} trial(s) passed")
