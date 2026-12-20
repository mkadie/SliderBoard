# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generic CAN bus simulator orchestrator.

Drives CAN frames from slide-pot positions, organized into pages selected with
the rotary encoder. Each page binds up to 4 sliders to signals (and may pin
fixed-value signals with `set`); the bound signals' frames are rebuilt from the
live slider values and broadcast on a fixed period. The button toggles transmit
so a receiver's bus-timeout / fail-safe can be exercised.
"""

import time

from can_bus import CanBus
from inputs import Inputs
from display import Display
from sim_config import SimConfig
from hardware_config import CAN_BAUDRATE, NUM_SLIDERS

SEND_PERIOD_S = 0.05        # rebuild + broadcast the current page's frames @ 20 Hz
DISPLAY_PERIOD_S = 0.20     # LCD refresh @ 5 Hz


class Simulator:
    """Ties configuration + inputs + CAN tx + display into the run loop."""

    def __init__(self):
        self._config = SimConfig().load()
        baud = self._config.baud if self._config.baud else CAN_BAUDRATE
        self._can = CanBus(baud)
        self._inputs = Inputs()
        self._display = Display()
        self._page_index = 0
        self._tx_on = True
        print("SIM: {} page(s), CAN @ {} bps".format(
            len(self._config.pages), baud))

    def _page_count(self):
        return len(self._config.pages)

    def _current_page(self):
        if not self._config.pages:
            return None
        return self._config.pages[self._page_index % self._page_count()]

    def _compute(self, page):
        """Build the page's CAN frames and the per-slider display values.

        Returns (frames, rendered):
          frames   -> {can_id: [bytearray, extended]}
          rendered -> {slider_index: (name, physical, unit)}
        Signals sharing a CAN id merge into one frame.
        """
        frames = {}
        rendered = {}

        def frame_for(sig):
            entry = frames.get(sig.can_id)
            if entry is None:
                entry = [bytearray(sig.dlc), sig.extended]
                frames[sig.can_id] = entry
            return entry[0]

        # Fixed-value signals first, then slider-driven (sliders win on overlap).
        for sig, physical in page.constants:
            sig.encode_physical_into(frame_for(sig), physical)
        for slider_index, sig, phys_min, phys_max in page.bindings:
            fraction = self._inputs.slider_fraction(slider_index)
            physical = phys_min + fraction * (phys_max - phys_min)
            sig.encode_physical_into(frame_for(sig), physical)
            rendered[slider_index] = (sig.name, physical, sig.unit)

        return frames, rendered

    def run(self):
        """Main loop: page scroll, frame build/send, display refresh."""
        now = time.monotonic()
        next_send = now
        next_display = now

        while True:
            now = time.monotonic()

            # Encoder scrolls pages (wraps around).
            delta = self._inputs.encoder_delta()
            if delta and self._page_count():
                self._page_index = (self._page_index + delta) % self._page_count()

            # Button toggles transmit (OFF -> receiver sees a bus timeout).
            if self._inputs.button_pressed():
                self._tx_on = not self._tx_on
                print("SIM: TX {}".format("ON" if self._tx_on else "OFF"))

            page = self._current_page()
            frames, rendered = ({}, {}) if page is None else self._compute(page)

            if self._tx_on and now >= next_send:
                next_send = now + SEND_PERIOD_S
                for can_id, entry in frames.items():
                    self._can.send(can_id, entry[0], entry[1])

            if now >= next_display:
                next_display = now + DISPLAY_PERIOD_S
                self._render(page, rendered)

            time.sleep(0.005)

    def _render(self, page, rendered):
        if page is None:
            self._display.show(["No pages in", "configuration.txt"])
            return
        header = "{}{} {}/{}".format(
            "" if self._tx_on else "OFF ", page.title,
            (self._page_index % self._page_count()) + 1, self._page_count())
        lines = [header]
        for i in range(NUM_SLIDERS):
            if i in rendered:
                name, physical, unit = rendered[i]
                lines.append("{}:{:>6.0f}{}".format(name[:8], physical, unit[:3]))
            else:
                lines.append("")
        self._display.show(lines)
