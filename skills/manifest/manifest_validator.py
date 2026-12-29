"""Manifest validator for per-asset alt_text and decorative flags.

Validates that assets have appropriate accessibility metadata.
Warnings are emitted for:
  - Asset has neither alt_text nor decorative=true
  - alt_text looks like a filename (no spaces, no special chars)
  - Both alt_text and decorative are set

Old manifests remain valid (no schema break). Warnings only.
"""

from typing import Any, Dict, List, Optional
import re


def validate_manifest(manifest: Dict[str, Any]) -> List[Dict[str, str]]:
    """Validate a manifest dict and return a list of warnings.

    Each warning is a dict with 'asset', 'message', and 'level' keys.
    Level is 'warning' or 'info'.
    """
    warnings: List[Dict[str, str]] = []

    if manifest.get('schema_version', 0) < 1:
        # Very old or broken manifest; accept but flag
        warnings.append({
            'asset': 'manifest',
            'message': 'Manifest schema version < 1; alt_text/decorative fields may not be recognized',
            'level': 'info'
        })
        return warnings

    assets = manifest.get('assets', [])
    for asset in assets:
        name = asset.get('name', 'unknown')
        alt_text = asset.get('alt_text')
        decorative = asset.get('decorative')

        has_alt_text = alt_text is not None and alt_text != ''
        has_decorative = decorative is True

        # Warning 1: asset has neither alt_text nor decorative=true
        if not has_alt_text and not has_decorative:
            warnings.append({
                'asset': name,
                'message': 'Asset has neither alt_text nor decorative=true; screen readers may announce filename',
                'level': 'warning'
            })

        # Warning 2: alt_text looks like a filename (no spaces, filename-like pattern)
        if has_alt_text and _looks_like_filename(str(alt_text)):
            warnings.append({
                'asset': name,
                'message': f'alt_text "{alt_text}" looks like a filename; consider descriptive text',
                'level': 'warning'
            })

        # Warning 3: both alt_text and decorative are set
        if has_alt_text and has_decorative:
            warnings.append({
                'asset': name,
                'message': 'Both alt_text and decorative=true set; decorative takes precedence for screen readers',
                'level': 'info'
            })

    return warnings


def _looks_like_filename(text: str) -> bool:
    """Check if alt_text looks like a filename rather than descriptive text.

    Heuristic: no spaces, short (< 30 chars), alphanumeric/underscore/dash/hyphen,
    matches common filename patterns.
    """
    t = text.strip()
    if not t:
        return False
    # No spaces means it's likely a name/identifier not descriptive text
    if ' ' not in t and len(t) < 50:
        # Check if it's mostly alphanumeric/underscore/dash
        alnum = re.sub(r'[a-zA-Z0-9 _\\-]', '', t)
        if len(alnum) == 0 and len(t) > 1:
            return True
    return False


if __name__ == '__main__':
    import json
    import sys

    # Allow reading from a file or stdin
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            manifest = json.load(f)
    else:
        manifest = json.load(sys.stdin)

    warnings = validate_manifest(manifest)
    if warnings:
        print(f"Found {len(warnings)} warning(s):\n")
        for w in warnings:
            print(f"  [{w['level'].upper()}] {w['asset']}: {w['message']}")
    else:
        print("No warnings. Manifest is valid.")
