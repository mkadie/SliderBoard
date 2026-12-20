> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Hardware

| File | What it is |
|---|---|
| `ThrottleBoard.sch`, `ThrottleBoard.brd` | Schematic and board, EAGLE 9 format, opens in Fusion Electronics. Keep the two files together: they share a name. |
| `BOM.csv` | Parts list taken from the schematic |

The files still carry the original name, ThrottleBoard. The board is marked "Linear Pot Util Board V1.0 2024/03/21".

- Two copper layers, about 146.5 x 145.1 mm, four 4 mm mounting holes
- Four 60 mm slide potentiometers, about 39 mm apart centre to centre
- Checked against each other: every part and every net match between schematic and board, and nothing is left unrouted

## Pin map

Taken from the schematic netlist. It matches `firmware/can_simulator/hardware_config.py`.

| Function | Feather pin | Where on the board |
|---|---|---|
| Slider, leftmost | A3 | front, with the display at the top |
| Slider, second from left | A2 | |
| Slider, third from left | A1 | |
| Slider, rightmost | A0 | |
| Encoder A, B, button | D5, D6, D13 | top right |
| CAN TX, RX | D11, D12 | to the SN65HVD232 |
| LCD CS, DC, reset | A5, TX, A4 | |
| Touch CS, IRQ | D9, D10 | |
| microSD CS | RX | shares the SPI bus with the LCD |
| I2C (OLED, EEPROM) | SDA, SCL | |

**Slider direction:** ground is at the display end. Push a slider towards the display and the reading goes *down*; pull it towards you and it goes up. The firmware notes say how to flip it.

## Power: USB or external, never both

| Powered from | Use it for |
|---|---|
| The Feather's USB port | Volume control, programming, and bench work next to a computer |
| The X2 screw terminal (V+ and GND) | Running without a computer |

This board was designed for one or the other. The 5 V regulator fed by X2 connects straight to the Feather's USB 5 V pin, with no diode between them. With both plugged in, the regulator and the computer's USB port drive the same wire, which can damage either one.

**Unplug X2 before you connect USB**, including when you only want to change the configuration file.

## Known issues

Read these before ordering a board.

1. **Power it from USB or from X2, never both.** See [Power](#power-usb-or-external-never-both).

2. **Resistor arrays RN1 and I2C_PULLUP are ambiguous.** The schematic says 1k, but the part number CAY16-331J4LF is the code for 330 Ohm. 330 Ohm is too strong for I2C pull-ups. Order by value, not by that part number.

3. **D3 clamps CAN+ to CAN-, not to ground.** It is not full ESD protection. Fine on a bench; look at it again before using the board in a vehicle.

4. **The two OLED headers have power and ground swapped**, so between them they fit both common pin orders. Plugging a module into the wrong one reverses its supply.

5. **The HT7550-1 is a small regulator.** Check the current your Feather and backlight draw before running from X2.
