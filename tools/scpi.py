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

  * the header as the firmware writes it, the file and the line, and the function that holds it;
  * whether it is a query, a set or both, read from the first test on the query flag in its branch
    (`if (!c.query ...) error(` means a query only, `if (c.query ...) error(` a set only, `if (c.query) reply(` both).
    A branch the tool cannot read this way, or one that several headers share and then tell apart, says "not described";
  * what it reaches: the `backend_` functions its branch calls, as the firmware names them, or for a table row the
    kind, choices and limits in the row;
  * the firmware's own words about it: a comment on its branch, or a comment that names the header (quoted, with its line);
  * which profile answers it, from the order of the chain (the cites of CHAIN are re-read on every build);
  * which board answers it, where the source says so: a test of the generator's capabilities in its branch, read for
    each board from the board's header (include/openosc/board/zt703s.hpp, zt706s.hpp);
  * what the project's own pages say: the line of a table in docs/*.md of the firmware or in the wiki's SCPI-Reference,
    quoted (at most about 25 words), with the document and the line.

The source wins. Where a page calls a command a query and the source only sets it (or the other way), the row prints the
source's fact and says that the page says otherwise; the case is in `--findings`. A command that no page describes keeps
"not described" in the project's-words column. Every quotation is the project's own text, never a third party's.

What is typed, and why. Everything about a command is read from the source except these, which are the tool's own and are
the places a change of the firmware's layout would show first: CHAIN (the order in which `Engine::dispatch` asks its
functions, and the words that must still be on its lines; the build stops if they are not), CALLED_BY and GROUP (which of the
chain's functions belongs to which of the four sections, and which function another one calls), PROFILE_WORDS (the plain
words for who answers), the names of the function and the anchor line that serve each of the four small tables (a
`for` or an `if` pattern; the class of their commands, query or set, is read from the code there, not typed), DOCS and
DESCRIPTION_HEADS (which pages are quoted and which of their table headings mean a description), and the fixed sentences the
tool prints (the form of a block reply, the board sentence and the plain phrase for what `Levels` and `Amplitude` stand for,
whose words "DAC" and "module" are the tool's names for the two generator drivers, the note on the order of dispatch), and
ESCAPE_NOTES (a source comment line with a C escape is described in the manual's words, not quoted with the escape taken
out; one such line exists, the layout of a waveform block, and any other stops the build until it is described).
The names in the "In the source"
column are the firmware's own function names, given as a reference for a reader of the source.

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


def constant(source, symbol, depth=0, cites=None):
    """An integer named in a table row: a number, or a constant looked up first in decode_settings.cpp and then in the
    firmware's headers (through one or two aliases, with a leading minus); the symbol itself when it is not found. When `cites`
    is a list, the line that gives the constant its number is added to it as (name, file name, line): the line itself is
    read from the source on every build, as the number is."""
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
                given = match.group(1).replace("'", "")
                value = constant(source, given, depth + 1, cites)
                if isinstance(value, int):
                    if cites is not None and re.fullmatch(r"-?\d+", given):
                        cites.append((name, path.name, number))
                    return sign * value
    return symbol


def limit_words(cites):
    """The sentence that names the constants a row's limits come from, each with its file and line: "The limit is the constant
    `ThresholdLimitMv` (`settings.hpp:139`)". None when both limits are numbers written in the row."""
    seen = []
    for cite in cites:
        if cite not in seen:
            seen.append(cite)
    if not seen:
        return None
    places = {}
    for name, file, number in seen:
        places.setdefault((file, number), []).append(name)
    parts = []
    for (file, number), names in places.items():
        listed = " and ".join(f"`{n}`" for n in names)
        parts.append(f"{listed} (`{file}:{number}`)")
    many = len(seen) > 1
    return f"The limit{'s are' if many else ' is'} the constant{'s' if many else ''} " + " and ".join(parts)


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
        cites = []
        info = dict(kind=kind, choices=choices.get(tokens, []) if tokens != "nullptr" else [],
                    low=constant(source, low.strip(), cites=cites) if kind != "Choice" else None,
                    high=constant(source, high.strip(), cites=cites) if kind != "Choice" else None, unit=units(source).get(kind))
        info["limits"] = limit_words(cites)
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
    """The command forms in a cell of backticks: (short form, query?, set?) with relative `:COUP` resolved against the
    absolute form before it in the same cell."""
    forms, base = [], None
    for span in re.findall(r"`([^`]+)`", cell):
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
                          span.strip().replace("\\|", "|")))
    return forms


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
            for form, query, setting, span in doc_forms(cells[0]):
                found.setdefault(form, []).append(dict(doc=doc, line=number, words=words, query=query, set=setting, cell=cells[0], span=span))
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


def refusals(source, row):
    """The lines of a command's branch that answer error -241, the firmware's "hardware missing", and the test that precedes each:
    [(file, line, condition)]. A command refused by the generator's capability test is described by the board sentence instead."""
    found = []
    if row["table"] or row.get("gate") or not row.get("span"):
        return found
    lines = source.lines(row["file"])
    for number in range(row["span"][0], row["span"][1] + 1):
        line = code_part(lines[number - 1])
        if re.search(r"error\(-241", line):
            test = next((t for t in tests(line) if re.search(r"error\(-241", t[1])), None)
            found.append((Path(row["file"]).name, number, test[0].strip() if test else None))
    return found


def read(firmware, wiki):
    source = Source(firmware)
    dispatch_check(source)
    rows = chain_rows(source) + node_rows(source) + menu_rows(source) + hold_rows(source) + function_rows(source)
    block_replies(source, rows)
    boards = board_flags(source)
    gates(source, rows, boards)
    docs = read_docs(source, wiki)
    for row in rows:
        row["refusals"] = refusals(source, row)
    for row in rows:
        row["short"] = row.get("short_form") or short(row["header"])
        row["group"] = GROUP.get(row["function"], "system")
        row["docs"] = docs.get(row["short"], []) + [d for key, found in docs.items() if key.endswith(":") and row["short"].startswith(key) for d in found]
        if row["table"] and row["function"] == "menuCommand":
            row["answers"] = ROUTE_WORDS[row["table"]["profile"]]
        else:
            top = CALLED_BY.get(row["function"], row["function"])
            kind = next((k for f, k, _ in CHAIN if f == top), "both")
            row["answers"] = PROFILE_WORDS.get(kind, "either profile")
    for row in rows:
        row["_source"] = source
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
    added, removed = sorted(set(now) - set(old)), sorted(set(old) - set(now))
    if added or removed:
        raise SystemExit("scpi: the pinned firmware's commands differ from openosc.scpi.json (recorded for the pin). Added: "
                         + (", ".join(added) or "none") + ". Removed or changed: " + (", ".join(removed) or "none")
                         + ". Read src/scpi, check the tables, then the project lead records the pin again (tools/scpi.py --record).")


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
            body = html.escape(code, quote=False)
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


def what(row, board):
    """The 'In the source' cell: query or set, what it reaches, whether the reply is a block, the firmware's own words."""
    parts = []
    table = row["table"]
    if table and "menu" in table:
        parts.append(f"Set only. Runs an action of the `{table['menu']}` menu" if table["action"] else
                     f"Query and set. Reads or sets a row of the `{table['menu']}` menu; `:OPTions?` lists a row's choices")
    elif table and "kind" in table:
        text = f"Query and set. A decoder setting, {table['kind'].lower()}"
        if table["choices"]:
            text += ", one of " + ", ".join(f"`{c}`" for c in table["choices"])
        elif table["low"] is not None:
            text += f", from {table['low']} to {table['high']}" + (f" ({table['unit']})" if table.get("unit") else "")
        parts.append(text)
        if table.get("limits"):
            parts.append(table["limits"])
    elif table and "function" in table:
        parts.append(f"Set only. Selects the multimeter function `{table['function']}`")
    elif table:
        parts.append(f"Query and set. A hold setting, `{table['member']}`")
    else:
        text = KIND_WORDS[row["kind"]]
        if row["calls"]:
            text += ". The code calls " + ", ".join(f"`{c}`" for c in row["calls"][:3])
        parts.append(text)
    if row.get("block"):
        parts.append("The reply is a block: `#`, a digit for the number of digits in the length, the length, then the data "
                     f"(`{row['block'][0]}:{row['block'][1]}`)")
    said = [(row["comment"], row["comment_line"])] if row["comment"] else row.get("named", [])
    for text, where in said:
        parts.extend(sayings(row, text, where))
    if row.get("refusals"):
        message = error_message(row["_source"], -241) if row.get("_source") else None
        for file, number, condition in row["refusals"]:
            parts.append("The code answers error −241" + (f" (“{message[0]}”, `errors.cpp:{message[1]}`)" if message else "")
                         + (f" when `{condition}`" if condition else "") + f" (`{file}:{number}`)")
    parts.append(f"Answers in {row['answers']}")
    return ". ".join(p.rstrip(".") for p in parts) + "."


def words_of(row):
    """The 'project's words' cell: each page line's description, quoted, with the page, the line and the forms it was written
    for; or 'not described'. Where the page and the source differ on query or set, the page's difference is said."""
    if not row["docs"]:
        return "not described"
    by_line = {}
    for doc in row["docs"]:
        by_line.setdefault((doc["doc"], doc["line"], doc["words"]), []).append(doc)
    out = []
    for (name, line, words), docs in list(by_line.items())[:3]:
        place = f"wiki page {name.removeprefix('wiki:').removesuffix('.md')}, line {line}" if name.startswith("wiki:") else f"{name}, line {line}"
        spans = " and ".join(f"`{d['span']}`" for d in docs)
        says = ""
        if row["kind"] == "query" and any(d["set"] and not d["query"] for d in docs) and not any(d["query"] for d in docs):
            says = " The page lists it as a set: the page says otherwise."
        elif row["kind"] == "set" and any(d["query"] and not d["set"] for d in docs) and not any(d["set"] for d in docs):
            says = " The page lists it as a query: the page says otherwise."
        said = "; ".join(f"{head} “{quote(value)}”" for head, value in words) if isinstance(words, tuple) else f"“{quote(words)}”"
        out.append(f"{said} ({place}, for {spans}).{says}")
    return " ".join(out)


def level_names(source):
    """The generator's level profiles as the firmware names them, with the line: (["Dedicated", "Low", "High", "Custom"], 83).
    Read from `Names[]` in the class `Levels`."""
    lines = source.lines("include/openosc/generator/waveform.hpp")
    start = next((n for n, line in enumerate(lines) if re.match(r"(class|struct) Levels\b", line)), None)
    for number in range(start or 0, len(lines)):
        match = re.search(r'static constexpr const char \*Names\[\] = \{([^}]*)\};', code_part(lines[number]))
        if start is not None and match:
            return re.findall(r'"([^"]+)"', match.group(1)), number + 1
    raise SystemExit("scpi: waveform.hpp no longer names the level profiles where this tool reads them (Levels::Names[])")


def capability_words(reading, flag, board):
    """One plain phrase for what a generator capability stands for, said from the board that does not have it: the profiles of
    the DAC (`Levels`) or the volt amplitude of the module (`Amplitude`), the boards that have it and the ones that do not,
    each with the line the source gives it on. The firmware's own words for both are quoted after it (generator.cpp:27)."""
    boards = reading["boards"]
    has = [LABELS[b] for b in BOARDS if boards[b]["caps"][flag]]
    lacks = LABELS[board]
    owner = next(b for b in BOARDS if boards[b]["caps"][flag])
    drivers = {"DacCapabilities": "DAC", "ModuleCapabilities": "module"}
    own, mine = drivers[boards[owner]["driver"]], drivers[boards[board]["driver"]]
    file, line = boards[owner]["caps"]["where"]
    if flag == "Levels":
        names, number = level_names(reading["source"])
        what = f"the {has[0]}'s {own} level profiles ({', '.join(names)}; `waveform.hpp:{number}`)"
    else:
        what = f"the {has[0]}'s {own} volt amplitude (`{file}:{line}`)"
    missing_in, missing_at = boards[board]["caps"]["where"]
    return f"`{flag}` stands for {what}, which the {lacks}, with its {mine}, does not have (`{missing_in}:{missing_at}`)."


def table(reading, group, board):
    """The markdown table of one group for one board, and the sentences on what the board does not answer. The multimeter's
    function commands are one family: the project's one description of them is quoted once above their own table."""
    rows = [r for r in reading["rows"] if r["group"] == group]
    mine = [r for r in rows if board in r["boards"]]
    other = [r for r in rows if board not in r["boards"]]
    family = [r for r in mine if r["table"] and "function" in r["table"]]
    singles = [r for r in mine if r not in family]
    out = ["| Command | In the source | The project's words |", "|------------------|---------------------|------------------------|"]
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
            place = f"wiki page {name.removeprefix('wiki:').removesuffix('.md')}, line {line}" if name.startswith("wiki:") else f"{name}, line {line}"
            text += f"The project's one description of the ones that its page lists, {listed}, is: “{quote(words)}” ({place}). "
        if not described:
            text += "No page describes them. "
        if unlisted and described:
            text += "The firmware also has " + ", ".join(f"`{r['header']}`" for r in unlisted) + ", which the page does not list. "
        text += "Each row below gives what the source shows of it.\n\n"
        rows_out = ["| Command | In the source |", "|------------------|----------------------------|"]
        for row in family:
            rows_out.append(f"| `{row['header']}` | {cell(what(row, board))} |")
        text += "\n".join(rows_out)
    if other:
        by_gate = {}
        for row in other:
            by_gate.setdefault(row["gate"], []).append(row["header"])
        for gate, heads in by_gate.items():
            names = ", ".join(f"`{h}`" for h in heads)
            if gate:
                file, number, flag, code, above = gate
                text += (f"\n\nOn the {LABELS[board]} the instrument does not answer {names}. The firmware refuses {'it' if len(heads) == 1 else 'them'}"
                         + (f" with error {code.replace('-', '−')}" if code else "") + f" when the board's generator does not have `{flag}`"
                         f" (`{Path(file).name}:{number}`). " + capability_words(reading, flag, board)
                         + (f" The source's own words: “{quote(above)}” (`{Path(file).name}:{number - 1}`)." if above else ""))
            else:
                text += f"\n\nOn the {LABELS[board]} the instrument does not answer {names}."
    if group == "meter-generator":
        source = reading["source"]
        lines = source.lines("src/scpi/engine.cpp")
        number = next((n for n, line in enumerate(lines, 1) if "Parallel: SYST:DMM:" in line), None)
        if number:
            words = comment_block(lines, number)
            meter = source.lines("src/scpi/meter.cpp")
            prefix = next((n for n, line in enumerate(meter, 1) if 'strncasecmp(header, "DMM:", 4)' in line), None)
            text += ("\n\nWhich profile answers which command is decided by the order in which the firmware asks its command "
                     f"functions (`engine.cpp`, `Engine::dispatch`). The firmware's own words on the multimeter's commands in parallel mode: "
                     f"“{quote(words)}” (`engine.cpp:{number}`). A command with the prefix `DMM:` is the same command, as `DMM:RANGe` (`meter.cpp:{prefix}`).")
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
