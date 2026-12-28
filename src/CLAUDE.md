# Source code

Rules for code in `src/soccercv/`. The pipeline stages are in [architecture.md](../docs/development/architecture.md). Read [soccertrack-v2.md](../docs/data/datasets/soccertrack-v2.md) before writing a loader.

## Code
- Build only what the current milestone needs. Don't create empty modules in advance.
- Use type hints on public functions. State units and coordinate frames in names or docstrings, such as `x_m` or `speed_mps`.
- Test parsing, time alignment, coordinate transforms and metrics. Bugs there give plausible but wrong results.
- Add dependencies to `environment.yml`. Add one to `pyproject.toml` too if the package imports it.

## Pipeline
- Keep the original frame index and the half with every record.
- Use one internal convention: metres, origin at the pitch centre, 0-based frames within a half. Convert when loading a dataset.
- Keep raw detections, tracks and calibrated positions as separate outputs.
- Keep confidence values. Never fill gaps silently.
- Put code for a specific external model behind a small adapter.
- Make every stage runnable on a short clip.
- Save the config and commit with every output.
