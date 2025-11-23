"""Small utility helpers for voiceclone project."""
from pathlib import Path


def ensure_data_dirs(base="data"):
    p = Path(base)
    (p / "recordings").mkdir(parents=True, exist_ok=True)
    return p
