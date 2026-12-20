> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Firmware

All CircuitPython.

| Folder | What it does | Feather |
|---|---|---|
| [`can_simulator`](can_simulator/) | Pages of CAN signals you set with the sliders. Built for Jay Leno's gauge set, works for any CAN receiver. | ESP32-S3 or ESP32-S2 |
| [`volume_control`](volume_control/) | One slider sets the computer's volume over USB | Any Feather with USB HID |

Only one runs at a time: each folder's `code.py` goes to the root of the board's CIRCUITPY drive.
