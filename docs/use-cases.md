> **Unreviewed ADHD Brain Dump post AI assistant pass**

# Where sliders could be useful

What a slider offers that a button, mouse or touchscreen does not:

- **It guides the hand.** Movement along a track needs less control than movement in open space.
- **It has ends.** Pushing to a stop is a clear, repeatable action.
- **It stays where you leave it.** No need to hold a position.
- **You can feel the setting** without looking.

**How strong is the evidence?** We found good research on related ideas, listed below. In a quick search we did not find a study of physical slide controls as an input for people with limited movement. So the assistive uses here are ideas to test with people, not proven benefits.

## Assistive input

| Use | How it would work | What supports it |
|---|---|---|
| Mouse or joystick replacement | Two sliders for left-right and up-down, or one slider plus a click from a big button, Sip-N-Puff or rubber chicken | Off-the-shelf adaptive controllers already accept plain potentiometers[^xac][^trinkey] |
| Choosing from a menu or a talker (AAC device) | Each part of the slider's travel is one choice. Pause, or use a switch, to select. | Sliding reduced finger tremor compared with tapping, and lowered errors, in a touchscreen study of older adults with tremor[^swab] |
| Steadier movement with tremor | The track and end stops take some of the unwanted movement | Physical edges were used to steady pen movement for people with motor impairments[^edge] |
| Gaming | Throttle, steering, aim or fishing-reel style control, one large movement per function | Rearrangeable game controls have been built and studied[^vgaming] |
| Expression for a talker | Sliders for volume, speed or feeling while the talker speaks | Two on-screen sliders have been calibrated against an established picture scale for reporting pleasure and arousal[^affective] |
| Saying how you feel or how much it hurts | Move the slider instead of finding words or numbers. It can be read continuously. | Physical sliders and dials are used for live self-reports in research[^vr][^dance][^dial] |
| Home control | Lights, fan, bed or blind position, with the setting visible and easy to feel | Same idea as the volume control here |
| Therapy and practice | Reach-and-return exercises with distance and smoothness recorded | Our idea, no source yet. Needs a therapist's advice first. |

## Test platform

| Use | How it would work |
|---|---|
| Testing an ECU or gauge | What this board did for the Detroit Electric: pages of CAN signals under your fingers |
| Testing assistive devices | Feed a device slow, shaky, partial or drifting input on purpose, and repeat it |
| Tuning settings | Put dead zone, speed and filter strength on sliders and adjust them live while a person tries the device |

## Everyday controls

| Use | Notes |
|---|---|
| Volume per program | What deej does, and what inspired this[^deej] |
| Lighting, video and music | Where faders already are the standard control |
| Keeping your eyes on something else | A study comparing physical and touch sliders suggests that physical ones make it easier to keep your attention on the display[^jansen] |

## Where a slider is a poor fit

- People who use a single switch and do not have a reliable sliding movement
- Strong or sudden involuntary movements, which can throw the slider to its end. Filtering may help, but do not assume it does.
- Anything where a wrong value is dangerous, such as driving a wheelchair, without a separate safety design

## References

[^swab]: C. Wacharamanotham and others, "Evaluating swabbing: a touchscreen input method for elderly users with tremor", CHI 2011. <https://doi.org/10.1145/1978942.1979031>
[^edge]: J. O. Wobbrock, B. A. Myers, J. A. Kembel, "EdgeWrite: a stylus-based text entry method designed for high accuracy and stability of motion", UIST 2003. <https://doi.org/10.1145/964696.964703>
[^xac]: Microsoft, Xbox Adaptive Controller: nineteen 3.5 mm ports and two USB ports for outside inputs. <https://www.xbox.com/en-US/accessories/controllers/xbox-adaptive-controller>
[^trinkey]: Adafruit, "DIY Adaptive Game Controllers", which covers wiring potentiometers to a 3.5 mm plug. <https://learn.adafruit.com/diy-adaptive-game-controllers>
[^vgaming]: N. Villar, K. M. Gilleade, D. Ramduny-Ellis, H. Gellersen, "The VoodooIO Gaming Kit: a real-time adaptable gaming controller". <https://core.ac.uk/download/70241.pdf>
[^affective]: A. Betella, P. F. M. J. Verschure, "The Affective Slider: a digital self-assessment scale for the measurement of human emotions", PLoS ONE 11(2), 2016. <https://doi.org/10.1371/journal.pone.0148037>
[^vr]: P. Saha, R. Islam, Q. He, J. Quarles, "Slide to Report: Continuous Reporting Symptom-Specific Cybersickness in VR", arXiv 2611.07345. The authors chose a physical linear potentiometer, citing earlier work that found a linear slider the easiest to use. <https://arxiv.org/abs/2611.07345>
[^dance]: J. C. Stamm, D. C. Richardson, J. A. Ward, "Squeeze and Slide: real-time continuous self-reports with physiological arousal to evaluate emotional engagement in short films of contemporary dance", 2024. <https://research.gold.ac.uk/35736/>
[^dial]: A. M. Ruef, R. W. Levenson, "Continuous measurement of emotion: the affect rating dial". <https://bpl.studentorg.berkeley.edu/docs/104-Continuous%20measurement07.pdf>
[^jansen]: Y. Jansen, P. Dragicevic, J.-D. Fekete, "Tangible remote controllers for wall-size displays", CHI 2012. <https://doi.org/10.1145/2207676.2208691>
[^deej]: O. Harel, deej. <https://github.com/omriharel/deej>
