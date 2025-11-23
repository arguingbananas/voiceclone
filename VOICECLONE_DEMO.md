# Voiceclone Demo

This repository includes a small demo pipeline to prepare audio and metadata for fine-tuning Coqui TTS.

Quick steps (demo):

- Place a WAV at the project root named `tmp.wav` (or pass another path to the demo script).
- Run the demo pipeline which will create `data/raw/`, `data/wavs/`, `data/texts/`, `data/metadata.csv`, and an `output/tts_run/config.json`:

```bash
python scripts/demo_pipeline.py
```

What the demo does:
- Copies `tmp.wav` to `data/raw/` and writes a matching transcript in `data/texts/`.
- Runs `src/normalize_trim.py` on the raw audio producing `data/wavs/`.
- Generates `data/metadata.csv` using `src/prepare_metadata.py` format.
- Writes a minimal Coqui/TTS config to `output/tts_run/config.json` using `src/train_coqui.py` helpers.

Next steps to train:

```bash
# Install Coqui TTS in your environment (see Coqui docs)
python -m pip install TTS

# Start training (example):
python src/train_coqui.py --metadata data/metadata.csv --outdir output/tts_run --model-name tts_models/en/ljspeech/tacotron2-DDC
```

Notes:
- The demo does not launch the trainer automatically — it only prepares the data and config so you can inspect and start training when ready.
- For realistic cloning quality, provide 10–30+ minutes of clean single-speaker audio and accurate transcripts.
