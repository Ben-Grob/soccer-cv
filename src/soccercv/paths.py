"""Find the external storage that holds data and outputs.

Data never lives in this repository, so each machine says where its storage is,
either in ``configs/paths.local.yaml`` (ignored by Git) or in the environment
variables ``SOCCERCV_DATA_ROOT`` and ``SOCCERCV_OUTPUT_ROOT``, which win.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = REPO_ROOT / "configs" / "paths.local.yaml"


class PathConfigError(RuntimeError):
    """The storage paths are missing or not allowed."""


@dataclass(frozen=True)
class Paths:
    data_root: Path
    output_root: Path

    def dataset(self, name: str) -> Path:
        """Folder of one dataset, for example ``dataset("soccertrack-v2")``."""
        return self.data_root / name


def load_paths(
    config_file: Path = DEFAULT_CONFIG,
    env: Mapping[str, str] | None = None,
    repo_root: Path = REPO_ROOT,
) -> Paths:
    """Read the storage paths for this machine. Does not create any folder."""
    env = os.environ if env is None else env
    config = {}
    if config_file.exists():
        config = yaml.safe_load(config_file.read_text()) or {}

    def resolve(key: str) -> Path:
        variable = f"SOCCERCV_{key.upper()}"
        value = env.get(variable) or config.get(key)
        if not value:
            raise PathConfigError(
                f"{key} is not set. Copy configs/paths.example.yaml to "
                f"configs/paths.local.yaml and edit it, or set {variable}."
            )
        path = Path(value).expanduser()
        if not path.is_absolute():
            raise PathConfigError(f"{key} must be an absolute path, got {value!r}.")
        path = path.resolve()
        if path.is_relative_to(repo_root.resolve()):
            raise PathConfigError(f"{key} must be outside the repository, got {path}.")
        return path

    return Paths(data_root=resolve("data_root"), output_root=resolve("output_root"))
