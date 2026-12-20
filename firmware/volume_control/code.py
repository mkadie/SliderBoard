# SPDX-FileCopyrightText: 2024-2026 Michael "T-Rex" Kadie (TSSFAA)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Simple volume control: one slider sets the computer's master volume.

Needs no CAN and no driver. The board shows up as a USB media keyboard and
sends volume up / volume down presses until the computer matches the slider.
Runs on any CircuitPython Feather with USB HID.

A media keyboard cannot read the volume back, so at start-up this sends enough
"down" presses to reach zero and counts from there. If you change the volume
somewhere else, the two disagree until the board restarts.
"""

import time

SLIDER_PIN = "A3"           # left to right the sliders are A3, A2, A1, A0
INVERT = True               # on this board, pushing up lowers the reading
VOLUME_STEPS = 50           # Windows moves 2 % per press, so 50 presses = 0..100 %
SAMPLES = 8                 # readings averaged each time
DEADBAND = 0.6              # in steps: the slider must move this far to count


def target_step(fraction, current, steps=VOLUME_STEPS, deadband=DEADBAND):
    """Slider position (0.0..1.0) -> volume step, ignoring small jitter."""
    wanted = max(0.0, min(1.0, fraction)) * steps
    if abs(wanted - current) < deadband:
        return current
    return int(wanted + 0.5)


def main():
    import analogio
    import board
    import usb_hid
    from adafruit_hid.consumer_control import ConsumerControl
    from adafruit_hid.consumer_control_code import ConsumerControlCode

    slider = analogio.AnalogIn(getattr(board, SLIDER_PIN))
    media = ConsumerControl(usb_hid.devices)

    for _ in range(VOLUME_STEPS):           # go to a known volume: zero
        media.send(ConsumerControlCode.VOLUME_DECREMENT)
        time.sleep(0.005)
    current = 0

    while True:
        total = 0
        for _ in range(SAMPLES):
            total += slider.value
            time.sleep(0.001)
        fraction = total / SAMPLES / 65535
        target = target_step(1.0 - fraction if INVERT else fraction, current)
        while current != target:
            if current < target:
                media.send(ConsumerControlCode.VOLUME_INCREMENT)
                current += 1
            else:
                media.send(ConsumerControlCode.VOLUME_DECREMENT)
                current -= 1
            time.sleep(0.005)
        time.sleep(0.01)


if __name__ == "__main__":
    main()
