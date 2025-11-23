"""
Simple microphone recorder helper.

Usage:
  python src/record.py --duration 5 --out data/recordings/sample.wav

This uses `sounddevice` + `soundfile`. If your environment doesn't have a
microphone, this script may fail; in that case you can copy audio into
`data/recordings/` manually.
"""
import argparse
from pathlib import Path

def record(duration: float, out: str, samplerate: int = 16000, channels: int = 1):
    try:
        import sounddevice as sd
        import soundfile as sf
    except Exception as e:
        raise RuntimeError("Recording dependencies missing: install sounddevice and soundfile") from e

    out_path = Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"Recording {duration}s to {out}")
    data = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=channels)
    sd.wait()
    sf.write(str(out_path), data, samplerate)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=float, default=5.0)
    parser.add_argument("--out", default="data/recordings/sample.wav")
    args = parser.parse_args()
    record(args.duration, args.out)
