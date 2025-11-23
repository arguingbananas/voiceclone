def test_import_transcriber():
    """Load `src/transcriber.py` via importlib and verify exported symbols."""
    import importlib.util
    from pathlib import Path

    src_path = Path(__file__).resolve().parents[1] / "src" / "transcriber.py"
    spec = importlib.util.spec_from_file_location("transcriber", str(src_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    assert hasattr(mod, "safe_load_whisper_model")
    assert hasattr(mod, "transcribe_file")
