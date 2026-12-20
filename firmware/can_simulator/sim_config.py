# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Parse configuration.txt into pages of slider->signal bindings.

Directives (one per line; text after '#' is a comment):

    baud <bits_per_sec>                      CAN bitrate (default 500000)
    dbc <file.dbc>                           load signal defs from a DBC
    signal <name> <id_hex> <ext> <start> <len> <order> <sign> <scale> <offset> <min> <max> [unit]
                                             inline signal definition
                                             order: 0=Motorola/big, 1=Intel/little
                                             sign:  + unsigned, - signed
    page <title...>                          start a new page
    bind <slider 0..3> <signal_name> [min] [max]
                                             slider drives a signal on this page;
                                             optional min/max override the slider's
                                             physical range (needed for DBC signals
                                             whose min/max are the full type range)
    set <signal_name> <physical_value>       fixed-value signal on this page
                                             (e.g. a status byte a receiver needs)

Signals are resolved by name from loaded DBCs and inline definitions. `bind`
and `set` signals sharing a CAN ID are merged into one frame.
"""

from signals import Signal
import dbc

DEFAULT_PATH = "/configuration.txt"


class Page:
    """A simulator page: a title plus slider bindings and fixed-value signals."""

    def __init__(self, title):
        self.title = title
        self.bindings = []      # list of (slider_index, Signal)
        self.constants = []     # list of (Signal, physical_value)


class SimConfig:
    """Loads and holds the simulator configuration (signals + pages)."""

    def __init__(self):
        self.baud = None
        self.signals = {}       # name -> Signal
        self.pages = []

    def load(self, path=DEFAULT_PATH):
        """Parse `path`; returns self. Bad lines are reported and skipped."""
        page = None
        with open(path, "r") as handle:
            for raw in handle:
                line = raw.split("#", 1)[0].strip()
                if not line:
                    continue
                parts = line.split()
                key = parts[0]
                try:
                    if key == "baud":
                        self.baud = int(parts[1])
                    elif key == "dbc":
                        self.signals.update(dbc.load_signals(parts[1]))
                        print("CFG: loaded DBC {}".format(parts[1]))
                    elif key == "signal":
                        sig = self._parse_inline_signal(parts)
                        self.signals[sig.name] = sig
                    elif key == "page":
                        page = Page(line[len("page"):].strip())
                        self.pages.append(page)
                    elif key == "bind":
                        self._add_binding(page, parts)
                    elif key == "set":
                        self._add_constant(page, parts)
                    else:
                        print("CFG: unknown directive '{}'".format(key))
                except Exception as error:
                    print("CFG: bad line '{}' ({})".format(line, error))
        return self

    def _parse_inline_signal(self, parts):
        # signal name id ext start len order sign scale offset min max [unit]
        unit = parts[12] if len(parts) > 12 else ""
        return Signal(
            parts[1], int(parts[2], 16), parts[3] == "1",
            int(parts[4]), int(parts[5]), parts[6] == "1", parts[7] == "-",
            float(parts[8]), float(parts[9]), float(parts[10]), float(parts[11]),
            unit)

    def _add_binding(self, page, parts):
        if page is None:
            print("CFG: 'bind' before any 'page'")
            return
        sig = self.signals.get(parts[2])
        if sig is None:
            print("CFG: bind unknown signal '{}'".format(parts[2]))
            return
        # Optional min/max override the slider's physical range.
        phys_min = float(parts[3]) if len(parts) > 3 else sig.phys_min
        phys_max = float(parts[4]) if len(parts) > 4 else sig.phys_max
        page.bindings.append((int(parts[1]), sig, phys_min, phys_max))

    def _add_constant(self, page, parts):
        if page is None:
            print("CFG: 'set' before any 'page'")
            return
        sig = self.signals.get(parts[1])
        if sig is None:
            print("CFG: set unknown signal '{}'".format(parts[1]))
            return
        page.constants.append((sig, float(parts[2])))
