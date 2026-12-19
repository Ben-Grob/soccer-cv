# soccer-cv

Automatic annotation of soccer matches from panoramic and tactical video, where the camera barely moves and the whole pitch stays in view.

The project aims to produce:
- **Game state:** where each player is on the pitch, and how fast they are moving.
- **Events:** what happens on the ball, such as passes and tackles.

It builds on [SoccerTrack v2](https://github.com/AtomScott/SoccerTrack-v2) by Atom Scott and colleagues, which serves as both the baseline and the first dataset.

**Status:** the repository is scaffolded. No models have been trained and there are no results yet.

## Layout
```text
src/soccercv/   Python package
tests/          Tests
configs/        Path template and experiment configs
scripts/        Command-line entry points
slurm/          Cluster job scripts
notebooks/      Exploration
docs/
  research/            Questions, papers, methods
  data/                Datasets, formats, storage
  development/         Setup, architecture, cluster
  analysis/            Evaluation and experiment log
  project-management/  Decisions and roadmap
```

## Setup
```bash
conda env create -f environment.yml
conda activate soccer-cv
cp configs/paths.example.yaml configs/paths.local.yaml   # then edit it
pytest
```
More detail is in [docs/development/setup.md](docs/development/setup.md).

## Data
No footage, annotations or model weights are stored here. SoccerTrack v2 comes from [Hugging Face](https://huggingface.co/datasets/atomscott/soccertrack-v2) under CC BY 4.0, after accepting its terms. See [docs/data](docs/data/README.md).

## Citation
This project uses SoccerTrack v2:

> Scott, A., Uchida, I., Kuroda, K., Kim, Y., Fujii, K. *SoccerTrack v2: A Full-Pitch Panoramic Video Dataset for Game State Reconstruction and Ball Action Spotting.* [arXiv:2508.01802](https://arxiv.org/abs/2508.01802)
