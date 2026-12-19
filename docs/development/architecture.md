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

These become modules in `src/soccercv/` as each one is needed. So far only `paths.py` exists.

## Rules
- Keep the original frame index and the half with every record.
- Use one internal convention: metres, origin at the pitch centre, 0-based frames within a half. Convert when loading a dataset.
- Keep raw detections, tracks and calibrated positions as separate outputs.
- Keep confidence values. Never fill gaps silently.
- Put code for a specific external model behind a small adapter.
- Make every stage runnable on a short clip.
- Save the config and commit with every output.
