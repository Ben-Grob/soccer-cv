# Evaluation

Draft. Fix the protocol before the first result that counts.

| Task | Metrics | Notes |
|---|---|---|
| Detection | AP, precision, recall | Report the ball separately |
| Tracking | HOTA, IDF1, MOTA | SoccerTrack v2 has boxes for one four-minute clip per match |
| Game state | GS-HOTA with DetA, AssA, LocA | Report clip length, because scores fall as it grows |
| Velocity | Error in m/s against a smoothed reference | No ground truth exists, so state how the reference was made |
| Events | mAP at 1 s and 5 s tolerance, per class | Report with and without the ball track |

Published baselines are in `../research/notes.md`. Dataset splits and limits are in `../data/datasets/soccertrack-v2.md`.

## Checklist for a result
- [ ] Split by match, and named
- [ ] Test matches not used for any choice
- [ ] Config, commit and dataset revision recorded
- [ ] Per-match and per-class results reviewed
- [ ] Compared with a simple baseline
- [ ] Failure cases described
