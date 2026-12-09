#!/usr/bin/env python3
"""Our own block diagram of how the firmware connects the processor to the other blocks of an instrument.

  python3 tools/blocks.py zt706s     # checks every source line below, writes build/blocks-zt706s.svg

What this draws, and how far it goes (R28). Every box and every line below carries `cite`: the file and the line
of the firmware's source (or of the wiki) that states it, and a piece of text that must be on that line. The
checkout the manual is built against is read each time (check()), and the build stops when a cited line no longer
says what it was cited for: the firmware moved, and whoever updates the pin reads the source again. Nothing is
drawn from a photograph and nothing is traced on a board: a line is a link that the source names between the
processor and a block, never a wire that anyone followed. A connector at the edge (the sockets, the meter's jacks,
the generator's terminals, the USB socket) is not drawn, because no source states how it reaches a block.

Words in the drawing follow R25a: a block is called what the source calls it. The processor is "as the firmware is
built"; the ADC is named in a comment and in the wiki and was not seen; a block the source names only by what it
does (the front end, the generator module, the power hold, the control word) has a dashed outline. The drawing has
link names and no pin numbers; the table under it ({{ blocks_table() }}) has the pins, each from a line that sets it.

Like tools/front.py this writes the SVG into the page itself ({{ blocks("caption") }}), where it takes the page's
typeface. The caption may say {files}: it is replaced by the source files the drawing rests on.
"""
import html
from pathlib import Path
import sys

import yaml

from front import INK, MUTED, RULE, WASH, text

REPO = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 770, 580
ARROW = 7

# A cite is (file, line, text that the line must contain). A file is relative to the firmware checkout, or
# "wiki:Name.md" for the wiki's checkout. `text` may be a tuple: every piece must be on the line.
FIRMWARE = {
    "zt706s": {
        # id: (x, y, width, height, lines of words, kind, small lines under them, cites)
        # kind: processor, part (the source names a part), function (the source names only what it does)
        "boxes": {
            "control": (130, 16, 580, 32, ["control word (a 16-bit register)"], "function", [],
                        [("src/platform/control_latch.cpp", 9, "external shift clock"),
                         ("src/platform/control_latch.cpp", 31, "GPIO_PIN_1 | GPIO_PIN_3 | GPIO_PIN_7")]),
            "inputs": (10, 96, 70, 72, ["CH1 and", "CH2 inputs"], "function", [],
                       [("src/acquisition/frontend.cpp", 94, "coupling[0]"),
                        ("src/acquisition/frontend.cpp", 95, "coupling[1]")]),
            "frontend": (130, 96, 160, 72, ["front end", "relays, coupling,", "offsets, trigger", "comparators and level"],
                         "function", [],
                         [("include/openosc/acquisition/frontend.hpp", 15, "CH1's relays"),
                          ("include/openosc/acquisition/frontend.hpp", 42, "relays, coupling"),
                          ("src/acquisition/trigger_gate.cpp", 43, "Comparator pads")]),
            "dmm": (310, 96, 130, 72, ["DMM controller", "(DTM0660)"], "part", ["named in capabilities.hpp"],
                    [("include/openosc/board/capabilities.hpp", 7, "DTM0660")]),
            "generator": (460, 96, 130, 72, ["generator module"], "function", [],
                          [("include/openosc/board/zt706s.hpp", 13, "external module on USART3")]),
            "hold": (610, 96, 100, 72, ["power hold"], "function", [],
                     [("src/platform/control_latch.cpp", 10, "power-hold bits"),
                      ("include/openosc/board/zt706s.hpp", 17, "power hold")]),
            "processor": (240, 270, 320, 230, ["processor", "(STM32H7B0, as the", "firmware is built)"], "processor", [],
                          [("boards/zt706s.json", 5, "stm32h7b0vbt6"),
                           ("platformio.ini", 19, "STM32H7B0xx")]),
            "adc": (10, 270, 130, 78, ["ADC (MXT2088)"], "part", ["named in run_mode.hpp", "and the wiki, not seen"],
                    [("include/openosc/settings/run_mode.hpp", 12, "MXT2088"),
                     ("wiki:Mod-FPGA-and-Fast-ADC.md", 4, "MXT2088")]),
            "display": (10, 372, 130, 56, ["display and", "backlight"], "function", [],
                        [("src/display/panel.cpp", 80, "LTDC_PIXEL_FORMAT_RGB565"),
                         ("src/platform/power.cpp", 20, "backlight")]),
            "keys": (10, 450, 130, 44, ["keys"], "function", [],
                     [("src/platform/input.cpp", 31, "F1")]),
            "usb": (640, 270, 95, 44, ["USB"], "function", [],
                    [("src/usb/pcd_init.cpp", 32, "USB1_OTG_HS")]),
            "charging": (640, 350, 95, 70, ["charging and", "the cell"], "function", [],
                         [("src/platform/battery_monitor.cpp", 13, "ExternalMask|ChargeMask"),
                          ("include/openosc/power/battery.hpp", 15, "1S Li-ion cell"),
                          ("include/openosc/power/battery.hpp", 14, "PC4 through")]),
            "nor": (640, 440, 95, 56, ["external", "NOR flash"], "function", [],
                    [("src/storage/spi_bus.cpp", 30, "SPI4"),
                     ("src/storage/nor_probe.cpp", 63, "0x9f")]),
        },
        # How the alt text calls each box.
        "names": {
            "control": "the control word (a 16-bit register)",
            "inputs": "the CH1 and CH2 inputs",
            "frontend": "the front end (relays, coupling, offsets, trigger comparators and level)",
            "dmm": "the DMM controller (DTM0660)",
            "generator": "the generator module",
            "hold": "the power hold",
            "processor": "the processor (STM32H7B0, as the firmware is built)",
            "adc": "the ADC (MXT2088, named in the source, not seen)",
            "display": "the display and its backlight",
            "keys": "the keys",
            "usb": "USB",
            "charging": "charging and the cell",
            "nor": "the external NOR flash",
        },
        # a, b, polyline points, arrow at a end, arrow at b end, dashed, name for the alt text,
        # labels (x, y, words, anchor), cites
        "links": [
            ("control", "frontend", [(205, 48), (205, 96)], False, True, False, "range, channel and interleave bits",
             [(212, 66, ["range, channel,", "interleave bits"], "start")],
             [("src/acquisition/frontend.cpp", 91, "ControlLatch::write(scopeWord_"),
              ("include/openosc/acquisition/frontend.hpp", 57, "relay switches"),
              ("include/openosc/acquisition/frontend.hpp", 46, "InterleaveBits")]),
            ("control", "dmm", [(375, 48), (375, 96)], False, True, False, "the meter's supply bit",
             [(382, 74, ["supply bit"], "start")],
             [("src/acquisition/frontend.cpp", 139, "MeterPower"),
              ("include/openosc/acquisition/frontend.hpp", 50, "meter's supply")]),
            ("control", "generator", [(525, 48), (525, 96)], False, True, True, "the generator bit, whose role is not established",
             [(532, 62, ["bit 10, role", "not established"], "start")],
             [("include/openosc/board/zt706s.hpp", 21, "1u << 10"),
              ("include/openosc/board/zt706s.hpp", 20, "Electrical role not established"),
              ("include/openosc/generator/control_bits.hpp", 9, "module's output disappeared")]),
            ("control", "hold", [(660, 48), (660, 96)], False, True, False, "the power-hold bit",
             [(667, 74, ["hold bit"], "start")],
             [("src/platform/control_latch.cpp", 10, "power-hold bits"),
              ("src/platform/power.cpp", 53, "ControlLatch::write(0)"),
              ("src/platform/board.cpp", 42, "holdPowerAtBoot")]),
            ("processor", "control", [(548, 270), (548, 244), (750, 244), (750, 32), (710, 32)], False, True, False,
             "shifted out, 16 bits",
             [(650, 238, ["shifted out, 16 bits"], "middle")],
             [("src/platform/control_latch.cpp", 21, "void ControlLatch::write"),
              ("src/platform/control_latch.cpp", 40, "bit >= 0")]),
            ("inputs", "frontend", [(80, 132), (130, 132)], False, True, False, "analog",
             [(105, 126, ["analog"], "middle")],
             [("src/acquisition/frontend.cpp", 94, "coupling[0]"),
              ("src/acquisition/frontend.cpp", 95, "coupling[1]")]),
            ("frontend", "adc", [(150, 168), (150, 214), (75, 214), (75, 270)], False, True, False, "analog",
             [(112, 208, ["analog"], "middle")],
             [("include/openosc/acquisition/frontend.hpp", 43, "before the ADC sees")]),
            ("frontend", "processor", [(262, 168), (262, 270)], True, True, False,
             "trigger level (DAC1), offsets (TIM8 PWM), coupling and the comparators (EXTI)",
             [(270, 214, ["DAC1, TIM8 PWM,", "EXTI"], "start")],
             [("src/acquisition/frontend.cpp", 108, "DAC1->DHR12R1"),
              ("src/acquisition/frontend.cpp", 52, "GPIO_AF3_TIM8"),
              ("src/acquisition/frontend.cpp", 94, "GPIO_PIN_12"),
              ("src/acquisition/trigger_gate.cpp", 45, "PE0")]),
            ("dmm", "processor", [(375, 168), (375, 270)], True, True, False, "UART5",
             [(382, 224, ["UART5"], "start")],
             [("src/measurement/dmm/uart_dma.cpp", 28, "GPIO_AF14_UART5")]),
            ("generator", "processor", [(525, 168), (525, 270)], True, True, False, "USART3",
             [(518, 224, ["USART3"], "end")],
             [("src/generator/module_output.cpp", 72, "GPIO_AF7_USART3")]),
            ("adc", "processor", [(140, 298), (240, 298)], False, True, False, "parallel, GPIOD",
             [(190, 292, ["parallel, GPIOD"], "middle")],
             [("src/acquisition/capture.cpp", 228, "GPIOD bits 0-7 are CH1"),
              ("wiki:Mod-FPGA-and-Fast-ADC.md", 4, "parallel bus")]),
            ("processor", "adc", [(240, 326), (140, 326)], False, True, False, "the ADC clock (TIM1)",
             [(190, 340, ["ADC clock (TIM1)"], "middle")],
             [("src/acquisition/adc_clock.cpp", 44, "clockPin(GPIOE"),
              ("include/openosc/settings/run_mode.hpp", 10, "TIM1 (ADC clock)")]),
            ("processor", "display", [(240, 392), (140, 392)], False, True, False, "LTDC",
             [(190, 386, ["LTDC"], "middle")],
             [("src/display/panel.cpp", 28, "GPIO_AF14_LTDC")]),
            ("processor", "display", [(240, 416), (140, 416)], False, True, False, "the backlight's PWM",
             [(190, 410, ["backlight PWM"], "middle")],
             [("src/platform/power.cpp", 23, "GPIO_PIN_1"),
              ("src/platform/power.cpp", 28, "PA1 AF4")]),
            ("keys", "processor", [(140, 472), (240, 472)], False, True, False, "13 single inputs",
             [(190, 466, ["13 inputs"], "middle")],
             [("src/platform/input.cpp", 16, "GPIO_PIN_1 | GPIO_PIN_2 | GPIO_PIN_3 | GPIO_PIN_5"),
              ("src/platform/input.cpp", 43, "Relative")]),
            ("processor", "usb", [(560, 292), (640, 292)], True, True, False, "USB OTG",
             [(600, 286, ["USB OTG"], "middle")],
             [("src/usb/pcd_init.cpp", 23, "GPIO_AF10_OTG1_HS")]),
            ("charging", "processor", [(640, 385), (560, 385)], False, True, False, "ADC1 and two status inputs",
             [(600, 360, ["ADC1 and", "two inputs"], "middle")],
             [("src/platform/battery_monitor.cpp", 13, "ExternalMask|ChargeMask"),
              ("src/platform/battery_monitor.cpp", 23, "ADC1")]),
            ("processor", "nor", [(560, 468), (640, 468)], True, True, False, "SPI4",
             [(600, 462, ["SPI4"], "middle")],
             [("src/storage/spi_bus.cpp", 24, "GPIO_AF5_SPI4")]),
        ],
        # The table under the drawing: block, link, processor pins, cites (the lines that set the pins).
        "table": [
            ("Front end: trigger level, offsets, coupling, comparators", "DAC1, TIM8 PWM, two output lines, EXTI",
             "level PA4; offsets PA7 and PC8; coupling PC12 (CH1) and PB5 (CH2); comparators PA15 (CH1) and PE0 (CH2)",
             [("src/acquisition/frontend.cpp", 102, "GPIO_PIN_4"), ("src/acquisition/frontend.cpp", 104, "GPIOA"),
              ("src/acquisition/frontend.cpp", 52, ("GPIOA", "GPIO_PIN_7")), ("src/acquisition/frontend.cpp", 53, ("GPIOC", "GPIO_PIN_8")),
              ("src/acquisition/frontend.cpp", 94, ("GPIOC", "GPIO_PIN_12")), ("src/acquisition/frontend.cpp", 95, ("GPIOB", "GPIO_PIN_5")),
              ("src/acquisition/trigger_gate.cpp", 45, "PE0, CH2"), ("src/acquisition/trigger_gate.cpp", 46, "PA15, CH1")]),
            ("ADC (MXT2088)", "parallel, GPIOD, read by DMA; the ADC clock from TIM1",
             "data PD0 to PD15 (CH1 on 0 to 7, CH2 on 8 to 15); clock PE9 and PA10",
             [("src/acquisition/capture.cpp", 165, "GPIO_PIN_All"), ("src/acquisition/capture.cpp", 166, "GPIOD"),
              ("src/acquisition/capture.cpp", 228, "GPIOD bits 0-7 are CH1, 8-15 CH2"),
              ("src/acquisition/adc_clock.cpp", 44, ("GPIOE,GPIO_PIN_9", "GPIOA,GPIO_PIN_10"))]),
            ("DMM controller (DTM0660)", "UART5",
             "PB12 and PB13",
             [("src/measurement/dmm/uart_dma.cpp", 24, "GPIO_PIN_12 | GPIO_PIN_13"),
              ("src/measurement/dmm/uart_dma.cpp", 29, "GPIOB")]),
            ("Generator module", "USART3",
             "PC10 (TX) and PC11 (RX)",
             [("include/openosc/board/zt706s.hpp", 13, "PC10 TX / PC11 RX"),
              ("src/generator/module_output.cpp", 71, "GPIO_PIN_10 | GPIO_PIN_11"),
              ("src/generator/module_output.cpp", 74, "GPIOC")]),
            ("Control word", "shifted out, 16 bits, most significant first. The source names bit 13 the meter's supply, "
             "bit 10 the generator bit, 0x1000 (bit 12) the power hold at start, and bits 8 and 11 together the CH1 interleave",
             "PE1 (the bits), PE7 (the shift clock), PE3 (one pulse after the sixteenth bit)",
             [("src/platform/control_latch.cpp", 31, "GPIO_PIN_1 | GPIO_PIN_3 | GPIO_PIN_7"),
              ("src/platform/control_latch.cpp", 37, "GPIOE"), ("src/platform/control_latch.cpp", 42, "GPIO_PIN_1"),
              ("src/platform/control_latch.cpp", 44, "GPIO_PIN_7"), ("src/platform/control_latch.cpp", 48, "GPIO_PIN_3"),
              ("src/acquisition/frontend.cpp", 10, "1U << 13"), ("include/openosc/board/zt706s.hpp", 21, "1u << 10"),
              ("include/openosc/board/zt706s.hpp", 18, "0x1000"),
              ("include/openosc/acquisition/frontend.hpp", 46, ("0x0900", "bits 8 and 11"))]),
            ("Display and backlight", "LTDC; the backlight by PWM",
             "PA3, PA5, PA8, PA9, PB0, PB1, PB8 to PB11, PB15, PC0, PC7, PE11 to PE15. PC13 is driven low for 50 ms, then "
             "high, before the display is set up. Backlight PA1",
             [("src/display/panel.cpp", 28, ("GPIOA", "GPIO_PIN_3 | GPIO_PIN_5 | GPIO_PIN_9")),
              ("src/display/panel.cpp", 29, ("GPIOA", "GPIO_PIN_8")), ("src/display/panel.cpp", 30, ("GPIOB", "GPIO_PIN_0 | GPIO_PIN_1")),
              ("src/display/panel.cpp", 31, ("GPIOB", "GPIO_PIN_8 | GPIO_PIN_9 | GPIO_PIN_10 | GPIO_PIN_11 | GPIO_PIN_15")),
              ("src/display/panel.cpp", 32, ("GPIOC", "GPIO_PIN_0")), ("src/display/panel.cpp", 33, ("GPIOC", "GPIO_PIN_7")),
              ("src/display/panel.cpp", 34, ("GPIOE", "GPIO_PIN_11 | GPIO_PIN_12 | GPIO_PIN_13 | GPIO_PIN_14 | GPIO_PIN_15")),
              ("src/display/panel.cpp", 38, ("GPIOC", "GPIO_PIN_13", "RESET")), ("src/display/panel.cpp", 39, "delay(50)"),
              ("src/display/panel.cpp", 40, ("GPIOC", "GPIO_PIN_13", "SET")),
              ("src/platform/power.cpp", 23, "GPIO_PIN_1"), ("src/platform/power.cpp", 25, "GPIOA")]),
            ("Keys", "13 single inputs. REL and the power key are one",
             "PC1, PC2, PC3, PC5, PB2, PB3, PB4, PB6, PB7, PB14, PA0, PA2; REL and POWER on PA6",
             [("src/platform/input.cpp", 16, "GPIO_PIN_1 | GPIO_PIN_2 | GPIO_PIN_3 | GPIO_PIN_5"), ("src/platform/input.cpp", 17, "GPIOC"),
              ("src/platform/input.cpp", 18, "GPIO_PIN_3 | GPIO_PIN_4 | GPIO_PIN_6 | GPIO_PIN_7 | GPIO_PIN_14"),
              ("src/platform/input.cpp", 19, "GPIOB"), ("src/platform/input.cpp", 21, "GPIO_PIN_2"), ("src/platform/input.cpp", 22, "GPIOB"),
              ("src/platform/input.cpp", 23, "GPIO_PIN_0 | GPIO_PIN_2"), ("src/platform/input.cpp", 24, "GPIOA"),
              ("src/platform/input.cpp", 43, "Relative"), ("include/openosc/board/zt706s.hpp", 10, "Port::A, 6")]),
            ("External NOR flash", "SPI4, with a chip select that the firmware sets itself",
             "PE2, PE5 and PE6; chip select PE4",
             [("src/storage/spi_bus.cpp", 21, "GPIO_PIN_2 | GPIO_PIN_5 | GPIO_PIN_6"), ("src/storage/spi_bus.cpp", 25, "GPIOE"),
              ("src/storage/spi_bus.cpp", 26, ("GPIOE", "GPIO_PIN_4")), ("src/storage/spi_bus.cpp", 36, "SPI_NSS_SOFT")]),
            ("Charging and the cell", "ADC1 for the cell; two status inputs",
             "cell PC4; charge status PC6; external power PC9",
             [("src/platform/battery_monitor.cpp", 21, "GPIO_PIN_4"), ("src/platform/battery_monitor.cpp", 22, "GPIOC"),
              ("src/platform/battery_monitor.cpp", 8, "GPIO_PIN_9"), ("src/platform/battery_monitor.cpp", 14, "GPIOC"),
              ("include/openosc/board/zt706s.hpp", 11, "Port::C, 6")]),
            ("USB", "USB OTG (the OTG1 HS core, built-in PHY)",
             "PA11 and PA12",
             [("src/usb/pcd_init.cpp", 20, "GPIO_PIN_11 | GPIO_PIN_12"), ("src/usb/pcd_init.cpp", 24, "GPIOA"),
              ("src/usb/pcd_init.cpp", 35, "PCD_PHY_EMBEDDED")]),
        ],
    },
}
LEGEND = [
    "A solid outline is a part that the source names. A dashed outline is a function that the source names without a part.",
    "A solid line is a link the source sets up. A dashed line is stated too, but what it does electrically is not.",
    "An arrowhead shows which way the source moves data. Pin names are in the table under the drawing.",
]


def facts(board):
    if board["id"] not in FIRMWARE:
        raise SystemExit(f"blocks: there is no block diagram of the {board['label']}: nobody has read its pins from "
                         f"the firmware ({', '.join(FIRMWARE)} have one)")
    return FIRMWARE[board["id"]]


def cites(diagram):
    """Every cite of the diagram, in order, once."""
    found = []
    for box in diagram["boxes"].values():
        found += box[7]
    for link in diagram["links"]:
        found += link[8]
    for row in diagram["table"]:
        found += row[3]
    return list(dict.fromkeys(found))


def source_files(diagram):
    """The files the drawing rests on, as the caption names them: the source's, then the wiki's."""
    names = []
    for path, _, _ in cites(diagram):
        name = path.removeprefix("wiki:") if path.startswith("wiki:") else Path(path).name
        names.append(("wiki: " if path.startswith("wiki:") else "") + name)
    return list(dict.fromkeys(sorted(names, key=lambda item: (item.startswith("wiki"), item))))


def check(diagram, firmware, wiki):
    """Each cited line must say what it is cited for. A mismatch stops the build: the source changed."""
    problems, lines = [], {}
    for path, number, words in cites(diagram):
        place = (wiki / path.removeprefix("wiki:")) if path.startswith("wiki:") else (firmware / path)
        if place not in lines:
            lines[place] = place.read_text(errors="replace").split("\n") if place.exists() else None
        if lines[place] is None:
            problems.append(f"{path}: the file is not in the checkout")
            continue
        if not 1 <= number <= len(lines[place]):
            problems.append(f"{path}:{number}: the file has {len(lines[place])} lines")
            continue
        pieces = [words] if isinstance(words, str) else list(words)
        missing = [piece for piece in pieces if piece not in lines[place][number - 1]]
        if missing:
            problems.append(f"{path}:{number}: no longer reads {missing!r}; it reads: {lines[place][number - 1].strip()[:90]!r}")
    if problems:
        raise SystemExit("blocks: the source no longer says what tools/blocks.py cites it for; read it again, move the "
                         "cite, and check the table and the labels:\n  " + "\n  ".join(problems))


def arrow(point, toward):
    """An arrowhead at `point`, on the line that comes from `toward`."""
    (x, y), (px, py) = point, toward
    length = max(((x - px) ** 2 + (y - py) ** 2) ** 0.5, 0.001)
    ux, uy = (x - px) / length, (y - py) / length
    bx, by = x - ux * ARROW, y - uy * ARROW
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - uy * ARROW / 2.2:.1f},{by + ux * ARROW / 2.2:.1f} '
            f'{bx + uy * ARROW / 2.2:.1f},{by - ux * ARROW / 2.2:.1f}" fill="{INK}"/>')


def line(points, first, last, dashed):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    style = ' stroke-dasharray="5 3"' if dashed else ""
    out = f'<path d="{d}" stroke="{INK}" stroke-width="1.4" fill="none"{style}/>'
    if first:
        out += arrow(points[0], points[1])
    if last:
        out += arrow(points[-1], points[-2])
    return out


def box(entry):
    x, y, w, h, words, kind, small, _ = entry
    fill = {"processor": "#e3e8ee", "part": "#ffffff", "function": "#ffffff"}[kind]
    dash = ' stroke-dasharray="6 3"' if kind == "function" else ""
    width = 2.2 if kind == "processor" else 1.5
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="{width}"{dash}/>']
    size = 13 if kind == "processor" else 11.5
    count = len(words) + (0.8 * len(small))
    top = y + h / 2 - (count - 1) * size * 0.58 + size * 0.32
    if kind == "processor":
        top = y + 30
    out.append(text(x + w / 2, top, words, size=size, weight=700))
    if small:
        below = top + (len(words) - 1) * size * 1.15 + size * 1.25
        out.append(text(x + w / 2, below, small, size=9.5, fill=MUTED))
    return "".join(out)


def svg(board):
    diagram = facts(board)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">']
    for link in diagram["links"]:
        _, _, points, first, last, dashed, _, labels, _ = link
        out.append(line(points, first, last, dashed))
    for entry in diagram["boxes"].values():
        out.append(box(entry))
    for link in diagram["links"]:
        for x, y, words, anchor in link[7]:
            out.append(text(x, y, words, size=11, anchor=anchor, fill=INK))
    top = 536
    out.append(f'<line x1="10" y1="{top - 14}" x2="{WIDTH - 10}" y2="{top - 14}" stroke="{RULE}" stroke-width="1"/>')
    out.append(text(10, top, LEGEND, size=10.5, anchor="start", fill=MUTED))
    out.append("</svg>")
    return "".join(out)


def alt(board):
    diagram = facts(board)
    names = diagram["names"]
    sentences = []
    for a, b, _, first, last, dashed, words, _, _ in diagram["links"]:
        both = first and last
        join = f"{names[a]} and {names[b]}, both ways" if both else f"{names[a]} to {names[b]}"
        sentences.append(f"{join[0].upper()}{join[1:]}: {words}{', drawn dashed' if dashed else ''}.")
    return (f"A block diagram of how the firmware connects the processor to the other blocks of the {board['label']}. "
            f"In the middle is {names['processor']}. Along the top is {names['control']}, with a line down to each block "
            "that its bits reach. Links: " + " ".join(sentences) + " The connectors at the edge of the case are not drawn.")


def table(board):
    """The table under the drawing, as markdown: how the firmware connects the processor to each block. The source
    column names files only: the lines are in the cites above, where check() reads them on every build."""
    diagram = facts(board)
    rows = ["| Block | Link | Processor pins | Source |", "|---|---|---|---|"]
    for block, link, pins, found in diagram["table"]:
        names = list(dict.fromkeys(Path(path.removeprefix("wiki:")).name for path, _, _ in found))
        rows.append(f"| {block} | {link} | {pins} | " + ", ".join(f"`{name}`" for name in names) + " |")
    return "\n".join(rows)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "zt706s"
    import openosc

    board = yaml.safe_load((REPO / "boards" / f"{name}.yml").read_text())
    board.setdefault("id", name)
    check(facts(board), openosc.root(), openosc.wiki())
    out = REPO / "build" / f"blocks-{name}.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg(board))
    print(out)
    print(alt(board))
    print(table(board))
    print(", ".join(source_files(facts(board))))
