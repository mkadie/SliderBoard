# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Physical inputs for the simulator: 4 slide pots + rotary encoder + button."""

import time
import digitalio
import rotaryio
from analogio import AnalogIn

from hardware_config import _pin, SLIDER_KEYS

BUTTON_DEBOUNCE_S = 0.05


class Inputs:
    """Reads the slide pots (as 0..1 fractions), encoder deltas, and button."""

    def __init__(self):
        self._sliders = [AnalogIn(_pin(key)) for key in SLIDER_KEYS]
        self._encoder = rotaryio.IncrementalEncoder(_pin("enc_a"), _pin("enc_b"))
        self._last_position = self._encoder.position
        self._button = digitalio.DigitalInOut(_pin("enc_button"))
        self._button.switch_to_input(pull=digitalio.Pull.UP)
        self._last_button = self._button.value
        self._last_edge = time.monotonic()

    def slider_fraction(self, index):
        """Slide pot reading as 0.0..1.0."""
        return self._sliders[index].value / 65535

    def encoder_delta(self):
        """Signed encoder steps since the last call (0 if still)."""
        position = self._encoder.position
        delta = position - self._last_position
        self._last_position = position
        return delta

    def button_pressed(self):
        """True once per debounced press (active-low falling edge)."""
        now = time.monotonic()
        value = self._button.value
        pressed = False
        if value != self._last_button and (now - self._last_edge) > BUTTON_DEBOUNCE_S:
            self._last_edge = now
            if value is False:
                pressed = True
            self._last_button = value
        return pressed
