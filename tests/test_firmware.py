# SPDX-FileCopyrightText: 2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Host tests: run the firmware logic on a PC, no board needed.

    python3 tests/test_firmware.py

Uses only the standard library. If `cantools` is installed (pip install
cantools), every signal in the DBC is also checked against it.
"""

import importlib.util
import os
import random
import struct
import sys
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIM = os.path.join(ROOT, "firmware", "can_simulator")
DBC = os.path.join(SIM, "Detroit_Electric_CAN3.dbc")
sys.path.insert(0, SIM)


# --- Stand-ins for the CircuitPython modules ---------------------------------
def stub(name, **attrs):
    module = types.ModuleType(name)
    module.__dict__.update(attrs)
    sys.modules[name] = module


class FakePin:
    def __init__(self, pin, *_):
        self.value = 0 if pin.startswith("A") else True

    def switch_to_input(self, pull=None):
        pass


class FakeEncoder:
    def __init__(self, *_):
        self.position = 0


SENT = []


class FakeCan:
    def __init__(self, **kwargs):
        self.kwargs = kwargs

    def send(self, message):
        SENT.append((message.id, message.data, message.extended))


class FakeMessage:
    def __init__(self, id, data, extended=False):
        self.id, self.data, self.extended = id, data, extended


stub("board", **{p: p for p in
                 "A0 A1 A2 A3 A4 A5 D5 D6 D9 D10 D11 D12 D13 TX RX".split()})
stub("digitalio", DigitalInOut=FakePin, Pull=types.SimpleNamespace(UP=1))
stub("rotaryio", IncrementalEncoder=FakeEncoder)
stub("analogio", AnalogIn=FakePin)
stub("canio", CAN=FakeCan, Message=FakeMessage)

import dbc                                                      # noqa: E402
import sim_config                                               # noqa: E402
import simulator                                                # noqa: E402


def load_config(name):
    here = os.getcwd()
    os.chdir(SIM)                   # configuration.txt names the DBC by bare name
    try:
        return sim_config.SimConfig().load(name)
    finally:
        os.chdir(here)


def make_simulator(name):
    config = load_config(name)
    real = simulator.SimConfig
    simulator.SimConfig = lambda: types.SimpleNamespace(load=lambda: config)
    try:
        return simulator.Simulator()
    finally:
        simulator.SimConfig = real


class SimulatorTests(unittest.TestCase):
    def test_shipped_config_binds_everything(self):
        config = load_config("configuration.txt")
        with open(os.path.join(SIM, "configuration.txt")) as handle:
            lines = [l.split("#")[0].split() for l in handle]
        count = lambda word: sum(1 for l in lines if l and l[0] == word)
        self.assertEqual(len(config.pages), count("page"))
        self.assertEqual(sum(len(p.bindings) for p in config.pages), count("bind"))
        self.assertEqual(sum(len(p.constants) for p in config.pages), count("set"))

    def test_gauges_page_bytes(self):
        sim = make_simulator("configuration.txt")
        sim._inputs._sliders[0].value = 65535       # full scale: 400 A
        sim._inputs._sliders[1].value = 0           # bottom: -108000 As
        frames, _ = sim._compute(sim._config.pages[0])
        self.assertEqual(bytes(frames[0x521][0]), b"\0\0" + struct.pack(">i", 400000))
        self.assertEqual(bytes(frames[0x527][0]), b"\0\0" + struct.pack(">i", -108000))

    def test_signals_sharing_an_id_merge(self):
        sim = make_simulator("configuration.txt")
        page = [p for p in sim._config.pages if p.title == "Bender"][0]
        sim._inputs._sliders[0].value = 65535
        sim._inputs._sliders[3].value = 65535
        frames, _ = sim._compute(page)
        self.assertEqual(list(frames), [0x37])
        self.assertEqual(bytes(frames[0x37][0]),
                         struct.pack("<HBBHBB", 2000, 0xFE, 0, 1, 0, 0))

    def test_extended_id(self):
        sim = make_simulator("configuration.txt")
        page = [p for p in sim._config.pages if p.title == "VCU"][0]
        frames, _ = sim._compute(page)
        self.assertTrue(frames[0x2F0A000][1])

    def test_simple_examples(self):
        sim = make_simulator(os.path.join("examples", "simple_4_channel.txt"))
        for i, value in enumerate((0, 65535, 0, 65535)):
            sim._inputs._sliders[i].value = value
        frames, _ = sim._compute(sim._config.pages[0])
        self.assertEqual(bytes(frames[0x123][0]), bytes([0, 255, 0, 255, 0, 0, 0, 0]))
        sim = make_simulator(os.path.join("examples", "simple_1_channel.txt"))
        sim._inputs._sliders[0].value = 65535
        frames, _ = sim._compute(sim._config.pages[0])
        self.assertEqual(bytes(frames[0x123][0])[:2], struct.pack("<H", 1000))

    def test_against_cantools(self):
        try:
            import cantools
        except ImportError:
            self.skipTest("cantools not installed")
        ours = dbc.load_signals(DBC)
        # strict=False: see the DBC note in firmware/can_simulator/README.md
        theirs = cantools.database.load_file(DBC, strict=False)
        random.seed(1)
        checked = 0
        for message in theirs.messages:
            for s in message.signals:
                mine = ours[s.name]
                if mine.can_id != message.frame_id:
                    continue                        # repeated name, last one wins
                low = -(1 << (s.length - 1)) if s.is_signed else 0
                high = low + (1 << s.length) - 1
                for raw in [low, high] + [random.randint(low, high) for _ in range(18)]:
                    data = bytearray(message.length)
                    mine.encode_physical_into(data, raw * s.scale + s.offset)
                    got = message.decode(bytes(data), decode_choices=False, scaling=False)
                    self.assertEqual(got[s.name], raw, s.name)
                    checked += 1
        self.assertGreater(checked, 3000)


class VolumeTests(unittest.TestCase):
    def setUp(self):
        path = os.path.join(ROOT, "firmware", "volume_control", "code.py")
        spec = importlib.util.spec_from_file_location("volume_control", path)
        self.volume = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.volume)

    def test_ends(self):
        self.assertEqual(self.volume.target_step(1.0, 0), 50)
        self.assertEqual(self.volume.target_step(0.0, 50), 0)
        self.assertEqual(self.volume.target_step(1.2, 50), 50)

    def test_jitter_is_ignored(self):
        self.assertEqual(self.volume.target_step(0.505, 25), 25)
        self.assertEqual(self.volume.target_step(0.53, 25), 27)

    def test_settles(self):
        for i in range(1001):
            first = self.volume.target_step(i / 1000, 0)
            self.assertEqual(self.volume.target_step(i / 1000, first), first)


if __name__ == "__main__":
    unittest.main()
