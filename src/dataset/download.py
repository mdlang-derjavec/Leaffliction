"""Dataset download and extraction helpers."""

from pathlib import Path
from zipfile import ZipFile

from kaggle.api.kaggle_api_extended import KaggleApi


def download_dataset(config: dict) -> Path:
    """Download the Kaggle dataset ZIP if needed."""
    data_dir, dataset = _read_dataset_config(config)
    zip_path = _build_zip_path(data_dir, dataset)

    if zip_path.is_file():
        return zip_path

    _download_kaggle_zip(dataset, data_dir)

    if not zip_path.is_file():
        raise FileNotFoundError(f"Downloaded ZIP not found: {zip_path}")

    return zip_path


def _read_dataset_config(config: dict) -> tuple[Path, str]:
    """Read dataset settings from config."""
    if "data_dir" not in config:
        raise KeyError("Missing 'data_dir' in config")

    if "dataset" not in config:
        raise KeyError("Missing 'dataset' in config")

    return Path(config["data_dir"]), config["dataset"]


def _build_zip_path(data_dir: Path, dataset: str) -> Path:
    """Build the expected Kaggle ZIP path."""
    dataset_name = dataset.split("/")[-1]
    return data_dir / f"{dataset_name}.zip"


def _download_kaggle_zip(dataset: str, data_dir: Path) -> None:
    """Download a Kaggle dataset ZIP."""
    data_dir.mkdir(parents=True, exist_ok=True)

    api = KaggleApi()
    api.authenticate()

    api.dataset_download_files(
        dataset,
        path=data_dir,
        unzip=False,
    )
