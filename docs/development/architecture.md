# Architecture

Each stage reads a documented format and writes a documented format, so one model can be replaced without touching the others.

| Stage | Does | Writes |
|---|---|---|
| Video | Reads metadata and frames | Frames with index and time |
| Detection | Finds players and ball | Boxes, classes, confidence |
| Tracking | Links detections over time | Track IDs |
| Calibration | Maps image to pitch | Transform, pitch positions in metres |
| Game state | Smooths positions, derives velocity | Position and velocity per player and frame |
| Events | Detects and classifies actions | Time, class, player |
| Evaluation | Compares with annotations | Metrics and error analysis |

These become modules in `src/soccercv/` as each one is needed. Folders are created when the code that needs them is written, not in advance. So far only `paths.py` exists.

The design rules for these stages are in [src/CLAUDE.md](../../src/CLAUDE.md).

## Repo layout

```text
src/soccercv/
  paths.py                       storage locations (exists)
  datasets/soccertrack_v2/       loader and split handling (week 2)
                                 stage modules from the table above, added when needed
tests/                           pytest tests, one folder per src folder, with made-up fixtures only (tests/fixtures/, added with the first loader)
configs/
  paths.example.yaml             template for paths.local.yaml
  paths.local.yaml               this machine, ignored by Git
  datasets/soccertrack-v2.yaml   match split, and revision (TBD until pinned)
  experiments/                   one file per run, named by its run ID
scripts/                         thin command-line entry points
slurm/                           cluster job scripts
notebooks/                       exploration, outputs cleared
docs/
  research/                      questions, papers, methods
  data/                          storage, permissions, and one file per dataset in datasets/
  data/datasets/soccertrack-v2.md   the first dataset, its formats and known traps
  development/                   setup, architecture, cluster
  analysis/                      evaluation and experiment log
  project-management/            decisions, open questions, roadmap
```

## Storage layout on Clipper

The real path goes in `hpc.local.md` and `configs/paths.local.yaml`, never in the repo. The project has no backups, so copy any output worth keeping somewhere else.

On Clipper, the project folder holds the repo clone and, beside it, the authors' clone. The authors' clone is a separate Git repository, so it sits outside ours. Everything else, including data, outputs, cache and environments, lives inside the repo folder and is git-ignored, as the authors do with their own `data/` and `outputs/`. On the Mac there is no `envs/` or `cache/` folder; data paths come from `paths.local.yaml`.

```
<project folder>/
├── reference/SoccerTrack-v2/               the authors' clone, with its own uv environment (its own Git repo, outside ours)
└── soccer-cv/                              this repo (Git)
    ├── data/                               data_root (git-ignored)
    │   ├── soccertrack-v2/<revision>/      downloaded files, read-only
    │   └── derived/soccertrack-v2/<revision>/  anything computed from the data: clips, frames, caches
    ├── outputs/                            output_root (git-ignored): one folder per run, named by run ID (e.g. 20270105-1432-gs-baseline)
    ├── cache/huggingface/                  HF_HOME, so downloads don't fill the 50 GB home folder (git-ignored)
    └── envs/                               conda environments, kept out of home (git-ignored)
```
