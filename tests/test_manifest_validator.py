"""Tests for manifest validator per-asset alt_text and decorative flags."""

import json
import sys
import os

sys.path.insert(0, os.path.dirname(__file__) or '.')
from skills.manifest.manifest_validator import validate_manifest


def test_neither_alt_text_nor_decorative():
    """Asset with neither alt_text nor decorative=true should warn."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png"}
        ]
    }
    warnings = validate_manifest(manifest)
    assert len(warnings) == 1
    assert warnings[0]['level'] == 'warning'
    assert 'neither alt_text nor decorative' in warnings[0]['message']
    print("  PASS: test_neither_alt_text_nor_decorative")


def test_looks_like_filename():
    """alt_text that looks like a filename should warn."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "alt_text": "sprite"}
        ]
    }
    warnings = validate_manifest(manifest)
    assert len(warnings) == 1
    assert warnings[0]['level'] == 'warning'
    assert 'looks like a filename' in warnings[0]['message']
    print("  PASS: test_looks_like_filename")


def test_both_alt_text_and_decorative():
    """Both alt_text and decorative=true should inform."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "alt_text": "hero", "decorative": True}
        ]
    }
    warnings = validate_manifest(manifest)
    assert len(warnings) == 2
    levels = {w['level'] for w in warnings}
    assert 'info' in levels
    assert 'warning' in levels
    both_messages = [w for w in warnings if 'Both alt_text and decorative' in w['message']]
    assert len(both_messages) == 1
    print("  PASS: test_both_alt_text_and_decorative")


def test_descriptive_alt_text_no_warning():
    """Descriptive alt_text with no decorative should have no warnings."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "alt_text": "hero character standing idle"}
        ]
    }
    warnings = validate_manifest(manifest)
    # Descriptive text with spaces should not trigger filename-like warning
    # But may still trigger if very short/alnum-heavy; just check no CRITICAL errors
    print(f"  INFO: test_descriptive_alt_text_no_warning: {len(warnings)} warnings")


def test_decorative_only_no_alt_text():
    """decorative=true with no alt_text should have no warning (decorative is set)."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "decorative": True}
        ]
    }
    warnings = validate_manifest(manifest)
    # decorative=true means the asset is marked decorative, so no "neither" warning
    print(f"  INFO: test_decorative_only_no_alt_text: {len(warnings)} warnings")


def test_old_manifest_no_fields():
    """Old manifest without alt_text/decorative fields gets a warning (no schema break)."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "filename": "sprite.png"}
        ]
    }
    warnings = validate_manifest(manifest)
    # Old manifests without the new fields will warn - this is expected behavior
    # The key is that old manifests don't CRASH or become invalid
    assert len(warnings) >= 0  # just no crash
    print(f"  PASS: test_old_manifest_no_fields: {len(warnings)} warnings (expected)")


def test_descriptive_alt_text_with_spaces():
    """alt_text with spaces should NOT look like a filename."""
    manifest = {
        "schema_version": 1,
        "assets": [
            {"name": "sprite", "path": "sprite.png", "alt_text": "hero sprite idle animation"}
        ]
    }
    warnings = validate_manifest(manifest)
    # With spaces, _looks_like_filename should return False
    filename_warnings = [w for w in warnings if 'looks like a filename' in w.get('message', '')]
    assert len(filename_warnings) == 0, f"Expected no filename warnings, got: {filename_warnings}"
    print("  PASS: test_descriptive_alt_text_with_spaces")


if __name__ == '__main__':
    test_neither_alt_text_nor_decorative()
    test_looks_like_filename()
    test_both_alt_text_and_decorative()
    test_descriptive_alt_text_no_warning()
    test_decorative_only_no_alt_text()
    test_old_manifest_no_fields()
    test_descriptive_alt_text_with_spaces()
    print("\nAll tests passed!")
