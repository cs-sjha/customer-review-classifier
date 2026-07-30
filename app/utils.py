import json
from pathlib import Path


def ensure_output_dirs(output_dir: str | None = None):
    target = Path(output_dir or "output")
    target.mkdir(parents=True, exist_ok=True)
    return target


def write_json(path, payload):
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=4)
