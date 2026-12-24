# Autonomous YouTube Studio

**A production workflow for Between the Saves, a video game documentary project.**

I’m building a system that helps me turn research into edited videos. The central challenge is matching what viewers see to what they hear. When the narrator explains how a game mechanic works, I want the footage to show that mechanic in action.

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

## Engineering example — camera motion

I spotted jitter during slow camera moves in the documentary, including a shot around 00:24. My next test is to render the same short shots with different position rounding and scaling settings while keeping narration, timing and frame rate fixed. Comparing the frames side by side should help isolate the cause before I render the full documentary again.

## What I plan to test with Grok

- **Grok Build** — write regression tests for camera motion and subtitle timing.
- **Grok API** — compare a narration excerpt with candidate gameplay frames and flag shots that fail to illustrate the action being described.

For the first evaluation, I’ll review the same clips manually and count both missed mismatches and false alarms. That will help me decide where automated review saves editing time.

This public overview documents the workflow. Production code, credentials and source media remain private.
