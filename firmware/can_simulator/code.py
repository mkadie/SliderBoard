# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Entry point: generic CAN bus simulator on the Throttle Board.

Reads /configuration.txt, then drives CAN frames from the four slide pots,
paging through signal sets with the rotary encoder. See throttle_board.md and
configuration.txt for setup. Deploy this file plus the modules and
configuration.txt (and any .dbc) to the throttle board's CIRCUITPY root.
"""

from simulator import Simulator

Simulator().run()
