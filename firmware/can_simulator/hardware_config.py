# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Pin map and hardware constants for the Throttle Board generic CAN simulator.

Adafruit ESP32-S3 Feather; pins per the ThrottleBoard v9 schematic. All physical
pins live here as board-alias strings, resolved with _pin() at init time.
"""

import board

# --- Pin map: logical name -> ESP32-S3 Feather board alias ------------------
BOARD = {
    "can_tx":     "D11",   # SN65HVD232 D
    "can_rx":     "D12",   # SN65HVD232 R
    "slider0":    "A0",    # slide pot wiper 0
    "slider1":    "A1",    # slide pot wiper 1
    "slider2":    "A2",    # slide pot wiper 2
    "slider3":    "A3",    # slide pot wiper 3
    "enc_a":      "D5",    # rotary encoder A (page scroll)
    "enc_b":      "D6",    # rotary encoder B
    "enc_button": "D13",   # encoder pushbutton (TX toggle)
    "lcd_cs":     "A5",    # ILI9341 chip-select
    "lcd_dc":     "TX",    # ILI9341 data/command
    "lcd_reset":  "A4",    # ILI9341 reset
}

SLIDER_KEYS = ("slider0", "slider1", "slider2", "slider3")
NUM_SLIDERS = 4

CAN_BAUDRATE = 500_000     # default; configuration.txt "baud" overrides
LCD_WIDTH = 320
LCD_HEIGHT = 240


def _pin(name):
    """Resolve a logical pin name (or raw board alias) to a board pin object."""
    if name is None:
        return None
    return getattr(board, BOARD.get(name, name))
