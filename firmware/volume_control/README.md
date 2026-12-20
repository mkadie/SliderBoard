> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Volume control

The leftmost slider sets the computer's master volume. The board shows up as a USB media keyboard, so there is nothing to install on the computer.

Copy `code.py` to the CIRCUITPY drive of any Feather with USB HID, then run `circup install adafruit_hid`. No CAN parts are needed.

This is a cleaned-up version of code that ran on the board in 2024. The slider logic passes its tests on a PC; **this version has not been run on the board yet.**

For a separate slider per program, use [deej](https://github.com/omriharel/deej), the project that inspired this one.
