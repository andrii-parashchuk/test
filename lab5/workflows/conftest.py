import sys
from pathlib import Path


def pytest_pycollect_makemodule(module_path, parent):
    folder = str(Path(module_path).resolve().parent)
    sys.modules.pop("app", None)
    if folder in sys.path:
        sys.path.remove(folder)
    sys.path.insert(0, folder)