# soccer-cv

Computer vision on panoramic or tactical soccer footage with minimal camera movement. Two outputs:
1. **Game state:** player positions and velocities in pitch coordinates.
2. **Events:** passes, tackles and other on-ball actions.

SoccerTrack v2 (Scott et al.) is the baseline and the first dataset. This is a graduate research project. Ben is learning as well as building, so explain unfamiliar ideas and trade-offs plainly.

## Rules
- **This repo is public.** Never commit footage, frames, datasets, annotations, weights, credentials, usernames, or personal cluster paths. Put machine-specific notes in `*.local.md` or `*.local.yaml`, which Git ignores.
- **Never upload team footage** to any outside service, including AI tools.
- **Never submit a Slurm job**, start a large download, or run heavy work on a login node until Ben approves the exact command and resources.
- **No pose estimation** as a project direction unless Ben agrees to it.
- **Ask before** deleting, moving or overwriting data or someone else's files.
- Get data and output locations from `soccercv.paths`. Never hard-code them.
- Check the licence of any dataset, model or weights before using it.
- Keep facts, hypotheses and recommendations apart. Never report a metric without its split and matching protocol.

## Map
| Path | Holds |
|---|---|
| `src/soccercv/` | Reusable Python package |
| `tests/` | pytest tests |
| `configs/` | Path template and experiment configs |
| `scripts/` | Thin command-line entry points |
| `slurm/` | Cluster job scripts |
| `notebooks/` | Exploration, outputs cleared |
| `docs/research/` | Questions, papers, methods |
| `docs/data/` | Datasets, formats, storage, permissions |
| `docs/development/` | Setup, architecture, cluster |
| `docs/analysis/` | Evaluation protocol, experiment log |
| `docs/project-management/` | Decisions, open questions, roadmap |

Each docs area has its own `CLAUDE.md` with its scope and conventions.

## Read before you start
- Any substantial change: `docs/project-management/decisions.md`
- Code that reads SoccerTrack v2: `docs/data/soccertrack-v2.md`, which lists traps in its frame numbers, timestamps and coordinates
- Anything on the cluster: `docs/development/hpc.md`

## Working method
- Start with the smallest baseline that can be tested, on a short clip, before any full match.
- Record a decision in `decisions.md` and a run in `experiment-log.md` in the same change that makes it. Log failed runs too.
- Check with `pytest` and `ruff check .`
