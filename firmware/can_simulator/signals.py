# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""CAN signal definition and value encoding for the generic simulator.

A Signal maps a physical value into a field of bits inside a CAN frame using
DBC conventions: Intel (little-endian, DBC `@1`) or Motorola (big-endian, DBC
`@0`), signed/unsigned, with scale and offset. The bit packer is pure and
host-testable (no hardware imports).
"""


def _place_bits(data, start_bit, length, raw, little_endian):
    """OR `length` bits of `raw` into bytearray `data` at `start_bit`.

    Intel (little_endian): `start_bit` is the LSB position; bits ascend.
    Motorola: `start_bit` is the signal's MSB position in the DBC "sawtooth"
    numbering; bits descend, jumping to the next byte's MSB (+15) at a byte
    boundary. Validated against byte-aligned big-endian fields (e.g. a 32-bit
    value at start bit 23 fills bytes 2..5 big-endian).
    """
    raw &= (1 << length) - 1                    # mask to width (two's complement)
    if little_endian:
        for i in range(length):
            if raw & (1 << i):
                pos = start_bit + i
                data[pos // 8] |= 1 << (pos % 8)
    else:
        pos = start_bit
        for i in range(length):
            if raw & (1 << (length - 1 - i)):   # MSB first
                data[pos // 8] |= 1 << (pos % 8)
            pos = pos + 15 if pos % 8 == 0 else pos - 1


class Signal:
    """One CAN signal: where its bits live and how to scale a value into them."""

    def __init__(self, name, can_id, extended, start_bit, length,
                 little_endian, signed, scale, offset, phys_min, phys_max,
                 unit="", dlc=8):
        self.name = name
        self.can_id = can_id
        self.extended = extended
        self.start_bit = start_bit
        self.length = length
        self.little_endian = little_endian
        self.signed = signed
        self.scale = scale
        self.offset = offset
        self.phys_min = phys_min
        self.phys_max = phys_max
        self.unit = unit
        self.dlc = dlc

    def _raw_from_physical(self, physical):
        """Physical value -> raw integer field value, clamped to the bit width."""
        raw = int(round((physical - self.offset) / self.scale))
        if self.signed:
            low = -(1 << (self.length - 1))
            high = (1 << (self.length - 1)) - 1
        else:
            low = 0
            high = (1 << self.length) - 1
        if raw < low:
            raw = low
        elif raw > high:
            raw = high
        return raw

    def encode_physical_into(self, data, physical):
        """Place a physical value into frame bytes `data` (via scale/offset)."""
        _place_bits(data, self.start_bit, self.length,
                    self._raw_from_physical(physical), self.little_endian)
