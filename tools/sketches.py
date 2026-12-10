#!/usr/bin/env python3
"""The sketches of the practice part: compiled on this computer in every build, and on a real board when asked.

  python3 tools/sketches.py                      # every sketch, on this computer, against stand-ins
  python3 tools/sketches.py onewire              # only these
  python3 tools/sketches.py --board /dev/ttyACM1 # with the Arduino tools, onto the Uno on that port

**On this computer** (the build runs this, tools/build.py): each sketch is compiled as C++ against
tools/sketch_host (a few dozen lines that declare what the sketches use of the Arduino core and of the Wire,
SPI and OneWire libraries), with every warning an error, and then run for a few rounds of loop(). That finds
a misspelt name, a missing bracket and a wrong argument. It does not find anything that depends on the real
core: the size of an `int`, timing, or a library that differs from the stand-in. A sketch that reads
something is also run against the faults its text describes (TRIALS): the 1-Wire sketch must print a
temperature for a sensor that answers, and must not print one when the wire is held low or the sensor is gone.

**On a board** (--board; needs `arduino-cli` with the core arduino:avr and the library OneWire, and an Arduino
Uno on the port, nothing on its pins): each sketch is compiled for the Uno and the Nano, loaded onto the Uno
and verified there, and what a printing sketch sends over USB is read back (SEEN). The result goes to
circuits/sketches/tested.yml with the versions of the tools and the SHA-256 of each file, and the practice
part prints it. Nobody has looked at the pins with an oscilloscope in this run: it shows that the sketches
build and start, not what their signals look like.

The build compares each sketch with tested.yml (tested()): a sketch that has changed since it was on the
board stops the build until it has been on the board again, or until its entry is taken out of tested.yml
and its first lines say NOT RUN again.
"""
from pathlib import Path
import datetime
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time

import yaml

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


TESTED = SKETCHES / "tested.yml"
BOARDS = {"arduino:avr:uno": "Arduino Uno", "arduino:avr:nano": "Arduino Nano"}
RUN_ON = "Arduino Uno R3"
# What a printing sketch has to send over USB on the board, at the speed it sets, and how the manual says it.
SEEN = {
    "serial_uart": (b"Hello\r\n", "Its output was read over USB: Hello and the two line-ending bytes, once a second."),
    "onewire": (b"No sensor found. Check the wiring.\r\n",
                "With no sensor connected it printed, over USB: No sensor found. Check the wiring."),
}


def digest(name):
    return hashlib.sha256((SKETCHES / name / f"{name}.ino").read_bytes()).hexdigest()


def tested():
    """What tested.yml says, checked against the files: {"date", "tool", "core", "compiler", "library",
    "compiled_for", "run_on", "sketches": {name: {"sha256", "seen"}}}. A sketch that is in it must be the file
    that was on the board and must say TESTED in its first lines; one that is not in it must say NOT RUN."""
    record = yaml.safe_load(TESTED.read_text()) if TESTED.exists() else {"sketches": {}}
    for path in sorted(SKETCHES.glob("*/*.ino")):
        name, text = path.parent.name, path.read_text()
        entry = record["sketches"].get(name)
        if entry is None:
            if "// NOT RUN:" not in text:
                raise SystemExit(f"sketches: {name}.ino is not in tested.yml: its first lines have to say `// NOT RUN: ...`")
            continue
        if "// TESTED:" not in text or "// NOT RUN:" in text:
            raise SystemExit(f"sketches: {name}.ino is in tested.yml: its first lines have to say `// TESTED: ...`")
        if entry["sha256"] != digest(name):
            raise SystemExit(f"sketches: {name}.ino has changed since it was on a board ({record['date']}). Put it on a board "
                             "again (tools/sketches.py --board PORT), or take its entry out of circuits/sketches/tested.yml "
                             "and make its first lines say NOT RUN")
    return record


def cli(*arguments):
    ran = subprocess.run(["arduino-cli", *arguments], capture_output=True, text=True)
    if ran.returncode:
        raise SystemExit(f"sketches: arduino-cli {' '.join(arguments)} failed:\n{ran.stdout}{ran.stderr}")
    return ran.stdout + ran.stderr


def on_board(port):
    """Compile every sketch for the Uno and the Nano, load it onto the Uno on `port`, read what it prints, and
    write tested.yml."""
    import serial  # pyserial: only this mode needs it
    names = sorted(path.name for path in SKETCHES.iterdir() if path.is_dir())
    record = {"sketches": {}}
    with tempfile.TemporaryDirectory() as work:
        for name in names:
            for board in BOARDS:
                said = cli("compile", "--fqbn", board, "--warnings", "all", "--build-path", f"{work}/{board.split(':')[-1]}-{name}",
                           str(SKETCHES / name))
                if re.search(rf"{name}\.ino:\d+.*warning", said):
                    raise SystemExit(f"sketches: {name}.ino compiles for {BOARDS[board]} with a warning of its own:\n{said}")
            cli("upload", "--fqbn", "arduino:avr:uno", "-p", port, "--input-dir", f"{work}/uno-{name}", "--verify", str(SKETCHES / name))
            seen = None
            if name in SEEN:
                wanted, seen = SEEN[name]
                speed = int(re.search(r"(?:MONITOR_BAUD|BAUD) = (\d+)", (SKETCHES / name / f"{name}.ino").read_text()).group(1))
                with serial.Serial(port, speed, timeout=0.2) as link:  # opening the port restarts the board
                    end, data = time.time() + 6, b""
                    while time.time() < end:
                        data += link.read(256)
                if data.count(wanted) < 2:
                    raise SystemExit(f"sketches: {name} on the board sent {data!r}, not {wanted!r} at least twice")
            record["sketches"][name] = {"sha256": digest(name), "seen": seen}
            print(f"{name}: compiled for {' and '.join(BOARDS.values())}, on the board" + (f"; {seen}" if seen else ""))
    version = json.loads(cli("version", "--json"))["VersionString"]
    cores = json.loads(cli("core", "list", "--json"))
    core = next(item for item in cores["platforms"] if item["id"] == "arduino:avr")
    libraries = json.loads(cli("lib", "list", "--json"))["installed_libraries"]
    onewire = next(item["library"] for item in libraries if item["library"]["name"] == "OneWire")
    tools = Path.home() / ".arduino15/packages/arduino/tools/avr-gcc"
    compiler = sorted(path.name for path in tools.iterdir())[-1].split("-")[0] if tools.exists() else None
    record = {"date": datetime.date.today().isoformat(), "tool": f"arduino-cli {version}",
              "core": f"Arduino AVR Boards {core['installed_version']}", "compiler": f"avr-gcc {compiler}" if compiler else None,
              "library": f"OneWire {onewire['version']}",
              # The library as its own library.properties gives it, for the practice part's prerequisites: the
              # manual names it and cannot carry it (the owner decides on carrying anyone else's code).
              "library_details": {"name": onewire.get("name"), "version": onewire.get("version"),
                                  "author": onewire.get("author"), "maintainer": onewire.get("maintainer"),
                                  "website": onewire.get("website")},
              "compiled_for": list(BOARDS.values()), "run_on": RUN_ON, **record}
    header = ("# What was done with the sketches on the Arduino tools and on a real board, and when: written by\n"
              "# `python3 tools/sketches.py --board PORT`, printed by the practice part ({{ sketch_test }}). Nobody looked at\n"
              "# the pins with an oscilloscope in this run. A sketch whose file no longer has the SHA-256 recorded here stops\n"
              "# the build (tools/sketches.py, tested()).\n")
    TESTED.write_text(header + yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=110))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--board"]:
        on_board(sys.argv[2])
        sys.exit(0)
    for sketch, trials in run(sys.argv[1:]).items():
        print(f"{sketch}: compiles against the stand-ins, {trials} trial(s) passed")
