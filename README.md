# simple-csv-filter

> Lightweight Python CLI utility (41c7e6) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/helix-box-75/simple-csv-filter.git
cd simple-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "cobalt, vertex, foxtrot"
csv-filter --verbose
```

## Highlights

- Build `0.5.0` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 helix-box-75.
