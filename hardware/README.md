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

## Known issues

Read these before ordering a board.

1. **Do not connect USB and X2 power together.** The 5 V regulator output goes straight to the Feather's USB pin, with no diode between them. Both at once ties the regulator to the computer's USB 5 V.

2. **Check RN1 and I2C_PULLUP on boards that are already built.** The original files said 1k but named CAY16-331J4LF, which is the 330 Ohm part. The files now name the 1k part, CAY16-102J4LF. If the array on your board is marked 331, it is 330 Ohm, which is too strong for I2C pull-ups.

3. **D3 clamps CAN+ to CAN-, not to ground.** It is not full ESD protection. Fine on a bench; look at it again before using the board in a vehicle.

4. **The two OLED headers have power and ground swapped**, so between them they fit both common pin orders. Plugging a module into the wrong one reverses its supply.

5. **The HT7550-1 is a small regulator.** Check the current your Feather and backlight draw before running from X2.
