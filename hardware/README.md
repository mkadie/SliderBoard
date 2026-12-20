> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Hardware

| File | What it is |
|---|---|
| `ThrottleBoard.sch`, `ThrottleBoard.brd` | Schematic and board, EAGLE 9 format, opens in Fusion Electronics. Keep the two files together: they share a name. |
| `BOM.csv` | Parts list taken from the schematic |

The files still carry the original name, ThrottleBoard. The board is marked "Linear Pot Util Board". These files are V1.1, dated 2026/12/19. The boards built so far are V1.0, dated 2024/03/21.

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

## Power

Look at the version printed on the back of the board.

| Board | USB and X2 external power |
|---|---|
| **V1.0** 2024/03/21 (built) | **Use one or the other, never both.** Both drive the same wire, which can damage the regulator or the computer's USB port. Unplug X2 before you connect USB. |
| **V1.1** 2026/12/19 (not built yet) | USB switches the external power off by itself. |

### How the V1.1 switch works

Q1, a P-channel MOSFET, sits between the external regulator and the Feather. Its gate is wired to the Feather's USB pin.

- **USB plugged in:** the gate is high, Q1 is off, and the Feather runs from USB.
- **USB unplugged:** R15 pulls the gate low, Q1 turns on, and the Feather runs from X2.

External power now goes to the Feather's **BAT** pin. On V1.0 it went to the USB pin, so a MOSFET there would have seen the external supply as USB and switched itself off. Adafruit also [advises against powering a Feather through its USB pin](https://learn.adafruit.com/adafruit-esp32-s3-feather/power-management).

Three rules for V1.1:

1. **The regulator must be a 4.0 V part**, HT7540-1. The BAT pin is made for a battery of up to 4.2 V, so do not fit the old 5 V part.
2. **Do not plug a LiPo battery into the Feather on this board.** It shares the BAT pin with the external supply. With USB unplugged it would feed back into the regulator, even with nothing connected to X2.
3. **Use an Adafruit Feather, or check the schematic of any other make.** The design relies on the Feather's own battery and USB power circuit.

The board may restart when you unplug USB, because Q1 takes a moment to turn on.

## Known issues

Read these before ordering a board.

1. **V1.0 boards: power from USB or from X2, never both.** V1.1 fixes this. See [Power](#power).

2. **Resistor arrays RN1 and I2C_PULLUP are ambiguous.** The schematic says 1k, but the part number CAY16-331J4LF is the code for 330 Ohm. 330 Ohm is too strong for I2C pull-ups. Order by value, not by that part number.

3. **D3 clamps CAN+ to CAN-, not to ground.** It is not full ESD protection. Fine on a bench; look at it again before using the board in a vehicle.

4. **The two OLED headers have power and ground swapped**, so between them they fit both common pin orders. Plugging a module into the wrong one reverses its supply.

5. **The regulator is small**, 100 mA at most. Check the current your Feather and backlight draw before running from X2.
