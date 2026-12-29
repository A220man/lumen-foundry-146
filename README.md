# lumen-foundry-146

Current version: `1.0.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Agent skills that turn a request into 2D game art: characters, moves, maps, and whole games you can play in the browser.

## Features (v0.1.0)
- **Per-asset alt text and decorative flag** in provenance manifests for browser-game accessibility
  - Optional `alt_text` string per asset
  - Optional `decorative` boolean per asset
  - Validator warns when asset has neither alt_text nor decorative=true
  - Validator warns when alt_text looks like a filename
  - Validator warns when both alt_text and decorative are set
  - Old manifests remain valid (no schema break)

## Implementation
- `skills/manifest/manifest_generator.py` — generates manifest JSON
- `skills/manifest/manifest_validator.py` — validates manifest and emits warnings
- `tests/test_manifest_validator.py` — test suite (7 tests, all passing)

## Getting Started
```bash
pip install -e .
# or run directly
python3 skills/manifest/manifest_generator.py
python3 skills/manifest/manifest_validator.py
```

## License
MIT

Maintainer: Ryan Vo <ryandtvo@gmail.com>
