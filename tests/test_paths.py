import pytest

from soccercv.paths import PathConfigError, load_paths


def write_config(tmp_path, data_root, output_root):
    config = tmp_path / "paths.local.yaml"
    config.write_text(f"data_root: {data_root}\noutput_root: {output_root}\n")
    return config


def test_reads_config_file(tmp_path):
    config = write_config(tmp_path, tmp_path / "data", tmp_path / "out")
    paths = load_paths(config, env={})
    assert paths.dataset("soccertrack-v2") == (tmp_path / "data" / "soccertrack-v2").resolve()
    assert paths.output_root == (tmp_path / "out").resolve()


def test_environment_wins_over_file(tmp_path):
    config = write_config(tmp_path, tmp_path / "data", tmp_path / "out")
    paths = load_paths(config, env={"SOCCERCV_DATA_ROOT": str(tmp_path / "other")})
    assert paths.data_root == (tmp_path / "other").resolve()


def test_missing_config_says_what_to_do(tmp_path):
    with pytest.raises(PathConfigError, match="paths.example.yaml"):
        load_paths(tmp_path / "absent.yaml", env={})


def test_relative_path_is_rejected(tmp_path):
    config = write_config(tmp_path, "data", tmp_path / "out")
    with pytest.raises(PathConfigError, match="absolute"):
        load_paths(config, env={})


def test_storage_inside_the_repo_is_rejected(tmp_path):
    repo = tmp_path / "repo"
    config = write_config(tmp_path, repo / "data", tmp_path / "out")
    with pytest.raises(PathConfigError, match="outside the repository"):
        load_paths(config, env={}, repo_root=repo)
