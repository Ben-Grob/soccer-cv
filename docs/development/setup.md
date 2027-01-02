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

PyTorch is installed from pip, with the version pinned in `environment.yml` (see `decisions.md`, 2027-01-01). On Linux, pip takes the CUDA 12.6 build from PyTorch's own index, so `CONDA_OVERRIDE_CUDA` is no longer needed. Check that the installed `torch.version.cuda` is `12.6`.

Build the environment as an approved batch job, not on the login node. Use a CPU partition, since no GPU is needed to install. Keep the conda and pip caches and the environment itself in the project folder, because the home folder has a small quota:
```bash
export CONDA_PKGS_DIRS=<project>/cache/conda
export PIP_CACHE_DIR=<project>/cache/pip
module load miniforge3/<version>
conda env create -p <project>/envs/soccer-cv -f environment.yml
```
Activate it by its full path, because it is not in your home folder. The real paths and module version are in `hpc.local.md`.

Then check inside an approved GPU job that `torch.cuda.is_available()` returns `True`. The login node has no GPU, so it will report `False` there.

Before the first experiment that counts, export the exact versions with `conda env export` and store them with the run.
