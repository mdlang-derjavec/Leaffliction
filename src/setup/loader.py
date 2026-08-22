import json
from pathlib import Path

from .parser import parse_config


def load_config(path: Path | str):
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(f"Config file not found at {path}")

    try:
        with path.open("r", encoding="utf-8") as f:
            raw_config = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in config file: {path}") from e

    return parse_config(raw_config)