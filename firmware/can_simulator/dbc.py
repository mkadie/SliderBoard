# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Minimal DBC reader: extract signal definitions for the simulator.

Parses `BO_` (message) and `SG_` (signal) lines into Signal objects keyed by
name. Everything else (value tables, attributes, comments, multiplexing) is
ignored. Enough to drive the simulator from a real .dbc; not a full DBC parser.
"""

from signals import Signal


def _parse_sg(line, can_id, extended, dlc):
    """Parse one ` SG_ Name : start|len@order sign (scale,offset) [min|max] "unit" ...`."""
    body = line.split("SG_", 1)[1].strip()
    name, rest = body.split(":", 1)
    name = name.strip()
    rest = rest.strip()

    layout, rest = rest.split(" ", 1)          # 'start|len@order+/-'
    start_s, after = layout.split("|", 1)
    len_s, order_sign = after.split("@", 1)
    little_endian = order_sign[0] == "1"       # 1 = Intel, 0 = Motorola
    signed = order_sign[1] == "-"

    scale_off = rest[rest.index("(") + 1:rest.index(")")]
    scale_s, offset_s = scale_off.split(",", 1)
    minmax = rest[rest.index("[") + 1:rest.index("]")]
    min_s, max_s = minmax.split("|", 1)

    unit = ""
    if '"' in rest:
        q = rest.index('"')
        unit = rest[q + 1:rest.index('"', q + 1)]

    return Signal(name, can_id, extended, int(start_s), int(len_s),
                  little_endian, signed, float(scale_s), float(offset_s),
                  float(min_s), float(max_s), unit, dlc)


def load_signals(path):
    """Parse a .dbc file -> dict {signal_name: Signal}."""
    signals = {}
    can_id = 0
    extended = False
    dlc = 8
    with open(path, "r") as handle:
        for raw in handle:
            line = raw.strip()
            if line.startswith("BO_ "):
                # 'BO_ <rawid> <name>: <dlc> <node>'
                parts = line.split()
                raw_id = int(parts[1])
                extended = (raw_id & 0x80000000) != 0   # high bit = 29-bit ID
                can_id = raw_id & 0x1FFFFFFF
                try:
                    dlc = int(parts[3])
                except (IndexError, ValueError):
                    dlc = 8
            elif line.startswith("SG_ "):
                try:
                    sig = _parse_sg(line, can_id, extended, dlc)
                    signals[sig.name] = sig
                except Exception as error:               # skip malformed signals
                    print("DBC: skip signal ({})".format(error))
    return signals
