#!/usr/bin/env python3
"""The tables of SCPI commands, built from the pinned firmware's own source and never typed.

  python3 tools/scpi.py                 # check the source against the record, print the size of every table
  python3 tools/scpi.py --dump          # every command as the tool read it, with file:line (JSON)
  python3 tools/scpi.py --findings      # what the source and the project's two documents disagree on (markdown)
  python3 tools/scpi.py --record        # PROJECT LEAD ONLY: write openosc.scpi.json for the pin in openosc.lock

What this reads, and how far it goes (R28). The firmware has no single table of commands. The instrument finds a
command by asking each of a chain of functions in turn whether the header is its own, with `match("SYSTem:REMote")`
(the capital letters of a pattern are its short form); the order of the chain is in `Engine::dispatch`
(src/scpi/engine.cpp). Besides that chain it has four small tables: `Nodes[]` (the decoder's settings, with their
kind, choices and limits), `Rows[]` and `Actions[]` (the menus), and the six hold fields of the multimeter. For every
header the tool records:

  * the header as the firmware writes it, the file and the line, and the function that holds it (`--dump` gives them; the
    manual's tables print none of them: the manual is not a guide to the firmware's source);
  * whether it is a query, a set or both, read from the first test on the query flag in its branch
    (`if (!c.query ...) error(` means a query only, `if (c.query ...) error(` a set only, `if (c.query) reply(` both).
    Where that test does not settle it (the header shares its branch, or the function tells it apart first), the tool
    follows the function's flow for that header (`follow`): the tests that name the header are decided for it, the query flag
    is tried both ways, a test it cannot decide (an argument, a backend's answer) is followed both ways, and a header is a
    query if some path with the flag set ends in a reply or the end of the branch, a set if some path with it clear does. A row
    that neither reading settles says "not described", and gives the forms that the project's page has for it;
  * the firmware's own words about it: a comment on its branch, or a comment that names the header (quoted, with its line).
    A table quotes a comment only where the comment says what the command accepts or returns (SOURCE_COMMENTS, each with
    its reason); `--findings` lists the others;
  * the errors that the command's own code gives and that tell the reader why it could not do what it was asked: -241
    "Hardware missing" and -200 "Execution error" (REPORTED_ERRORS), with the message and the line from errors.cpp. They are
    found by following the flow for the header, and a row that a board refuses is described by the board's sentence instead.
    The syntax and parameter errors (-1xx, -22x) are not reported: any wrong argument draws them, and they would stand in
    every row;
  * which profile answers it, from the order of the chain (the cites of CHAIN are re-read on every build);
  * which board answers it, where the source says so: a test of the generator's capabilities in its branch, read for
    each board from the board's header (include/openosc/board/zt703s.hpp, zt706s.hpp);
  * what the project's own pages say: the line of a table in docs/*.md of the firmware or in the wiki's SCPI-Reference,
    quoted (at most about 25 words), with the document and the line. A page line that lists several commands under one
    description is a group: its description is printed as the group's label ("Listed with other commands under ..."), and
    only the sentences of it that name one command are printed in that command's row.

The source wins. Where a page calls a command a query and the source only sets it (or the other way), the row prints the
source's fact and says that the page says otherwise; the case is in `--findings`. A command that no page describes keeps
"not described" in the project's-words column. Every quotation is the project's own text, never a third party's, and is
the source's own characters: the only changes are the double quotation marks inside a quotation turned single, and the
markup of a wiki link or of bold type dropped (see `quote`).

What is typed, and why. Everything about a command is read from the source except these, which are the tool's own and are
the places a change of the firmware's layout would show first: CHAIN (the order in which `Engine::dispatch` asks its
functions, and the words that must still be on its lines; the build stops if they are not), CALLED_BY and GROUP (which of the
chain's functions belongs to which of the four sections, and which function another one calls), PROFILE_WORDS (the plain
words for who answers), the names of the function and the anchor line that serve each of the four small tables (a
`for` or an `if` pattern; the class of their commands, query or set, is read from the code there, not typed), DOCS and
DESCRIPTION_HEADS (which pages are quoted and which of their table headings mean a description), the fixed sentences the
tool prints (the form of a block reply, the board sentence, the note on parallel mode), and
  * COLUMN: the name of the column that says how a command is used;
  * SOURCE_COMMENTS: which source comments are quoted, each with the reason that it tells the reader what the command accepts
    or returns (the lead rules on the list), and OTHER_COMMENTS, the two quoted under a table (which model, which profile);
    a listed comment that is not where the list says stops the build;
  * nothing in the flow reader is typed: the tests, the error calls, the replies and the returns are all read from the
    function's text. KIND_NOTES: a row that the reader settles but that "Query and set" would mislead (MMEMory:UPLoad:DATA takes
    a block and never replies, with or without a "?") is described in our words instead, and the build stops if its code replies;
  * FLAG_WORDS and DRIVER_WORDS: the manual's words for what the generator capabilities `Levels` and `Amplitude` stand for
    ("level profiles", "volt amplitude"), and for the two drivers ("DAC", "module");
  * ESCAPE_NOTES: a source comment line with a C escape is described in the manual's words, not quoted with the escape taken
    out; one such line exists, the layout of a waveform block, and any other stops the build until it is described.

Standing checks, at every build, so that a later change to the reader cannot unsettle or turn a settled row unseen:
  * the two readings agree on every row that the first settled (138 of the 229 when they were put together; the flow reading
    settled the other 26 and the 65 rows of the small tables are read apart): a disagreement stops the build and names the row;
  * verify(): a kind that the record has settled (query, set or both) and that the reading no longer gives stops the build with
    its own error, naming the row;
  * --record refuses to write an unsettled kind over a settled one.

The build stops when the source moves: openosc.scpi.json (beside openosc.lock) records, for the pin, every header with its
class, and a pin that reads differently stops the build with the difference. Recording a new pin (`--record`) is the
project lead's work, as moving the pin and `--accept` are: writers do not re-record.
"""
import html
import json
from pathlib import Path
import re
import sys

REPO = Path(__file__).resolve().parents[1]
RECORD = REPO / "openosc.scpi.json"
BOARDS = ("zt703s", "zt706s")
LABELS = {"zt703s": "ZT-703S", "zt706s": "ZT-706S"}
QUOTE_WORDS = 25
# A source comment line that holds a C escape (a backslash and the character after it: `\n`, `\"` and the like) is never
# quoted: a quotation in quotation marks has the source's own characters, and a quote with the escape taken out, or with its
# quotation mark turned, is not that. The lines around it are quoted as they stand, and a line with an escape is described in
# the manual's own words instead, from this table: the line as the source has it, then what it lays out, and the pieces of
# code that the branch must hold below that line, each by a name. A {name} in the description becomes the line that holds
# that piece, found on every build, so what the description says the code does is cited to the code that does it. A comment line with an escape that is not here stops the
# build: describe it here, or quote around it.
ESCAPE = r"\\."
ESCAPE_NOTES = {
    'One block: "seq,channels\\n", "CHANn,<exact preamble>\\n" per displayed channel, then their points.':
        ("a header line, `seq,channels`, which the branch writes as the record's sequence number and the number of channels "
         "switched on and calibrated (the count at `{rule}`, written at `{write}`), then one line for each displayed channel "
         "with its preamble, then their points",
         {"rule": "m.channels[ch].enabled && m.channels[ch].calibrated", "write": "(unsigned long)m.sequence, shown"}),
}

# The name of the column that says how a command is used. The chapters' "How to read a table" says the same name.
COLUMN = "How it is used"

# The source comments that a table quotes, each with the reason that it stays: a source comment is quoted only where it tells
# the reader what the command accepts or what it returns. Every other comment of the source is left out (--findings lists them).
# The key is the command and the line of the comment as the source has it: a comment that moves, or goes, stops the build.
SOURCE_COMMENTS = {
    ("SOURce:ARBitrary:DATA", "arbitrary.cpp:8"): "what it accepts: a block of DAC codes, their range and how many points on each model",
    ("SOURce:ARBitrary:DATA", "arbitrary.cpp:9"): "what it returns: the loaded waveform as the same block",
    ("SOURce:ARBitrary:SRATe", "arbitrary.cpp:10"): "what it accepts and returns: the sample rate, and its limits on each model",
    ("SOURce:ARBitrary:POINts", "arbitrary.cpp:12"): "what it returns: the number of points, and what 0 means",
    ("SOURce:ARBitrary:SOURce", "arbitrary.cpp:13"): "what it returns: the three sources a waveform can come from",
    ("SYSTem:MEMory", "common.cpp:104"): "what it returns: the fields of the reply, in order, and what it gives with no display",
    ("SYSTem:KEY", "common.cpp:121"): "what it accepts: a key name and a time in ms, and the default time",
    ("SYSTem:BOOT", "common.cpp:148"): "what it returns: the boot stages timed, in order",
    ("SYSTem:CALibration:FACTory", "common.cpp:153"): "what it returns: the fields of the record, in order",
    ("SYSTem:CALibration:ZERO", "common.cpp:159"): "what it accepts: HARDware or SOFTware",
    ("SYSTem:CALibration:GAIN", "common.cpp:165"): "what it accepts: three fields, and what fewer or more do",
    ("SYSTem:CALibration:INTerleave", "common.cpp:192"): "what it accepts: the three offsets it sets",
    ("SYSTem:CALibration:STATe", "common.cpp:198"): "what it returns: the fields of the reply, in order",
    ("SYSTem:CALibration:FACTory:FORMat", "common.cpp:211"): "what it returns: the two fields of the reply",
    ("OUTPut:STARtup", "generator.cpp:18"): "what it accepts: OFF or RESTore, and which is the default",
    ("SYSTem:DMM:HOLD:STATe", "meter.cpp:78"): "what it returns: the four fields, and the phases the first can name",
    ("SYSTem:DMM:PACKet", "meter.cpp:140"): "what it returns: the newest raw packet, in hex",
    ("SYSTem:DMM:STATistics", "meter.cpp:166"): "what it returns: the six fields, in order, and what it gives with no reading",
    ("SYSTem:DMM:RANGe:LIST", "meter.cpp:180"): "what it returns: the full scales of the current function, in the order of the range index",
    ("ACQuire:SETTings", "scope.cpp:30"): "what it returns: the other read-only replies, as one line",
    ("TIMebase:VERNier", "scope.cpp:102"): "what it accepts and returns: steps only, the query is 0, ON and OFF are taken with no effect",
    ("ACQuire:MDEPth", "scope.cpp:108"): "what it accepts: a depth per channel, and which record budget it picks",
    ("ACQuire:INTerleave:STATe", "scope.cpp:124"): "what it returns: the two fields",
    ("TRIGger:MODE", "scope.cpp:147"): "what it accepts: the five trigger types",
    ("TRIGger:VIDeo:STANdard", "scope.cpp:152"): "what it accepts: the video standards",
    ("TRIGger:VIDeo:SYNC", "scope.cpp:160"): "what it accepts: the sync choices, each said in words",
    ("SYSTem:SET", "settings.cpp:44"): "what it accepts: a settings path and a value, and what a query takes",
    ("SYSTem:POWer:TIMeout", "backend.hpp:227"): "what it accepts: the Settings menu's idle choices",
    ("MMEMory:CATalog", "system.cpp:80"): "what it accepts and returns: a folder, and the fields of the reply",
    ("MMEMory:DATA", "system.cpp:94"): "what it accepts and returns: a path, and the file as a definite block",
    ("MMEMory:UPLoad:DATA", "upload.cpp:5"): (
        "what it accepts: a name, an offset and 1 to 512 bytes",
        ['MMEMory:UPLoad:DATA "<name>",<offset>,<block> 1 to 512 bytes at <offset> of <name>.TMP'],
        "The block's bytes are taken in as they arrive, and the command writes them to the file"),
    ("MMEMory:UPLoad:END", "upload.cpp:6"): (
        "what it returns: the byte count and the checksum", ["MMEMory:UPLoad:END? closes and publishes it: <bytes>,<crc32>"], None),
    ("SYSTem:MODE", "common.cpp:226"): "what it does: choosing a different measurement reconnects USB (one whole sentence, as it stands)",
    ("SYSTem:PARallel", "common.cpp:237"): (
        "what on and off mean (every sentence names internal commands or is longer than a quotation may be: in our words)", [],
        "Parallel mode is off by default. While it is on, the profile in force stays, with `*IDN?` and the unprefixed commands, until "
        "it is turned off; once it is off, the profile follows the measurement again, and a different measurement ends the USB "
        "session, as `SYST:MODE` does"),
    ("DISPlay:DATA", "backend.hpp:175"): (
        "what it returns: the copy of the screen is refused when there is no display or its buffer is in use (the comment's words "
        "are internal: in ours)", [],
        "The firmware refuses to copy the screen when there is no display, or when the buffer that holds the copy is in use"),
    ("HCOPy:DATA", "backend.hpp:175"): (
        "the same command as DISPlay:DATA", [],
        "The firmware refuses to copy the screen when there is no display, or when the buffer that holds the copy is in use"),
    ("DECode:DATA", "engine.hpp:190"): (
        "what it returns: a definite block, measured first (the comment's words are internal: in ours)", [],
        "The decoded data is measured first, and then sent as a definite block"),
    ("WAVeform:POINts", "waveform.cpp:359"): "what it accepts: 0 for every point, or a count",
    ("WAVeform:POINts:MODE", "waveform.cpp:362"): "what it accepts: STRide or PEAK, and what each gives",
    ("WAVeform:KEY", "waveform.cpp:370"): "what it returns: the record's full key, and what it is matched with",
    ("WAVeform:MEASure", "waveform.cpp:379"): "what it accepts and returns: SCReen or RECord, and the readouts in order",
    ("WAVeform:EVENt", "waveform.cpp:420"): "what it returns: the comparator event, in points from the trigger point",
    ("WAVeform:DATA", "engine.hpp:138"): "what it returns: stride samples, or a min/max pair per bucket",
    ("WAVeform:FRAMe", "waveform.cpp:458"): "what it returns: the layout of the block (described in the manual's words, ESCAPE_NOTES)",
    ("WAVeform:ENVelope", "waveform.cpp:458"): "what it returns: the layout of the block (described in the manual's words, ESCAPE_NOTES)",
    ("WAVeform:VIEW", "waveform.cpp:458"): "what it returns: the layout of the block (described in the manual's words, ESCAPE_NOTES)",
}
# The errors that a row reports when its own code gives them (found by following the flow for its header: `follow` records each
# `error(code` that a path meets). Only the execution errors that tell the reader why the command could not do what it was
# asked: -241 "Hardware missing" (the instrument lacks the hardware) and -200 "Execution error" (the command's own code
# answers it when the instrument could not carry the command out). The syntax and parameter errors (-1xx, -22x) are not
# reported: any wrong argument draws them, and they would stand in every row. The message and its line come from errors.cpp.
REPORTED_ERRORS = (-200, -241)

# A row whose kind the reader settles but that the reader's words do not fit: said in our own words in place of "Query and set".
# The build stops if the code of the row replies on any path (`follow` finds a reply), so the note cannot outlive its fact.
KIND_NOTES = {
    "MMEMory:UPLoad:DATA": "It takes a block and gives no reply, whether or not it is written with a question mark",
}
# Two comments quoted under a table, not in a row, and why: neither says what a command accepts or returns, each says which
# model or which profile answers which commands.
OTHER_COMMENTS = {
    "generator.cpp:27": "which commands belong to which model's generator",
    "engine.cpp:267": "which commands answer in parallel mode",
}
# What a generator capability stands for (and its verb), in the words of generator.cpp:27 ("Level profiles and DAC codes are the ZT703S DAC's;
# a volt amplitude is the ZT706S module's"), and the two drivers in the words the manual uses.
FLAG_WORDS = {"Levels": ("level profiles", "belong"), "Amplitude": ("volt amplitude", "belongs")}
DRIVER_WORDS = {"DacCapabilities": "DAC", "ModuleCapabilities": "module"}

# ---- the order of the chain: what engine.cpp's dispatch says, re-read on every build -----------------------------------

# (function, profiles that answer it, words that must be on engine.cpp's dispatch)
CHAIN = [
    ("settingsCommand", "both", "settingsCommand(c)"),
    ("common", "both", "common(c)"), ("systemCommand", "both", "systemCommand(c)"), ("uploadCommand", "both", "uploadCommand(c)"),
    ("generatorCommand", "both", "generatorCommand(c)"), ("decodeCommand", "both", "decodeCommand(c)"),
    ("analysisDataCommand", "both", "analysisDataCommand(c)"), ("menuCommand", "route", "menuCommand(c)"),
    ("meterPrefixed", "meter-prefix", "meterPrefixed(c)"),
    ("scopeStateCommand", "scope", "scopeStateCommand(c)"), ("scopeCommand", "scope", "scopeCommand(c)"),
    ("meterSystemCommand", "meter-system", "meterSystemCommand(c)"),
    ("meterProfileCommand", "meter", "meterProfileCommand(c)"),
]
# A function that another function in the chain calls, and so answers where its caller does.
CALLED_BY = {"arbitraryCommand": "generatorCommand", "decodeSettingsCommand": "decodeCommand", "channelCommand": "scopeCommand",
             "waveformCommand": "scopeCommand", "meterHoldCommand": "meterSystemCommand"}
GROUP = {
    "settingsCommand": "system", "common": "system", "systemCommand": "system", "uploadCommand": "system", "menuCommand": "system",
    "generatorCommand": "meter-generator", "arbitraryCommand": "meter-generator",
    "meterSystemCommand": "meter-generator", "meterProfileCommand": "meter-generator", "meterHoldCommand": "meter-generator",
    "decodeCommand": "decoder", "decodeSettingsCommand": "decoder",
    "analysisDataCommand": "scope", "scopeStateCommand": "scope", "scopeCommand": "scope", "channelCommand": "scope",
    "waveformCommand": "scope",
}
PROFILE_WORDS = {
    "both": "either profile", "scope": "the oscilloscope profile, or either in parallel mode",
    "meter": "the multimeter profile (in parallel mode with the `DMM:` prefix)",
    "meter-system": "the multimeter profile, or either in parallel mode",
    "meter-prefix": "the multimeter profile, or either in parallel mode",
}
ROUTE_WORDS = {"Scope": "the oscilloscope profile", "Meter": "the multimeter profile", "Any": "either profile"}


def lines_of(path):
    return path.read_text(errors="replace").split("\n")


def short(pattern):
    """The short form of a pattern: the capitals (and everything up to the last one) of each node. `CHANnel#` is `CHAN#`."""
    nodes = []
    for node in pattern.lstrip(":").split(":"):
        suffix = "#" if node.endswith("#") else ""
        node = node.rstrip("#")
        last = max([i for i, c in enumerate(node) if not c.islower()] or [-1])
        nodes.append(node[:last + 1].upper() + suffix)
    return ":".join(nodes)


def code_part(line):
    """A line without its // comment (a // inside a string is rare in the files read; the quote test keeps it)."""
    in_string = False
    for index, char in enumerate(line):
        if char == '"' and (index == 0 or line[index - 1] != "\\"):
            in_string = not in_string
        if not in_string and line.startswith("//", index):
            return line[:index]
    return line


def comment_part(line):
    code = code_part(line)
    return line[len(code):].lstrip("/ ").strip() if len(code) < len(line) else ""


# ---- the source: the chain's branches ----------------------------------------------------------------------------------

HEADER_CALL = re.compile(r'(?:\bmatch\(|Header::matches\(\s*(?:c|command)\.header\s*,\s*)"([^"]+)"')
VARIABLE = re.compile(r'\b(\w+)\s*=\s*(?:match\(|Header::matches\(\s*(?:c|command)\.header\s*,\s*)"([^"]+)"\)?')
FUNCTION = re.compile(r"^(?:bool|void|int16_t|int)\s+Engine::(\w+)\(")
BACKEND = re.compile(r"\bbackend_\.(\w+)\(")


class Source:
    def __init__(self, firmware):
        self.firmware = Path(firmware)
        self.root = self.firmware / "src/scpi"
        self.cache = {}

    def lines(self, name):
        if name not in self.cache:
            self.cache[name] = lines_of(self.firmware / name)
        return self.cache[name]

    def functions(self, name):
        """(first line, last line, name) of each Engine:: function of a file, counted from 1."""
        lines = self.lines(name)
        starts = [(i + 1, m.group(1)) for i, line in enumerate(lines) if (m := FUNCTION.match(line))]
        return [(start, (starts[k + 1][0] - 1 if k + 1 < len(starts) else len(lines)), function) for k, (start, function) in enumerate(starts)]


def tests(branch):
    """Every `if (...)` of a branch, in order: (condition, the words after it, where it starts)."""
    found = []
    for match in re.finditer(r"\bif\s*\(", branch):
        depth, i = 1, match.end()
        while i < len(branch) and depth:
            depth += {"(": 1, ")": -1}.get(branch[i], 0)
            i += 1
        found.append((branch[match.end():i - 1], branch[i:], match.start()))
    return found


def first_test(branch):
    """The first test of a branch that names the query flag, or None: it decides whether the command is a query, a set or both."""
    return next((t for t in tests(branch) if re.search(r"\.query\b", t[0])), None)


def then_part(text):
    """What a test controls: a block or one statement; and the words after it."""
    text = text.lstrip()
    if text.startswith("{"):
        end = balanced(text, 1, "{", "}")
        return text[:end], text[end:]
    depth, quote = 0, False
    for i, char in enumerate(text):
        if char == '"':
            quote = not quote
        elif not quote:
            depth += {"(": 1, ")": -1}.get(char, 0)
            if char == ";" and depth == 0:
                return text[:i + 1], text[i + 1:]
    return text, ""


def classify(condition, after, at=0):
    """query/set from the first test on the query flag: 'query', 'set', 'both' or None (not read)."""
    if re.search(r"\bmatch\(|Header::", condition):
        return None
    lead = condition.split("||")[0].strip()
    refuses = re.match(r"\s*(\{\s*)?error\(", after) is not None
    if re.fullmatch(r"!\s*\w+\.query", lead) and refuses:
        return "query"
    if re.fullmatch(r"\w+\.query", lead):
        if refuses:
            return "set"
        _, remainder = then_part(after)
        return "query" if re.match(r"\s*else\s*(\{\s*)?error\(", remainder) else "both"
    return None


def quote(text):
    """At most about 25 words of a quotation, cut at a sentence or a clause, with an ellipsis where it is cut. The words are the
    source's. What is done to them, and all that is done: the markup of a wiki link or of bold type is dropped (`[[Recovery]]`
    is `Recovery`, a link keeps its text), and a double quotation mark inside the quotation becomes a single one, because
    a quotation mark inside a quotation mark is not readable. Nothing else is changed: a C escape is never removed or turned
    into a space (a comment line that has one is not given to this function: see `sayings` and ESCAPE_NOTES). Where a quotation
    is cut, its line breaks and runs of spaces become single spaces."""
    text = re.sub(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("\\|", "|").strip()
    pieces = text.split("`")   # a code span (a reply or a name) is left whole
    for index in range(0, len(pieces), 2):
        pieces[index] = pieces[index].replace('"', "'")
    text = "`".join(pieces)
    words = text.split()
    if len(words) <= QUOTE_WORDS:
        return text
    head = " ".join(words[:QUOTE_WORDS])
    for stop in (". ", "; ", ", "):
        cut = head.rfind(stop)
        if cut > len(head) // 2:
            return head[:cut + (1 if stop == ". " else 0)].rstrip(";,") + ("" if stop == ". " else " …")
    return head + " …"


def comment_lines(lines, number, deep=False):
    """The comment that begins at `number`: with `deep`, only the first line and the lines indented under it (`//` and eight
    spaces or more), as a list of commands in a header comment lays them out."""
    words = [lines[number - 1].strip().lstrip("/ ").strip()] if lines[number - 1].strip().startswith("//") else [comment_part(lines[number - 1])]
    number += 1
    while number <= len(lines) and lines[number - 1].strip().startswith("//") and (
            re.match(r"\s*//\s{8,}\S", lines[number - 1]) or (words[-1] and words[-1][-1] not in ".?);:" and len(words) < 5)):
        words.append(lines[number - 1].strip().lstrip("/ ").strip())
        number += 1
    return " ".join(w for w in words if w)


def comment_block(lines, number):
    """The consecutive `//` lines that begin at `number`, joined; the line of the first."""
    words = []
    while number <= len(lines) and lines[number - 1].strip().startswith("//"):
        words.append(lines[number - 1].strip().lstrip("/ ").strip())
        number += 1
    return " ".join(words)


def comment_pieces(lines, number):
    """The lines of the comment that `branch_comment` read at `number`, one by one: [(text, line number)]. A comment at the
    end of a code line first, then the `//` lines under it; or the `//` lines themselves."""
    pieces = []
    if lines[number - 1].strip().startswith("//"):
        here = number
    else:
        found = comment_part(lines[number - 1])
        if found:
            pieces.append((found, number))
        here = number + 1
    while here <= len(lines) and lines[here - 1].strip().startswith("//"):
        pieces.append((lines[here - 1].strip().lstrip("/ ").strip(), here))
        here += 1
    return pieces


def branch_comment(source, name, start, end):
    """The firmware's own words on a branch, and where they stand ("common.cpp:59"): a comment at the end of its first line, or
    in the lines just under it. A block of `//` lines is read whole."""
    lines = source.lines(name)
    here = Path(name).name
    found = comment_part(lines[start - 1])
    if found:
        return " ".join([found, comment_block(lines, start + 1)]).strip(), f"{here}:{start}"
    for number in range(start + 1, min(end, start + 3) + 1):
        if lines[number - 1].strip().startswith("//"):
            return comment_block(lines, number), f"{here}:{number}"
    return None, None


def named_comments(source, name, header, most=2):
    """Comments of the SCPI sources or their headers that begin by naming this header, in the long or the short form
    (`// DISP:DATA?: the screen ...`): [(text, "file:line")], at most `most`."""
    forms = "|".join(re.escape(h) for h in (header, short(header) + "?", short(header)))
    found = []
    for place in [name] + [f"include/openosc/scpi/{p.name}" for p in sorted((source.firmware / "include/openosc/scpi").glob("*.hpp"))]:
        placed = source.lines(place)
        for number, line in enumerate(placed, 1):
            stripped = line.strip()
            text = stripped.lstrip("/ ").strip() if stripped.startswith("//") else comment_part(line)
            if text and re.match(r"(?:" + forms + r")(?![A-Za-z:])", text):
                found.append((comment_lines(placed, number, True), f"{Path(place).name}:{number}"))
                if len(found) == most:
                    return found
    return found


def block_end(lines, number, last):
    """The last line of the block that a line opens with a `{` at its end (an `if (match(...)) {`), or `last` when it opens none.
    A line that closes this block and opens the next (`} else if (...) {`) ends the block one line before it."""
    if not code_part(lines[number - 1]).rstrip().endswith("{"):
        return last
    depth = 1
    for at in range(number + 1, last + 1):
        text = re.sub(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'', "", code_part(lines[at - 1]))
        depth += text.count("{") - text.count("}")
        if depth <= 0:
            return at - 1 if text.lstrip().startswith("}") and "{" in text else at
    return last


def chain_rows(source):
    """Every header the chain's functions test, with its branch read."""
    rows, seen = [], set()
    for path in sorted(source.root.glob("*.cpp")):
        name = f"src/scpi/{path.name}"
        if path.name == "engine.cpp":
            continue  # its tests are the dispatch's own, and the arguments a query may take
        lines = source.lines(name)
        for first, last, function in source.functions(name):
            body = lines[first - 1:last]
            # 1. variables: const bool a = match("..."), b = match("...") and one body for them all
            variables = {}
            continued = False
            for offset, line in enumerate(body):
                own_level = re.match(r"    \S", line) is not None   # a boolean inside a branch belongs to that branch
                if own_level or continued:
                    for var, pattern in VARIABLE.findall(code_part(line)):
                        variables[var] = (pattern, first + offset)
                    if VARIABLE.search(code_part(line)) or continued:
                        continued = code_part(line).rstrip().endswith(",")
            if variables:
                rows += variable_rows(source, name, function, first, last, variables, seen)
            # 2. a branch for each line that tests a header in an `if`
            starters = [first + offset for offset, line in enumerate(body)
                        if HEADER_CALL.search(code_part(line)) and re.search(r"\bif\b|\|\|", code_part(line)) and not VARIABLE.search(code_part(line))]
            for index, line_no in enumerate(starters):
                heads = HEADER_CALL.findall(code_part(lines[line_no - 1]))
                end = last
                for later in starters[index + 1:]:
                    if set(HEADER_CALL.findall(code_part(lines[later - 1]))) - set(heads):
                        end = later - 1
                        break
                end = min(end, block_end(lines, line_no, last))
                branch = "\n".join([re.sub(r"^.*?\)\s*\{", "", code_part(lines[line_no - 1]), count=1)] +
                                   [code_part(line) for line in lines[line_no:end]])
                test = first_test(branch)
                kind = classify(test[0], test[1]) if test else None
                inner = re.search(r"\bmatch\(", branch)
                if kind and len(heads) > 1 and inner and inner.start() < test[2]:
                    kind = None  # several headers share the branch and tell themselves apart before the test is made
                calls = list(dict.fromkeys(BACKEND.findall(branch)))
                local = branch_comment(source, name, line_no, end)
                guard = all(re.search(r"!\s*(?:Header::matches\([^)]*\"" + re.escape(h) + r"\"|match\(\"" + re.escape(h) + r"\")", code_part(lines[line_no - 1]))
                            for h in heads)
                for header in heads:
                    if (name, header) in seen:
                        earlier = next((r for r in rows if r["file"] == name and r["header"] == header), None)
                        if earlier and earlier.get("guard") and not guard:
                            rows.remove(earlier)
                        else:
                            continue
                    seen.add((name, header))
                    if guard:
                        calls = []
                    comment, comment_line = local if local[0] else (None, None)
                    named = [] if local[0] else named_comments(source, name, header)
                    rows.append(dict(guard=guard, span=(line_no, end), header=header, file=name, line=line_no, function=function, kind=kind,
                                     calls=calls, comment=comment, comment_line=comment_line, named=named, table=None, aliases=[h for h in heads if h != header]))
    return rows


# ---- reading a function by following its code ----------------------------------------------------------------------------
#
# A header that shares a branch with others, or that a function tells apart before it reaches the test of the query flag, is
# read by following the function's own flow for that header: the tests that name the header (`match("X")`, a boolean set from it)
# are decided for it, the query flag is tried both ways, and a test that the tool cannot decide (an argument, a backend's answer)
# is followed both ways. A header can be a query if some path with the flag set ends in a reply or the end of the branch, and
# a set if some path with the flag clear does. A path that meets `error(` is refused; `return false` is not the header's.

def _end_of_string(text, i):
    quote = text[i]
    i += 1
    while i < len(text) and text[i] != quote:
        i += 2 if text[i] == "\\" else 1
    return i + 1


def _match_close(text, i):
    """The index just past the bracket that opens at `i` (strings skipped)."""
    closers = {"(": ")", "{": "}", "[": "]"}
    stack = [closers[text[i]]]
    i += 1
    while i < len(text) and stack:
        ch = text[i]
        if ch in "\"'":
            i = _end_of_string(text, i)
            continue
        if ch in closers:
            stack.append(closers[ch])
        elif ch == stack[-1]:
            stack.pop()
        i += 1
    return i


def _end_of_statement(text, i):
    """The index just past the `;` that ends the statement that starts at `i`."""
    while i < len(text):
        ch = text[i]
        if ch in "\"'":
            i = _end_of_string(text, i)
        elif ch in "({[":
            i = _match_close(text, i)
        elif ch == ";":
            return i + 1
        else:
            i += 1
    return i


def _parse_one(text, i):
    """(statement, index after it): ("if", condition, then, else, position), ("block", [..]) or ("simple", text, position)."""
    while i < len(text) and text[i].isspace():
        i += 1
    at = i
    keyword = re.match(r"(if|for|while)\s*\(", text[i:])
    if keyword and keyword.group(1) == "if":
        open_at = i + keyword.end() - 1
        close = _match_close(text, open_at)
        then, j = _parse_one(text, close)
        k = j
        while k < len(text) and text[k].isspace():
            k += 1
        other = None
        if re.match(r"else\b", text[k:]):
            other, j = _parse_one(text, k + 4)
        return ("if", text[open_at + 1:close - 1], then, other, at), j
    if keyword:   # a loop: its body may run or not, which the tool cannot tell
        close = _match_close(text, i + keyword.end() - 1)
        body, j = _parse_one(text, close)
        return ("if", "?", body, None, at), j
    if text[i:i + 1] == "{":
        close = _match_close(text, i)
        inner, j = [], i + 1
        while j < close - 1:
            statement, j = _parse_one(text, j)
            inner.append(statement)
            while j < close - 1 and text[j].isspace():
                j += 1
        return ("block", inner), close
    end = _end_of_statement(text, i)
    return ("simple", text[i:end].strip(), at), end


def parse_body(text):
    statements, i = [], 0
    while i < len(text):
        while i < len(text) and text[i].isspace():
            i += 1
        if i >= len(text):
            break
        statement, i = _parse_one(text, i)
        statements.append(statement)
    return statements


def _split_top(text, operator):
    parts, depth, last, i = [], 0, 0, 0
    while i < len(text):
        ch = text[i]
        if ch in "\"'":
            i = _end_of_string(text, i)
            continue
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif depth == 0 and text.startswith(operator, i):
            parts.append(text[last:i])
            last = i + len(operator)
            i += len(operator)
            continue
        i += 1
    parts.append(text[last:])
    return parts


def evaluate(condition, env, header, query):
    """A condition of a branch for one header and one value of the query flag: True, False, or None when it depends on something
    else (an argument, a backend's answer)."""
    text = condition.strip()
    parts = _split_top(text, "||")
    if len(parts) > 1:
        values = [evaluate(part, env, header, query) for part in parts]
        return True if any(v is True for v in values) else None if any(v is None for v in values) else False
    parts = _split_top(text, "&&")
    if len(parts) > 1:
        values = [evaluate(part, env, header, query) for part in parts]
        return False if any(v is False for v in values) else None if any(v is None for v in values) else True
    if text.startswith("!") and not text.startswith("!="):
        inner = evaluate(text[1:], env, header, query)
        return None if inner is None else not inner
    if text.startswith("(") and _match_close(text, 0) == len(text):
        return evaluate(text[1:-1], env, header, query)
    found = re.fullmatch(r'(?:match\(\s*|Header::matches\(\s*\w+\.header\s*,\s*)"([^"]+)"\s*\)', text)
    if found:
        return found.group(1) == header
    if re.fullmatch(r"(?:match|Header::matches\(\s*\w+\.header\s*,)\(?\s*[A-Za-z_][\w.\->]*\s*\)", text):
        return False    # a header looked up in a table (`match(f.header)`): the rows of the tables are read apart
    if re.fullmatch(r"\w+\.query", text):
        return query
    if text in ("0", "1"):
        return text == "1"
    if re.fullmatch(r"\w+", text) and text in env:
        return env[text]
    delegate = re.fullmatch(r"(\w+)\(\s*\w+\s*\)", text)
    if delegate and delegate.group(1) in COMMAND_FUNCTIONS:
        return delegate.group(1) == env["__function__"]    # another command function takes the headers that it holds
    return None


def _assign(statement, env, header, query):
    """What a statement that is not a branch does to the facts known so far: a boolean set from the header, or a value that is an
    error code when the query flag has one value (`int problem = c.query ? -108 : ...`)."""
    matched = VARIABLE.findall(statement)
    for var, pattern in matched:
        env[var] = pattern == header
    if matched:
        return
    found = re.match(r"(?:const\s+)?(?:[\w:]+[\s*&]+)?(\w+)\s*=\s*(.+);$", statement, re.S)
    if not found:
        return
    name, value = found.group(1), found.group(2)
    if re.search(r"\bquery\b", value) and "?" in value:
        env["__q__"].add(name)   # a value that comes from the query flag: a test of it is a test of the flag
    while True:
        parts = _split_top(value, "?")
        if len(parts) < 2:
            break
        condition, rest = parts[0], "?".join(parts[1:])
        colon = _split_top(rest, ":")
        if len(colon) < 2:
            break
        decided = evaluate(condition, env, header, query)
        if decided is None:
            env[name] = None
            return
        value = colon[0] if decided else ":".join(colon[1:])
    number = re.fullmatch(r"\s*(-?\d+)\s*", value)
    env[name] = (int(number.group(1)) != 0) if number else None


def _run(statements, env, header, query, line_of):
    """(outcomes, falls): the ways the statements can end for this header and query flag, each with the lines that lead there
    ({"handled": [line, ...], "refused": [...]}), and whether the flow can go on past them."""
    outcomes, witness = {}, []
    for statement in statements:
        kind = statement[0]
        if kind == "block":
            sub, falls = _run(statement[1], _copy(env), header, query, line_of)
            for key, lines in sub.items():
                _keep(outcomes, key, witness + lines)
            if not falls:
                return outcomes, False
        elif kind == "if":
            _, condition, then, other, at = statement
            decided = evaluate(condition, env, header, query)
            mentions = re.search(r"\bquery\b|\bblock\b", condition) or any(re.search(r"\b" + re.escape(v) + r"\b", condition) for v in env["__q__"])
            paths = []
            if decided is not False:
                paths.append(_run([then], _copy(env), header, query, line_of))
            if decided is not True:
                paths.append(_run([other], _copy(env), header, query, line_of) if other else ({}, True))
            lead = witness + ([line_of(at)] if mentions and decided is not None else [])
            falls = False
            for sub, goes in paths:
                for key, lines in sub.items():
                    _keep(outcomes, key, lead + lines)
                falls = falls or goes
            if not falls:
                return outcomes, False
        else:
            text = statement[1]
            if re.match(r"error\(", text):
                _keep(outcomes, "refused", witness + [line_of(statement[2])])
                given = re.match(r"error\(\s*(-\d+)", text)
                if given:
                    _keep(outcomes, "error" + given.group(1), witness + [line_of(statement[2])])
                return outcomes, False
            if re.match(r"return\s+false\b", text):
                _keep(outcomes, "declined", witness + [line_of(statement[2])])
                return outcomes, False
            if re.match(r"return\s+\w+\(", text):
                _keep(outcomes, "delegated", witness + [line_of(statement[2])])
                return outcomes, False
            if re.match(r"(continue|break)\b", text):
                return outcomes, False
            if re.match(r"return\b", text) or re.match(r"(reply|number)\(", text):
                _keep(outcomes, "handled", witness + [line_of(statement[2])])
                if not re.match(r"return\b", text):
                    _keep(outcomes, "answered", witness + [line_of(statement[2])])
                return outcomes, False
            _assign(text, env, header, query)
    return outcomes, True


COMMAND_FUNCTIONS = {name for name, _, _ in CHAIN} | set(CALLED_BY) | {"common"}


def _keep(outcomes, key, lines):
    """Remember one way a path can end, with the lines that lead there: the one that was decided by the most tests of the query flag."""
    if key not in outcomes or len(lines) > len(outcomes[key]):
        outcomes[key] = lines


def _copy(env):
    return {**env, "__q__": set(env["__q__"])}


_PARSED = {}


def follow(source, name, function, header):
    """What the code of `function` does with `header`: ("both" | "query" | "set" | None, evidence) where the evidence is the lines
    (counted in the file) that decide it: for each side, the way it ends and the lines that lead there."""
    key = (str(source.firmware), name, function)
    if key not in _PARSED:
        lines = source.lines(name)
        first, last = next((a, b) for a, b, f in source.functions(name) if f == function)
        body = [code_part(line) for line in lines[first:last]]    # the lines after the signature
        text = "\n".join(body)
        starts, at = [], 0
        for line in body:
            starts.append(at)
            at += len(line) + 1
        _PARSED[key] = (first, starts, parse_body(text))
    first, starts, statements = _PARSED[key]

    def line_of(position):
        number = 0
        while number + 1 < len(starts) and starts[number + 1] <= position:
            number += 1
        return first + 1 + number
    result = {}
    for query in (True, False):
        outcomes, falls = _run(statements, {"__q__": set(), "__function__": function}, header, query, line_of)
        ends = dict(outcomes)
        if falls:
            ends.setdefault("handled", [])
        result[query] = ends
    can_query, can_set = "handled" in result[True], "handled" in result[False]
    kind = "both" if can_query and can_set else "query" if can_query else "set" if can_set else None
    return kind, result


def indent(line):
    return len(line) - len(line.lstrip())


def variable_rows(source, name, function, first, last, variables, seen):
    """A function that sets booleans from the header and then handles them together. A variable's side is read, in this order:
    from a test `v && !c.query` that refuses the set (a query only); from the function's own `if (c.query) {` block, which
    names the variable on its query side (the code after it is the set side); or from the one block `if (v) {` that
    holds the variable's code, read like any branch. A variable the tool cannot place by one of these says "not described"."""
    lines = source.lines(name)
    code = [code_part(line) for line in lines[first - 1:last]]
    body = "\n".join(code)
    query_block, rest = "", body
    starts, at = [], 0
    for line in code:
        starts.append(at)
        at += len(line) + 1
    for offset, line in enumerate(code):
        if re.match(r"    if \(\s*\w+\.query\s*\)\s*\{", line):
            begin = starts[offset] + line.index("{") + 1
            end = balanced(body, begin, "{", "}")
            query_block, rest = body[begin:end], body[end:]
            break
    top_refusal = None     # the function's first own-level test of the query flag refuses one side: every command of it is one-sided
    for line in code:
        own = re.match(r"    if \((.*)\)\s*\{?\s*error\(", line) or re.match(r"    if \((.*)\)", line)
        if own and re.search(r"\.query\b", own.group(1)):
            if re.match(r"    if \(\s*!\s*\w+\.query\s*\)\s*\{?\s*error\(", line):
                top_refusal = "query"
            elif re.match(r"    if \(\s*\w+\.query\s*\)\s*\{?\s*error\(", line):
                top_refusal = "set"
            break
    refused = set()
    for group in re.findall(r"\(([\w\s|]+)\)\s*&&\s*!\s*\w+\.query", body) + re.findall(r"\b(\w+)\s*&&\s*!\s*\w+\.query", body):
        refused |= {v.strip() for v in group.split("||")}
    rows = []
    for var, (header, line_no) in variables.items():
        used = r"\b" + re.escape(var) + r"\b"
        own_span = None
        if var in refused:
            kind = "query"
        elif query_block and re.search(used, query_block):
            kind = "both" if re.search(used, rest) else "query"
        else:
            own = []   # the tests that name the variable (not a guard that returns when none is set), with where each stands
            for offset, line in enumerate(code):
                for condition, _, _ in tests(line):
                    if re.search(used, condition) and not condition.strip().startswith("!"):
                        own.append((indent(line), offset, condition.strip()))
            kind = None
            if own:
                outer = [t for t in own if t[0] == min(t[0] for t in own)]
                if len(outer) == 1 and re.fullmatch(r"\w+(\s*\|\|\s*\w+)*", outer[0][2]):
                    base, start = outer[0][0], outer[0][1]
                    block = []
                    for text in code[start + 1:]:
                        if text.strip() and indent(text) <= base:
                            break
                        block.append(text)
                    own_span = (first + start, first + start + len(block))
                    test = first_test("\n".join(block))
                    kind = classify(test[0], test[1]) if test else None
        if kind is None and top_refusal:
            kind = top_refusal
        if (name, header) in seen:
            continue
        seen.add((name, header))
        calls = list(dict.fromkeys(BACKEND.findall("\n".join(code[own_span[0] - first:own_span[1] - first + 1])))) if own_span else []
        comment, comment_line = None, None
        rows.append(dict(header=header, file=name, line=line_no, function=function, kind=kind, calls=calls, comment=comment,
                         comment_line=comment_line, named=named_comments(source, name, header), table=None, aliases=[], variable=var, span=own_span))
    return rows


def balanced(text, start, opener, closer):
    """The index just past the bracket that closes the one opened just before `start`."""
    depth, i = 1, start
    while i < len(text) and depth:
        depth += {opener: 1, closer: -1}.get(text[i], 0)
        i += 1
    return i


# ---- the tables ---------------------------------------------------------------------------------------------------------

def enclosing(lines, number):
    """The name of the struct or class whose body holds line `number`: the nearest `struct X` or `class X` above it that is
    indented less (None at the top level of a file). A constant named `Protocols::MinimumBaud` is the one inside `Protocols`."""
    indent = len(lines[number - 1]) - len(lines[number - 1].lstrip())
    for n in range(number - 2, -1, -1):
        match = re.match(r"(\s*)(?:struct|class) (\w+)", lines[n])
        if match and len(match.group(1)) < indent:
            return match.group(2)
    return None


def constant(source, symbol, depth=0):
    """An integer named in a table row: a number, or a constant looked up first in decode_settings.cpp and then in the
    firmware's headers (through one or two aliases, with a leading minus; `Protocols::MinimumBaud` is the one inside `Protocols`);
    the symbol itself when it is not found."""
    text = symbol.strip()
    sign = -1 if text.startswith("-") else 1
    scope = text.lstrip("-+").split("::")
    name = scope[-1]
    qualifier = scope[-2] if len(scope) > 1 else None
    if re.fullmatch(r"\d+", name):
        return sign * int(name)
    places = [source.firmware / "src/scpi/decode_settings.cpp"] + sorted((source.firmware / "include").rglob("*.hpp"))
    for path in places:
        lines = lines_of(path)
        for number, line in enumerate(lines, 1):
            match = re.search(r"\b" + re.escape(name) + r"\s*=\s*([-\w:']+)\s*[;,]", code_part(line))
            if match and depth < 4 and (qualifier is None or enclosing(lines, number) == qualifier):
                value = constant(source, match.group(1).replace("'", ""), depth + 1)
                if isinstance(value, int):
                    return sign * value
    return symbol


def units(source):
    """The field units that decode_settings.cpp's own comment gives for its kinds: {"Millivolts": "V over SCPI", ...}."""
    lines = source.lines("src/scpi/decode_settings.cpp")
    start = next((n for n, line in enumerate(lines) if "enum class Kind" in line), None)
    block = comment_lines(lines, start - 1) if start and lines[start - 1].lstrip().startswith("//") else ""
    for n in range(start - 1, 0, -1):
        if not lines[n - 1].lstrip().startswith("//"):
            block = comment_block(lines, n + 1)
            break
    return {kind: note for kind, note in re.findall(r"(\w+) \(([^)]*)\)", block)}


def short_numbered(header):
    """The short form of a header of Nodes[], whose trailing digits are a numeric suffix: decode_settings.cpp's token() matches
    the pattern's stem with `#` and compares the number, so `CHANnel1` is written `CHAN1` as well as `CHANNEL1`."""
    nodes = header.split(":")
    stem = nodes[-1].rstrip("0123456789")
    digits = nodes[-1][len(stem):]
    return short(":".join(nodes[:-1] + [stem])) + digits if digits and stem else short(header)


def read_kind(source, name, function, anchor, own_level=False):
    """The class (query, set or both) of the commands that a table serves, read from the code that serves them: the first test
    on the query flag at or after the line of `function` that matches `anchor`, within that line's block (a `for` or an `if`
    that opens one) or, for an own-level test (`own_level`), within the rest of the function. None when the anchor is not found,
    which makes the rows say "not described". The tool names the function and the anchor; the class is the code's."""
    lines = source.lines(name)
    for first, last, found in source.functions(name):
        if found != function:
            continue
        for number in range(first, last + 1):
            line = code_part(lines[number - 1])
            if re.search(anchor, line) and (not own_level or re.match(r"    \S", line)):
                end = block_end(lines, number, last) if line.rstrip().endswith("{") and not own_level else last
                text = "\n".join(code_part(l) for l in lines[number - 1:end])
                test = first_test(text)
                return (classify(test[0], test[1]) if test else None), number
    return None, None


def node_rows(source):
    """The decoder's Nodes[]: header, kind, choices and limits of each setting."""
    name = "src/scpi/decode_settings.cpp"
    lines = source.lines(name)
    choices = {}
    for number, line in enumerate(lines, 1):
        match = re.match(r"\s*constexpr const char \*(\w+)\[\]\s*=\s*\{(.*)\};", code_part(line))
        if match:
            choices[match.group(1)] = re.findall(r'"([^"]+)"', match.group(2))
    start = next(n for n, line in enumerate(lines, 1) if re.match(r"constexpr Node Nodes\[\]", line))
    setting_class, _ = read_kind(source, name, "decodeSettingsCommand", r"^\s{4}if \(c\.query\) \{", own_level=True)
    rows = []
    for number in range(start, len(lines) + 1):
        line = lines[number - 1]
        if line.startswith("};"):
            break
        match = re.match(r'\s*\{"([^"]+)",\s*Kind::(\w+),\s*(\w+|nullptr),\s*([^,]+),\s*([^,]+),', line)
        if not match:
            continue
        header, kind, tokens, low, high = match.groups()
        info = dict(kind=kind, choices=choices.get(tokens, []) if tokens != "nullptr" else [],
                    low=constant(source, low.strip()) if kind != "Choice" else None,
                    high=constant(source, high.strip()) if kind != "Choice" else None, unit=units(source).get(kind))
        rows.append(dict(header=header, short_form=short_numbered(header), file=name, line=number, function="decodeSettingsCommand",
                         kind=setting_class, calls=[], comment=None, comment_line=None, named=[], table=info, aliases=[]))
    return rows


def menu_rows(source):
    """Rows[] and Actions[] of menu.cpp: one command (with its forms) for each menu."""
    name = "src/scpi/menu.cpp"
    rows_kind, _ = read_kind(source, name, "menuRows", r"^\s{4}if \(c\.query\) \{", own_level=True)
    action_kind, _ = read_kind(source, name, "menuCommand", r"^\s{4}if \(c\.query\) \{ error\(", own_level=True)
    rows, table = [], None
    for number, line in enumerate(source.lines(name), 1):
        if re.match(r"constexpr Route (Rows|Actions)\[\]", line):
            table = "Rows" if "Rows" in line else "Actions"
            continue
        if table and line.startswith("};"):
            table = None
        match = re.match(r'\s*\{"([^"]+)",\s*Menu::(\w+),\s*Profile::(\w+)\}', line)
        if table and match:
            header, menu, profile = match.groups()
            rows.append(dict(header=header, file=name, line=number, function="menuCommand", kind=rows_kind if table == "Rows" else action_kind,
                             calls=[], comment=None, comment_line=None, named=[], aliases=[],
                             table=dict(menu=menu, profile=profile, action=table == "Actions")))
    return rows


def hold_rows(source):
    """meterHoldCommand's fields[]: six settings read and written alike."""
    name = "src/scpi/meter.cpp"
    kind, _ = read_kind(source, name, "meterHoldCommand", r"for \(const auto &f : fields\) \{")
    rows = []
    for number, line in enumerate(source.lines(name), 1):
        for header, member in re.findall(r'\{"(SYSTem:DMM:HOLD:[A-Za-z]+)",\s*&dmm::HoldSettings::(\w+)\}', line):
            rows.append(dict(header=header, file=name, line=number, function="meterHoldCommand", kind=kind, calls=[], comment=None,
                             comment_line=None, named=[], table=dict(member=member), aliases=[]))
    return rows


def function_rows(source):
    """meter.cpp's functions[]: the CONFigure command of each multimeter function (a set only: the branch that serves them
    refuses a query or an argument)."""
    name = "src/scpi/meter.cpp"
    lines = source.lines(name)
    kind, _ = read_kind(source, name, "meterProfileCommand", r"for \(const auto &f : functions\) if \(match\(f\.command\)\)")
    rows = []
    for number, line in enumerate(lines, 1):
        for function, label, command in re.findall(r'\{dmm::Function::(\w+),\s*"([^"]+)",\s*"([^"]+)"\}', line):
            rows.append(dict(header=command, file=name, line=number, function="meterProfileCommand", kind=kind, calls=["selectFunction"],
                             comment=None, comment_line=None, named=[], table=dict(function=function, label=label), aliases=[]))
    return rows


def block_replies(source, rows):
    """Where a command's reply is a block: `reply("#%u%s", ...)` in its branch, or in a function of the same file that its
    branch calls (the usual `#`, the digits of the length, the length, then the bytes). The line, or None."""
    for row in rows:
        row["block"] = None
        if row["table"] or not row.get("span"):
            continue
        lines = source.lines(row["file"])
        span = range(row["span"][0], row["span"][1] + 1)
        hit = next((n for n in span if re.search(r'reply\("#', code_part(lines[n - 1]))), None)
        if hit is None:
            called = set(re.findall(r"\b(\w+)\(", "\n".join(code_part(lines[n - 1]) for n in span)))
            for first, last, function in source.functions(row["file"]):
                if function in called and function != row["function"]:
                    hit = next((n for n in range(first, last + 1) if re.search(r'reply\("#', code_part(lines[n - 1]))), None)
                    if hit:
                        break
        row["block"] = (Path(row["file"]).name, hit) if hit else None


def dispatch_check(source):
    """The chain of Engine::dispatch is what this tool's CHAIN and CALLED_BY say, in this order; or the build stops."""
    lines = source.lines("src/scpi/engine.cpp")
    start = next(n for n, line in enumerate(lines) if line.startswith("void Engine::dispatch"))
    end = next(n for n in range(start + 1, len(lines)) if lines[n].startswith("}"))
    text = "\n".join(lines[start:end])
    problems = [f"engine.cpp's dispatch no longer calls {words}" for _, _, words in CHAIN if words not in text]
    first = re.search(r"if \((common\(c\)(?:\s*\|\|\s*\w+\(c\))*)\)\s*return;", text)
    names = re.findall(r"(\w+)\(c\)", first.group(1)) if first else []
    if names != ["common", "systemCommand", "uploadCommand", "generatorCommand", "decodeCommand", "analysisDataCommand", "menuCommand"]:
        problems.append(f"the first chain of dispatch is {names}")
    if problems:
        raise SystemExit("scpi: the order in which the firmware asks its command functions has changed since this tool was written; "
                         "read engine.cpp's dispatch again, and update CHAIN (tools/scpi.py): " + "; ".join(problems))
    return text


# ---- the boards --------------------------------------------------------------------------------------------------------

def board_flags(source):
    """What each board's header says of its generator, and the generator capabilities of each driver, read from the source."""
    names = [m.group(1) for line in source.lines("include/openosc/board/capabilities.hpp")
             if (m := re.match(r"\s*(?:GeneratorDriver|bool|DmmCounts)\s+(\w+);", line))]
    drivers = {}
    for path in ("include/openosc/generator/capabilities.hpp", "include/openosc/generator/waveform.hpp"):
        text = "\n".join(source.lines(path))
        for found in re.finditer(r"struct (\w+Capabilities) \{\s*static constexpr bool Levels = (\w+), Amplitude = (\w+);", text):
            struct, levels, amplitude = found.groups()
            line = text.count("\n", 0, found.start(2)) + 1   # the line of `Levels = ...`, where both flags are given
            drivers[struct] = {"Levels": levels == "true", "Amplitude": amplitude == "true", "where": (Path(path).name, line)}
    boards = {}
    for board in BOARDS:
        text = "\n".join(source.lines(f"include/openosc/board/{board}.hpp"))
        match = re.search(r"Features\{([^}]*)\}", text)
        values = [v.strip() for v in match.group(1).split(",")]
        features = dict(zip(names, values))
        struct = "ModuleCapabilities" if "SerialModule" in features["generator"] else "DacCapabilities"
        boards[board] = dict(features=features, caps=drivers[struct], driver=struct)
    return boards


def gates(source, rows, boards):
    """Where a command's branch refuses unless a capability is present (`... && !Caps::Levels`), the boards that answer it."""
    for row in rows:
        row["boards"] = list(BOARDS)
        row["gate"] = None
    for first, last, function in source.functions("src/scpi/generator.cpp"):
        lines = source.lines("src/scpi/generator.cpp")
        for number in range(first, last + 1):
            line = code_part(lines[number - 1])
            if "!Caps::" not in line:
                continue
            for group, flag in re.findall(r"\(?([\w\s|]+?)\)?\s*&&\s*!Caps::(\w+)", line):
                for var in (v.strip() for v in group.split("||")):
                    for row in rows:
                        if row.get("variable") == var and row["function"] == function:
                            row["boards"] = [b for b in row["boards"] if boards[b]["caps"].get(flag)]
                            code_found = re.search(r"error\((-?\d+)", line)
                            above = lines[number - 2].strip()
                            row["gate"] = ("src/scpi/generator.cpp", number, flag, code_found.group(1) if code_found else None,
                                           above.lstrip("/ ").strip() if above.startswith("//") else None)


# ---- the project's own pages -------------------------------------------------------------------------------------------

DOCS = ["docs/SCPI_DESKTOP.md", "docs/SCOPE_TRIGGERS.md", "docs/AWG.md", "wiki:SCPI-Reference.md"]
DESCRIPTION_HEADS = {"", "result", "purpose", "description", "meaning", "what it does", "notes"}


def doc_forms(cell):
    """The command forms in a cell of backticks: (short form, query?, set?, the span, alias?) with relative `:COUP` resolved
    against the absolute form before it in the same cell. An alias is a form in brackets after another: the same command. A bare
    word after "or" or "|" is another value of the command's argument, not a command."""
    forms, base, ended = [], None, 0
    for found in re.finditer(r"`([^`]+)`", cell):
        span = found.group(1)
        between = cell[ended:found.start()].strip()
        ended = found.end()
        bare = ":" not in span and not span.startswith(("*", ":"))
        if bare and re.search(r"(?:\bor|\|)$", between):
            continue   # `WAV:MEAS? SCR` or `REC`: a word after "or" is another value of the argument, not another command
        alias = cell[:found.start()].rstrip().endswith("(")   # `DISP:DATA?` (`HCOP:DATA?`): the same command under another name
        token = re.split(r"\s", span.strip())[0].replace("\\|", "|")
        query = token.endswith("?") or "[?]" in token
        both = "[?]" in token
        token = token.replace("[?]", "").rstrip("?")
        token = re.sub(r"<[a-zA-Z]+>", "#", token)
        token = re.sub(r"\[[^\]]*\]", "", token)
        prefix = token.endswith(":…")            # `CONF:MVOL:…`: every command that begins so
        token = token.removesuffix("…")
        tokens = [token]
        if "|" in token:                         # `CONF:VOLT:DC|AC`: the last word has alternatives
            head, _, tail = token.rpartition(":")
            tokens = [f"{head}:{alternative}" for alternative in tail.split("|")]
        for token in tokens:
            if prefix:
                token = token.rstrip(":")
            if not re.fullmatch(r":?[*A-Za-z0-9#]+(:[A-Za-z0-9#]+)*", token) or not re.search(r"[A-Za-z]{2,}", token):
                continue
            if token.startswith(":") and base:
                token = base + token
            elif not token.startswith(":"):
                base = ":".join(token.split(":")[:-1])
            forms.append((short(token) if not prefix else short(token.rstrip(":")) + ":", query or both, (not query) or both,
                          span.strip().replace("\\|", "|"), alias))
    return forms


def spells(key, header):
    """Whether a page's form is the header written out in full or in part, as `FETCH` is `FETCh`: each node of the form starts with
    the node's capitals and is no longer than the node's name (the matching of header.cpp, case apart)."""
    nodes, patterns = key.split(":"), header.split(":")
    if len(nodes) != len(patterns):
        return False
    for node, pattern in zip(nodes, patterns):
        capitals = re.match(r"(.*[A-Z0-9#*])", pattern)
        if not capitals or not node.upper().startswith(capitals.group(1).upper()) or not pattern.upper().startswith(node.upper()):
            return False
    return True


def numbered(form):
    """A command's short form with the number of a channel node replaced by `#`: `CHAN1:PROB` and `CHAN#:PROB` are one command,
    and so are `DEC:THR:CHAN1` and `DEC:THR:CHAN2`."""
    return re.sub(r"(?<![A-Za-z])CHAN\d+(?=:|$)", "CHAN#", form.rstrip(":"))


def sentences_of(text):
    """The sentences of a page's description: split where a full stop is followed by a space and a capital letter, outside
    backticks."""
    spans = []
    masked = re.sub(r"`[^`]*`", lambda m: spans.append(m.group(0)) or f"\0{len(spans) - 1}\0", text)
    parts = re.split(r"(?<=\.)\s+(?=[A-Z])", masked)
    return [re.sub(r"\0(\d+)\0", lambda m: spans[int(m.group(1))], part).strip() for part in parts]


def label_and_segments(words):
    """What a group's description says, taken apart: its label (the first sentence, or for a table of settings each cell under
    its heading, the heading outside the quotation marks), and the rest as segments [(text, [commands it names])]. A sentence
    that names no command belongs to the next one that does, as "Probe ratios: 1, 10, ..." belongs to "For example, `CHAN1:PROB
    10000`". Only the row of a command that a segment names is given the segment."""
    if isinstance(words, tuple):   # a table of settings: its column headings are not a group's name, so the label has a colon
        return "; ".join(f"{head}: “{quote(value)}”" for head, value in words), []
    sentences = sentences_of(words)
    segments, pending = [], []
    for sentence in sentences[1:]:
        pending.append(sentence)
        named = [re.split(r"\s", span.strip())[0].rstrip("?") for span in re.findall(r"`([^`]+)`", sentence)]
        named = [short(n) for n in named if re.fullmatch(r"[A-Za-z*][A-Za-z0-9:*]*", n) and ":" in n]
        if named:
            segments.append((" ".join(pending), named))
            pending = []
    return f"“{quote(sentences[0].rstrip('.'))}”", segments


def read_docs(source, wiki):
    """Every command form that a table of the project's pages gives, with the description cell, the page and the line."""
    found = {}
    for doc in DOCS:
        path = (wiki / doc.removeprefix("wiki:")) if doc.startswith("wiki:") else source.firmware / doc
        if not path.exists():
            continue
        header = None
        for number, line in enumerate(lines_of(path), 1):
            if not line.lstrip().startswith("|"):
                header = None
                continue
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            if header is None:
                header, heads = [c.lower() for c in cells], cells
                continue
            if set("".join(cells)) <= set("-: "):
                continue
            if len(cells) < 2 or len(header) < 2:
                continue
            if header[1:] == ["off", "on"]:   # the table of which profile answers with parallel mode off and on: the rows say that already
                continue
            if header[1] in DESCRIPTION_HEADS:
                words = cells[1]
            else:   # a table of settings: its other columns are the description, each cell under its own heading. The
                # cells are kept apart: each is quoted on its own, with the table's heading before it and outside the quotation
                # marks, so that no quotation holds a word the page does not have there.
                words = tuple((head, value) for head, value in zip(heads[1:], cells[1:]) if value)
            forms = doc_forms(cells[0])
            # A row of the page that lists several different commands under one description is a group: the description is the
            # group's label, and does not speak of any one of them. The same command as a query and a set, as an alias, or with
            # another channel number (`DEC:THR:CHAN1`, `DEC:THR:CHAN2`) is one command.
            group = len({numbered(form) for form, _, _, _, alias in forms if not alias}) > 1
            for form, query, setting, span, _ in forms:
                found.setdefault(form, []).append(dict(doc=doc, line=number, words=words, query=query, set=setting, cell=cells[0],
                                                       span=span, group=group))
    return found


# ---- the whole reading -------------------------------------------------------------------------------------------------

def error_message(source, code):
    """The firmware's own message for an error code (errors.cpp), and its line: ("Hardware missing", 33), or None."""
    lines = source.lines("src/scpi/errors.cpp")
    for number, line in enumerate(lines, 1):
        match = re.search(r"case " + re.escape(str(code)) + r':\s*return "([^"]+)"', line)
        if match:
            if match.group(1) not in lines[number - 1] or str(code) not in lines[number - 1]:
                raise SystemExit(f"scpi: errors.cpp:{number} no longer holds the message of error {code}")
            return match.group(1), number
    return None


def read(firmware, wiki):
    source = Source(firmware)
    dispatch_check(source)
    rows = chain_rows(source) + node_rows(source) + menu_rows(source) + hold_rows(source) + function_rows(source)
    block_replies(source, rows)
    boards = board_flags(source)
    gates(source, rows, boards)
    docs = read_docs(source, wiki)
    for row in rows:
        row["short"] = row.get("short_form") or short(row["header"])
    shorts = {row["short"] for row in rows}   # a page's form that is one row's short form is that row's, whatever else it could spell
    for row in rows:
        row["group"] = GROUP.get(row["function"], "system")
        row["docs"] = (docs.get(row["short"], []) + [d for key, found in docs.items() if key.endswith(":") and row["short"].startswith(key) for d in found]
                       + [d for key, found in docs.items() if key not in shorts and not key.endswith(":") and "#" not in key
                          and spells(key, row["header"]) for d in found])
        if row["table"] and row["function"] == "menuCommand":
            row["answers"] = ROUTE_WORDS[row["table"]["profile"]]
        else:
            top = CALLED_BY.get(row["function"], row["function"])
            kind = next((k for f, k, _ in CHAIN if f == top), "both")
            row["answers"] = PROFILE_WORDS.get(kind, "either profile")
    for row in rows:   # `match("A") || match("B")`: the comment that names A is on B's command too
        if row.get("span") and not row["comment"] and not row["named"]:
            row["named"] = next((o["named"] for o in rows if o is not row and o["file"] == row["file"] and o.get("span") == row["span"]
                                 and o["named"] and o["header"] in row["aliases"]), [])
    for row in rows:
        row["_source"] = source
        row["ways"] = None
        row["errors"] = []
        if row["kind"] is not None and not row["table"]:
            # the standing check: the two readings agree wherever the first one settled a row (a later change to either must not
            # unsettle or turn a settled row without the build saying so)
            followed, flow = follow(source, row["file"], row["function"], row["header"])
            row["errors"] = [code for code in REPORTED_ERRORS if any(f"error{code}" in flow[query] for query in (True, False))]
            if followed != row["kind"]:
                raise SystemExit(f"scpi: the two readings of {row['header']} ({row['file']}:{row['line']}) disagree: the first test of "
                                 f"the query flag gives {row['kind']}, following the function's flow gives {followed}. A change to the "
                                 "reader turned or unsettled a row that was settled; read the branch and correct the reader.")
        if row["kind"] is None and not row["table"]:
            # the first test of the query flag did not settle it (the header shares its branch, or a function tells it apart
            # first): follow the function's flow for this header, the query flag both ways
            row["kind"], row["ways"] = follow(source, row["file"], row["function"], row["header"])
            row["errors"] = [code for code in REPORTED_ERRORS if any(f"error{code}" in row["ways"][query] for query in (True, False))]
        if row.get("gate"):
            row["errors"] = []   # a command that a board refuses is described by the board's sentence
    check_comments(rows)
    return dict(rows=rows, boards=boards, docs=docs, source=source)


def signature(reading):
    """The record: every header with its file, function and class, in the order read."""
    return sorted(f"{r['file'].removeprefix('src/scpi/')}|{r['function']}|{r['header']}|{r['kind'] or '-'}" for r in reading["rows"])


def verify(reading, firmware):
    """The build stops when the pinned firmware reads differently from the record."""
    if not RECORD.exists():
        raise SystemExit("scpi: openosc.scpi.json (beside openosc.lock) is missing. The project lead records it for the pin: "
                         "python3 tools/scpi.py --record. Writers do not record.")
    recorded = json.loads(RECORD.read_text())
    if recorded.get("commit") != pinned_commit():
        raise SystemExit(f"scpi: openosc.scpi.json was recorded for {recorded.get('commit')} and the pin is {pinned_commit()}. "
                         "Read what changed in src/scpi, then the project lead records the new pin (tools/scpi.py --record).")
    now = signature(reading)
    old = recorded["commands"]
    unsettled = unsettling(old, now)
    if unsettled:
        raise SystemExit("scpi: the reading no longer settles whether these are queries or sets, which the record (openosc.scpi.json) "
                         "has settled: " + ", ".join(unsettled) + ". A change to the reader unsettled a row it had settled; "
                         "correct the reader.")
    added, removed = sorted(set(now) - set(old)), sorted(set(old) - set(now))
    if added or removed:
        raise SystemExit("scpi: the pinned firmware's commands differ from openosc.scpi.json (recorded for the pin). Added: "
                         + (", ".join(added) or "none") + ". Removed or changed: " + (", ".join(removed) or "none")
                         + ". Read src/scpi, check the tables, then the project lead records the pin again (tools/scpi.py --record).")


def unsettling(old, now):
    """The rows of a record that have a settled kind (query, set or both) and whose kind in `now` is not: ["file|function|header"]."""
    kinds = {entry.rsplit("|", 1)[0]: entry.rsplit("|", 1)[1] for entry in now}
    return [entry.rsplit("|", 1)[0] for entry in old if entry.rsplit("|", 1)[1] != "-" and kinds.get(entry.rsplit("|", 1)[0], "x") == "-"]


def pinned_commit():
    return json.loads((REPO / "openosc.lock").read_text())["commit"]


# ---- the tables as the manual prints them -----------------------------------------------------------------------------

KIND_WORDS = {"query": "Query only", "set": "Set only", "both": "Query and set", None: "Query or set: not described"}


def cell(text):
    """A table cell in Pandoc's pipe-table markdown. Outside a code span the characters that would start markup or a tag are
    escaped. A long code span (a command's name, a reply's form) is written as a <code> element with a place to break after
    each colon, comma and slash, because a table cannot be wider than the page and a name has no space to break at; the
    characters on the page and in the copied text are the same. A short one stays a code span, unless it holds a bar."""
    pieces = text.split("`")
    for index in range(0, len(pieces), 2):
        escaped = re.sub(r"([\\*_<>\[\]|])", r"\\\1", pieces[index])
        # a word with no space in it that is longer than a line has no place to break: give it one after each separator
        pieces[index] = re.sub(r"\S{24,}", lambda word: re.sub(r"([,/:;=])", r"\1<wbr>", word.group(0)), escaped)
    for index in range(1, len(pieces), 2):
        code = pieces[index]
        if len(code) > 14 or "|" in code:
            # Markdown reads the inside of the element. A pipe is written as an entity: a pipe-table cell is cut at every bar that
            # is not escaped, and an escaped one keeps its backslash inside a code span (Pandoc 3.1.3), so `\|` would be printed.
            body = html.escape(code, quote=True)   # a quotation mark is an entity: Pandoc turns a typed one into a curly one, even here
            body = re.sub(r"([\\*_\[\]])", r"\\\1", body).replace("|", "&#124;")
            if len(code) > 14:
                body = re.sub(r"([:,/]|&#124;)", r"\1<wbr>", body)
            pieces[index] = "<code>" + body + "</code>"
        else:
            pieces[index] = "`" + code + "`"
    return "".join(pieces)


def sayings(row, text, where):
    """The sentences that give a source comment: "The source says: “…” (`file:line`)", the comment as it stands. A comment that
    has a C escape in one of its lines is read line by line (`comment_pieces`): the lines without one are quoted, each run of
    them with the line it starts at, and a line with one is described from ESCAPE_NOTES, with its own line."""
    if not re.search(ESCAPE, text):
        return [f"The source says: “{quote(text)}” (`{where}`)"]
    source = row["_source"]
    base, number = where.rsplit(":", 1)
    place = row["file"] if Path(row["file"]).name == base else next(
        str(path.relative_to(source.firmware)) for path in sorted((source.firmware / "include/openosc/scpi").glob(base)))
    lines = source.lines(place)
    pieces = comment_pieces(lines, int(number))
    if " ".join(t for t, _ in pieces).strip() != text.strip():
        raise SystemExit(f"scpi: {where} has a C escape in a comment this tool cannot read line by line; describe it in ESCAPE_NOTES")
    out, run = [], []
    for words, line in pieces + [(None, None)]:
        if words is not None and not re.search(ESCAPE, words):
            run.append((words, line))
            continue
        if run:
            out.append(f"The source says: “{quote(' '.join(t for t, _ in run))}” (`{base}:{run[0][1]}`)")
            run = []
        if words is not None:
            if words not in ESCAPE_NOTES:
                raise SystemExit(f"scpi: the comment at {base}:{line} has a C escape and no description in ESCAPE_NOTES "
                                 f"(tools/scpi.py): {words!r}. Describe it there; it is not quoted with the escape taken out.")
            note, needles = ESCAPE_NOTES[words]
            at = {}
            for name, needle in needles.items():
                found = next((n for n in range(line, len(lines) + 1) if needle in lines[n - 1]), None)
                if found is None:
                    raise SystemExit(f"scpi: ESCAPE_NOTES (tools/scpi.py): {needle!r} is no longer below {base}:{line}; read "
                                     "the branch again and correct the description")
                at[name] = f"{base}:{found}"
            out.append(f"The comment at `{base}:{line}` lays the data out as {note.format(**at)}")
    return out


def page_place(name):
    """A page as the manual names it: "docs/SCPI_DESKTOP.md", or "wiki page SCPI-Reference"."""
    return f"wiki page {name.removeprefix('wiki:').removesuffix('.md')}" if name.startswith("wiki:") else name


def page_forms(row):
    """The forms that the project's pages give for a command, each with its page and line: "`DEC:STAT?` (docs/SCPI_DESKTOP.md, line
    481), ..." """
    seen = []
    for doc in row["docs"]:
        item = f"`{doc['span']}` ({page_place(doc['doc'])}, line {doc['line']})"
        if item not in seen:
            seen.append(item)
    return ", ".join(seen[:-1]) + (" and " if len(seen) > 1 else "") + seen[-1]


def comments_of(row):
    """The source comments the reader of the tool has for a command: [(text, "file:line")]."""
    return [(row["comment"], row["comment_line"])] if row["comment"] else row.get("named", [])


def check_comments(rows):
    """Every comment of SOURCE_COMMENTS is still on its command at its line: or the build stops."""
    present = {(row["header"], where) for row in rows for _, where in comments_of(row)}
    gone = sorted(key for key in SOURCE_COMMENTS if key not in present)
    if gone:
        raise SystemExit("scpi: SOURCE_COMMENTS (tools/scpi.py) lists comments that the source no longer has where it says: "
                         + ", ".join(f"{header} at {where}" for header, where in gone) + ". Read the source again and correct the list.")


def kept_sayings(row, text, where, entry):
    """What the manual says of a kept comment. A reason alone: the comment, quoted as it stands (`sayings`). A reason with the
    whole sentences to quote and, where the comment's own words are internal names, our own words for the rest (no file or
    line): a sentence to quote must be in the comment, and short enough to be quoted whole."""
    if isinstance(entry, str):
        return sayings(row, text, where)
    take, says = entry[1], entry[2]
    flat = re.sub(r"\s+", " ", text)
    out = []
    for sentence in take:
        if sentence not in flat:
            raise SystemExit(f"scpi: SOURCE_COMMENTS (tools/scpi.py) quotes {sentence!r}, which {where} does not hold")
        if len(sentence.split()) > QUOTE_WORDS:
            raise SystemExit(f"scpi: SOURCE_COMMENTS quotes {sentence!r}, which is longer than a quotation may be; say it in our words")
        out.append(f"The source says: “{quote(sentence)}” (`{where}`)")
    if says:
        out.append(says)
    return out


def what(row, board, extra=()):
    """The cell of the column COLUMN: query or set, whether the reply is a block, the comments that say what the command accepts
    or returns (SOURCE_COMMENTS), the error that the command's own code gives, and the profile that answers it. Nothing that
    names the firmware's functions or files except where a quotation or an error's text is cited."""
    parts = []
    table = row["table"]
    if table and "menu" in table:
        parts.append("Set only. Runs an action of a menu" if table["action"] else
                     "Query and set. Reads or sets a row of a menu; `:OPTions?` lists a row's choices")
    elif table and "kind" in table:
        text = f"Query and set. A decoder setting, {table['kind'].lower()}"
        if table["choices"]:
            text += ", one of " + ", ".join(f"`{c}`" for c in table["choices"])
        elif table["low"] is not None:
            text += f", from {table['low']} to {table['high']}" + (f" ({table['unit']})" if table.get("unit") else "")
        parts.append(text)
    elif table and "function" in table:
        parts.append("Set only. Selects a multimeter function")
    elif table:
        parts.append("Query and set. A hold setting")
    elif row["header"] in KIND_NOTES:
        ways = row["ways"] or follow(row["_source"], row["file"], row["function"], row["header"])[1]
        if any("answered" in ways[query] for query in (True, False)):
            raise SystemExit(f"scpi: KIND_NOTES (tools/scpi.py) says that {row['header']} gives no reply, but its code replies")
        parts.append(KIND_NOTES[row["header"]])
    elif row["kind"] is None and row["docs"]:
        parts.append("The code does not make plain whether it is a query or a set. The project's page gives " + page_forms(row))
    elif row["kind"] is None and any((row["header"], where) in SOURCE_COMMENTS for _, where in comments_of(row)):
        parts.append("The code does not make plain whether it is a query or a set; the firmware's own comment, quoted next, gives the forms")
    else:
        parts.append(KIND_WORDS[row["kind"]])
    if row.get("block"):
        parts.append("The reply is a block: `#`, a digit for the number of digits in the length, the length, then the data "
                     f"(`{row['block'][0]}:{row['block'][1]}`)")
    for text, where in comments_of(row):
        if (row["header"], where) in SOURCE_COMMENTS:
            parts.extend(kept_sayings(row, text, where, SOURCE_COMMENTS[(row["header"], where)]))
    for code in row["errors"]:
        message = error_message(row["_source"], code)
        parts.append(f"The command's own code answers error {str(code).replace('-', '−')}"
                     + (f" (“{message[0]}”, `errors.cpp:{message[1]}`)" if message else ""))
    parts.extend(extra)
    parts.append(f"Answers in {row['answers']}")
    return ". ".join(p.rstrip(".") for p in parts) + "."


def words_of(row):
    """The 'project's words' cell: each page line's description, quoted, with the page, the line and the forms it was written
    for; or 'not described'. A page line that lists several commands under one description is a group: its description is
    given as the group's label ("Listed with other commands under “Capture control”"), and the sentences of it that show one
    command (an example) only in that command's row. Where the page and the source differ on query or set, the page's
    difference is said."""
    if not row["docs"]:
        return "not described"
    by_line = {}
    for doc in row["docs"]:
        by_line.setdefault((doc["doc"], doc["line"], doc["words"]), []).append(doc)
    out = []
    for (name, line, words), docs in list(by_line.items())[:3]:
        place = f"{page_place(name)}, line {line}"
        spans = " and ".join(f"`{d['span']}`" for d in docs)
        if docs[0]["group"]:
            label, segments = label_and_segments(words)
            item = (f"Listed with other commands. {label} ({place}, for {spans})." if isinstance(words, tuple)
                    else f"Listed with other commands under {label} ({place}, for {spans}).")
            for text, named in segments:
                if any(numbered(n) == numbered(row["short"]) for n in named):
                    item += f" The example there: “{quote(text)}” ({place})."
            out.append(item)
            continue
        says = ""
        if row["kind"] == "query" and any(d["set"] and not d["query"] for d in docs) and not any(d["query"] for d in docs):
            says = " The page lists it as a set: the page says otherwise."
        elif row["kind"] == "set" and any(d["query"] and not d["set"] for d in docs) and not any(d["set"] for d in docs):
            says = " The page lists it as a query: the page says otherwise."
        said = "; ".join(f"{head} “{quote(value)}”" for head, value in words) if isinstance(words, tuple) else f"“{quote(words)}”"
        out.append(f"{said} ({place}, for {spans}).{says}")
    return " ".join(out)


def level_names(source):
    """The generator's level profiles as the firmware names them: ["Dedicated", "Low", "High", "Custom"]. Read from `Names[]` in
    the class `Levels`."""
    lines = source.lines("include/openosc/generator/waveform.hpp")
    start = next((n for n, line in enumerate(lines) if re.match(r"(class|struct) Levels\b", line)), None)
    for number in range(start or 0, len(lines)):
        match = re.search(r'static constexpr const char \*Names\[\] = \{([^}]*)\};', code_part(lines[number]))
        if start is not None and match:
            return re.findall(r'"([^"]+)"', match.group(1))
    raise SystemExit("scpi: waveform.hpp no longer names the level profiles where this tool reads them (Levels::Names[])")


def capability_words(reading, flag, board):
    """Why a board does not answer a generator command, in plain words: the profiles of the DAC (`Levels`) or the volt amplitude
    of the module (`Amplitude`) belong to the board whose generator has them. Read from the capability flags of the two
    drivers; FLAG_WORDS and DRIVER_WORDS are the manual's words for them."""
    boards = reading["boards"]
    owner = next(b for b in BOARDS if boards[b]["caps"][flag])
    own, mine = DRIVER_WORDS[boards[owner]["driver"]], DRIVER_WORDS[boards[board]["driver"]]
    names = f" ({', '.join(level_names(reading['source']))})" if flag == "Levels" else ""
    words, verb = FLAG_WORDS[flag]
    return f"the {words}{names} {verb} to the {LABELS[owner]}'s {own}, and the {LABELS[board]} has a {mine} instead"


def table(reading, group, board):
    """The markdown table of one group for one board, and the sentences on what the board does not answer. The multimeter's
    function commands are one family: the project's one description of them is quoted once above their own table."""
    rows = [r for r in reading["rows"] if r["group"] == group]
    mine = [r for r in rows if board in r["boards"]]
    other = [r for r in rows if board not in r["boards"]]
    family = [r for r in mine if r["table"] and "function" in r["table"]]
    singles = [r for r in mine if r not in family]
    out = [f"| Command | {COLUMN} | The project's words |", "|------------------|---------------------|------------------------|"]
    for row in singles:
        out.append(f"| `{row['header']}` | {cell(what(row, board))} | {cell(words_of(row))} |")
    text = "\n".join(out)
    if family:
        described = {}
        for row in family:
            for doc in row["docs"]:
                described.setdefault((doc["doc"], doc["line"], doc["words"], doc["cell"]), []).append(row)
        unlisted = [r for r in family if not r["docs"]]
        text += "\n\nThese commands each select one function of the multimeter. "
        for (name, line, words, listed), _ in described.items():
            listed = listed.replace("\\|", "|")
            label, _ = label_and_segments(words)
            text += f"The project's one description of the ones that its page lists, {listed}, is: {label} ({page_place(name)}, line {line}). "
        if not described:
            text += "No page describes them. "
        if unlisted and described:
            text += "The firmware also has " + ", ".join(f"`{r['header']}`" for r in unlisted) + ", which the page does not list. "
        text += "Each row below says what the source shows of it.\n\n"
        rows_out = [f"| Command | {COLUMN} |", "|------------------|----------------------------|"]
        for row in family:
            extra = [f"The example on the page: “{quote(seg)}” ({page_place(doc['doc'])}, line {doc['line']})"
                     for doc in row["docs"] if doc["group"] for seg, named in label_and_segments(doc["words"])[1]
                     if any(numbered(n) == numbered(row["short"]) for n in named)]
            rows_out.append(f"| `{row['header']}` | {cell(what(row, board, extra))} |")
        text += "\n".join(rows_out)
    if other:
        by_gate = {}
        for row in other:
            by_gate.setdefault(row["gate"], []).append(row["header"])
        for gate, heads in by_gate.items():
            names = ", ".join(f"`{h}`" for h in heads)
            if gate:
                file, number, flag, code, above = gate
                message = error_message(reading["source"], int(code)) if code else None
                if above and f"{Path(file).name}:{number - 1}" not in OTHER_COMMENTS:
                    raise SystemExit(f"scpi: the comment above {Path(file).name}:{number} is not where OTHER_COMMENTS (tools/scpi.py) says")
                text += (f"\n\nOn the {LABELS[board]} the instrument does not answer {names}. The firmware answers {'it' if len(heads) == 1 else 'them'}"
                         + (f" with error {code.replace('-', '−')}" if code else "")
                         + (f" (“{message[0]}”, `errors.cpp:{message[1]}`)" if message else "")
                         + f", because {capability_words(reading, flag, board)}."
                         + (f" The source's own words: “{quote(above)}” (`{Path(file).name}:{number - 1}`)." if above else ""))
            else:
                text += f"\n\nOn the {LABELS[board]} the instrument does not answer {names}."
    if group == "meter-generator":
        source = reading["source"]
        lines = source.lines("src/scpi/engine.cpp")
        number = next((n for n, line in enumerate(lines, 1) if "Parallel: SYST:DMM:" in line), None)
        if number:
            if f"engine.cpp:{number}" not in OTHER_COMMENTS:
                raise SystemExit(f"scpi: the parallel-mode comment is at engine.cpp:{number}, not where OTHER_COMMENTS (tools/scpi.py) says")
            words = comment_block(lines, number)
            meter = source.lines("src/scpi/meter.cpp")
            prefix = next((n for n, line in enumerate(meter, 1) if 'strncasecmp(header, "DMM:", 4)' in line), None)
            if prefix is None:
                raise SystemExit("scpi: meter.cpp no longer matches the prefix `DMM:` where this tool reads it")
            text += ("\n\nWhich profile answers which command is decided by the order in which the firmware tries them. "
                     f"The firmware's own words on the multimeter's commands in parallel mode: “{quote(words)}” (`engine.cpp:{number}`). "
                     "A command with the prefix `DMM:` is the same command, as `DMM:RANGe`.")
    return text


def findings(reading):
    """Markdown: what the source and the two pages disagree on, for the project lead; none of it goes into the manual."""
    rows, docs = reading["rows"], reading["docs"]
    heads = {r["short"] for r in rows}
    undescribed = [r for r in rows if not r["docs"]]
    unmatched = sorted(k for k in docs if k not in heads and not (k.endswith(":") and any(h.startswith(k) for h in heads)))
    conflicts = []
    for row in rows:
        for doc in row["docs"]:
            if (row["kind"] == "query" and doc["set"] and not doc["query"]) or (row["kind"] == "set" and doc["query"] and not doc["set"]):
                conflicts.append((row, doc))
    out = ["# SCPI: what the source and the project's pages disagree on (generated by tools/scpi.py --findings)", "",
           f"Commands read from the source: {len(rows)}. Not read for query or set: {sum(1 for r in rows if not r['kind'])}.", "",
           f"## In the source, in no page ({len(undescribed)})", ""]
    out += [f"- `{r['header']}` ({Path(r['file']).name}:{r['line']})" for r in undescribed]
    out += ["", f"## In a page, not in the source ({len(unmatched)})", ""]
    out += [f"- `{k}`: " + "; ".join(f"{d['doc']}:{d['line']}" for d in docs[k]) for k in unmatched]
    groups = {}
    for r in rows:
        for d in r["docs"]:
            if d["group"]:
                groups.setdefault((d["doc"], d["line"]), (d["cell"], set()))[1].add(r["header"])
    out += ["", f"## Page lines that list several different commands under one description: groups ({len(groups)}), with the rows each labels", ""]
    out += [f"- {page_place(doc)}, line {line}: {cell[:90]} -> {len(heads)} rows: " + ", ".join(sorted(heads))
            for (doc, line), (cell, heads) in sorted(groups.items())]
    followed = [r for r in rows if r.get("ways")]
    out += ["", f"## Rows whose query or set was read by following the function's flow ({len(followed)}): the kind, and the lines that settle each side", ""]
    for r in followed:
        lines = r["_source"].lines(r["file"])
        out.append(f"- `{r['header']}` ({Path(r['file']).name}): **{KIND_WORDS[r['kind']] if r['kind'] else 'not settled'}**")
        for query, side in ((True, "query"), (False, "set")):
            for way in ("handled", "refused"):
                witness = r["ways"][query].get(way)
                if witness is not None:
                    where = "; ".join(f"{n}: {lines[n - 1].strip()[:110]}" for n in dict.fromkeys(witness)) or "end of the branch"
                    out.append(f"    - {side} {way}: {where}")
    skipped = [(r["header"], text, where) for r in rows for text, where in comments_of(r) if (r["header"], where) not in SOURCE_COMMENTS]
    out += ["", f"## Source comments that the tables do not quote ({len(skipped)}; SOURCE_COMMENTS says which are quoted)", ""]
    out += [f"- `{header}` ({where}): {text[:160]}" for header, text, where in skipped]
    out += ["", f"## The page and the source differ on query or set ({len(conflicts)})", ""]
    out += [f"- `{r['header']}` is {KIND_WORDS[r['kind']]} in the source ({Path(r['file']).name}:{r['line']}); {d['doc']}:{d['line']} lists `{d['cell']}`"
            for r, d in conflicts]
    return "\n".join(out)


def main():
    import openosc
    args = sys.argv[1:]
    firmware = openosc.root()
    reading = read(firmware, openosc.wiki())
    if "--record" in args:
        if RECORD.exists():
            unsettled = unsettling(json.loads(RECORD.read_text())["commands"], signature(reading))
            if unsettled:
                raise SystemExit("scpi: --record refused: the reading leaves these unsettled, and the record has them settled: "
                                 + ", ".join(unsettled))
        RECORD.write_text(json.dumps({"commit": pinned_commit(), "commands": signature(reading)}, indent=1) + "\n")
        print(f"recorded {len(reading['rows'])} commands for {pinned_commit()} in {RECORD}")
        return
    if "--dump" in args:
        print(json.dumps([{k: v for k, v in r.items() if k not in ("docs", "_source")} for r in reading["rows"]], indent=1))
        return
    if "--findings" in args:
        print(findings(reading))
        return
    verify(reading, firmware)
    for group in ("system", "scope", "meter-generator", "decoder"):
        for board in BOARDS:
            print(group, board, len([r for r in reading["rows"] if r["group"] == group and board in r["boards"]]), "commands")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
