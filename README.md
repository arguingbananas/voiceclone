# voiceclone

Demo workspace for transcription and a minimal Coqui TTS voice-cloning pipeline.

This repository contains utilities and demo scripts used to prepare audio/text data,
run small Coqui TTS experiments, and perform transcription with a safe Whisper loader
that can fall back to CPU when native inference libraries are incompatible with the
system GPU runtime.

Quickstart

- Create and activate your Conda environment (see `environment.yml` / `requirements.txt`).
- Normalize and prepare a demo sample (this project includes `scripts/demo_pipeline.py`):

```bash
python scripts/demo_pipeline.py --wav sample.wav --text "Hello world"
```

- Train a tiny smoke run (Coqui TTS):

```bash
python -m TTS.bin.train_tts --config_path output/tts_run/config.json --small_run 1
```

- Synthesize with a pretrained model (example):

```bash
python scripts/synthesize_demo.py --model-dir tts_models/en/ljspeech/vits --text "Hello" --out output/synth.wav
```

Notes
- Audio files and model checkpoints are intentionally excluded from the repository by
  `.gitignore`. Do not commit large audio/model files; use Git LFS if you need to track
  large artifacts.
- The repository was pushed to `https://github.com/arguingbananas/voiceclone`.

License
- MIT — see `LICENSE`.
# voiceclone

Quickstart for local voice cloning experiments using open-source tools.

Requirements:
- Python 3.8+
- ffmpeg (for audio handling with pydub)

Install:
```
pip install -r requirements.txt
```

Record samples:
```
python src/record.py --duration 10 --out data/recordings/sample1.wav
```

Synthesize (demo fallback uses gTTS):
```
python src/synthesize.py --text "Hello" --out output.wav
```

For full voice cloning workflows use Coqui TTS and follow their docs.
- `src/prepare_metadata.py` - build `data/metadata.csv` from your wavs and transcripts
- `src/normalize_trim.py` - normalize audio and trim silence for all wavs in a directory
- `src/train_coqui.py` - convenience wrapper to prepare a minimal config and launch Coqui TTS trainer

Conda environment (recommended for GPU training)
-----------------------------------------------

I recommend creating a conda environment with CUDA-enabled PyTorch and the packages
required for Coqui TTS. A ready `environment.yml` is included as `environment.yml`.

Create the environment (mamba is faster):
```bash
mamba env create -f environment.yml
# or
conda env create -f environment.yml
```

Activate and verify GPU support:
```bash
conda activate voiceclone-coqui-gpu
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

If you run into native library errors (cuDNN / libcudnn), prefer creating the
environment with `mamba` and ensure your system NVIDIA driver is recent enough
for CUDA 11.8 (driver >= 520 recommended).
```

For full voice cloning workflows use Coqui TTS and follow their docs.
