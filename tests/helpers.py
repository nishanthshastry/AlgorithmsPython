import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(relative_path):
    """Import an algorithm file by its path from the repository root."""
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
