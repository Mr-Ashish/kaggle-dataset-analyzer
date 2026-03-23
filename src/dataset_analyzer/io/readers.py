from __future__ import annotations

from pathlib import Path

import pandas as pd

SUPPORTED_EXTENSIONS = (".csv", ".xlsx")


def list_supported_files(root: str | Path) -> list[Path]:
    """
    Return CSV/XLSX files in the given directory (non-recursive), sorted by name.
    """
    root_path = Path(root).expanduser().resolve()
    if not root_path.exists():
        raise FileNotFoundError(f"Directory does not exist: {root_path}")
    if not root_path.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {root_path}")

    files = [
        path
        for path in root_path.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    ]
    return sorted(files, key=lambda p: p.name.lower())


def read_dataset(file_path: str | Path, **kwargs) -> pd.DataFrame:
    """
    Read a CSV or XLSX file into a pandas DataFrame.
    """
    path = Path(file_path).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path, **kwargs)
    if suffix == ".xlsx":
        return pd.read_excel(path, engine="openpyxl", **kwargs)

    raise ValueError(
        f"Unsupported file type '{suffix}'. Supported types: {', '.join(SUPPORTED_EXTENSIONS)}"
    )
