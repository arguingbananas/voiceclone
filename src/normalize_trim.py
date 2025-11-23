"""Normalize and trim silence from WAV files using pydub.

This script processes all WAV files in `in_dir` and writes cleaned files
to `out_dir` preserving filenames.

Usage:
    python src/normalize_trim.py --in-dir data/raw --out-dir data/wavs
"""
from pathlib import Path
from pydub import AudioSegment, effects
from pydub.silence import detect_nonsilent
import argparse


def normalize_and_trim_file(in_path: Path, out_path: Path, silence_len=200, silence_thresh=-40):
    audio = AudioSegment.from_file(in_path)
    audio = effects.normalize(audio)
    nonsilent = detect_nonsilent(audio, min_silence_len=silence_len, silence_thresh=silence_thresh)
    if nonsilent:
        start = nonsilent[0][0]
        end = nonsilent[-1][1]
        audio = audio[start:end]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    audio.export(out_path, format="wav")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--in-dir", type=Path, default=Path("data/raw"))
    p.add_argument("--out-dir", type=Path, default=Path("data/wavs"))
    p.add_argument("--silence-len", type=int, default=200)
    p.add_argument("--silence-thresh", type=int, default=-40)
    args = p.parse_args()

    inputs = sorted(args.in_dir.glob("*.wav"))
    if not inputs:
        print("No input wav files found in", args.in_dir)
        return
    for pth in inputs:
        out = args.out_dir / pth.name
        print("Processing", pth, "->", out)
        normalize_and_trim_file(pth, out, silence_len=args.silence_len, silence_thresh=args.silence_thresh)


if __name__ == "__main__":
    main()
