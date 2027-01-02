# Roadmap

The stages at the end are provisional until scope is agreed with the supervisor. Tick items off as they are done, and edit this file when the plan changes.

## Current plan: December 28, 2026 to January 10, 2027

A sprint before the project officially starts, so scope can move. Budget: about 15 hours a week, 30 in total. The hours below are estimates. Re-plan at the January 3 checkpoint if they change.

**Target:** the repo and environments work on the Mac and on Clipper. The full SoccerTrack v2 dataset sits in a defined layout in Clipper project storage. The authors' code has run on that data. A one-page semester proposal is ready for the supervisor. No model training in this window.

### Goals
| Goal | Done when |
|---|---|
| 1. Working setup | The code is on GitHub. `pytest` and `ruff check .` pass on the Mac and on Clipper from a fresh clone. A short approved GPU job shows that PyTorch sees the GPU. |
| 2. Folder structure | The storage layout in [architecture.md](../development/architecture.md#storage-layout-on-clipper) exists in the project folder, and `configs/paths.local.yaml` points at it on each machine |
| 3. Data in place | The full dataset, labels and video for all 10 matches, is in the project folder from one pinned revision, with that revision recorded and the traps in [soccertrack-v2.md](../data/datasets/soccertrack-v2.md) checked |
| 4. Authors' code runs | In its own clone and environment on Clipper, the authors' identity tests score GS-HOTA 1.0 and BAS mAP 1.0 on the real labels. Their detector and tracker have run on a 30-second clip of 117093 with pretrained weights. |
| 5. Trusted labels | A tested loader reads positions and events, and a 30-second overlay shows labels on players and events at the right moments |
| 6. Semester proposal | A one-page proposal is ready for the supervisor |

If time runs short, first cut the overlay in goal 5 to one first-half clip, then drop the tracker run in goal 4. Keep the trap checks and the identity tests. A misread label or a broken metric would affect every later result.

### Storage layout on Clipper
The layout is kept in one place: [architecture.md](../development/architecture.md#storage-layout-on-clipper). The real path goes in `hpc.local.md` and `configs/paths.local.yaml`, never in this file.

### Week 1, December 28 to January 3: setup and data (about 15 h)
- [x] Finalize the folder structure, commit pending edits, create the GitHub repo and push. Add the `LICENSE` file only once the university IP policy is confirmed (see `decisions.md`). (1 h) Done 2026-12-29: pending edits committed and pushed. `LICENSE` still waits for the IP policy.
- [ ] Ask cluster support for the Slurm account, GPU limits, and where a 145 GB download should run. (0.5 h) Progress 2026-12-29: account and GPU limits are known from the cluster output (see `hpc.local.md`). Progress 2026-12-31: the download route is tested on Barge (see `decisions.md`), so the location question is largely answered. The email to support is deferred to a later session.
- [x] Mac: free up disk space, install Miniforge, build the environment, run `pytest`. (2 h) Done 2026-12-28: `pytest` and `ruff check .` pass on the Mac; `ruff format --check .` passes.
- [ ] Clipper: create the storage layout, clone the repo, build the environment in `envs/`, and write `paths.local.yaml` and `hpc.local.md`. (2.5 h) Progress 2026-12-29: storage folders and the repo clone are in place, and `hpc.local.md` is written. Still open: the environment build (waits for the PyTorch pin) and checking `paths.local.yaml`.
- [ ] Clipper: an approved short GPU job confirms that PyTorch sees the GPU. (1 h)
- [x] Approved download of the full dataset, pinned to one revision, run where cluster support advises. Record the revision. Start it early so the transfer runs while other tasks continue. (2 h of hands-on time) Done 2026-12-31: downloaded on Barge to `data/soccertrack-v2/325bd4c57ee8e135ab652f3921d274526ada496b/`. All 197 files are present and match the listing's sizes (144.8 GB). The trap checks are still open. Elapsed time was not recorded.
- [ ] Check the files against the traps. In particular, check second-half event times on 117093 (trap 3), check whether match 132831 has been fixed (trap 7), and see whether `mot/` holds four-minute clips or full halves. (3 h)
- [ ] Clone the authors' repo into `reference/`, run `uv sync`, and run their two identity tests on the real labels. (2 h) Progress 2026-12-29: clone is in `reference/` on Clipper, and the Mac copy's tests were read. Deferred to a later session: `uv sync` and the tests, which need the real labels.
- [ ] Buffer. (1 h)

**Checkpoint, January 3:** if Clipper storage or the Slurm account isn't sorted out, continue on the Mac with the labels and one of the dataset's four-minute clips. Limit the tracker run to a few seconds of video.

**Clipper maintenance, January 5 at 00:00 to January 7 (end time not yet confirmed).** Clipper is unavailable for the whole window, and jobs that run into it are cancelled. Finish anything that must run on the cluster before January 5, and plan Mac-only work for January 5 to 7.

### Week 2, January 4 to 10: labels, authors' models, proposal (about 15 h)
- [ ] Write the loader for positions and events, with tests for frame numbers, second-half times and pitch coordinates. The authors' MIT-licensed loader can be adapted, with attribution. (4 h)
- [ ] Draw the labels on a 30-second clip and on a small pitch map. Check a second-half clip too. (3 h)
- [ ] Approved GPU job: run the authors' detector and tracker on the same clip with pretrained weights, and draw the result. (3 h)
- [ ] Write a one-page note on what failed, such as missed far-side players, lost ball and swapped identities. (1 h)
- [ ] Draft the semester proposal. (3 h)
- [ ] Buffer. (1 h)

**Stretch:** derive player velocity from the labelled positions and compare two smoothing windows. It needs only the labels.

### Why this plan
- **Project storage on Clipper.** The developer has a project folder with about 2 TB. The dataset is [145 GB](https://huggingface.co/datasets/atomscott/soccertrack-v2), so it fits. It is downloaded in one go from a single pinned revision (decided 2026-12-27). If a trap check shows a later revision fixes something, such as match 132831, re-download the affected files from that revision and record it. Home folders are [50 GB](https://services.gvsu.edu/TDClient/60/Portal/KB/PrintArticle?ID=19607), which is why the Hugging Face cache and environments go in the project folder.
- **Match 117093 first.** It isn't a test match, and the authors' code cites it for how second-half event times are counted (trap 3).
- **The authors' "models" are code, not weights.** Their baselines fine-tune YOLOv8-s with ByteTrack, and train a T-DEED-style event spotter on MViT features. No weights are provided. A full-half game-state run takes [about 37 GPU-hours](https://arxiv.org/pdf/2508.01802). This sprint therefore runs the detector and tracker with general pretrained weights only, plus the identity tests. Expect weak detection of small, distant players. Finding where it fails is the point.
- **The authors' code runs in its own clone (decided 2026-12-27).** It depends on Ultralytics, which is [AGPL-3.0](https://github.com/ultralytics/ultralytics). Keeping it out of this repo leaves this repo's own licence open. As we understand AGPL, using it unmodified for research, without distributing it or running it as a service, adds no obligations. It also uses uv and Python 3.12 rather than our conda environment.
- **The authors' frame-level pipeline may need calibrated video.** Their game-state baseline reads undistorted panoramas, which their scripts render at about 10 to 15 GPU-minutes per half. Check what the download's `videos/` holds before relying on it. The detector and tracker can run on the raw panorama for a visual check.
- **Splits disagree.** The authors' baseline config uses 118578 for validation. The paper's single-split protocol uses M2 and M10. Both use 128057 and 132831 for test. The paper's split is the provisional choice (2026-12-27), pending the supervisor, so never tune on the test matches.
- **RF-DETR with ByteTrack for our own pipeline (proposed, not decided).** RF-DETR's Nano to Large models are [Apache 2.0](https://github.com/roboflow/rf-detr). This choice can wait until after the sprint. Players are tiny in a 4K panorama, so frames will need tiling.

### Semester directions to propose (none chosen)
Areas already agreed to be worthwhile: improving tracking accuracy, and measuring how tracking accuracy affects downstream statistics. The direction may shift as problems turn up in the baseline work. The developer chooses the direction, and it isn't needed before week 2.

1. **Events from predicted tracks (recommended).** The paper spots events from labelled player positions. Measure how much accuracy drops when a model supplies the positions.
2. **Player identity over a full half.** The published GS-HOTA falls from [31.35 on 30 seconds to 12.25 on a full half](https://arxiv.org/pdf/2508.01802).
3. **Transfer to team footage.** Depends on access that isn't granted yet.

## Longer-term stages

1. **Workspace**
   - [x] Repo scaffold
   - [x] GitHub repository
   - [x] Conda environment works on the Mac
   - [ ] Repo and environment work on the cluster
2. **Data**
   - [x] Cluster storage confirmed and laid out
   - [x] SoccerTrack v2 access accepted on Hugging Face (done 2026-12-31, confirmed from Barge with a token)
   - [ ] One match downloaded, and the traps in `../data/datasets/soccertrack-v2.md` checked against it
   - [x] Full dataset on the cluster (done 2026-12-31, all 197 files checked against the listing)
3. **First look**
   - [ ] Authors' identity tests pass on the real labels
   - [ ] Loader for game state and events, with tests
   - [ ] Annotations drawn on a short clip to check alignment
4. **Baseline**
   - [ ] Existing detector and tracker run on a short clip
   - [ ] Evaluation agrees with the published protocol
   - [ ] One published baseline reproduced, or the gap explained
5. **Build on it**
   - [ ] Velocity estimation
   - [ ] Event detection
   - [ ] Direction chosen from what the baseline shows
