# SoccerTrack v2

Checked 2026-12-19 against the paper, the GitHub docs and the public file listing. **We have not opened the files yet**, because the dataset needs a Hugging Face login.

| | |
|---|---|
| Paper | [arXiv:2508.01802v2](https://arxiv.org/abs/2508.01802v2) |
| Code | [AtomScott/SoccerTrack-v2](https://github.com/AtomScott/SoccerTrack-v2), MIT |
| Data | [Hugging Face](https://huggingface.co/datasets/atomscott/soccertrack-v2), CC BY 4.0, gated: log in and accept the terms |
| Content | 10 university-level matches, 932 minutes, fixed 4K panoramic cameras |
| Release described in the paper | v1.2 |
| Download size | Not stated. Check it before downloading. |

## What is annotated
| Folder | Content |
|---|---|
| `videos/` | One panoramic video per half |
| `gsr/` | Game state per frame: pitch position, image box, track ID, role, team side, jersey number. One JSON per half. |
| `bas/` | Ball events: time, class, team, player. One JSON per match. |
| `mot/` | Image boxes for one four-minute clip per match |
| `ball/` | Ball track, reconstructed and not measured |
| `raw/` | Source files, including calibration |

**Event classes (12):** Pass, Drive, Header, High Pass, Out, Cross, Throw In, Shot, Ball Player Block, Player Successful Tackle, Free Kick, Goal.

## What this means for our goals
- **Velocity is not annotated.** We have to derive it from positions.
- **Positions are coarse.** They sit on a 1.05 m by 0.68 m grid. Differencing consecutive frames at 25 fps therefore gives about 26 m/s of noise, so velocity needs smoothing over a longer window. The paper uses 0.48 s and 1.52 s. These labels can't support claims finer than a few metres.
- **Only successful tackles are labelled.** Missed tackles can't be learned or evaluated from this dataset.
- **The ball track leaks event labels.** The ball moves in straight lines between anchors, most of which are annotated events. Report event results with and without it.

## Split
Released by the authors, by match:
- **Test:** M7 and M9. By ID order these should be 128057 and 132831, the pair used in the repo's evaluation examples. Confirm this before use.
- **Validation:** M2 and M10, in the single-split protocol.
- **Train:** the other six.

The authors' baseline config (`baselines/gsr/config.yaml`, commit `a752d29`) differs: validation is 118578 alone, and seven matches are used for training. The test pair is the same. We use the paper's split, provisionally (see `decisions.md`).

The headline event results use a separate five-fold protocol. Always say which one was used.

## Traps
Check each one against the downloaded revision before relying on it.

1. **GSR files differ from their written spec.** The repo reports that they are SoccerNet-style objects (`info`, `images`, `annotations`, `categories`), not flat arrays. The position is in `bbox_pitch.x_bottom_middle` and `y_bottom_middle`, and role, team and jersey are under `attributes`.
2. **Frame numbers.** GSR `image_id` is a string with a prefix and a 1-based frame number. The spec says 0-based integers. MOT frames are 1-based.
3. **Event times in the second half.** The GitHub docs contradict each other on whether `position` counts from the start of the half or of the match. The v2 paper says the half. Using the wrong one shifts every second-half event by 67,500 frames. *Unverified lead:* a comment on `HALF_MS` in the repo's loader (`src/data_utils/soccertrack_v2.py`, commit `a752d29`) says it counts from the start of the **match**. It reports checking match 117093, whose second-half events run from 2,700,760 to 5,506,280 ms, and says `docs/format-bas.md` and the paper are wrong. Check this on 117093 first.
4. **Declared image size.** The repo reports that GSR files declare 3840x1504 for every match, which is right for only one.
5. **Clamped positions.** In M9 and M10, positions are clamped to the pitch, so the ball never appears to leave it.
6. **Team side** can flip at half time, because it follows the attacking direction.
7. **Match 132831's calibration and GSR labels may be wrong, and the match is in the test split.** *Unverified lead* from the repo's `data_corrections/README.md` (commit `a752d29`). The repo says two of the match's 65 pitch keypoints have swapped image coordinates, so the camera fit's RMS error is 1260.95 px instead of 18.07 px. The other nine matches fit at 8.6 to 30.6 px. The repo also says the GSR labels for 132831 were generated through the broken calibration and have not yet been regenerated. Its corrected keypoints are in `data_corrections/132831_keypoints.json`. Before trusting 132831's test results, check whether the downloaded revision includes a fix, and report results with and without that match.

Pitch coordinates are in metres with the origin at the centre, on an assumed 105 x 68 m pitch.
