"""Helpers for loading and using a Whisper model with a safe GPU fallback.

This module provides `safe_load_whisper_model` which attempts to initialize
the model on GPU (fp16) when available and falls back to CPU if native GPU
libraries fail to load. This prevents the process from aborting on native
loader errors.
"""
from __future__ import annotations

import logging
import traceback
from typing import Tuple
import ctypes
import ctypes.util


def safe_load_whisper_model(model_size: str = "tiny.en", prefer_gpu: bool = True):
    """Load a `faster_whisper.WhisperModel` with a safe GPU initialization.

    Returns a tuple `(model, device)` where `device` is either `'cuda'` or
    `'cpu'`. If GPU initialization raises an exception (for example, due to
    native cuDNN/loader issues), the function logs the failure and falls back
    to loading the model on CPU.

    Note: importing `faster_whisper` is deferred until the call to avoid
    importing heavy native modules at import-time.
    """
    try:
        import torch
    except Exception:
        torch = None

    try:
        # Import here to avoid heavy import at module import time
        from faster_whisper import WhisperModel

        use_gpu = False
        if prefer_gpu and torch is not None:
            try:
                use_gpu = torch.cuda.is_available()
            except Exception:
                use_gpu = False

        # Quick check: ensure cuDNN symbols are loadable before attempting
        # to initialize GPU native backends. Some native stacks (CTranslate2)
        # will abort the process if shared libs are incompatible or missing.
        def _cudnn_usable() -> bool:
            # Try common libcudnn library names and verify a core symbol exists.
            names = [
                "libcudnn_ops.so.9.1.0",
                "libcudnn_ops.so.9.1",
                "libcudnn_ops.so.9",
                "libcudnn_ops.so",
                "libcudnn.so.9.1.0",
                "libcudnn.so.9.1",
                "libcudnn.so.9",
                "libcudnn.so",
            ]
            for nm in names:
                try:
                    path = ctypes.util.find_library(nm) or nm
                    lib = ctypes.CDLL(path)
                    # Check for a known symbol; if it exists, assume usable
                    if hasattr(lib, "cudnnCreateTensorDescriptor"):
                        return True
                except Exception:
                    continue
            # Last attempt: try loading generic 'libcudnn' via find_library
            try:
                p = ctypes.util.find_library("cudnn")
                if p:
                    lib = ctypes.CDLL(p)
                    if hasattr(lib, "cudnnCreateTensorDescriptor"):
                        return True
            except Exception:
                pass
            return False

        if use_gpu and not _cudnn_usable():
            logging.warning("cuDNN symbols not loadable — skipping GPU to avoid native aborts")
            use_gpu = False

        if use_gpu:
            try:
                model = WhisperModel(model_size, device="cuda", compute_type="float16")
                return model, "cuda"
            except Exception as e:
                logging.warning("GPU model init failed, falling back to CPU: %s", e)
                logging.debug(traceback.format_exc())

        # CPU fallback
        model = WhisperModel(model_size, device="cpu")
        return model, "cpu"

    except Exception as e:
        # If we reach here it means even importing faster_whisper or CPU load failed.
        logging.error("Failed to load WhisperModel: %s", e)
        logging.debug(traceback.format_exc())
        raise


def transcribe_file(model, path: str, language: str = "en"):
    """Transcribe an audio file using a loaded `WhisperModel`.

    Returns a tuple `(text, info)` where `text` is the concatenated segment
    texts and `info` is the model's `info` return value.
    """
    segments, info = model.transcribe(path, language=language)
    text = " ".join(s.text for s in segments)
    return text, info


__all__ = ["safe_load_whisper_model", "transcribe_file"]
