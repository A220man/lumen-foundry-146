# Changelog

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## Changelog
### v0.1.0 (2026-12-29)
- **feat**: per-asset alt_text and decorative flag in manifest
  - Added optional `alt_text` string field per asset in manifest JSON
  - Added optional `decorative` boolean field per asset
  - Added manifest validator with three warning rules:
    - Asset has neither alt_text nor decorative=true
    - alt_text looks like a filename
    - Both alt_text and decorative are set
  - No schema break: old manifests remain valid (warnings only)
- **test**: added 7-test suite for manifest validator
  - test_neither_alt_text_nor_decorative
  - test_looks_like_filename
  - test_both_alt_text_and_decorative
  - test_descriptive_alt_text_no_warning
  - test_decorative_only_no_alt_text
  - test_old_manifest_no_fields
  - test_descriptive_alt_text_with_spaces
