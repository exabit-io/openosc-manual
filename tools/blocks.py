#!/usr/bin/env python3
"""Our own block diagram of how the processor of an instrument is joined to the other blocks.

  python3 tools/blocks.py zt706s              # checks every source line below, writes build/blocks-zt706s.svg
  python3 tools/blocks.py zt706s --fit        # also measures every line of words against its box, in the page's font
  python3 tools/blocks.py zt706s --board-file F.yml   # draw from another copy of the board file (to try readings)

What this draws, and how far it goes (R28). A line of the drawing rests on one of three things, and is drawn in the
style that says which:

  * stated by the firmware: a solid line. Every box and every line of this kind carries `cite`: the file and the
    line of the firmware's source (or of the wiki) that states it, and a piece of text that must be on that line.
    The checkout the manual is built against is read each time (check()), and the build stops when a cited line no
    longer says what it was cited for: the firmware moved, and whoever updates the pin reads the source again.
  * traced on a photograph: a dashed line. It comes from `board.inside.traced`, which says in words which joints we
    followed by eye on photographs of one board. Nothing was measured.
  * measured with a second meter: a double line. It is drawn only when the key of `board.inside.measured` that
    holds the reading is not null (a null key is a reading nobody has taken), and then in the shape the reading
    gives: true (a beep on continuity; for the three joints of the current path, joined by the reading on ohms
    beside it, `current_paths_how`) or a number of ohms. A reading this tool does not know how to read stops the build.

A line that ends in an open circle is where the tracing stopped (`board.inside.traced.not_followed`): nothing is
claimed beyond it. A connector at the edge of the case is drawn only where a photograph traced it.

Lead numbers. Each processor lead named in a box is printed with its number in ST's 100-lead package, read from
`board.inside.pins` (the rows senior-a typed from ST's data sheet DS13196 Rev 7, Table 7). A board file without that
block draws the names alone. A lead the drawing names that `pins` does not have stops the build.

Words in the drawing follow R25a: a block is called what the source calls it. The processor is "as the firmware is
built"; the ADC is named in a comment and in the wiki and was not seen; a block the source names only by what it
does (the front end, the generator module, the power hold, the control word) has a dashed outline.

Like tools/front.py this writes the SVG into the page itself ({{ blocks("caption") }}), where it takes the page's
typeface. A caption names the kind of source in words, never its files (the project lead's rule): the files are in the section's sources line, and `source_files` lists them for a reader of this tool.
"""
import html
from pathlib import Path
import re
import sys

import yaml

from front import INK, MUTED, RULE, WASH, text

REPO = Path(__file__).resolve().parents[1]
WIDTH = 1000
ARROW = 7
TITLE, ROW, SMALL = 15.5, 13.5, 12.5      # the sizes of type, in drawing units (the page scales the drawing to its width)
TL, RL = 19, 16.6                       # line heights of a title and of a row
PAD = 9

# The firmware says PC2 and PC3; ST's table names those leads PC2_C and PC3_C (a switch inside the processor joins them).
ALIAS = {"PC2": "PC2_C", "PC3": "PC3_C"}


def S(path, line, words):
    return (path, line, words)


# A cite is (file, line, text that the line must contain). A file is relative to the firmware checkout, or
# "wiki:Name.md" for the wiki's checkout. `text` may be a tuple: every piece must be on the line.
# A card is (id): x, width, kind, words of the title, small words under it, rows, cites of the card as a whole.
# kind: processor, part (the source names a part), function (the source names only what it does), seen (a part
# that we saw on the board: a jack, a fuse). A row is (words, cites): "{PB12,PB13}" is the leads, with their
# numbers; "{PD0-PD7}" a run of leads; "*words*" is set bold; "\n" starts a continuation line.
CARDS = {
    "inputs": dict(
        kind="function", title=["CH1 and CH2 inputs"], sub=[],
        rows=[("the oscilloscope's two channels", [S("src/acquisition/frontend.cpp", 97, "coupling[0]"),
                                                    S("src/acquisition/frontend.cpp", 98, "coupling[1]")])]),
    "control": dict(
        kind="function", title=["control word"], sub=[],
        rows=[("a register loaded with a 16-bit word, one bit at a\ntime, most significant bit first",
               [S("src/platform/control_latch.cpp", 9, "external shift clock"),
                S("src/platform/control_latch.cpp", 31, "GPIO_PIN_1 | GPIO_PIN_3 | GPIO_PIN_7"),
                S("src/platform/control_latch.cpp", 40, "bit >= 0")]),
              ("GPIOE, driven by software: {PE1} data, {PE7} shift clock,\n{PE3} one pulse after the sixteenth bit",
               [S("src/platform/control_latch.cpp", 31, "GPIO_PIN_1 | GPIO_PIN_3 | GPIO_PIN_7"),
                S("src/platform/control_latch.cpp", 42, "GPIO_PIN_1"), S("src/platform/control_latch.cpp", 44, "GPIO_PIN_7"),
                S("src/platform/control_latch.cpp", 48, "GPIO_PIN_3")]),
              ("bit 12 holds the power on: set at start, cleared at power-off",
               [S("include/openosc/board/zt706s.hpp", 17, "power hold"), S("include/openosc/board/zt706s.hpp", 18, "0x1000"),
                S("src/platform/control_latch.cpp", 20, "holdPowerAtBoot"), S("src/platform/power.cpp", 53, "ControlLatch::write(0)")])]),
    "frontend": dict(
        kind="function", title=["front end"], sub=[],
        rows=[("relays and coupling, set by the control word", [S("include/openosc/acquisition/frontend.hpp", 42, "relays, coupling"),
                                                                S("src/acquisition/frontend.cpp", 94, "ControlLatch::write(scopeWord_")]),
              ("*DAC1* · {PA4} · trigger level", [S("src/acquisition/frontend.cpp", 116, "DAC1->DHR12R1"),
                                                  S("src/acquisition/frontend.cpp", 110, "GPIO_PIN_4")]),
              ("*TIM8* PWM · {PA7}, {PC8} · offsets", [S("src/acquisition/frontend.cpp", 55, ("GPIOA", "GPIO_PIN_7")),
                                                       S("src/acquisition/frontend.cpp", 56, ("GPIOC", "GPIO_PIN_8")),
                                                       S("src/acquisition/frontend.cpp", 99, "TIM8->CCR1")]),
              ("*outputs* · {PC12} CH1, {PB5} CH2 · coupling", [S("src/acquisition/frontend.cpp", 97, ("GPIOC", "GPIO_PIN_12")),
                                                              S("src/acquisition/frontend.cpp", 98, ("GPIOB", "GPIO_PIN_5"))]),
              ("*output* · {PE8} · high while a channel is on", [S("src/acquisition/frontend.cpp", 96, "GPIO_PIN_8")]),
              ("*EXTI* · {PA15} CH1, {PE0} CH2 · comparators", [S("src/acquisition/trigger_gate.cpp", 67, "PE0, CH2"),
                                                                        S("src/acquisition/trigger_gate.cpp", 68, "PA15, CH1")])]),
    "adc": dict(
        kind="part", title=["ADC (MXT2088)"], sub=["named in the source and the wiki; not seen on the board"],
        rows=[("*GPIOD* · {PD0-PD7} CH1,\n{PD8-PD15} CH2 · read by DMA", [S("src/acquisition/capture.cpp", 174, "GPIO_PIN_All"),
                                                                        S("src/acquisition/capture.cpp", 175, "GPIOD"),
                                                                        S("src/acquisition/capture.cpp", 240, "GPIOD bits 0-7 are CH1, 8-15 CH2")]),
              ("*TIM1* clocks · {PE9}, {PA10} · one clock for\neach converter", [S("src/acquisition/adc_clock.cpp", 45, ("GPIOE,GPIO_PIN_9", "GPIOA,GPIO_PIN_10")),
                                                                              S("src/acquisition/adc_clock.cpp", 24, "Both ADC clocks (CH1 and CH3)")]),
              ("sample clock per channel: core clock divided by\n2, 2 or 4: 100, 140 or 90 million a second", [S("include/openosc/settings/run_mode.hpp", 44, "200000000, 80, 2, 5"),
                                                                                                    S("include/openosc/settings/run_mode.hpp", 33, "MXT2088")])]),
    "dmm": dict(
        kind="part", title=["meter chip"], sub=["the source's DMM controller, DTM0660"],
        rows=[("*UART5* · {PB12}, {PB13}\npull-up on both · 9600 baud", [S("src/measurement/dmm/uart_dma.cpp", 33, "GPIO_PIN_12 | GPIO_PIN_13"),
                                                                       S("src/measurement/dmm/uart_dma.cpp", 37, "GPIO_AF14_UART5"),
                                                                       S("src/measurement/dmm/uart_dma.cpp", 35, "GPIO_PULLUP"),
                                                                       S("src/measurement/dmm/uart_dma.cpp", 55, "9600")]),
              ("packets of 18 bytes", [S("include/openosc/measurement/dmm/packet.hpp", 8, "Bytes = 18")]),
              ("supply: control word bit 13", [S("src/acquisition/frontend.cpp", 13, "1U << 13"),
                                               S("src/acquisition/frontend.cpp", 147, "MeterPower")])]),
    "generator": dict(
        kind="function", title=["generator module"], sub=[],
        rows=[("*USART3* · {PC10} send, {PC11}\nreceive · pull-up · 9600 baud", [S("include/openosc/board/zt706s.hpp", 13, "PC10 TX / PC11 RX"),
                                                                              S("src/generator/module_output.cpp", 74, "GPIO_PIN_10 | GPIO_PIN_11"),
                                                                              S("src/generator/module_output.cpp", 28, "BaudRate = 9600")]),
              ("one 512-byte frame for each setting; the\nmodule answers with a checksum byte", [S("include/openosc/generator/frame_codec.hpp", 9, "Bytes = 512"),
                                                                                              S("include/openosc/generator/module_link.hpp", 10, "checksum byte")]),
              ("control word bit 10: in every scope word, and in\nthe meter word until the output is confirmed off; not\ntaken out while the meter chip is starting", [S("src/instrument/poll.cpp", 17, "meterStarting()"),
                                                                                         S("include/openosc/board/zt706s.hpp", 21, "1u << 10"),
                                                                                         S("src/acquisition/frontend.cpp", 84, "word = 0x1600"),
                                                                                         S("include/openosc/generator/control_bits.hpp", 10, "offConfirmed ? 0"),
                                                                                         S("include/openosc/board/zt706s.hpp", 20, "Electrical role not established")]),
              ("{PE10} low, with a pull-up, while it runs;\nwhat it joins is not known", [S("src/platform/board.cpp", 84, "Factory main drives PE10 high"),
                                                                                         S("src/platform/board.cpp", 85, "The external circuit is unknown")])]),
    "display": dict(
        kind="function", title=["display"], sub=[],
        rows=[("*LTDC* · 18 leads, in the table below", [S("src/display/panel.cpp", 28, ("GPIOA", "GPIO_PIN_3 | GPIO_PIN_5 | GPIO_PIN_9")),
                                                         S("src/display/panel.cpp", 31, ("GPIOB", "GPIO_PIN_8 | GPIO_PIN_9 | GPIO_PIN_10 | GPIO_PIN_11 | GPIO_PIN_15")),
                                                         S("src/display/panel.cpp", 34, ("GPIOE", "GPIO_PIN_11 | GPIO_PIN_12 | GPIO_PIN_13 | GPIO_PIN_14 | GPIO_PIN_15"))]),
              ("320 × 240 pixels of 16 bits (RGB565), read from\na frame buffer in memory", [S("include/openosc/display/display.hpp", 6, "Width = 320, Height = 240"),
                                                                                              S("src/display/panel.cpp", 84, "LTDC_PIXEL_FORMAT_RGB565")]),
              ("{PC13} low for 50 ms, then high, before the\ndisplay is set up", [S("src/display/panel.cpp", 38, ("GPIOC", "GPIO_PIN_13", "RESET")),
                                                                                  S("src/display/panel.cpp", 39, "delay(50)"),
                                                                                  S("src/display/panel.cpp", 40, ("GPIOC", "GPIO_PIN_13", "SET"))])]),
    "backlight": dict(
        kind="function", title=["backlight"], sub=[],
        rows=[("*TIM15* channel 1N · {PA1} · 1 kHz", [S("src/platform/power.cpp", 23, "GPIO_PIN_1"), S("src/platform/power.cpp", 28, "PA1 AF4"),
                                                      S("src/platform/power.cpp", 14, "1 kHz")]),
              ("brightness = how long each period is high:\nthe setting in percent times 10, out of 1000", [S("src/platform/power.cpp", 11, "percent > 100 ? 100 : percent) * 10")])]),
    "keys": dict(
        kind="function", title=["keys"], sub=[],
        rows=[("*12 inputs* · pull-up · a pressed key reads low\n{PA0}, {PA2}, {PB2}, {PB3},\n{PB4}, {PB6}, {PB7}, {PB14},\n{PC1}, {PC2}, {PC3}, {PC5}",
               [S("src/platform/input.cpp", 21, "GPIO_PULLUP"), S("src/platform/input.cpp", 22, "GPIO_PIN_1 | GPIO_PIN_2 | GPIO_PIN_3 | GPIO_PIN_5"),
                S("src/platform/input.cpp", 24, "GPIO_PIN_3 | GPIO_PIN_4 | GPIO_PIN_6 | GPIO_PIN_7 | GPIO_PIN_14"),
                S("src/platform/input.cpp", 27, "GPIO_PIN_2"), S("src/platform/input.cpp", 29, "GPIO_PIN_0 | GPIO_PIN_2"),
                S("src/platform/input.cpp", 37, "!(c & GPIO_PIN_2)")]),
              ("*REL and power* · {PA6} · no pull, reads high\nwhen pressed", [S("include/openosc/board/zt706s.hpp", 10, "Port::A, 6"),
                                                                              S("src/platform/power.cpp", 34, "without pull"),
                                                                              S("src/platform/power.cpp", 45, "Active high")])]),
    "cell": dict(
        kind="function", title=["the cell's voltage"], sub=[],
        rows=[("*ADC1* channel 4 · {PC4} · 12 bits, every 100 ms,\nthrough \"the factory's divider scale\" (the source)", [S("src/platform/battery_monitor.cpp", 21, "GPIO_PIN_4"),
                                                                                                        S("src/platform/battery_monitor.cpp", 23, "ADC1"),
                                                                                                        S("src/platform/battery_monitor.cpp", 26, "ADC_RESOLUTION_12B"),
                                                                                                        S("src/platform/battery_monitor.cpp", 56, "now+100"),
                                                                                                        S("include/openosc/power/battery.hpp", 14, "PC4 through the factory's divider scale")])]),
    "charger": dict(
        kind="function", title=["charger and supply status"], sub=[],
        rows=[("*input* · {PC6} · charge status, no pull", [S("src/platform/battery_monitor.cpp", 7, "ChargeMask"), S("src/platform/battery_monitor.cpp", 13, "ExternalMask|ChargeMask"),
                                                            S("include/openosc/board/zt706s.hpp", 11, "Port::C, 6")]),
              ("*input* · {PC9} · external power, no pull; the\nsource says \"not proven VBUS\"", [S("src/platform/battery_monitor.cpp", 8, "not proven VBUS"),
                                                                                             S("src/platform/battery_monitor.cpp", 13, "GPIO_NOPULL")])]),
    "usb": dict(
        kind="function", title=["USB"], sub=[],
        rows=[("*USB1 OTG HS* · {PA11}, {PA12} · the processor's\nown transceiver", [S("src/usb/pcd_init.cpp", 21, "GPIO_PIN_11 | GPIO_PIN_12"),
                                                                                    S("src/usb/pcd_init.cpp", 24, "GPIO_AF10_OTG1_HS"),
                                                                                    S("src/usb/pcd_init.cpp", 42, "PCD_PHY_EMBEDDED")])]),
    "nor": dict(
        kind="function", title=["external NOR flash"], sub=[],
        rows=[("*SPI4* · {PE2}, {PE5}, {PE6} · clock idles high,\ndata on the second edge, 8 bits", [S("src/storage/spi_bus.cpp", 24, "GPIO_PIN_2 | GPIO_PIN_5 | GPIO_PIN_6"),
                                                                                                        S("src/storage/spi_bus.cpp", 27, "GPIO_AF5_SPI4"),
                                                                                                        S("src/storage/spi_bus.cpp", 37, "SPI_POLARITY_HIGH"),
                                                                                                        S("src/storage/spi_bus.cpp", 38, "SPI_PHASE_2EDGE")]),
              ("chip select {PE4}, set by the firmware itself", [S("src/storage/spi_bus.cpp", 29, ("GPIOE", "GPIO_PIN_4")),
                                                                S("src/storage/spi_bus.cpp", 39, "SPI_NSS_SOFT")]),
              ("clock: 64 MHz divided by 8 (by 16 in Recovery)", [S("src/storage/spi_bus.cpp", 17, "Fixed64 MHz"), S("src/storage/spi_bus.cpp", 41, "PRESCALER_8"),
                                                       S("src/storage/spi_bus.cpp", 43, "PRESCALER_16")])]),
    "processor": dict(
        kind="processor", title=["processor", "(STM32H7B0, as the", "firmware is built)"], sub=[],
        rows=[("clock: an outside\noscillator, 25 MHz,\nswitched on (HSE)",
               [S("src/platform/clocks.cpp", 28, "RCC_HSE_ON"), S("platformio.ini", 21, "HSE_VALUE=25000000U")]),
              ("its leads, by ST's data\nsheet: {PH0}, {PH1}.\nNo source names a\ncrystal or says what\nis on them",
               [S("boards/zt706s.json", 5, "stm32h7b0vbt6"), S("platformio.ini", 19, "STM32H7B0xx")])]),
}

# The table under the drawing keeps every lead the drawing names, and the leads of a box that the drawing sends to the
# table (the display's eighteen). Each row: block, peripheral, the leads, and the cites that set them.
TABLE = [
    ("Front end", "DAC1, the trigger level", ["PA4"],
     [S("src/acquisition/frontend.cpp", 110, "GPIO_PIN_4"), S("src/acquisition/frontend.cpp", 112, "GPIOA"), S("src/acquisition/frontend.cpp", 116, "DAC1->DHR12R1")]),
    ("Front end", "TIM8 PWM, the offsets", ["PA7", "PC8"],
     [S("src/acquisition/frontend.cpp", 55, ("GPIOA", "GPIO_PIN_7")), S("src/acquisition/frontend.cpp", 56, ("GPIOC", "GPIO_PIN_8"))]),
    ("Front end", "outputs, coupling (CH1, CH2) and enable", ["PC12", "PB5", "PE8"],
     [S("src/acquisition/frontend.cpp", 97, ("GPIOC", "GPIO_PIN_12")), S("src/acquisition/frontend.cpp", 98, ("GPIOB", "GPIO_PIN_5")),
      S("src/acquisition/frontend.cpp", 96, "GPIO_PIN_8")]),
    ("Front end", "EXTI, the trigger comparators (CH1, CH2)", ["PA15", "PE0"],
     [S("src/acquisition/trigger_gate.cpp", 67, "PE0, CH2"), S("src/acquisition/trigger_gate.cpp", 68, "PA15, CH1")]),
    ("ADC", "GPIOD, the data: CH1 on PD0 to PD7, CH2 on PD8 to PD15", ["PD0-PD15"],
     [S("src/acquisition/capture.cpp", 174, "GPIO_PIN_All"), S("src/acquisition/capture.cpp", 175, "GPIOD"),
      S("src/acquisition/capture.cpp", 240, "GPIOD bits 0-7 are CH1, 8-15 CH2")]),
    ("ADC", "TIM1, the two clocks", ["PE9", "PA10"],
     [S("src/acquisition/adc_clock.cpp", 45, ("GPIOE,GPIO_PIN_9", "GPIOA,GPIO_PIN_10"))]),
    ("Meter chip", "UART5", ["PB12", "PB13"],
     [S("src/measurement/dmm/uart_dma.cpp", 33, "GPIO_PIN_12 | GPIO_PIN_13"), S("src/measurement/dmm/uart_dma.cpp", 38, "GPIOB")]),
    ("Generator module", "USART3: send, receive", ["PC10", "PC11"],
     [S("include/openosc/board/zt706s.hpp", 13, "PC10 TX / PC11 RX"), S("src/generator/module_output.cpp", 74, "GPIO_PIN_10 | GPIO_PIN_11"),
      S("src/generator/module_output.cpp", 76, "GPIOC")]),
    ("Generator module", "an output, low in generator mode", ["PE10"],
     [S("src/platform/board.cpp", 87, "GPIO_PIN_10"), S("src/platform/board.cpp", 85, "The external circuit is unknown")]),
    ("Control word", "GPIOE, driven by software: data, shift clock, latch pulse", ["PE1", "PE7", "PE3"],
     [S("src/platform/control_latch.cpp", 31, "GPIO_PIN_1 | GPIO_PIN_3 | GPIO_PIN_7"), S("src/platform/control_latch.cpp", 37, "GPIOE")]),
    ("Display", "LTDC", ["PA3", "PA5", "PA8", "PA9", "PB0", "PB1", "PB8", "PB9", "PB10", "PB11", "PB15", "PC0", "PC7", "PE11", "PE12", "PE13", "PE14", "PE15"],
     [S("src/display/panel.cpp", 28, ("GPIOA", "GPIO_PIN_3 | GPIO_PIN_5 | GPIO_PIN_9")), S("src/display/panel.cpp", 29, ("GPIOA", "GPIO_PIN_8")),
      S("src/display/panel.cpp", 30, ("GPIOB", "GPIO_PIN_0 | GPIO_PIN_1")),
      S("src/display/panel.cpp", 31, ("GPIOB", "GPIO_PIN_8 | GPIO_PIN_9 | GPIO_PIN_10 | GPIO_PIN_11 | GPIO_PIN_15")),
      S("src/display/panel.cpp", 32, ("GPIOC", "GPIO_PIN_0")), S("src/display/panel.cpp", 33, ("GPIOC", "GPIO_PIN_7")),
      S("src/display/panel.cpp", 34, ("GPIOE", "GPIO_PIN_11 | GPIO_PIN_12 | GPIO_PIN_13 | GPIO_PIN_14 | GPIO_PIN_15"))]),
    ("Display", "a lead the firmware drives by hand", ["PC13"],
     [S("src/display/panel.cpp", 38, ("GPIOC", "GPIO_PIN_13", "RESET")), S("src/display/panel.cpp", 39, "delay(50)"), S("src/display/panel.cpp", 40, ("GPIOC", "GPIO_PIN_13", "SET"))]),
    ("Backlight", "TIM15 channel 1N", ["PA1"],
     [S("src/platform/power.cpp", 23, "GPIO_PIN_1"), S("src/platform/power.cpp", 25, "GPIOA"), S("src/platform/power.cpp", 28, "PA1 AF4")]),
    ("Keys", "12 inputs", ["PA0", "PA2", "PB2", "PB3", "PB4", "PB6", "PB7", "PB14", "PC1", "PC2", "PC3", "PC5"],
     [S("src/platform/input.cpp", 22, "GPIO_PIN_1 | GPIO_PIN_2 | GPIO_PIN_3 | GPIO_PIN_5"),
      S("src/platform/input.cpp", 24, "GPIO_PIN_3 | GPIO_PIN_4 | GPIO_PIN_6 | GPIO_PIN_7 | GPIO_PIN_14"),
      S("src/platform/input.cpp", 27, "GPIO_PIN_2"), S("src/platform/input.cpp", 29, "GPIO_PIN_0 | GPIO_PIN_2"), S("src/platform/input.cpp", 30, "GPIOA")]),
    ("Keys", "REL and the power key, one lead", ["PA6"],
     [S("include/openosc/board/zt706s.hpp", 10, "Port::A, 6"), S("src/platform/power.cpp", 34, "power key")]),
    ("The cell", "ADC1, channel 4", ["PC4"],
     [S("src/platform/battery_monitor.cpp", 21, "GPIO_PIN_4"), S("src/platform/battery_monitor.cpp", 22, "GPIOC"), S("src/platform/battery_monitor.cpp", 23, "ADC1")]),
    ("Charger and supply status", "two inputs: charge status, external power", ["PC6", "PC9"],
     [S("src/platform/battery_monitor.cpp", 8, "GPIO_PIN_9"), S("src/platform/battery_monitor.cpp", 14, "GPIOC"), S("include/openosc/board/zt706s.hpp", 11, "Port::C, 6")]),
    ("USB", "USB1 OTG HS", ["PA11", "PA12"],
     [S("src/usb/pcd_init.cpp", 21, "GPIO_PIN_11 | GPIO_PIN_12"), S("src/usb/pcd_init.cpp", 25, "GPIOA")]),
    ("External flash", "SPI4", ["PE2", "PE5", "PE6"],
     [S("src/storage/spi_bus.cpp", 24, "GPIO_PIN_2 | GPIO_PIN_5 | GPIO_PIN_6"), S("src/storage/spi_bus.cpp", 28, "GPIOE")]),
    ("External flash", "chip select, set by the firmware", ["PE4"],
     [S("src/storage/spi_bus.cpp", 29, ("GPIOE", "GPIO_PIN_4")), S("src/storage/spi_bus.cpp", 39, "SPI_NSS_SOFT")]),
    ("Processor", "the outside oscillator, 25 MHz (by ST's data sheet)", ["PH0", "PH1"],
     [S("src/platform/clocks.cpp", 28, "RCC_HSE_ON"), S("platformio.ini", 21, "HSE_VALUE=25000000U")]),
]

# Links of the drawing that rest on the firmware and are not a row of a card: (a, b, what it says for the alt text, cites).
SIDE_LINKS = {
    "control-frontend": ("the control word", "the front end", "the range, channel and interleave bits",
                         [S("src/acquisition/frontend.cpp", 94, "ControlLatch::write(scopeWord_"), S("include/openosc/acquisition/frontend.hpp", 57, "relay switches"),
                          S("include/openosc/acquisition/frontend.hpp", 46, "InterleaveBits")]),
    "control-dmm": ("the control word", "the meter chip", "its supply bit, bit 13",
                    [S("src/acquisition/frontend.cpp", 147, "MeterPower"), S("include/openosc/acquisition/frontend.hpp", 50, "meter's supply")]),
    "control-generator": ("the control word", "the generator module", "bit 10, whose electrical role is not established",
                          [S("include/openosc/board/zt706s.hpp", 21, "1u << 10"), S("include/openosc/board/zt706s.hpp", 20, "Electrical role not established"),
                           S("include/openosc/generator/control_bits.hpp", 9, "module's output disappeared")]),
    "processor-control": ("the processor", "the control word", "shifted out, sixteen bits",
                          [S("src/platform/control_latch.cpp", 25, "void ControlLatch::write"), S("src/platform/control_latch.cpp", 40, "bit >= 0")]),
    "inputs-frontend": ("the CH1 and CH2 inputs", "the front end", "analog, one coupling setting for each",
                        [S("src/acquisition/frontend.cpp", 97, "coupling[0]"), S("src/acquisition/frontend.cpp", 98, "coupling[1]")]),
    "frontend-adc": ("the front end", "the ADC", "analog",
                     [S("include/openosc/acquisition/frontend.hpp", 43, "before the ADC sees")]),
}

# The measured keys of board.inside.measured that this drawing can show as a line, and between what:
# key -> (the two ends, words). Only the joints of the jack end; the keys that are not joints (ground_hole, gauge_v_for_cell,
# holes_v_on, holes_v_off, wireless_swd_row) are printed by the text, not drawn.
MEASURED_JOINTS = {
    "a_tab_to_fuse_clip": ("jack10", "fuse10", "the 10A jack's tab and the clip of its fuse"),
    "ma_tab_to_fuse_clip": ("jackma", "fuse600", "the mAuA jack's tab and the clip of its fuse"),
    "ma_fuse_to_com_ohms": ("fuse600", "jackcom", "the standing fuse's upper clip and the COM jack's tab"),
    "wire_end_to_com_tab": ("pad", "jackcom", "the bare wire's upper end and the COM jack's tab"),
    "spring_to_usb_shell": ("spring", "usbshell", "the cell holder's spring and the USB socket's metal shell"),
    "spring_to_shield": ("spring", "shield", "the cell holder's spring and the metal shield"),
    "spring_to_com_tab": ("spring", "jackcom", "the cell holder's spring and the COM jack's tab"),
    "spring_to_scope_ground": ("spring", "scopeground", "the cell holder's spring and the ground of the oscilloscope's sockets"),
    "spring_to_generator_ground": ("spring", "generatorground", "the cell holder's spring and the generator's ground terminal"),
}

# A joint read in ohms, kept as the text it is: "about 1.16 Ω" (the meter's own words for how close). For the three joints of the
# current path, read on ohms only (`current_paths_how`), true is joined and the ohms are in the key of the same name with _ohms added.
TEXT_OHMS = ("ma_fuse_to_com_ohms",)
BEEP_OHMS = {"a_tab_to_fuse_clip": "a_tab_to_fuse_clip_ohms", "ma_tab_to_fuse_clip": "ma_tab_to_fuse_clip_ohms",
             "wire_end_to_com_tab": "wire_end_to_com_tab_ohms"}

# Readings that are a beep (true) or no beep (false) on continuity, taken between more than two points at once. A no beep draws
# no line: it says the resistance was above that meter's threshold, not that the points are isolated (R13), and it is printed
# in the foot of the drawing. A beep on one of these would need a line this tool does not draw yet, and stops the build.
NOTE_ONLY = ("spring_to_jack_tabs", "spring_to_wire_end", "spring_to_fuse_clips", "usb_shell_to_shield", "usb_shell_to_scope_ground",
             "usb_shell_to_generator_ground")


# ---- words, leads ---------------------------------------------------------------------------------------------

def leads_of(board):
    """Lead name -> number (or list of numbers), from board.inside.pins; {} for a board file without it."""
    rows = (board.get("inside") or {}).get("pins") or []
    found = {row["name"]: row["lead"] for row in rows}
    for firmware_name, table_name in ALIAS.items():
        if table_name in found:
            found[firmware_name] = found[table_name]
    return found


def run_of(first, last):
    """PD0-PD7 -> ['PD0', ..., 'PD7']."""
    a, b = re.fullmatch(r"P([A-Z])(\d+)", first), re.fullmatch(r"P([A-Z])(\d+)", last)
    if not a or not b or a.group(1) != b.group(1) or int(a.group(2)) > int(b.group(2)):
        raise SystemExit(f"blocks: {first}-{last} is not a run of leads of one port")
    return [f"P{a.group(1)}{n}" for n in range(int(a.group(2)), int(b.group(2)) + 1)]


def names_in(token):
    return run_of(*token.split("-")) if "-" in token else [token]


def lead_words(token, leads):
    """'PD0-PD7' -> 'PD0–PD7 (81–88)'; 'PB12' -> 'PB12 (51)'; the name alone where the board file has no leads."""
    names = names_in(token)
    shown = f"{names[0]}–{names[-1]}" if len(names) > 1 else names[0]
    if not leads:
        return shown
    missing = [name for name in names if name not in leads]
    if missing:
        raise SystemExit(f"blocks: the drawing names lead {missing[0]} and board.inside.pins has no row for it")
    numbers = [leads[name] for name in names]
    if not all(isinstance(number, int) for number in numbers):
        raise SystemExit(f"blocks: {token} has more than one lead number; the drawing names single leads")
    if len(numbers) == 1:
        return f"{shown} ({numbers[0]})"
    ascending = all(b == a + 1 for a, b in zip(numbers, numbers[1:]))
    return f"{shown} ({numbers[0]}–{numbers[-1]})" if ascending else f"{shown} (" + ", ".join(map(str, numbers)) + ")"


PLACE = re.compile(r"\{([^}]+)\}")


def expand(words, leads):
    """The leads of one row of words: {PB12,PB13} -> PB12 (51), PB13 (52)."""
    return PLACE.sub(lambda found: ", ".join(lead_words(token.strip(), leads) for token in found.group(1).split(",")), words)


def placeholders(words):
    return [name for found in PLACE.findall(words) for token in found.split(",") for name in names_in(token.strip())]


def segments(line):
    """'*UART5* · PB12' -> [('UART5', True), (' · PB12', False)]."""
    out = []
    for index, piece in enumerate(line.split("*")):
        if piece:
            out.append((piece, index % 2 == 1))
    return out


# ---- the cards ------------------------------------------------------------------------------------------------

def card_lines(card, leads):
    """The lines of a card, each (kind, words): kind is title, sub or row; a row's continuation lines are 'cont'."""
    lines = [("title", words) for words in card["title"]] + [("sub", words) for words in card["sub"]]
    for words, _ in card["rows"]:
        for index, line in enumerate(expand(words, leads).split("\n")):
            lines.append(("row" if index == 0 else "cont", line))
    return lines


def card_height(card, leads):
    height = 2 * PAD
    for kind, _ in card_lines(card, leads):
        height += {"title": TL, "sub": SMALL * 1.35, "row": RL + 1.2, "cont": RL}[kind]
    return height


def row_y(card, leads, top, index):
    """The height, on the drawing, of the middle of the first line of row `index` of a card whose top edge is `top`."""
    y = top + PAD
    seen = -1
    for kind, _ in card_lines(card, leads):
        step = {"title": TL, "sub": SMALL * 1.35, "row": RL + 1.2, "cont": RL}[kind]
        if kind == "row":
            seen += 1
            if seen == index:
                return y + RL / 2 + 1
        y += step
    raise SystemExit(f"blocks: a card has no row {index}")


def draw_card(card, x, y, w, h, leads):
    kind = card["kind"]
    fill = {"processor": "#e3e8ee", "part": "#ffffff", "function": "#ffffff", "seen": WASH}[kind]
    dash = ' stroke-dasharray="6 3"' if kind == "function" else ""
    stroke = 2.2 if kind == "processor" else 1.5
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="{stroke}"{dash}/>']
    top = y + PAD
    for line_kind, words in card_lines(card, leads):
        step = {"title": TL, "sub": SMALL * 1.35, "row": RL + 1.2, "cont": RL}[line_kind]
        base = top + step * 0.72 if line_kind in ("title", "sub") else top + RL * 0.78
        if line_kind == "title":
            out.append(f'<text x="{x + PAD:.1f}" y="{base:.1f}" font-size="{TITLE}" font-weight="700" fill="{INK}">{html.escape(words)}</text>')
        elif line_kind == "sub":
            out.append(f'<text x="{x + PAD:.1f}" y="{base:.1f}" font-size="{SMALL}" fill="{MUTED}">{html.escape(words)}</text>')
        else:
            indent = 0 if line_kind == "row" else 9
            spans = "".join(f'<tspan font-weight="700">{html.escape(piece)}</tspan>' if bold else html.escape(piece)
                            for piece, bold in segments(words))
            out.append(f'<text x="{x + PAD + indent:.1f}" y="{base:.1f}" font-size="{ROW}" fill="{INK}" xml:space="preserve">{spans}</text>')
        top += step
    return "".join(out)


# ---- lines -----------------------------------------------------------------------------------------------------

def arrow(point, toward):
    """An arrowhead at `point`, on the line that comes from `toward`."""
    (x, y), (px, py) = point, toward
    length = max(((x - px) ** 2 + (y - py) ** 2) ** 0.5, 0.001)
    ux, uy = (x - px) / length, (y - py) / length
    bx, by = x - ux * ARROW, y - uy * ARROW
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - uy * ARROW / 2.2:.1f},{by + ux * ARROW / 2.2:.1f} '
            f'{bx + uy * ARROW / 2.2:.1f},{by - ux * ARROW / 2.2:.1f}" fill="{INK}"/>')


def line(points, basis, first=False, last=False):
    """basis: firmware (solid), traced (dashed), measured (double)."""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    if basis == "traced":
        out = f'<path d="{d}" stroke="{INK}" stroke-width="1.8" fill="none" stroke-dasharray="7 4"/>'
    elif basis == "measured":
        out = (f'<path d="{d}" stroke="{INK}" stroke-width="5.2" fill="none"/>'
               f'<path d="{d}" stroke="#ffffff" stroke-width="2" fill="none"/>')
    else:
        out = f'<path d="{d}" stroke="{INK}" stroke-width="1.6" fill="none"/>'
    if first:
        out += arrow(points[0], points[1])
    if last:
        out += arrow(points[-1], points[-2])
    return out


def open_end(point):
    x, y = point
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>'


def words_at(x, y, words, anchor="start", size=SMALL, fill=INK, weight=400):
    lines = words if isinstance(words, list) else [words]
    return "".join(f'<text x="{x:.1f}" y="{y + index * size * 1.25:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
                   f'fill="{fill}">{html.escape(piece)}</text>' for index, piece in enumerate(lines))


# ---- the drawing ------------------------------------------------------------------------------------------------
# The geometry. The left column is the analog chain and what the processor shows and reads; the right column is the
# links to other parts; the processor stands between them as one tall box, so that every line is straight.

LEFT_X, LEFT_W = 14, 352
HUB_X, HUB_W = 396, 208
RIGHT_X, RIGHT_W = 634, 352
CONTROL_X, CONTROL_W = 262, 476
INPUTS_W = 214
LANE_X = 994
SPACE = 12          # between two cards of a column

LEFT = ["frontend", "adc", "display", "backlight", "keys"]
RIGHT = ["dmm", "generator", "cell", "charger", "usb", "nor"]

# The lines between a row of a card and the processor: card, row, which way the source moves data or drives the lead
# ("out": the processor drives it; "in": the processor reads it; "both").
ROWLINES = [
    ("frontend", 1, "out"), ("frontend", 2, "out"), ("frontend", 3, "out"), ("frontend", 4, "out"), ("frontend", 5, "in"),
    ("adc", 0, "in"), ("adc", 1, "out"),
    ("dmm", 0, "both"),
    ("generator", 0, "both"), ("generator", 3, "out"),
    ("display", 0, "out"), ("display", 2, "out"),
    ("backlight", 0, "out"),
    ("keys", 0, "in"), ("keys", 1, "in"),
    ("cell", 0, "in"),
    ("charger", 0, "in"), ("charger", 1, "in"),
    ("usb", 0, "both"),
    ("nor", 0, "both"), ("nor", 1, "out"),
]

WAY = {"out": "the processor drives it", "in": "the processor reads it", "both": "both ways"}


def layout(board):
    """Where everything goes: cards (id -> x, y, w, h), lines, and the pieces of the jack end."""
    leads = leads_of(board)
    inside = board.get("inside") or {}
    cards = {}

    def put(name, x, y, w):
        card = CARDS[name]
        cards[name] = dict(x=x, y=y, w=w, h=card_height(card, leads))
        return cards[name]

    inputs = put("inputs", 14, 14, INPUTS_W)
    control = put("control", CONTROL_X, 14, CONTROL_W)
    top = max(control["y"] + control["h"] + 28, inputs["y"] + inputs["h"] + 34)
    y = top
    for name in LEFT:
        cards[name] = dict(x=LEFT_X, y=y, w=LEFT_W, h=card_height(CARDS[name], leads))
        y += cards[name]["h"] + SPACE
    left_bottom = y - SPACE
    y = top
    for name in RIGHT:
        cards[name] = dict(x=RIGHT_X, y=y, w=RIGHT_W, h=card_height(CARDS[name], leads))
        y += cards[name]["h"] + SPACE
    right_bottom = y - SPACE
    hub_top = control["y"] + control["h"] + 30
    bottom = max(left_bottom, right_bottom)
    cards["processor"] = dict(x=HUB_X, y=hub_top, w=HUB_W, h=bottom - hub_top)

    lines = []

    def add(points, first, last, basis, words, cites, a, b):
        lines.append(dict(points=points, first=first, last=last, basis=basis, words=words, cites=cites, a=a, b=b))

    # the lines of the rows
    for name, index, way in ROWLINES:
        card = cards[name]
        yy = row_y(CARDS[name], leads, card["y"], index)
        if name in LEFT:
            near, far = card["x"] + card["w"], HUB_X
        else:
            near, far = RIGHT_X, HUB_X + HUB_W
        card_end, hub_end = (near, far)
        add([(card_end, yy), (hub_end, yy)], way in ("in", "both") and False, False, "firmware", "", CARDS[name]["rows"][index][1], name, "processor")
        # arrowheads: toward the card when the processor drives or both; toward the processor when it reads or both
        line_ = lines[-1]
        if name in LEFT:
            line_["first"] = way in ("out", "both")      # first point is the card's edge
            line_["last"] = way in ("in", "both")
        else:
            line_["first"] = way in ("out", "both")
            line_["last"] = way in ("in", "both")
        line_["way"] = way
        line_["row"] = index
    # the lines between blocks, from the source
    fe, ad, ct, ip, dm, ge, pr = (cards[k] for k in ("frontend", "adc", "control", "inputs", "dmm", "generator", "processor"))
    cx = lambda card: card["x"] + card["w"] / 2
    add([(cx(ip), ip["y"] + ip["h"]), (cx(ip), fe["y"])], False, True, "firmware", SIDE_LINKS["inputs-frontend"][2], SIDE_LINKS["inputs-frontend"][3], "inputs", "frontend")
    add([(CONTROL_X + 40, ct["y"] + ct["h"]), (CONTROL_X + 40, fe["y"])], False, True, "firmware", SIDE_LINKS["control-frontend"][2], SIDE_LINKS["control-frontend"][3], "control", "frontend")
    add([(CONTROL_X + CONTROL_W - 40, ct["y"] + ct["h"]), (CONTROL_X + CONTROL_W - 40, dm["y"])], False, True, "firmware", SIDE_LINKS["control-dmm"][2], SIDE_LINKS["control-dmm"][3], "control", "dmm")
    gen_y = row_y(CARDS["generator"], leads, ge["y"], 2)
    exit_y = ct["y"] + 34
    add([(CONTROL_X + CONTROL_W, exit_y), (LANE_X, exit_y), (LANE_X, gen_y), (RIGHT_X + RIGHT_W, gen_y)], False, True, "firmware",
        SIDE_LINKS["control-generator"][2], SIDE_LINKS["control-generator"][3], "control", "generator")
    add([(HUB_X + HUB_W / 2, pr["y"]), (HUB_X + HUB_W / 2, ct["y"] + ct["h"])], False, True, "firmware", SIDE_LINKS["processor-control"][2],
        SIDE_LINKS["processor-control"][3], "processor", "control")
    add([(LEFT_X + 60, fe["y"] + fe["h"]), (LEFT_X + 60, ad["y"])], False, True, "firmware", SIDE_LINKS["frontend-adc"][2], SIDE_LINKS["frontend-adc"][3], "frontend", "adc")

    band = jack_end(board, bottom + 24)
    height = band["bottom"] + 20
    return dict(leads=leads, cards=cards, lines=lines, band=band, height=height, main_bottom=bottom)


def wrap(words, chars=136):
    """Words broken into lines of at most `chars` letters, at spaces."""
    lines, line = [], ""
    for word in words.split():
        if line and len(line) + 1 + len(word) > chars:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line] if line else lines


def listed(items):
    """['a', 'b', 'c'] -> 'a, b or c'."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " or " + items[-1]


def no_beep_text(measured):
    """The no beeps of board.inside.measured, as the lines of the note in the foot of the drawing. Nothing is printed for a key that is
    null (not read) or a beep (drawn as a line). A no beep is the resistance above that meter's threshold, never isolation (R13)."""
    def none_from(key):
        return measured.get(key) is False

    spring = []
    if none_from("spring_to_usb_shell"):
        spring.append("to the USB socket's metal shell")
    if none_from("spring_to_jack_tabs"):
        spring.append("to the tab of any of the four meter jacks")
    elif none_from("spring_to_com_tab"):
        spring.append("to the COM jack's tab")
    if none_from("spring_to_wire_end"):
        spring.append("to the bare wire's upper end")
    if none_from("spring_to_fuse_clips"):
        spring.append("to any clip of the two fuses")
    shell = []
    if none_from("usb_shell_to_shield"):
        shell.append("to the metal shield")
    if none_from("usb_shell_to_scope_ground"):
        shell.append("to the ground of the oscilloscope's sockets")
    if none_from("usb_shell_to_generator_ground"):
        shell.append("to the generator's ground terminal")
    sentences = []
    if spring:
        sentences.append("No beep from the cell holder's spring " + listed(spring) + ".")
    if shell:
        sentences.append("No beep from the USB socket's metal shell " + listed(shell) + ".")
    if not sentences:
        return ""
    how = measured.get("continuity_how") or "each once"
    return (f"Second meter on continuity, the cell out; {how}. " + " ".join(sentences) +
            " A no beep means the resistance was above that meter's threshold, not that the points are isolated.")


def ohms_note(measured):
    """What the readings in ohms say, in the words the project lead ruled: the meter's own leads read so much by themselves; the
    standing fuse's upper clip to COM read about an ohm more, so something of about an ohm lies between; no part is named, and nothing
    is read into the differences between the joined ones, because tips held by hand on solder add resistance of their own, which we did
    not measure."""
    leads = measured.get("leads_shorted_ohms")
    fuse = measured.get("ma_fuse_to_com_ohms")
    if not (isinstance(leads, str) and leads) and not (isinstance(fuse, str) and fuse):
        return ""
    parts_ = []
    if isinstance(fuse, str) and fuse:
        parts_.append(f"In ohms, the standing fuse's upper clip to the COM jack's tab read {fuse}"
                      + (f", about an ohm more than the meter's own leads touched together ({leads})" if isinstance(leads, str) and leads else "")
                      + ": something of about an ohm lies between them, and we do not say what.")
    elif isinstance(leads, str) and leads:
        parts_.append(f"In ohms, the meter's own leads touched together read {leads}.")
    parts_.append("We read nothing into the differences between the other readings: tips held by hand on solder add resistance of their "
                  "own, which we did not measure.")
    return " ".join(parts_)


def foot_notes(measured):
    text = " ".join(piece for piece in (no_beep_text(measured), ohms_note(measured)) if piece)
    return wrap(text) if text else []


def jack_end(board, top):
    """The pieces of the jack end of the board below the firmware's drawing, and its lines: traced from
    board.inside.traced, measured from board.inside.measured (a null key draws nothing)."""
    inside = board.get("inside") or {}
    traced = inside.get("traced") or {}
    measured = inside.get("measured") or {}
    B = top
    parts = {}

    def part(name, title, sub, x, y, w):
        card = dict(kind="seen", title=title, sub=sub, rows=[])
        parts[name] = dict(card=card, x=x, y=y, w=w, h=card_height(card, {}))

    J, P = B + 140, B + 212           # the row of the jacks, and the row of the pad and the fuse below it
    part("fuse600", ["600 mA fuse"], ["standing at the right edge"], 284, B + 50, 190)
    part("jackvz", ["V\u03a9Hz jack"], [], 14, J, 130)
    part("jackcom", ["COM jack"], [], 164, J, 130)
    part("jackma", ["mAuA jack"], [], 314, J, 130)
    part("jack10", ["10A jack"], [], 464, J, 130)
    part("pad", ["pad between COM", "and mAuA"], [], 226, P, 156)
    pad_h = parts["pad"]["h"]
    part("fuse10", ["10 A fuse"], ["along the bottom edge"], 449, P, 160)
    parts["fuse10"]["y"] = P + (pad_h - parts["fuse10"]["h"]) / 2
    def beeped(key):
        value = measured.get(key)
        return value is True or (isinstance(value, (int, float)) and not isinstance(value, bool))

    for key in NOTE_ONLY:
        if beeped(key):
            raise SystemExit(f"blocks: board.inside.measured.{key} is a beep; tools/blocks.py draws a no beep as a note and "
                             "does not yet draw a beep between these points. Tell senior-b.")
    spring_wanted = any(beeped(key) for key in ("spring_to_usb_shell", "spring_to_shield", "spring_to_com_tab", "spring_to_scope_ground",
                                                "spring_to_generator_ground"))
    if spring_wanted:
        part("spring", ["cell holder's spring"], ["the cell's negative end"], 700, J, 286)
        x = 700
        if beeped("spring_to_shield"):
            part("shield", ["metal shield"], [], x, P, 110)
            x += 122
        if beeped("spring_to_scope_ground"):
            part("scopeground", ["oscilloscope", "sockets' ground"], [], x, P, 150)
        if beeped("spring_to_usb_shell"):
            part("usbshell", ["USB socket's", "metal shell"], [], 700, B + 58, 136)
        if beeped("spring_to_generator_ground"):
            part("generatorground", ["generator's", "ground terminal"], [], 850, B + 58, 136)

    def at(name, side, offset=0.5):
        p = parts[name]
        if side == "top":
            return (p["x"] + p["w"] * offset, p["y"])
        if side == "bottom":
            return (p["x"] + p["w"] * offset, p["y"] + p["h"])
        if side == "left":
            return (p["x"], p["y"] + p["h"] * offset)
        return (p["x"] + p["w"], p["y"] + p["h"] * offset)

    lines, stubs, labels = [], [], []

    def joint(key):
        value = measured.get(key)
        if value is None:
            return None
        if isinstance(value, bool) or isinstance(value, (int, float)):
            return value
        if isinstance(value, str) and key in TEXT_OHMS:
            return value
        raise SystemExit(f"blocks: board.inside.measured.{key} reads {value!r}; tools/blocks.py draws a joint from true, false, "
                         "a number of ohms, or for the keys that hold ohms as text, that text. Tell senior-b what the key holds.")

    def ohms_of(key):
        """The ohms of a beeped joint, as the text the board file holds, or None."""
        text = measured.get(BEEP_OHMS.get(key, ""))
        return text if isinstance(text, str) and text else None

    def trace(key, a, b, points, words, label=None, measured_key=None, ohms_label=None):
        """A traced joint; a measured joint between the same two ends replaces the traced style."""
        basis = "traced"
        reading = joint(measured_key) if measured_key else None
        if reading is not None and reading is not False:
            basis = "measured"
        if traced.get(key):
            ohms = ohms_of(measured_key) if basis == "measured" else None
            lines.append(dict(points=points, basis=basis, words=words, a=a, b=b, key=key, reading=reading, measured_key=measured_key, ohms=ohms))
            if label:
                labels.append(label)
            if ohms and ohms_label:
                labels.append((ohms_label[0], ohms_label[1], ohms, ohms_label[2]))

    x10 = parts["jack10"]["x"] + parts["jack10"]["w"] / 2
    xma = parts["jackma"]["x"] + parts["jackma"]["w"] / 2
    trace("a_jack_to_fuse", "jack10", "fuse10", [at("jack10", "bottom"), at("fuse10", "top")],
          "the 10A jack's own tab to the copper under the right-hand clip of the fuse along the bottom edge",
          (x10 + 9, P - 22, ["tab soldered under", "the right-hand clip"], "start"), measured_key="a_tab_to_fuse_clip",
          ohms_label=(x10 - 9, P - 14, "end"))
    trace("ma_jack_to_fuse", "jackma", "fuse600", [at("jackma", "top"), at("fuse600", "bottom")],
          "the mAuA jack's tab, by a track, to the lower clip of the fuse that stands at the right edge",
          (xma + 9, B + 127, "a track to the lower clip", "start"), measured_key="ma_tab_to_fuse_clip",
          ohms_label=(xma - 9, B + 127, "end"))
    wire = [at("fuse10", "left"), at("pad", "right")]
    trace("fuse_to_bare_wire", "fuse10", "pad", wire,
          "the copper under the left-hand clip of the fuse along the bottom edge, by a bare wire, to the pad between COM and mAuA",
          ((wire[0][0] + wire[1][0]) / 2, wire[0][1] - 7, "bare wire", "middle"))
    for key, (a, b, words) in MEASURED_JOINTS.items():
        if key in ("a_tab_to_fuse_clip", "ma_tab_to_fuse_clip"):
            continue
        reading = joint(key)
        if reading is None or reading is False:
            continue
        ohms = ohms_of(key)
        if key == "ma_fuse_to_com_ohms":
            start = at("jackcom", "top", 0.3)
            end = at("fuse600", "top", 0.2)
            points = [start, (start[0], B + 38), (end[0], B + 38), end]
            labels.append(((start[0] + end[0]) / 2, B + 33, reading, "middle"))
        elif key == "wire_end_to_com_tab":
            points = [(262, at("jackcom", "bottom")[1]), (262, at("pad", "top")[1])]
            if ohms:
                labels.append((272, at("pad", "top")[1] - 9, ohms, "start"))
        elif key == "spring_to_usb_shell":
            points = [at("usbshell", "bottom", 0.5), (at("usbshell", "bottom", 0.5)[0], at("spring", "top")[1])]
        elif key == "spring_to_shield":
            x = at("shield", "top", 0.5)[0]
            points = [(x, at("spring", "bottom")[1]), at("shield", "top", 0.5)]
        elif key == "spring_to_scope_ground":
            x = at("scopeground", "top", 0.5)[0]
            points = [(x, at("spring", "bottom")[1]), at("scopeground", "top", 0.5)]
        elif key == "spring_to_generator_ground":
            points = [at("generatorground", "bottom", 0.5), (at("generatorground", "bottom", 0.5)[0], at("spring", "top")[1])]
        else:  # spring_to_com_tab
            start = at("spring", "left", 0.2)
            end = at("jackcom", "bottom", 0.1)
            points = [start, (676, start[1]), (676, P + pad_h + 28), (end[0], P + pad_h + 28), end]
        lines.append(dict(points=points, basis="measured", words=words, a=a, b=b, key=None, reading=reading, measured_key=key, ohms=ohms))
    if traced.get("not_followed"):
        # a place that a reading now answers is a measured line to COM, not an open end
        if measured.get("ma_fuse_to_com_ohms") is None:
            stubs.append((at("fuse600", "top", 0.85), (at("fuse600", "top", 0.85)[0], parts["fuse600"]["y"] - 16), "the upper clip of the standing fuse"))
        if not beeped("wire_end_to_com_tab"):
            stubs.append((at("pad", "left", 0.5), (parts["pad"]["x"] - 22, at("pad", "left", 0.5)[1]), "the pad between COM and mAuA"))
        stubs.append((at("jackvz", "bottom", 0.5), (at("jackvz", "bottom", 0.5)[0], J + parts["jackvz"]["h"] + 24), "the V\u03a9Hz jack's tab"))
        stubs.append((at("jackcom", "bottom", 0.35), (at("jackcom", "bottom", 0.35)[0], J + parts["jackcom"]["h"] + 24), "the COM jack's tab"))
    bottom = max(p["y"] + p["h"] for p in parts.values())
    if any(line["measured_key"] == "spring_to_com_tab" for line in lines if line.get("measured_key")):
        bottom = max(bottom, P + pad_h + 28)
    notes = foot_notes(measured)
    note_top = bottom + 26
    if notes:
        bottom = note_top + len(notes) * SMALL * 1.25 - 8
    return dict(top=B, parts=parts, lines=lines, stubs=stubs, labels=labels, notes=notes, note_top=note_top, bottom=bottom + 8,
                readings=any(measured.get(key) is not None for key in list(MEASURED_JOINTS) + list(NOTE_ONLY)))


# ---- the legend, the whole drawing -------------------------------------------------------------------------------

def legend_items(model):
    any_measured = model["band"]["readings"]
    return [
        ("firmware", ["stated by the firmware's source; arrowheads show direction"]),
        ("traced", ["traced by eye on photographs; nothing measured"]),
        ("measured", ["measured with a second meter; a no beep draws no line" if any_measured else "measured with a second meter (no reading yet)"]),
        ("open", ["where the tracing stopped; nothing is claimed beyond it"]),
        ("solid-box", ["a part a source names by its type, or that we saw"]),
        ("dashed-box", ["a block the source names only by what it does"]),
        ("lead", ["PB12 (51): the firmware's name, then ST's lead number"]),
    ]


def legend_svg(items, top):
    """The legend, in two columns of samples and words. Returns the drawing of it and the height it reaches."""
    out = [f'<line x1="14" y1="{top - 10:.1f}" x2="{WIDTH - 14}" y2="{top - 10:.1f}" stroke="{RULE}" stroke-width="1"/>']
    ends = []
    for column, group in enumerate((items[:4], items[4:])):
        x = 14 if column == 0 else 520
        y = top + 6
        for kind, words in group:
            sample_y = y + 2
            if kind in ("firmware", "traced", "measured"):
                out.append(line([(x, sample_y), (x + 60, sample_y)], kind, last=(kind == "firmware")))
            elif kind == "open":
                out.append(f'<path d="M{x} {sample_y} L{x + 52} {sample_y}" stroke="{INK}" stroke-width="1.5" fill="none"/>' + open_end((x + 56, sample_y)))
            elif kind in ("solid-box", "dashed-box"):
                dash = ' stroke-dasharray="6 3"' if kind == "dashed-box" else ""
                out.append(f'<rect x="{x}" y="{sample_y - 7:.1f}" width="60" height="14" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="1.5"{dash}/>')
            out.append(words_at(x + (0 if kind == "lead" else 76), sample_y + 4, words, size=SMALL, fill=INK))
            y += 20 + (len(words) - 1) * SMALL * 1.25
        ends.append(y)
    return "".join(out), max(ends)


def model_of(board):
    model = layout(board)
    items = legend_items(model)
    top = model["band"]["bottom"] + 22
    _, bottom = legend_svg(items, top)
    model["legend"] = (items, top)
    model["height"] = bottom + 8
    return model


def svg(board):
    model = model_of(board)
    leads = model["leads"]
    height = model["height"]
    # The page's stylesheet sets the typeface of a drawing's text, and the browser applies it. WeasyPrint's drawing code does
    # not read a variable in font-family and would set the PDF in DejaVu Sans, which is wider: the attribute names the face.
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible Next, sans-serif" '
           f'viewBox="0 0 {WIDTH} {height:.0f}" width="{WIDTH}" height="{height:.0f}">']
    for item in model["lines"]:
        out.append(line(item["points"], item["basis"], item["first"], item["last"]))
    for name, place in model["cards"].items():
        out.append(draw_card(CARDS[name], place["x"], place["y"], place["w"], place["h"], leads))
    band = model["band"]
    out.append(words_at(14, band["top"] + 12, "The jack end of the board and the cell holder: traced on photographs of one board, and measured. The firmware says nothing of this.",
                        size=SMALL, fill=MUTED))
    for item in band["lines"]:
        out.append(line(item["points"], item["basis"]))
    for start, end, _ in band["stubs"]:
        out.append(f'<path d="M{start[0]:.1f} {start[1]:.1f} L{end[0]:.1f} {end[1]:.1f}" stroke="{INK}" stroke-width="1.5" fill="none"/>' + open_end(end))
    for part in band["parts"].values():
        out.append(draw_card(part["card"], part["x"], part["y"], part["w"], part["h"], {}))
    for x, y, words, anchor in band["labels"]:
        out.append(words_at(x, y, words, anchor=anchor, size=SMALL, fill=MUTED))
    if band["notes"]:
        out.append(words_at(14, band["note_top"], band["notes"], size=SMALL, fill=MUTED))
    items, top = model["legend"]
    out.append(legend_svg(items, top)[0])
    out.append("</svg>")
    return "".join(out)


# ---- the words that stand for the drawing, the table, the cites -----------------------------------------------------

def plain(words):
    return words.replace("*", "").replace("\n", " ")


NAMES = {"inputs": "the CH1 and CH2 inputs", "control": "the control word", "frontend": "the front end", "adc": "the ADC (MXT2088)",
         "dmm": "the meter chip", "generator": "the generator module", "display": "the display", "backlight": "the backlight",
         "keys": "the keys", "cell": "the cell's voltage", "charger": "the charger and supply status", "usb": "USB",
         "nor": "the external NOR flash", "processor": "the processor"}


def alt(board):
    model = model_of(board)
    leads = model["leads"]
    sentences = []
    for item in model["lines"]:
        if "row" in item:
            name = item["a"]
            sentences.append(f"{NAMES[name][0].upper()}{NAMES[name][1:]} ({WAY[item['way']]}): "
                             f"{plain(expand(CARDS[name]['rows'][item['row']][0], leads))}.")
        else:
            sentences.append(f"{NAMES[item['a']][0].upper()}{NAMES[item['a']][1:]} to {NAMES[item['b']]}: {item['words']}.")
    band = model["band"]
    jack = []
    for item in band["lines"]:
        style = {"traced": "traced on photographs, not measured", "measured": "measured with a second meter"}[item["basis"]]
        reading = item.get("reading")
        if isinstance(reading, str):
            extra = f", reading {reading}"
        elif reading in (None, True):
            extra = f", reading {item['ohms']}" if item.get("ohms") else ""
        else:
            extra = f", reading {reading} ohms"
        jack.append(f"{item['words']} ({style}{extra}).")
    stops = ", ".join(words for _, _, words in band["stubs"])
    if band["notes"]:
        jack.append(" ".join(band["notes"]))
    text = (f"A block diagram of how the processor of the {board['label']} is joined to the other blocks, in four parts. "
            "In the middle is the processor, as the firmware is built. At the top is the control word, a register that the firmware loads through three of the processor's leads. "
            "On the left are the CH1 and CH2 inputs, the front end, the ADC, the display, the backlight and the keys. "
            "On the right are the meter chip, the generator module, the cell's voltage, the charger and supply status, USB and the external flash. "
            "Each line below is stated by the firmware's source. " + " ".join(sentences))
    text += (" Below, the jack end of the board, from photographs and measurements and not from the firmware: " + " ".join(jack)) if jack else ""
    if stops:
        text += f" Lines that end in an open circle stop where we stopped following them: {stops}."
    return text


def facts(board):
    if board["id"] not in ("zt706s",):
        raise SystemExit(f"blocks: there is no block diagram of the {board['label']}: nobody has read its pins from the firmware "
                         "(zt706s has one)")
    diagram = dict(cards=CARDS, table=TABLE, side=SIDE_LINKS)
    # every lead the drawing names is in the table under it
    in_table = {name for _, _, tokens, _ in TABLE for token in tokens for name in names_in(token)}
    for card in CARDS.values():
        for words, _ in card["rows"]:
            for name in placeholders(words):
                if name not in in_table:
                    raise SystemExit(f"blocks: the drawing names lead {name} and the table under it does not")
    return diagram


def cites(diagram):
    """Every cite of the drawing, in order, once."""
    found = []
    for card in diagram["cards"].values():
        for _, row_cites in card["rows"]:
            found += row_cites
    for entry in diagram["side"].values():
        found += entry[3]
    for _, _, _, row_cites in diagram["table"]:
        found += row_cites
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
    problems = cite_problems(cites(diagram), firmware, wiki)
    if problems:
        raise SystemExit("blocks: the source no longer says what tools/blocks.py cites it for; read it again, move the "
                         "cite, and check the table and the labels:\n  " + "\n  ".join(problems))


def cite_problems(found, firmware, wiki):
    """The cites in `found` that their line no longer bears out, as sentences; an empty list when all hold."""
    problems, lines = [], {}
    for path, number, words in found:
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
    return problems


def table(board):
    """The table under the drawing, as markdown: every lead the drawing names, with its number. The source column
    names files only: the lines are in the cites above, where check() reads them on every build."""
    diagram = facts(board)
    leads = leads_of(board)
    rows = ["| Block | Peripheral | Leads | Source |", "|-----------|---------------------|-----------------------------------|------------|"]
    for block, peripheral, tokens, found in diagram["table"]:
        names = list(dict.fromkeys(Path(path.removeprefix("wiki:")).name for path, _, _ in found))
        shown = ", ".join(lead_words(token, leads) for token in tokens)
        rows.append(f"| {block} | {peripheral} | {shown} | " + ", ".join(f"`{name}`" for name in names) + " |")
    return "\n".join(rows)


# ---- the control word, bit by bit ----------------------------------------------------------------------------------

# The numbers of the word are read from the firmware's source, each from the line that is cited for it: (file, line, a regular
# expression with the number in its first group). A line that moved or reads otherwise stops the build, with the file and the
# line, and so does a bit that the rows below say one thing about and the numbers say another about.
WORD_PLACES = {
    "boot": ("include/openosc/board/zt706s.hpp", 18, r"BootPowerControlWord = (0x[0-9A-Fa-f]+);"),
    "generator": ("include/openosc/board/zt706s.hpp", 21, r"GeneratorControlBits = 1u << (\d+);"),
    "meter_power": ("src/acquisition/frontend.cpp", 13, r"MeterPower = 1U << (\d+);"),
    "codes": ("src/acquisition/frontend.cpp", 14, r"codes\[2\]\[11\] = \{\{([\d, ]+)\}, \{([\d, ]+)\}\};"),
    "scope": ("src/acquisition/frontend.cpp", 84, r"word = (0x[0-9A-Fa-f]+) \| \(settings\.selector\(\) \? InterleaveBits : 0\);"),
    "code_shift": ("src/acquisition/frontend.cpp", 88, r"codes\[c\]\[range\]\) << \(c \* (\d+)\);"),
    "range_limit": ("src/acquisition/frontend.cpp", 89, r"if \(range < (\d+)\)"),
    "range_bit": ("src/acquisition/frontend.cpp", 90, r"word \|= 1U << \((\d+) \+ c\);"),
    "enable_bit": ("src/acquisition/frontend.cpp", 91, r"word \|= 1U << \((\d+) \+ c\);"),
    "interleave": ("include/openosc/acquisition/frontend.hpp", 46, r"InterleaveBits = (0x[0-9A-Fa-f]+);"),
    "scope_off": ("src/acquisition/frontend.cpp", 140, r"ControlLatch::write\((0x[0-9A-Fa-f]+)\);"),
    "meter": ("src/acquisition/frontend.cpp", 147, r"ControlLatch::write\((0x[0-9A-Fa-f]+) \| MeterPower \| generatorBits\);"),
    "scope_meter": ("src/acquisition/frontend.cpp", 94, r"(scopeWord_) \| \(scopeMeterPowered_ \? MeterPower : 0\)"),
    "generator_gate": ("include/openosc/generator/control_bits.hpp", 10, r"(offConfirmed \? 0 : board::Current::GeneratorControlBits)"),
    "off": ("src/platform/power.cpp", 53, r"ControlLatch::write\((0)\);"),
    "order": ("src/platform/control_latch.cpp", 40, r"for \(int bit = (15); bit >= 0; --bit\)"),
    "values": ("include/openosc/acquisition/ranges.hpp", 7, r"Values\[\] = \{([\d, ]+)\};"),
}


def word_numbers(firmware):
    """The numbers of the control word, read from the source; stops when a cited line no longer holds them."""
    problems, found, lines = [], {}, {}
    for name, (path, number, pattern) in WORD_PLACES.items():
        place = firmware / path
        if place not in lines:
            lines[place] = place.read_text(errors="replace").split("\n") if place.exists() else None
        if lines[place] is None or not 1 <= number <= len(lines[place]):
            problems.append(f"{path}:{number}: not in the checkout")
            continue
        match = re.search(pattern, lines[place][number - 1])
        if not match:
            problems.append(f"{path}:{number}: no longer matches /{pattern}/; it reads: {lines[place][number - 1].strip()[:90]!r}")
            continue
        found[name] = match.groups()
    if problems:
        raise SystemExit("blocks: the control word's numbers are not where tools/blocks.py reads them; read the source again:\n  "
                         + "\n  ".join(problems))
    number = lambda key: int(found[key][0], 0)
    codes = [[int(x) for x in group.split(",")] for group in found["codes"]]
    values = [int(x) for x in found["values"][0].split(",")]
    numbers = dict(
        boot=number("boot"), scope=number("scope"), scope_off=number("scope_off"), meter=number("meter"), off=number("off"),
        generator=1 << number("generator"), meter_power=1 << number("meter_power"), interleave=number("interleave"),
        enable_bit=number("enable_bit"), range_bit=number("range_bit"), range_limit=number("range_limit"),
        code_shift=number("code_shift"), codes=codes, values=values)
    if len(codes) != 2 or any(len(row) != len(values) for row in codes) or any(not 0 <= c <= 7 for row in codes for c in row):
        raise SystemExit("blocks: the range-code table of frontend.cpp:11 is no longer two rows of three-bit codes, one for each "
                         "range of ranges.hpp:7")
    return numbers


def S_(name, line, words):
    return S({"zt706s.hpp": "include/openosc/board/zt706s.hpp", "frontend.cpp": "src/acquisition/frontend.cpp",
              "frontend.hpp": "include/openosc/acquisition/frontend.hpp", "control_bits.hpp": "include/openosc/generator/control_bits.hpp",
              "power.cpp": "src/platform/power.cpp", "bode.cpp": "src/application/bode.cpp",
              "control_latch.cpp": "src/platform/control_latch.cpp", "ranges.hpp": "include/openosc/acquisition/ranges.hpp",
              "poll.cpp": "src/instrument/poll.cpp", "data_access.cpp": "src/instrument/data_access.cpp"}[name],
             line, words)


# One row for each bit or run of bits, from bit 15 down (the order the firmware shifts them out). `kinds` says which of the words'
# parts hold the bit; the numbers of the source must agree, or the build stops. Words are the firmware's: what a bit switches on the
# board is not said where the source does not say it.
WORD_ROWS = [
    ((15,), {"enable"}, "While channel 2 is on.", [S_("frontend.cpp", 91, "1U << (14 + c)")]),
    ((14,), {"enable"}, "While channel 1 is on.", [S_("frontend.cpp", 91, "1U << (14 + c)")]),
    ((13,), {"meter_power"}, "The source calls it MeterPower, and calls the function that changes it a change of “the meter's supply”. "
     "Always in the meter word; in the scope word only while the scope path keeps the meter powered.",
     [S_("frontend.cpp", 13, "MeterPower"), S_("frontend.cpp", 94, "scopeMeterPowered_ ? MeterPower"), S_("frontend.cpp", 147, "MeterPower"),
      S_("frontend.hpp", 50, "meter's supply")]),
    ((12,), {"boot", "scope", "meter"}, "In the boot word, which the source says matches the factory bootloader's power hold, and in every "
     "scope word and meter word. The power-off word is zero: the source says that write clears “both power-enable bits” and does not "
     "say which two bits they are.",
     [S_("zt706s.hpp", 17, "power hold"), S_("zt706s.hpp", 18, "BootPowerControlWord"), S_("frontend.cpp", 84, "word = 0x1600"),
      S_("frontend.cpp", 147, "0x1200"), S_("power.cpp", 53, "both power-enable bits")]),
    ((11,), {"interleave"}, "With bit 8, while the interleave is on or, in a build for the interleave probe, while the probe's shared "
     "input is used. The source calls the two the interleave selector.",
     [S_("frontend.cpp", 83, "interleave selector"), S_("frontend.hpp", 46, "InterleaveBits"), S_("frontend.hpp", 34, "OPENOSC_INTERLEAVE_PROBE"),
      S_("frontend.hpp", 37, "return interleave")]),
    ((10,), {"scope", "generator"}, "In every scope word. In the meter word only while the generator's output is not confirmed off: "
     "the source says that without it the generator module's output disappeared under the meter. It also says the bit's electrical role "
     "is not established.",
     [S_("zt706s.hpp", 20, "Electrical role not established"), S_("zt706s.hpp", 21, "GeneratorControlBits"),
      S_("frontend.cpp", 84, "word = 0x1600"), S_("control_bits.hpp", 9, "module's output disappeared"),
      S_("control_bits.hpp", 10, "offConfirmed ? 0"), S_("bode.cpp", 13, "bit 10 is in every Scope word")]),
    ((9,), {"scope", "meter"}, "In every scope word and in the meter word. The source gives this bit no name.",
     [S_("frontend.cpp", 82, "Common power/control bits"), S_("frontend.cpp", 84, "word = 0x1600"), S_("frontend.cpp", 147, "0x1200")]),
    ((8,), {"interleave"}, "With bit 11, as above.", [S_("frontend.hpp", 46, "InterleaveBits")]),
    ((7,), {"range_flag"}, "While channel 2 is on and its range, as the firmware writes it, is one of the first {low} rows of the range table.",
     [S_("frontend.cpp", 89, "range < 5"), S_("frontend.cpp", 90, "1U << (6 + c)")]),
    ((6,), {"range_flag"}, "While channel 1 is on and its range, as the firmware writes it, is one of the first {low} rows of the range table.",
     [S_("frontend.cpp", 89, "range < 5"), S_("frontend.cpp", 90, "1U << (6 + c)")]),
    ((5, 4, 3), {"code"}, "Channel 2's range code, three bits, while channel 2 is on.",
     [S_("frontend.cpp", 14, "codes[2][11]"), S_("frontend.cpp", 88, "codes[c][range]")]),
    ((2, 1, 0), {"code"}, "Channel 1's range code, three bits, while channel 1 is on.",
     [S_("frontend.cpp", 14, "codes[2][11]"), S_("frontend.cpp", 88, "codes[c][range]")]),
]


def word_parts(numbers):
    """Bit -> the parts of the word that hold it, from the numbers of the source."""
    parts = {}
    for bit in range(16):
        mask = 1 << bit
        held = set()
        for key in ("boot", "scope", "meter"):
            if numbers[key] & mask:
                held.add(key)
        if numbers["meter_power"] & mask:
            held.add("meter_power")
        if numbers["generator"] & mask:
            held.add("generator")
        if numbers["interleave"] & mask:
            held.add("interleave")
        if bit in (numbers["enable_bit"], numbers["enable_bit"] + 1):
            held.add("enable")
        if bit in (numbers["range_bit"], numbers["range_bit"] + 1):
            held.add("range_flag")
        if any(numbers["code_shift"] * channel <= bit < numbers["code_shift"] * channel + 3 for channel in (0, 1)):
            held.add("code")
        parts[bit] = held
    return parts


def word_problems(numbers):
    """What the rows say that the numbers of the source do not bear out, and the bits no row speaks of."""
    parts, problems, spoken = word_parts(numbers), [], set()
    for bits, kinds, words, _ in WORD_ROWS:
        for bit in bits:
            spoken.add(bit)
            if parts[bit] != kinds:
                problems.append(f"bit {bit}: the row says it is held by {sorted(kinds)}; the source's numbers say {sorted(parts[bit])}")
    for bit in range(16):
        if bit not in spoken and parts[bit]:
            problems.append(f"bit {bit} is held by {sorted(parts[bit])} and no row speaks of it")
    return problems


def word_cites():
    found = []
    for *_, row_cites in WORD_ROWS:
        found += row_cites
    return list(dict.fromkeys(found))


def source_cell(found):
    """`file:line`, one for each cite, in the order of the files."""
    return ", ".join(f"`{Path(path).name}:{number}`" for path, number, _ in found)


def word_check(firmware):
    """The numbers and the cites of the control word table: the source is read each time."""
    numbers = word_numbers(firmware)
    problems = word_problems(numbers) + cite_problems(word_cites(), firmware, None)
    if problems:
        raise SystemExit("blocks: the control word table no longer agrees with the source:\n  " + "\n  ".join(problems))
    return numbers


def hex16(value):
    return f"0x{value:04X}"


def word_tables(board, firmware):
    """Three tables, as markdown, built from the source: the words the firmware writes, the bits, and the range codes. Nothing in
    them is typed in the page: the numbers are read from the lines that the tables cite, and a row that the numbers contradict, or
    a line that changed, stops the build."""
    if board.get("id", "zt706s") != "zt706s":
        raise SystemExit("blocks: the control word table is read from the ZT-706S's source and has no other board")
    n = word_check(firmware)
    low = n["range_limit"]
    scope_notes = (f"{hex16(n['scope'])} with the channel, range and interleave bits, and bit {n['meter_power'].bit_length() - 1} while "
                   "the scope path keeps the meter powered")
    words = [
        ("The boot word", "at boot, to hold the power", hex16(n["boot"]),
         [S_("zt706s.hpp", 18, "BootPowerControlWord"), S_("control_latch.cpp", 20, "holdPowerAtBoot")]),
        ("The scope word", "when the scope applies its settings", scope_notes,
         [S_("frontend.cpp", 84, "word = 0x1600"), S_("frontend.cpp", 88, "codes[c][range]"), S_("frontend.cpp", 91, "1U << (14 + c)"),
          S_("frontend.cpp", 94, "scopeMeterPowered_ ? MeterPower")]),
        ("The scope word, both channels off", "when the meter chip is switched off", hex16(n["scope_off"]),
         [S_("frontend.cpp", 140, "ControlLatch::write(0x1600)"), S_("frontend.hpp", 52, "DMM chip unpowered")]),
        ("The meter word, the source's DMM word", "when the meter is switched on, and again when the generator's output is confirmed on or off "
         "while the meter is on; the write that takes bit 10 out waits while the meter chip is still starting",
         f"{hex16(n['meter'])} with bit {n['meter_power'].bit_length() - 1}, and bit {n['generator'].bit_length() - 1} while the "
         "generator's output is not confirmed off",
         [S_("frontend.cpp", 147, "0x1200 | MeterPower | generatorBits"), S_("control_bits.hpp", 10, "offConfirmed ? 0"),
          S_("data_access.cpp", 136, "meterGeneratorBits_ = generator::controlBits"), S_("data_access.cpp", 137, "frontend_.multimeter("),
          S_("poll.cpp", 13, "followMeterGenerator"), S_("poll.cpp", 17, "meterStarting()"), S_("poll.cpp", 19, "frontend_.multimeter(bits)")]),
        ("The power-off word", "at power-off", str(n["off"]), [S_("power.cpp", 53, "ControlLatch::write(0)")]),
    ]
    problems = cite_problems([c for *_, found in words for c in found], firmware, None)
    if problems:
        raise SystemExit("blocks: the control word table no longer agrees with the source:\n  " + "\n  ".join(problems))
    one = ["| Word | Written | Value | Source |", "|------------|------------|--------------------|----------------------|"]
    for name, when, value, found in words:
        one.append(f"| {name} | {when} | {value} | {source_cell(found)} |")
    two = ["| Bit | When the code sets it | Source |", "|----|--------------------------------|--------------|"]
    number_words = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}
    for bits, _, text, found in WORD_ROWS:
        label = str(bits[0]) if len(bits) == 1 else f"{bits[0]} to {bits[-1]}"
        text = text.replace("{low}", number_words.get(low, str(low)))
        two.append(f"| {label} | {text} | {source_cell(found)} |")
    three = ["| Range | Bit 6 (CH1) and bit 7 (CH2) | CH1, bits 2 to 0 | CH2, bits 5 to 3 |", "|----------|----------|----------|----------|"]
    for index, millivolts in enumerate(n["values"]):
        shown = f"{millivolts / 1000:g} V/div" if millivolts >= 1000 else f"{millivolts} mV/div"
        flag = "1" if index < low else "0"
        three.append(f"| {shown} | {flag} | {n['codes'][0][index]:03b} | {n['codes'][1][index]:03b} |")
    return "\n".join(one), "\n".join(two), "\n".join(three)


# ---- the current path at the jack end, alone ------------------------------------------------------------------------
# D1. The same joints as the foot of the block diagram, drawn alone and larger: the jacks, the two fuses, the pad at the bare
# wire's upper end and the COM jack, with what each joint read. Nothing is drawn that board.inside.measured and
# board.inside.traced do not hold: a joint nobody read is dashed where a photograph traced it and absent where nothing did.
# The drawing has few words, so its type is larger than the block diagram's: on an A4 page the smallest line of it is about 7 pt.

P_TITLE, P_SUB, P_NOTE = 19.0, 15.5, 15.5      # the sizes of type, in drawing units
P_TITLE_STEP, P_SUB_STEP = 23.0, 20.0
# The drawing's right is the board's right, seen from the back with the jacks along the bottom (the view the board file's words use):
# the 10A jack stands at the right, its fuse's right-hand clip next to it, the bare wire leaves the fuse's left-hand clip to the pad,
# and the COM jack is at the left. Where the boxes stand, and the words of position under a rating ("along the bottom edge"), are
# the layout of this drawing, as in the block diagram; the ratings of the fuses and every figure come from the board file.
PATH_BOXES = dict(jackcom=(14, 116), pad=(190, 210), fuse10=(495, 230), jack10=(860, 120), fuse600=(495, 230), jackma=(860, 120))
PATH_ROWS = (46, 194)          # the middle line of the 10 A row and of the mA row
PATH_COM_X = 72                # where the lines to the COM jack come in


def path_card(card, x, y, w, h):
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{WASH}" stroke="{INK}" stroke-width="1.5"/>']
    base = y + PAD + P_TITLE * 0.9
    for words in card["title"]:
        out.append(f'<text x="{x + PAD:.1f}" y="{base:.1f}" font-size="{P_TITLE}" font-weight="700" fill="{INK}">{html.escape(words)}</text>')
        base += P_TITLE_STEP
    for words in card["sub"]:
        out.append(f'<text x="{x + PAD:.1f}" y="{base - 2:.1f}" font-size="{P_SUB}" fill="{MUTED}">{html.escape(words)}</text>')
        base += P_SUB_STEP
    return "".join(out)


def path_model(board):
    inside = board.get("inside") or {}
    traced, measured = inside.get("traced") or {}, inside.get("measured") or {}
    for key in ("a_tab_to_fuse_clip", "ma_tab_to_fuse_clip", "wire_end_to_com_tab", "ma_fuse_to_com_ohms"):
        value = measured.get(key)
        if value not in (None, True) and not (isinstance(value, str) and key in TEXT_OHMS):
            raise SystemExit(f"blocks: board.inside.measured.{key} reads {value!r}; the current-path drawing draws a joint read "
                             "as joined on ohms (true, with its ohms), or the ohms as text. Tell senior-b what the key holds.")
    fuses = inside.get("fuses") or {}
    try:
        rating10 = fuses["a_jack"]["marking"].split(" ")[0]       # "10A", as printed on the cap
        rating_ma = fuses["ma_jack"]["marking"].split(" ")[0]     # "600mA"
    except (KeyError, AttributeError, IndexError):
        raise SystemExit("blocks: board.inside.fuses.a_jack.marking and ma_jack.marking name the fuses of the current-path drawing")
    # The manual writes a quantity with a space ("10 A fuse", as the block diagram does); the form without one is for
    # quoting the print on a cap (the project lead, job 10).
    rating10, rating_ma = (re.sub(r"^(\d+(?:\.\d+)?)\s*([A-Za-z]+)$", r"\1 \2", r) for r in (rating10, rating_ma))
    parts = {}

    def part(name, title, sub, middle):
        x, w = PATH_BOXES[name]
        h = 2 * PAD + len(title) * P_TITLE_STEP + len(sub) * P_SUB_STEP - (3 if sub else 0)
        parts[name] = dict(card=dict(title=title, sub=sub), x=x, y=middle - h / 2, w=w, h=h)

    middle = sum(PATH_ROWS) / 2
    part("jackcom", ["COM jack"], [], middle)
    part("pad", ["pad between COM", "and mAuA"], [], PATH_ROWS[0])
    part("fuse10", [f"{rating10} fuse"], ["along the bottom edge"], PATH_ROWS[0])
    part("jack10", ["10A jack"], [], PATH_ROWS[0])
    part("fuse600", [f"{rating_ma} fuse"], ["standing at the right edge"], PATH_ROWS[1])
    part("jackma", ["mAuA jack"], [], PATH_ROWS[1])

    def side(name, which):
        p = parts[name]
        return {"left": (p["x"], p["y"] + p["h"] / 2), "right": (p["x"] + p["w"], p["y"] + p["h"] / 2),
                "top": (p["x"] + p["w"] / 2, p["y"]), "bottom": (p["x"] + p["w"] / 2, p["y"] + p["h"])}[which]

    lines, labels = [], []

    def joint(key, ends, points, words, above, below, traced_key=None):
        value = measured.get(key)
        if value is not None:
            ohms = value if isinstance(value, str) else measured.get(BEEP_OHMS.get(key, ""))
            lines.append(dict(points=points, basis="measured", words=words, ohms=ohms, a=ends[0], b=ends[1]))
            if ohms:
                labels.append((above[0], above[1], ohms, "middle"))
        elif traced_key and traced.get(traced_key):
            lines.append(dict(points=points, basis="traced", words=words, ohms=None, a=ends[0], b=ends[1]))
        else:
            return
        labels.append((below[0], below[1], below[2], "middle"))

    a = (side("jack10", "left"), side("fuse10", "right"))
    mid = (a[0][0] + a[1][0]) / 2
    joint("a_tab_to_fuse_clip", ("jack10", "fuse10"), list(a), f"the 10A jack's tab and the right-hand clip of the {rating10} fuse",
          (mid, PATH_ROWS[0] - 9), (mid, PATH_ROWS[0] + 21, ["tab to the", "right-hand clip"]), "a_jack_to_fuse")
    a = (side("jackma", "left"), side("fuse600", "right"))
    mid = (a[0][0] + a[1][0]) / 2
    joint("ma_tab_to_fuse_clip", ("jackma", "fuse600"), list(a), f"the mAuA jack's tab and the lower clip of the {rating_ma} fuse",
          (mid, PATH_ROWS[1] - 9), (mid, PATH_ROWS[1] + 21, ["tab to the", "lower clip"]), "ma_jack_to_fuse")
    # the bare wire, from the left-hand clip of the lying fuse to the pad: traced, never read
    if traced.get("fuse_to_bare_wire"):
        a = (side("fuse10", "left"), side("pad", "right"))
        lines.append(dict(points=list(a), basis="traced", words=f"the left-hand clip of the {rating10} fuse, by a bare wire, and the pad between COM and mAuA",
                          ohms=None, a="fuse10", b="pad"))
        labels.append(((a[0][0] + a[1][0]) / 2, PATH_ROWS[0] - 9, "bare wire", "middle"))
    top_com, bottom_com = side("jackcom", "top")[1], side("jackcom", "bottom")[1]
    start = side("pad", "left")
    joint("wire_end_to_com_tab", ("pad", "jackcom"), [start, (PATH_COM_X, start[1]), (PATH_COM_X, top_com)],
          "the pad between COM and mAuA and the COM jack's tab",
          ((start[0] + PATH_COM_X) / 2, start[1] - 9), ((start[0] + PATH_COM_X) / 2, start[1] + 21, ["to the", "COM jack's tab"]))
    start = side("fuse600", "left")
    joint("ma_fuse_to_com_ohms", ("fuse600", "jackcom"), [start, (PATH_COM_X, start[1]), (PATH_COM_X, bottom_com)],
          f"the {rating_ma} fuse's upper clip and the COM jack's tab",
          ((start[0] + PATH_COM_X) / 2, start[1] - 9), ((start[0] + PATH_COM_X) / 2, start[1] + 21, ["upper clip to the COM jack's tab"]))
    how = measured.get("current_paths_how")
    notes = " ".join(piece for piece in (
        f"Read with {how}." if how else "", ohms_note(measured),
        "The bare wire itself was traced on photographs and not read." if traced.get("fuse_to_bare_wire") else "") if piece)
    note_lines = wrap(notes, 104)
    bottom = max(p["y"] + p["h"] for p in parts.values())
    note_top = bottom + 56
    legend_top = note_top + len(note_lines) * P_NOTE * 1.3 + 14
    items = [("traced", "traced by eye on photographs; nothing measured"),
             ("measured", "read with a second meter on ohms; the figure is beside the line"),
             ("solid-box", "a part that we saw on the board")]
    return dict(parts=parts, lines=lines, labels=labels, notes=note_lines, note_top=note_top, legend=(items, legend_top),
                height=legend_top + 8 + len(items) * 26, ratings=(rating10, rating_ma))


def path_legend(items, top):
    out = [f'<line x1="14" y1="{top - 12:.1f}" x2="{WIDTH - 14}" y2="{top - 12:.1f}" stroke="{RULE}" stroke-width="1"/>']
    y = top + 14
    for kind, words in items:
        if kind in ("traced", "measured"):
            out.append(line([(14, y), (74, y)], kind))
        else:
            out.append(f'<rect x="14" y="{y - 8:.1f}" width="60" height="16" rx="3" fill="{WASH}" stroke="{INK}" stroke-width="1.5"/>')
        out.append(words_at(92, y + 5, words, size=P_NOTE, fill=INK))
        y += 26
    return "".join(out)


def path_svg(board):
    model = path_model(board)
    # font-family on the root, as in svg(): WeasyPrint does not read the stylesheet's variable for an SVG.
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Atkinson Hyperlegible Next, sans-serif" '
           f'viewBox="0 0 {WIDTH} {model["height"]:.0f}" width="{WIDTH}" height="{model["height"]:.0f}">']
    for item in model["lines"]:
        out.append(line(item["points"], item["basis"]))
    for part in model["parts"].values():
        out.append(path_card(part["card"], part["x"], part["y"], part["w"], part["h"]))
    for x, y, words, anchor in model["labels"]:
        out.append(words_at(x, y, words, anchor=anchor, size=P_NOTE, fill=MUTED))
    if model["notes"]:
        out.append(words_at(14, model["note_top"], model["notes"], size=P_NOTE, fill=MUTED))
    items, top = model["legend"]
    out.append(path_legend(items, top))
    out.append("</svg>")
    return "".join(out)


def path_alt(board):
    model = path_model(board)
    sentences = []
    for item in model["lines"]:
        style = {"traced": "traced on photographs, not measured", "measured": "read with a second meter on ohms"}[item["basis"]]
        extra = f", {item['ohms']}" if item.get("ohms") else ""
        sentences.append(f"{item['words'][0].upper()}{item['words'][1:]} ({style}{extra}).")
    rating10, rating_ma = model["ratings"]
    text = (f"A drawing of the meter's current path at the jack end of one {board['label']}, from photographs and measurements. "
            f"In the top row, from the left, are the pad between COM and mAuA, the {rating10} fuse, which lies along the bottom edge of "
            f"the board, and the 10A jack. In the bottom row are the {rating_ma} fuse, which stands at the right edge, and the mAuA jack. "
            "The COM jack stands at the left, between the rows. The drawing's right is the board's right, seen from the back with the "
            f"jacks along the bottom. The {rating_ma} fuse is drawn lying: its upper clip on the board is at the left of its box and its "
            "lower clip at the right. " + " ".join(sentences))
    if model["notes"]:
        text += " " + " ".join(model["notes"])
    return text


def path_fit(board):
    """The same check as fit(), for the current-path drawing: every word against its box or its gap, in Atkinson."""
    try:
        from PIL import ImageFont
    except ImportError:
        raise SystemExit("blocks --fit: Pillow is not installed")
    fonts = REPO / "build" / "fonts"
    regular = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Regular.ttf"), 100)
    bold = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Bold.ttf"), 100)
    model, problems = path_model(board), []
    width = lambda font, words, size: font.getlength(words) * size / 100
    for name, part in model["parts"].items():
        for words in part["card"]["title"]:
            if width(bold, words, P_TITLE) > part["w"] - 2 * PAD - 6:
                problems.append(f"{name}: {words!r} too wide")
        for words in part["card"]["sub"]:
            if width(regular, words, P_SUB) > part["w"] - 2 * PAD - 6:
                problems.append(f"{name}: {words!r} too wide")
    for x, y, words, anchor in model["labels"]:
        for piece in (words if isinstance(words, list) else [words]):
            half = width(regular, piece, P_NOTE) / 2
            # a label is centred on its line, in the gap between the boxes of its row: neither end may reach a box
            for p in model["parts"].values():
                if p["y"] - 4 <= y <= p["y"] + p["h"] + 40 and x - half < p["x"] + p["w"] and x + half > p["x"]:
                    problems.append(f"label {piece!r} at {x:.0f},{y:.0f} touches the box at {p['x']:.0f}")
            if x - half < 10 or x + half > WIDTH - 10:
                problems.append(f"label {piece!r} runs off the drawing")
    for words in model["notes"]:
        if width(regular, words, P_NOTE) > WIDTH - 28:
            problems.append(f"note too long: {words!r}")
    for _, words in model["legend"][0]:
        if width(regular, words, P_NOTE) > WIDTH - 92 - 14:
            problems.append(f"legend too long: {words!r}")
    return problems


# ---- a check that the words fit their boxes, in the page's own type ----------------------------------------------

def fit(board):
    """Measure every line of words of every card against its box, in Atkinson Hyperlegible Next. Needs Pillow and the
    fonts that tools/fonts.py fetches; says so and stops when it has neither."""
    try:
        from PIL import ImageFont
    except ImportError:
        raise SystemExit("blocks --fit: Pillow is not installed")
    fonts = REPO / "build" / "fonts"
    try:
        regular = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Regular.ttf"), 100)
        bold = ImageFont.truetype(str(fonts / "AtkinsonHyperlegibleNext-Bold.ttf"), 100)
    except OSError:
        raise SystemExit("blocks --fit: the fonts are not in build/fonts (python3 tools/fonts.py fetches them)")
    model = model_of(board)
    leads = model["leads"]
    problems = []
    boxes = [(name, CARDS[name], place) for name, place in model["cards"].items()]
    boxes += [(name, part["card"], part) for name, part in model["band"]["parts"].items()]
    for name, card, place in boxes:
        for kind, words in card_lines(card, {} if name in model["band"]["parts"] else leads):
            size = {"title": TITLE, "sub": SMALL, "row": ROW, "cont": ROW}[kind]
            width = 0.0
            for piece, strong in (segments(words) if kind in ("row", "cont") else [(words, kind == "title")]):
                width += (bold if strong or kind == "title" else regular).getlength(piece) * size / 100
            room = place["w"] - 2 * PAD - (9 if kind == "cont" else 0)
            if width > room:
                problems.append(f"{name}: {width:.0f} > {room:.0f}: {words!r}")
    for line_ in model["band"]["notes"]:
        if regular.getlength(line_) * SMALL / 100 > WIDTH - 28:
            problems.append(f"note: too long: {line_!r}")
    # the legend and the labels of the jack end
    items, _ = model["legend"]
    for _, words in items:
        for piece in words:
            if regular.getlength(piece) * SMALL / 100 > WIDTH - 90 - 14:
                problems.append(f"legend: too long: {piece!r}")
    return problems


if __name__ == "__main__":
    args = sys.argv[1:]
    name = next((a for a in args if not a.startswith("--")), "zt706s")
    source = REPO / "boards" / f"{name}.yml"
    if "--board-file" in args:
        source = Path(args[args.index("--board-file") + 1])
        if name == source.as_posix():
            name = "zt706s"
    import openosc

    board = yaml.safe_load(source.read_text())
    board.setdefault("id", name)
    diagram = facts(board)
    check(diagram, openosc.root(), openosc.wiki())
    out = REPO / "build" / f"blocks-{name}.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(svg(board))
    print(out)
    print(alt(board))
    print(table(board))
    print(", ".join(source_files(diagram)))
    if "--path" in args:
        out = REPO / "build" / f"current-path-{name}.svg"
        out.write_text(path_svg(board))
        print(out)
        print(path_alt(board))
    if "--word" in args:
        for piece in word_tables(board, openosc.root()):
            print(piece + "\n")
    if "--fit" in args:
        problems = fit(board) + [f"current path: {p}" for p in path_fit(board)]
        print("fit:", "all words fit" if not problems else "\n  " + "\n  ".join(problems))
    print("height", model_of(board)["height"])
