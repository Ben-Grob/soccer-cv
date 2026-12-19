# Development area

Covers environment, code structure and the cluster.

- Add dependencies to `environment.yml`. Add one to `pyproject.toml` too if the package imports it.
- Build only what the current milestone needs. Don't create empty modules in advance.
- Use type hints on public functions. State units and coordinate frames in names or docstrings, such as `x_m` or `speed_mps`.
- Test parsing, time alignment, coordinate transforms and metrics. Bugs there give plausible but wrong results.
- Cluster observations go stale. Check them live before relying on them.
- Personal cluster details go in `hpc.local.md`, which Git ignores. Never put them in `hpc.md`.
