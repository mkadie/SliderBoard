# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""CAN bus for the simulator: canio init + frame send."""

import board
import digitalio
import canio

from hardware_config import _pin


class CanBus:
    """Owns the canio bus and sends frames (same front-end as the T-Rex Box)."""

    def __init__(self, baudrate):
        # Bring the transceiver out of standby if the board gates it.
        if hasattr(board, "CAN_STANDBY"):
            digitalio.DigitalInOut(board.CAN_STANDBY).switch_to_output(False)
        self._can = canio.CAN(rx=_pin("can_rx"), tx=_pin("can_tx"),
                              baudrate=baudrate, auto_restart=True)

    def send(self, can_id, data, extended=False):
        """Send one CAN frame (data is a bytes/bytearray)."""
        self._can.send(canio.Message(id=can_id, data=bytes(data),
                                     extended=extended))
