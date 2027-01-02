# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-12-19 | Focus on panoramic or tactical footage with minimal camera movement | Broadcast cuts and zooms break continuous tracking |
| 2026-12-19 | Produce game state (position and velocity) and events | These are the two annotation types the project is about |
| 2026-12-19 | Use SoccerTrack v2 as the baseline and first dataset | Public footage with both annotation types, usable while team footage is pending |
| 2026-12-19 | Public repo on the developer's personal GitHub account | The developer's choice. Data, weights and secrets must stay out. |
| 2026-12-19 | Start the repo fresh and reuse only the starter's useful docs | The starter was built around a different dataset |
| 2026-12-19 | Standard code layout, with five docs areas | Keeps code conventional and gives each area its own context |
| 2026-12-19 | Python with one conda environment | Works on the Mac and the cluster, and handles CUDA |
| 2026-12-19 | Keep data outside the repo, with its path set in a config | Size, licences and privacy |
| 2026-12-19 | Short root `CLAUDE.md`, plus one per docs area | Claude Code loads the context for the folder it works in |
| 2026-12-19 | Run heavy work on the cluster, develop on the Mac for now | Training needs GPUs |
| 2026-12-19 | Keep coding rules in `src/CLAUDE.md`, and setup, cluster and architecture docs in `docs/development/` | Claude Code loads the rules when it works on the code |
| 2026-12-27 | Use the developer's Clipper project folder (about 2 TB) for data, outputs, caches and environments. The path is in `hpc.local.md`. | Home folders hold 50 GB and the dataset is 145 GB |
| 2026-12-27 | Two-week sprint, December 28 to January 10, at about 15 hours a week | Gets setup, data and a semester plan ready before the project officially starts |
| 2026-12-27 | MIT licence for this repo's code. Add the `LICENSE` file once the university IP policy is confirmed. | Simple and permissive, and the same as the SoccerTrack v2 code |
| 2026-12-27 | Run the SoccerTrack v2 authors' pipelines unmodified from a separate clone with its own uv environment. Adapt only small MIT pieces into this repo, with an attribution header. Never copy code that imports Ultralytics. | Reproduces their results from their own code, and keeps AGPL code out of this MIT repo |
| 2026-12-27 | In the first sprint, "running the authors' models" means their identity tests plus their detector and tracker with general COCO weights on one 30-second clip. No fine-tuning. | Shows the metrics work and where off-the-shelf models fail, within about 5 hours. Fine-tuning waits until the loader and evaluation are trusted. |
| 2026-12-27 | Download the full SoccerTrack v2 dataset (145 GB) in week 1, pinned to one Hugging Face revision | Storage is ample, and data is never the bottleneck later |
| 2026-12-27 | Provisional, to be confirmed with the supervisor: use the paper's single split as the main protocol (validation M2 and M10, test M7 and M9), and five-fold only when comparing with the paper's event results. Hold out the test matches from now on. | Makes results comparable with the published numbers, and keeps the test set clean |
| 2026-12-28 | Python 3.12.3, pinned in `environment.yml` to match the HPC | Same interpreter on the Mac and the cluster |
| 2026-12-28 | `environment.yml` holds Python, PyTorch and video libraries. `pyproject.toml` holds every Python package the code imports, plus the dev tools and their settings. `environment.yml` installs the package with `pip install -e .[dev]`. | One place for each package version, so the two files cannot drift apart |
| 2026-12-28 | Repo stays public, as confirmed by the developer | The developer's choice, as in the 2026-12-19 row. The university IP question stays open for the `LICENSE` file. |
| 2026-12-28 | Main split is the authors' split from their baseline config (commit `a752d29`): train 117092, 117093, 118575, 118576, 118577, 128058, 132877; validation 118578; test 128057 and 132831. It is stored in `configs/datasets/soccertrack-v2.yaml`. This replaces the 2026-12-27 paper split. The five-fold protocol is still used for the paper's event results, and results must say which protocol was used. | The developer chose the authors' split and wants one split used everywhere. It can be checked without the footage, and the supervisor's confirmation is no longer needed. |
| 2026-12-28 | SoccerTrack v2 is pinned to Hugging Face commit `325bd4c57ee8e135ab652f3921d274526ada496b`, the newest commit on 2026-12-28. The download must request this exact commit, and its files must be checked against it. The paper's "v1.2" is not yet matched to a commit. | A pinned commit lets every result be traced to the same labels. The paper's version label is not a commit ID, so the link is still unconfirmed. |
| 2026-12-28 | No `LICENSE` file until the university IP policy is answered. The roadmap now says so, instead of "use an MIT license". The MIT plan from 2026-12-27 stands. | The developer chose to wait. Until then the public code carries no reuse permission, which is accepted for now. |
| 2026-12-28 | Use `ruff format` as well as `ruff check`. Run both before each commit. | One fixed layout, so commits show only real changes |
| 2026-12-28 | The dataset's revision and match split live in `configs/datasets/soccertrack-v2.yaml`, not only in the docs. Docs link to the file. | A test can check that test matches never reach training or tuning, and docs and code can't drift apart |
| 2026-12-28 | Derived data is nested by dataset and revision: `data/derived/<dataset>/<revision>/`. | Every derived file can be traced to the data revision it came from |
| 2026-12-28 | Every run gets a run ID, recorded in its config, its output folder and its `experiment-log.md` entry. The ID format is not yet set. | Two runs on the same day can't collide, and each output links back to its config and commit |
| 2026-12-28 | Run ID format is `YYYYMMDD-HHMM-short-name`, lowercase with hyphens, for example `20270105-1432-gs-baseline`. It replaces the output name `<date>-<short-name>` and the unset format above. A run must refuse to write into an existing run folder. | The ID sorts by time and stays readable in file lists. The minute and the name make a collision very unlikely, and the refusal rule makes one harmless. The commit goes in the config, not in the ID. |
| 2026-12-28 | Each dataset has its own document in `docs/data/datasets/<name>.md`, using `dataset-template.md`. | Team footage will have different formats, permissions and traps, so one file would mix datasets and make it easy to apply the wrong trap list |
| 2026-12-28 | Tests mirror the layout of `src/soccercv/`, and made-up fixtures go in `tests/fixtures/`. Both are created with the code they test. | Loader tests need small sample annotations, and the data rules forbid committing real ones |
| 2026-12-28 | Package folders are created when the code that needs them is written. The layout is planned in `architecture.md`, not as empty folders. The first new folder is the SoccerTrack loader, in week 2. | Follows `src/CLAUDE.md`, which says not to create empty modules in advance |
| 2026-12-28 | `docs/development/architecture.md` is the single description of the folder layout. `CLAUDE.md` and `README.md` link to it instead of repeating it. | One place to update, so the copies can't drift apart |
| 2026-12-29 | The authors' repo is also cloned on Clipper, at `reference/SoccerTrack-v2/` beside the repo, so it can be run there for practice as well as for the sprint's identity tests. Replaces the 2026-12-29 row that put it inside the repo folder. | The developer wants the authors' code on Clipper without nesting one Git repo inside another |
| 2026-12-29 | On Clipper, only `reference/` (the authors' clone, its own Git repo) sits beside `soccer-cv/`, outside the repo. `data/`, `outputs/`, `cache/` and `envs/` stay inside `soccer-cv/` and are git-ignored. Replaces the earlier 2026-12-29 row that moved `data/` and `outputs/` out. | Matches the authors' repo, which keeps `data/` and `outputs/` inside its clone and ignores them. Only nested repos need to sit outside. |
| 2026-12-29 | Use the project's Slurm account for GPU jobs, provisionally, pending the supervisor's check on or about 2027-01-05. Not the course allocation. | The project account matches the project folder, and is allowed on every GPU partition. Our fair share is full with no usage. The `class` partition is closed to us, and the course allocation is for coursework. Another user also draws on the project account, and the allocation size is unknown. Account names and usernames are in `hpc.local.md`. |
| 2026-12-29 | Use a CUDA 12 PyTorch build for now, so one environment runs on every GPU type, including the V100S (`cuda12` nodes). Pin the PyTorch version in `environment.yml` once chosen. Revisit if CUDA 12 starts to limit us. | A CUDA 12 build also runs on the `cuda13` nodes, since newer drivers run older builds. A CUDA 13 build would leave the V100S unused. PyTorch's recent releases differ little for our current work, so the cost of the older build is small. Volta support ends in PyTorch's CUDA 12.6 build at 2.15 (see the PyTorch notice). |
| 2026-12-29 | Accept the world-writable project root on Clipper (`drwxrwsrwx`). No support request is needed. `soccer-cv/` and everything inside it stay group-only. | The developer judges the risk acceptable. Residual risk: anyone with a Clipper login can rename or delete items in the project root, including `soccer-cv/`. The code is on GitHub. Outputs have no backup, so copy anything important. |
| 2026-12-31 | Download the dataset on Barge (`barge.clipper.gvsu.edu`) with `curl`, into the project folder. Pass a read-only Hugging Face token for the session only, never in a file or the repo. Use the login node only for small transfers. Keep a Mac download followed by `rsync` to Barge, and Globus, as fallbacks. | The GVSU file-management page recommends Barge for large transfers. A test showed Barge reaches `huggingface.co`. The dataset is gated, so a token is needed. One 3.3 GB panorama downloaded in 36 s (about 93 MB/s) on 2026-12-31. The full-run time is not yet measured. |
| Carried over | No pose estimation for now | Not needed for either output |

## Open questions
| Question | Needed for | Who can answer |
|---|---|---|
| Milestones, scope and deliverables for next semester | Roadmap | Supervisor |
| Final research question | Experiment design | Developer and supervisor |
| Purge rules for the project folder, and whether any backups exist | Keeping outputs safe | Cluster support |
| Is the project account confirmed as the GPU account (provisional, see 2026-12-29)? What is its allocation size, and who is the other user on it? | First job | Supervisor (confirm), cluster support (allocation) |
| Whether Claude Code may run on login nodes | Working remotely | Cluster support |
| Access and permission for team footage | Testing transfer | Team and supervisor |
| Which open-source models to try first | First experiment | Developer |
| Does the university IP policy allow releasing this code under MIT? | Adding the `LICENSE` file | Supervisor or university policy |
| Where may a 145 GB download run: login node, data-transfer node or Slurm job? | Goal 3 of the sprint | Cluster support |
