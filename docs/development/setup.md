# Setup

## Mac
1. Install conda. [Miniforge](https://github.com/conda-forge/miniforge) is a good choice, since this project uses conda-forge.
2. From the repo root:
   ```bash
   conda env create -f environment.yml
   conda activate soccer-cv
   cp configs/paths.example.yaml configs/paths.local.yaml
   ```
3. Edit `configs/paths.local.yaml`.
4. Run `pytest`, `ruff check .` and `ruff format .` (run `ruff format .` before each commit so the layout stays consistent)

In VS Code, open the repo folder, install the Python extension, and pick the `soccer-cv` interpreter with **Python: Select Interpreter**.

## Cluster
Load the cluster's Miniforge or Miniconda module, then follow the same steps. Check the storage rules first, because conda environments are large and home folders often have small quotas.

conda-forge decides between CPU and CUDA builds from the GPU it can see. A login node may have none, so it can install the CPU build without warning. To ask for a CUDA build there, set the version that the GPU nodes support:
```bash
CONDA_OVERRIDE_CUDA="<version>" conda env create -f environment.yml
```
Then check inside an approved GPU job that `torch.cuda.is_available()` returns `True`.

The environment isn't pinned yet. Before the first experiment that counts, export the exact versions with `conda env export` and store them with the run.
