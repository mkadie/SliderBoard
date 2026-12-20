> **Unreviewed ADHD Brain Dump post AI assistant pass**

# CAN simulator

Stands in for the other boxes on a CAN bus so you can test a receiver on the bench. Written for the dash ECU in Jay Leno's 1914 Detroit Electric, and driven entirely by a text file, so it works for anything else on CAN.

- **Turn the encoder** to change page.
- **Move a slider** to set the signal bound to it on that page. The display shows its name and live value.
- **Press the encoder** to stop or restart sending. Stopping is how you test what a receiver does when the bus goes quiet.

## Install

**Power the board from USB or from the X2 terminal, never both.** [Why](../../hardware/README.md#power-usb-or-external-never-both).

1. Put CircuitPython 10 on an Adafruit Feather ESP32-S3. The ESP32-S2 Feather has CAN too, but check the pin names in `hardware_config.py`.
2. Copy every `.py` file here, `configuration.txt` and `Detroit_Electric_CAN3.dbc` to the CIRCUITPY drive.
3. Run `circup install adafruit_ili9341 adafruit_display_text`. Without the display or the libraries it still runs, sending CAN only.
4. Press reset.

Wire CAN+ to CAN+ and CAN- to CAN-. A two-board bench bus needs 120 Ohm at both ends: fit the H8 jumper here and terminate the other board.

## Pages shipped, for the Detroit Electric

| Page | Slider 0 (right) | Slider 1 | Slider 2 | Slider 3 (left) |
|---|---|---|---|---|
| Gauges | Pack current, 0 to 400 A | Charge counter, full range of the charge gauge | | |
| Charging | Charger status | Charger voltage | Charger current | |
| Faults | Main contactor fault | DC voltage safe light fault | | |
| Bender | Isolation resistance | | | Warnings and alarms |
| VCU | Run mode | Drive mode | Run time | |
| DC-DC | Output voltage | Output current | HV input voltage | Temperature |
| DriverInputs | Accelerator pedal | Brake switch | Ignition switch | Start switch |

## Make your own

Edit `configuration.txt` on the drive and press reset. Its header lists every directive. Two starting points that need no DBC file:

- [`examples/simple_4_channel.txt`](examples/simple_4_channel.txt): four sliders, one byte each, one message
- [`examples/simple_1_channel.txt`](examples/simple_1_channel.txt): one slider as a 0 to 100 % throttle

**To flip a slider**, swap its limits: `bind 0 Throttle 100 0`.

## Good to know

- **Use it on a bench bus only.** It sends messages that a real vehicle would believe. Never connect it to a vehicle that can move or that has high voltage live.
- A slider may not read all the way to the top, because the ESP32-S3 converter can run out of range just below 3.3 V. Check the top reading on the display, and stretch the `bind` limits if you need the full span.
- Signals are looked up by name. If two messages in a DBC use the same signal name, only the last one can be bound.

## About the DBC file

`Detroit_Electric_CAN3.dbc` was compiled for this project from the vendors' own protocol documents (Isabellenhuette IVT-S, Bender iso175, AEM CCU and VCU200). It is a bench aid, not a vendor file. Check it against the current vendor document before relying on it. The product names belong to their owners.

Changed for this repository: six comment and value-table lines pointed at message IDs that do not exist, and now point at the right ones. Still open: `Stop_Command_State` overlaps `Run_Time` in message M100, so strict DBC tools reject the file (in cantools, load it with `strict=False`). The simulator does not use `Stop_Command_State`.
