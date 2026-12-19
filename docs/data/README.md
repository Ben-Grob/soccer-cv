# Data

- [soccertrack-v2.md](soccertrack-v2.md): the first dataset, its formats and known traps
- [dataset-template.md](dataset-template.md): checklist to fill in for any new dataset

| Dataset | Use | Status |
|---|---|---|
| SoccerTrack v2 | Baseline, training, evaluation | Chosen, not downloaded |
| Team footage | Possible later test of transfer | Access not yet granted |

## Storage
Data lives outside the repo. Each machine sets its location in `configs/paths.local.yaml`:
```text
<data_root>/
  soccertrack-v2/     Downloaded files, never edited
  <dataset>-derived/  Anything we compute from them
<output_root>/
  <experiment-id>/    Predictions, checkpoints, logs, figures
```

## Provenance
For each download, record the source, revision, date and licence. For each derived file, record the script, config and commit that made it.

## Team footage
Nothing is approved yet. Before any is copied anywhere, get written permission that covers academic use, who may access it, where it is stored, how long it is kept, and whether results or images may be shown publicly. It never goes to an outside service.
