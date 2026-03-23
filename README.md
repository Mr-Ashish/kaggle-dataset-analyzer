# dataset-analyzer

Extensible Python project for dataset analysis.  
Current scope includes utility functions to discover and read `CSV` and `XLSX` files.

## Project structure

```text
dataset-analyzer/
├── src/
│   └── dataset_analyzer/
│       ├── __init__.py
│       └── io/
│           ├── __init__.py
│           └── readers.py
├── tests/
│   └── test_readers.py
├── docs/
├── pyproject.toml
└── README.md
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```python
from dataset_analyzer.io import list_supported_files, read_dataset

files = list_supported_files(".")
for file in files:
    df = read_dataset(file)
    print(file.name, df.shape)
```

## Next feature ideas

- Add profiling utilities (`shape`, `nulls`, `dtypes`, `summary stats`)
- Add visualization module
- Add ML inference pipelines and model registry support
