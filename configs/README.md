# configs

Settings that change between machines or experiments. No secrets.

- `paths.example.yaml`: template for `paths.local.yaml`, which tells the code where data and outputs live on this machine.
- `datasets/`: one YAML file per dataset, holding its match split and its revision. The revision reads `TBD` until it is pinned.
- `experiments/`: one YAML file per run, named by its run ID. The same ID appears in its output folder and in `docs/analysis/experiment-log.md`.
