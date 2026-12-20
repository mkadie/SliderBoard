> **Unreviewed ADHD Brain Dump post AI assistant pass**

# How should the sliders be arranged?

**We do not know yet, and we should not guess.** The layout on this board came from a car test bench. Before drawing another one, we need to talk with people who would use it.

## Who we want to hear from

- People who find buttons, mice, joysticks or touchscreens hard to use
- Occupational therapists, speech-language pathologists and assistive technology specialists
- Family members and caregivers, alongside the person and not in place of them

[Open an issue](../../../issues) to answer any of the questions below. Please leave out medical details and anything private: issues are public.

## What we want to ask

**About the movement**
1. Which movement is easiest for you: side to side, towards and away, or up and down?
2. Which part of you would move it: fingers, a fist, forearm, elbow, foot, chin, mouthstick?
3. How far can you move comfortably, and does that change during the day?

**About the slider**

4. How stiff should it be? Should it stay put, or spring back to the middle?
5. What should you hold or push: a small cap, a large knob, a T-bar, a cup for a fist, a strap?
6. Do clicks or bumps along the track help, or get in the way?

**About the arrangement**

7. How many sliders could you use without hitting the wrong one? Is one enough?
8. How far apart should they be? This board has about 39 mm between centres.
9. Side by side, end to end, in a fan around your hand, or one for each hand?
10. Flat on a table, tilted, on a wheelchair tray, or on an arm?

**About the job**

11. What would you want to control first?
12. How would you click or say yes: pause, push to the end, a second switch, breath?

## The modular idea

Instead of one fixed board, each slider becomes its own small piece, so the layout can change to fit the person, and change again later. Nothing here is decided.

| Way to connect | Good | Not so good |
|---|---|---|
| **Fixed board** (what we have) | Simple, sturdy, cheapest | One layout for everyone |
| **Separate slider on a 3.5 mm plug** | Plugs into adaptive controllers people already own | One cable per slider, and only as many as there are sockets |
| **Sliders chained on I2C cables** (STEMMA QT or Qwiic) | One cable run, can mix with buttons and other sensors | Each one needs its own small chip and address, and cables must stay short |
| **Magnetic or peg base, sliders placed anywhere** | Quick to rearrange while someone tries it | Must not shift in use, and the wiring is still needed |
| **Smart surface that powers and reads whatever is placed on it** | Neatest to use | Hardest to build |

The last one has been built before. VoodooIO, from Lancaster University, let people push buttons, knobs and sliders into a flexible sheet that powered them and recognised each one.[^voodoo][^thesis] It is the closest earlier work we have found, and worth learning from.

### What a module would need

- To tell the host what it is, so it works when plugged in
- Its own settings for range, direction and filtering, so they travel with the person
- A mount that holds under a hard push, and comes off without tools
- A choice of knobs

## A cheap first step

Before making any electronics: print loose slider holders, stick them to a tray with hook-and-loop tape, and let people move them around. Write down where they end up. That tells us more than another PCB would.

[^voodoo]: N. Villar, H. Gellersen, "A malleable control structure for softwired user interfaces", TEI 2007, pages 49 to 56. <https://doi.org/10.1145/1226969.1226980>
[^thesis]: N. Villar, "Flexible physical interfaces", PhD thesis, Lancaster University, 2007. <https://eprints.lancs.ac.uk/id/eprint/42425>
