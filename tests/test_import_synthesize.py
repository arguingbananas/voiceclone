def test_import_synthesize():
    """Ensure synthesize module can be loaded from the src path and has synthesize_text."""
    import importlib.util
    from pathlib import Path

    src_path = Path(__file__).resolve().parents[1] / "src" / "synthesize.py"
    spec = importlib.util.spec_from_file_location("synthesize", str(src_path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert hasattr(mod, "synthesize_text")
