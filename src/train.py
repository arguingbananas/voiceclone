"""
Training stub for Coqui TTS voice cloning.

This file is intentionally a lightweight guide rather than a runnable training
script. Training TTS models requires GPUs and substantial storage; please see
the Coqui TTS docs for full training instructions.

Quick pointers:
- Prepare your dataset in LJS or multispeaker format
- Create a `metadata.csv` with text and audio file paths
- Use `TTS/bin/train_tts.py` with appropriate config

References:
 - https://github.com/coqui-ai/TTS
"""

def training_instructions():
    msg = (
        "This repo intentionally does not implement full training. "
        "See Coqui TTS docs: https://github.com/coqui-ai/TTS"
    )
    print(msg)


if __name__ == "__main__":
    training_instructions()
