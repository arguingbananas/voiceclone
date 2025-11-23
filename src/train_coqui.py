"""Starter training runner for fine-tuning Coqui TTS on your dataset.

This script creates a minimal training config and launches the Coqui TTS
trainer for fine-tuning a multi-speaker model or training from a base.

Note: training requires `TTS` installed (Coqui) and a GPU for reasonable speed.

Usage example:
    python src/train_coqui.py --metadata data/metadata.csv --outdir output/tts_run --model_name tts_models/en/ljspeech/tacotron2-DDC

This script is a convenience wrapper; for real training you'll want to craft
an appropriate config or use Coqui's command-line trainer directly.
"""
from pathlib import Path
import argparse
import json
import subprocess
import sys


def build_basic_config(outdir: Path, metadata_path: Path, sample_rate: int = 22050):
    # Minimal config snippet that TTS can consume — you may expand as needed.
    cfg = {
        "run_name": outdir.name,
        "output_path": str(outdir),
        "audio": {
            "sample_rate": sample_rate,
            "num_mels": 80
        },
        "datasets": [{
            "name": "custom",
            "path": str(metadata_path.parent),
            "meta_file": str(metadata_path.name),
        }]
    }
    return cfg


def write_config(cfg: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    print("Wrote config to", path)


def run_trainer(config_path: Path, model_name: str = None):
    # Use Coqui TTS CLI if available
    # Use the correct Coqui entrypoint `train_tts` and point to the
    # output directory (continue_path expects the directory containing
    # a `config.json`).
    cmd = [sys.executable, "-m", "TTS.bin.train_tts"]
    cmd += ["--continue_path", str(config_path.parent)]
    if model_name:
        cmd += ["--model_name", model_name]
    print("Running trainer:", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--metadata", type=Path, required=True, help="Path to metadata.csv")
    p.add_argument("--outdir", type=Path, default=Path("output/tts_run"))
    p.add_argument("--model-name", type=str, default=None, help="Base model to continue from (Coqui model id)")
    p.add_argument("--sample-rate", type=int, default=22050)
    args = p.parse_args()

    cfg = build_basic_config(args.outdir, args.metadata, sample_rate=args.sample_rate)
    cfg_path = args.outdir / "config.json"
    write_config(cfg, cfg_path)

    # Launch trainer (this will stream logs to stdout)
    run_trainer(cfg_path, model_name=args.model_name)


if __name__ == "__main__":
    main()
