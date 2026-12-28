"""Checks on the SoccerTrack v2 split in configs/datasets/soccertrack-v2.yaml.

These tests read only the config file. They never touch footage or labels.
"""

import re
from pathlib import Path

import yaml

CONFIG = Path(__file__).resolve().parents[1] / "configs" / "datasets" / "soccertrack-v2.yaml"


def load_config():
    return yaml.safe_load(CONFIG.read_text())


def test_split_has_train_val_and_test():
    split = load_config()["split"]
    assert set(split) == {"train", "val", "test"}
    assert all(split[name] for name in ("train", "val", "test"))


def test_splits_are_disjoint():
    split = load_config()["split"]
    seen = {}
    for name in ("train", "val", "test"):
        for match in split[name]:
            assert match not in seen, f"match {match} is in both {seen[match]} and {name}"
            seen[match] = name


def test_split_covers_ten_distinct_matches():
    split = load_config()["split"]
    matches = [m for name in ("train", "val", "test") for m in split[name]]
    assert len(matches) == 10
    assert len(set(matches)) == 10


def test_revision_is_a_full_commit_id():
    # A branch name or "TBD" would let the data change under us.
    revision = load_config()["revision"]
    assert isinstance(revision, str)
    assert re.fullmatch(r"[0-9a-f]{40}", revision), revision
