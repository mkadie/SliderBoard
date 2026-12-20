> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Slider Board

Four sliders, a knob and a screen in a box. It started as a test tool for cars, also works as a volume control, and is now on its way to becoming an input device for people who find buttons, mice or joysticks hard to use.

![The Slider Board case with four sliders, a display window and an encoder knob](docs/images/case.png)

*Drawn from the CAD file. Photos to come.*

## What it has done so far

**Jay Leno's 1914 Detroit Electric.** This is the interesting one. The car is getting a modern electric drivetrain and a pair of custom analog gauges. I built the ECU that drives the gauge pack and does everything that is missing between the other devices. To test that ECU without the car, the Slider Board pretends to be the rest of the car. It has page after page of CAN bus signals: pack current, charge, charger state, faults, pedal and switches. Turn the knob to change page, move a slider, and watch the gauge follow. Press the knob and the bus goes quiet, which shows whether the ECU fails safe.

**Simple CAN simulators.** The same board sends one to four channels for testing other CAN devices. [Two example files](firmware/can_simulator/examples/) show how.

**A volume control for my Windows PC.** This part was inspired by a Linus Tech Tips video that built an open-source Arduino volume mixer, [deej](https://github.com/omriharel/deej).[^ltt][^deej]

## Where it is going

The board will join our assistive device ecosystem in two roles:

1. **A test platform.** Sliders make repeatable analog signals, which is what you need to test how a device handles a slow, shaky or partial movement.
2. **An input device.** Some people can move an arm but cannot press a small button. A slider has a track that guides the movement, an end stop you can push against, and a position you can feel. Paired with a big button, a [Sip-N-Puff](https://github.com/mkadie/SipNPuff) or even a rubber chicken for the click, it could stand in for a mouse or joystick.

We have ideas about who this helps, not proof. See [where sliders could be useful](docs/use-cases.md).

## We need your help: how should the sliders be arranged?

This board has four sliders in a row because that suited a car. **That is probably the wrong layout for most people.** We need to talk with people who would use it, and with the therapists and families who know them, before we design the next one.

We are also considering a **modular version**, where each slider is its own piece that can be moved around or plugged in in different ways. Read [the arrangement questions and the options so far](docs/slider-arrangement.md), then [open an issue](../../issues) and tell us what would work for you.

## What is here

| Folder | Contents |
|---|---|
| [`hardware`](hardware/) | Schematic, board, parts list, pin map and **known issues to read before ordering** |
| [`enclosure`](enclosure/) | Fusion and STEP files for the printed case |
| [`firmware`](firmware/) | CAN simulator and volume control, in CircuitPython |
| [`docs`](docs/) | Use cases, arrangement questions, references |
| [`tests`](tests/) | Checks that run on a PC: `python3 tests/test_firmware.py` |

It uses an Adafruit Feather ESP32-S2 or ESP32-S3 when it needs CAN, and any Feather when it does not.

**What is not here:** the code for the Detroit Electric's dash ECU, the box this simulator was built to test. It is a different board, and it is not useful unless you are building a retro-mod of a 100-year-old car.

## Status

| Part | State |
|---|---|
| Board V1.0 and case | Built and used on the bench |
| CAN simulator | Used on the bench to drive the Detroit Electric gauges. The message encoding also matches an independent CAN library for every signal it can bind. |
| Volume control | Worked in 2024. The cleaned-up version here still has to be run on the board. |
| Assistive input (USB joystick, mouse or I2C) | Planned |
| Board V1.1, modular sliders | Not started. [Why we are waiting](#why-v11-is-waiting) |

### Why V1.1 is waiting

V1.0 works, so we are sharing it as it is. V1.1 should let the sliders be moved quickly while testing with people with special needs. A new board with the same fixed layout would not help with that, and we do not want to guess the layout before [asking the people who would use it](docs/slider-arrangement.md).

Smaller fixes are being held for V1.1 so they go into one new board. The first is [a switch that cuts external power when USB is plugged in](https://github.com/mkadie/SliderBoard/pull/1). Until then, use USB or external power, never both.

**This is not a medical device** and has not been tested with users. The CAN simulator is for a bench bus only, never a moving vehicle.

## Credits

- **[deej](https://github.com/omriharel/deej)** by Omri Harel, the open-source volume mixer that started this (MIT licence). No deej code is used here.
- **[Linus Tech Tips](https://www.youtube.com/watch?v=8BxVi6YiicQ)**, whose video showed me deej.
- **Adafruit**, for the Feather boards, CircuitPython and its libraries, and the Feather parts and models used in the design files.

## Licence

Hardware and enclosure: CERN-OHL-S-2.0. Firmware: GPL-3.0-or-later. Documents: CC BY-SA 4.0. In short: use it, change it, sell it, and share your changes under the same terms. Details in [LICENSE.md](LICENSE.md).

---

Michael "T-Rex" Kadie, [TSSFAA](https://tssfaa.com) (T-Rex Successful, Slightly Famous, Autistic Adult), YouTube: [@but_Idigress](https://www.youtube.com/@but_Idigress)

[^ltt]: Linus Tech Tips, "I Made This for Under $10. You Can Too - Handy Tech Under $100", YouTube, 2024. <https://www.youtube.com/watch?v=8BxVi6YiicQ>. Some write-ups quote an earlier title, "Everyone Needs This and it's Under $10 - Handy Tech Under $100".
[^deej]: Omri Harel, deej, an open-source hardware volume mixer for Windows and Linux. <https://github.com/omriharel/deej>
