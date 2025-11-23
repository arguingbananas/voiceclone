"""Prepare metadata CSV for training a TTS model.

This script walks a directory of WAV files and corresponding transcript
text files and writes a `data/metadata.csv` file in Coqui/TTS-compatible
format: each line `wav_filename|transcript`.

Usage:
    python src/prepare_metadata.py --wav-dir data/wavs --txt-dir data/texts --out data/metadata.csv
"""
from pathlib import Path
import argparse


def build_metadata(wav_dir: Path, txt_dir: Path, out: Path, skip_missing: bool = False):
    wavs = sorted(wav_dir.glob("*.wav"))
    lines = []
    for wav in wavs:
        txt_file = txt_dir / (wav.stem + ".txt")
        if txt_file.exists():
            transcript = txt_file.read_text(encoding="utf-8").strip()
        else:
            if skip_missing:
                continue
            transcript = ""
        # Escape pipe characters which Coqui/TTS uses as separator
        transcript = transcript.replace("|", " ")
        lines.append(f"{wav.name}|{transcript}")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(lines)} entries to {out}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--wav-dir", type=Path, default=Path("data/wavs"))
    p.add_argument("--txt-dir", type=Path, default=Path("data/texts"))
    p.add_argument("--out", type=Path, default=Path("data/metadata.csv"))
    p.add_argument("--skip-missing", action="store_true", help="Skip wavs without matching txt files")
    args = p.parse_args()
    build_metadata(args.wav_dir, args.txt_dir, args.out, skip_missing=args.skip_missing)


if __name__ == "__main__":
    main()
