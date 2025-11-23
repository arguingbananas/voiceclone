"""Synthesize demo using Coqui TTS saved model directory.

Usage:
  python scripts/synthesize_demo.py --model-dir output/tts_run --text "Hello world"

This script will try to use the Python TTS API if available, otherwise it
falls back to the Coqui CLI if installed.
"""
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def synth_with_api(model_dir: Path, text: str, out_path: Path):
    from TTS.api import TTS
    # Ensure we pass a string model name/path to the API (it expects a
    # string, not a Path object).
    model_arg = str(model_dir)
    tts = TTS(model_arg)
    tts.tts_to_file(text=text, file_path=str(out_path))


def synth_with_cli(model_dir: Path, text: str, out_path: Path):
    import subprocess
    # Use the Coqui provided CLI entrypoint `TTS.bin.synthesize` for
    # command-line synthesis with a model path.
    cmd = [
        sys.executable,
        "-m",
        "TTS.bin.synthesize",
        "--model_path",
        str(model_dir),
        "--out_path",
        str(out_path),
        "--text",
        text,
    ]
    subprocess.run(cmd, check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model-dir", type=Path, default=Path("output/tts_run"))
    p.add_argument("--text", type=str, default="This is a test synthesis.")
    p.add_argument("--out", type=Path, default=Path("output/synth.wav"))
    args = p.parse_args()

    try:
        # Prefer Python API
        synth_with_api(args.model_dir, args.text, args.out)
        print("Synthesized to", args.out)
    except Exception as e:
        print("API synth failed, trying CLI fallback:", e)
        try:
            synth_with_cli(args.model_dir, args.text, args.out)
            print("Synthesized (CLI) to", args.out)
        except Exception as e2:
            print("Synthesis failed:", e2)
            raise


if __name__ == "__main__":
    main()
