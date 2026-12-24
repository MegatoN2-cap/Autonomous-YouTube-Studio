<img width="2172" height="724" alt="4eebf045-4ea1-46a6-9550-417694c4f958" src="https://github.com/user-attachments/assets/6ef335b4-a4ad-4edb-8d8c-f04bf46a40f8" />

**A production workflow for Between the Saves, a video game documentary project.**

I’m building a system that helps me turn research into edited videos. The central challenge is matching what viewers see to what they hear. When the narrator explains how a game mechanic works, I want the footage to show that mechanic in action.

![A simulated 15-pixel pan with 45 stationary steps out of 60 after rounding](demo/motion.svg)

[Run the camera motion experiment](#camera-motion-experiment) · [Explore the workflow](#how-the-agents-work-together)

## Production examples

| Project | Output | What I tested |
| --- | --- | --- |
| Celeste | 63-second pilot at 1080p, 30 fps | Timing gameplay clips to narration and exporting a captioned version and a clean cut |
| The evolution of action RPGs | 20-minute work in progress | Keeping a longer story coherent across chapters, from early action RPGs to Path of Exile 2 |

## How the agents work together

```mermaid
flowchart TD
    A[Research] --> B[Script and narrative review]
    B --> C[Narration and audio]
    B --> D[Gameplay and illustration selection]
    C --> E[Editing and subtitles]
    D --> E
    E --> F[Human review]
    F -->|Revise a scene| D
    F -->|Approve| G[Final export]
```

I use OpenBot to coordinate specialized agents, Cartesia for narration and FFmpeg for video processing. I also use a local Model Context Protocol (MCP) connection to review production reports. I make the final editorial decisions.

## Camera motion experiment

I noticed jitter during a slow camera move around 00:24 in the documentary. Could rounding camera coordinates too early explain it?

The [standalone Python demo](demo/motion.py) models a 15-pixel pan over two seconds at 30 fps. It samples both endpoints, giving 61 positions and 60 transitions. The ideal camera advances 0.25 pixels per step. Rounding each position to the nearest pixel leaves **45 stationary steps and 15 one-pixel jumps**.

To regenerate the chart from the repository root with Python 3.9 or later, run the following command. No external packages are required.

```sh
python demo/motion.py
```

Open [the generated chart](demo/motion.svg). For a control, run `python demo/motion.py --distance 60` and reopen the chart. At one pixel per step, both tracks coincide. Run the default command again to restore the original chart.

This simulation illustrates one possible cause. It does not measure the documentary footage. The next step is to compare two renders of the same shot with different coordinate precision while keeping frame rate, timing and scaling fixed.

## What I plan to test with Grok

- **Grok Build** — write regression tests for camera motion and subtitle timing.
- **Grok API** — compare a narration excerpt with candidate gameplay frames and flag shots that fail to illustrate the action being described.

For the first evaluation, I’ll review the same clips manually and count both missed mismatches and false alarms. That will help me decide where automated review saves editing time.

This public overview documents the workflow. Production code, credentials and source media remain private.
