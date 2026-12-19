# Research notes

A living summary, not a finished literature review.

## SoccerTrack v2 baselines
From [arXiv:2508.01802v2](https://arxiv.org/abs/2508.01802v2) (October 2026). Version 1 had no baselines, so cite version 2 for these.

**Game state reconstruction (GS-HOTA, higher is better)**
| Setting | Score |
|---|---:|
| Full half, mean of 20 halves | 12.25 |
| Opening 30 seconds, run independently | 31.35 |

Scores fall as the sequence gets longer. Keeping identities over a full half is the open problem.

**Ball action spotting (mAP, mean of five folds)**
| Input | 1 s tolerance | 5 s tolerance |
|---|---:|---:|
| Player trajectories | 0.222 | 0.524 |
| Player trajectories and ball track | 0.599 | 0.666 |

Read these with care:
- The spotting model uses the *annotated* trajectories, not video and not predicted tracks.
- The ball track is reconstructed largely from the annotated events, so it can leak the answer. The authors say it may inflate the with-ball scores.

**Openings this leaves (hypotheses):** event spotting from predicted tracks instead of annotated ones, longer-term identity, and a ball signal that doesn't depend on event labels.

## Themes to investigate
- **Detection:** small players and ball in a 4K panorama, occlusion, tiling, fine-tuning.
- **Tracking:** identity switches, fragmentation, jersey and team cues.
- **Calibration:** lens distortion and stitching, homography error in metres.
- **Velocity:** smoothing and differentiation of noisy positions.
- **Events:** class definitions, temporal tolerance, class imbalance, attribution to a player.

## Leads not yet reviewed
FOOTPASS, Seeing Into the Future, Space and Control in Soccer, EPV-OJN, Wide Open Gazes, Better Prevent than Tackle, xPass and intended receiver, graph attention networks, CNN/U-Net architectures. Check the task, data, code and licence before adopting any of them.
