# Data

- [datasets/](datasets/): one document per dataset, with its formats and known traps. [soccertrack-v2.md](datasets/soccertrack-v2.md) is the first.
- [dataset-template.md](dataset-template.md): checklist to fill in for any new dataset, saved as `datasets/<name>.md`

| Dataset | Use | Status |
|---|---|---|
| SoccerTrack v2 | Baseline, training, evaluation | Chosen, not downloaded |
| Team footage | Possible later test of transfer | Access not yet granted |

## Storage
Data lives outside the repo. The folder layout is in [architecture.md](../development/architecture.md#storage-layout-on-clipper), and each machine's paths go in `configs/paths.local.yaml`.

## Provenance
For each download, record the source, revision, date and licence. For each derived file, record the script, config and commit that made it.

## Team footage
Nothing is approved yet. Before any is copied anywhere, get written permission that covers academic use, who may access it, where it is stored, how long it is kept, and whether results or images may be shown publicly. It never goes to an outside service.
