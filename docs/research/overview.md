# Project overview

## Goal
Produce two kinds of annotation from panoramic or tactical soccer footage with minimal camera movement:
1. **Game state:** player positions and velocities in pitch coordinates.
2. **Events:** passes, tackles and other on-ball actions.

## Why
Event data says what players do. Tracking data says where everyone is. Tracking usually needs dedicated optical systems or player GPS, so getting both from a single fixed view would make it available to teams without that equipment.

Wide, stable footage matters because broadcast video cuts away, zooms, and leaves players out of frame, which breaks continuous tracking.

## Starting point
SoccerTrack v2 provides panoramic video with game-state and event annotations on the same matches. That allows training and evaluation now, while access to team footage is still being arranged. See `../data/datasets/soccertrack-v2.md`.

## Research question (draft)
How well can player positions, velocities and events be recovered from panoramic footage, and how much does the recovered spatial information help event detection?

The wording stays open until we agree on scope with the supervisor and have reproduced a baseline.

## Pipeline
```text
panoramic video
  -> player and ball detection
  -> tracking and identity
  -> pitch calibration
  -> positions and velocities   (game state)
  -> event detection            (events)
  -> evaluation and error analysis
```
Not every stage needs a new method. Reusing and evaluating existing open-source models is the plan, then building on them.

## Out of scope for now
- Pose estimation as a project direction.
- Downstream analytics such as pitch control or expected possession value, until tracking and events can be trusted.
