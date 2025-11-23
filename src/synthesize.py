"""
Simple synthesize example for the voiceclone project.

This module provides a lightweight `synthesize_text` function that will attempt
to use Coqui TTS if available; otherwise it falls back to gTTS (Google TTS)
to produce a short `output.wav` file. The heavy Coqui TTS workflow is left
as comments for users who want to plug it in.
"""
from pathlib import Path
import logging

log = logging.getLogger(__name__)


def synthesize_text(text: str, out_path: str = "output.wav", lang: str = "en") -> str:
    """Synthesize `text` to `out_path`.

    Attempts to use Coqui TTS if installed; falls back to gTTS if not.
    Returns the path to the written file.
    """
    out = Path(out_path)

    # Try Coqui TTS first (preferred for cloning workflows). Use GPU if
    # available in the current Python environment (torch.cuda.is_available).
    try:
        from TTS.api import TTS
        # decide whether GPU is available
        use_gpu = False
        try:
            import torch
            use_gpu = torch.cuda.is_available()
        except Exception:
            use_gpu = False

        # Note: users must select a model that supports speaker embeddings
        # and possibly provide a speaker_wav or embedding. For quick demo we
        # use a single-speaker model name placeholder.
        model_name = "tts_models/en/ljspeech/tacotron2-DDC"
        log.info("Using Coqui TTS model: %s (gpu=%s)", model_name, use_gpu)
        tts = TTS(model_name, progress_bar=False, gpu=use_gpu)
        tts.tts_to_file(text=text, file_path=str(out))
        return str(out)
    except Exception as e:
        log.debug("Coqui TTS unavailable or failed: %s", e)

    # Fallback: gTTS online
    try:
        from gtts import gTTS

        tts = gTTS(text=text, lang=lang)
        tts.save(str(out))
        return str(out)
    except Exception as e:
        log.debug("gTTS unavailable or failed: %s", e)

    raise RuntimeError("No TTS backend available. Install `TTS` or `gTTS`.")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--text", default="Hello from voiceclone!", help="Text to synthesize")
    parser.add_argument("--out", default="output.wav", help="Output wav file")
    args = parser.parse_args()
    synthesize_text(args.text, args.out)
