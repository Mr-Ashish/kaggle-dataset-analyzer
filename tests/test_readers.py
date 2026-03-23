from pathlib import Path

import pandas as pd
import pytest

from dataset_analyzer.io.readers import list_supported_files, read_dataset


def test_list_supported_files_finds_csv_and_xlsx(tmp_path: Path) -> None:
    (tmp_path / "data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    pd.DataFrame({"x": [1], "y": [2]}).to_excel(tmp_path / "data.xlsx", index=False)
    (tmp_path / "ignore.txt").write_text("nope", encoding="utf-8")

    files = list_supported_files(tmp_path)

    names = [file.name for file in files]
    assert names == ["data.csv", "data.xlsx"]


def test_read_dataset_reads_csv(tmp_path: Path) -> None:
    file_path = tmp_path / "input.csv"
    file_path.write_text("name,age\nashish,30\n", encoding="utf-8")

    data = read_dataset(file_path)

    assert list(data.columns) == ["name", "age"]
    assert data.shape == (1, 2)


def test_read_dataset_reads_xlsx(tmp_path: Path) -> None:
    file_path = tmp_path / "input.xlsx"
    pd.DataFrame({"name": ["ashish"], "age": [30]}).to_excel(file_path, index=False)

    data = read_dataset(file_path)

    assert list(data.columns) == ["name", "age"]
    assert data.shape == (1, 2)


def test_read_dataset_errors_for_unsupported_extension(tmp_path: Path) -> None:
    file_path = tmp_path / "input.txt"
    file_path.write_text("hello", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file type"):
        read_dataset(file_path)
