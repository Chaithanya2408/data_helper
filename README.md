# Data Helper Package

A beginner-friendly Python package containing reusable functions for cleaning and analyzing small datasets.

## Features

- `clean_text(value)`: trims text and reduces repeated spaces.
- `remove_duplicates(items)`: removes duplicates while keeping the original order.
- `calculate_average(values)`: calculates the arithmetic mean.
- `filter_by_threshold(values, threshold)`: selects values greater than or equal to a threshold.
- `normalize_min_max(values)`: scales numeric values into the range 0 to 1.

## Project structure

```text
data-helper-package/
├── src/
│   └── data_helper/
│       ├── __init__.py
│       └── helpers.py
├── tests/
│   └── test_helpers.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Requirements

- Python 3.9 or newer
- pip
- pytest (for running tests)

## Setup

Create and activate a virtual environment:

**Windows**
```bash
python -m venv .venv
.venv\\Scripts\\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the package and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Run the tests

```bash
pytest
```

The test suite checks normal input, edge cases, and invalid input. It contains 9 tests.

## Example usage

```python
from data_helper import (
    clean_text,
    calculate_average,
    normalize_min_max,
)

print(clean_text("  Hello    Python  "))
# Hello Python

print(calculate_average([10, 20, 30]))
# 20.0

print(normalize_min_max([10, 20, 30]))
# [0.0, 0.5, 1.0]
```

## Error handling

- `clean_text` raises `TypeError` if its input is not a string.
- `calculate_average` and `normalize_min_max` raise `ValueError` for empty input.
- `normalize_min_max` returns zeros when all input values are equal.

## Git version history

The repository is organized into meaningful commits:

1. `chore: create Python package structure`
2. `feat: implement reusable data helper functions`
3. `test: add pytest coverage and project documentation`

## License

This project is provided for educational use under the MIT License.
