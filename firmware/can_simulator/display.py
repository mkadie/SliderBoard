# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""ILI9341 page display for the simulator. Fails soft if the LCD is absent.

Shows a title row plus one row per slider (signal name + live value + unit).
Display libraries are imported lazily so the simulator still runs headless
(CAN only) when they aren't installed.
"""

from hardware_config import _pin, LCD_WIDTH, LCD_HEIGHT

NUM_ROWS = 5            # title + up to 4 sliders


class Display:
    """Five-row text readout on the 2.8" ILI9341 (or a no-op if not present)."""

    def __init__(self):
        self._rows = None
        try:
            import board
            import displayio
            import fourwire
            import terminalio
            from adafruit_display_text import label
            import adafruit_ili9341

            displayio.release_displays()
            bus = fourwire.FourWire(board.SPI(), command=_pin("lcd_dc"),
                                    chip_select=_pin("lcd_cs"),
                                    reset=_pin("lcd_reset"))
            display = adafruit_ili9341.ILI9341(bus, width=LCD_WIDTH,
                                               height=LCD_HEIGHT)
            group = displayio.Group(scale=3)
            self._rows = []
            for i in range(NUM_ROWS):
                row = label.Label(terminalio.FONT, text="", color=0xFFFFFF,
                                  x=2, y=8 + i * 14)
                group.append(row)
                self._rows.append(row)
            display.root_group = group
            print("DISP: ILI9341 ready")
        except Exception as error:          # missing display / libs -> headless
            print("DISP: unavailable ({})".format(error))

    def show(self, lines):
        """Update the rows (no-op if the display is absent)."""
        if self._rows is None:
            return
        for i in range(NUM_ROWS):
            self._rows[i].text = lines[i] if i < len(lines) else ""
