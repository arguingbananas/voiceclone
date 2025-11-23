"""Demo pipeline: scaffold data layout, normalize audio, prepare metadata, write a training config.

This script uses the repository helpers to create a minimal dataset and
training config for Coqui TTS. It does NOT launch training.

Usage: python scripts/demo_pipeline.py
"""
from pathlib import Path
import shutil
import json
import sys

# Ensure project root is on sys.path so `from src.*` imports work when
# running this script directly (sys.path[0] would otherwise be scripts/).
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# Import helpers from repo
from src.normalize_trim import normalize_and_trim_file
from src.prepare_metadata import build_metadata
from src.train_coqui import build_basic_config, write_config


DATA_RAW = ROOT / "data" / "raw"
DATA_WAVS = ROOT / "data" / "wavs"
DATA_TEXTS = ROOT / "data" / "texts"
METADATA = ROOT / "data" / "metadata.csv"
OUTDIR = ROOT / "output" / "tts_run"


def ensure_dirs():
    for p in (DATA_RAW, DATA_WAVS, DATA_TEXTS, OUTDIR):
        p.mkdir(parents=True, exist_ok=True)


def add_example_audio(src_wav: Path, transcript: str):
    """Copy a WAV into data/raw and create a matching .txt transcript."""
    dst_wav = DATA_RAW / src_wav.name
    dst_txt = DATA_TEXTS / (src_wav.stem + ".txt")
    shutil.copy2(src_wav, dst_wav)
    dst_txt.write_text(transcript, encoding="utf-8")
    print(f"Added {dst_wav} and transcript {dst_txt}")


def run_pipeline(sample_wav: Path, transcript: str):
    ensure_dirs()

    add_example_audio(sample_wav, transcript)

    # Normalize & trim -> data/wavs
    in_path = DATA_RAW / sample_wav.name
    out_path = DATA_WAVS / sample_wav.name
    print("Normalizing and trimming", in_path, "->", out_path)
    normalize_and_trim_file(in_path, out_path)

    # Build metadata.csv
    print("Building metadata ->", METADATA)
    build_metadata(DATA_WAVS, DATA_TEXTS, METADATA)

    # Create a minimal Coqui config (does not start training)
    cfg = build_basic_config(OUTDIR, METADATA)
    cfg_path = OUTDIR / "config.json"
    write_config(cfg, cfg_path)

    print("Demo pipeline completed.")
    print()
    print("Next steps:")
    print("  - Inspect the dataset: ls data/wavs data/texts data/metadata.csv")
    print("  - Start training when ready:")
    print("      python src/train_coqui.py --metadata data/metadata.csv --outdir output/tts_run --model-name <base-model>")


if __name__ == "__main__":
    # Default demo uses repo-local tmp.wav if present.
    fallback = ROOT / "tmp.wav"
    if not fallback.exists():
        print("No example WAV found at tmp.wav — please place a WAV at project root or pass an explicit path.")
        print("Usage: python scripts/demo_pipeline.py /path/to/my_audio.wav 'Transcript text here'")
        sys.exit(1)

    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("wav", nargs="?", type=Path, default=fallback)
    p.add_argument("transcript", nargs="?", type=str, default="This is a GPU transcription test, MP3 to wave conversion.")
    args = p.parse_args()

    run_pipeline(args.wav, args.transcript)
