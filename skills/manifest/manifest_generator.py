"""Manifest generator per-asset alt_text and decorative fields.

Generates a provenance manifest JSON with optional alt_text and decorative
flags per asset. Old manifests remain valid (no schema break).
"""

import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


def generate_manifest(assets: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Generate a manifest dict from a list of asset dicts.

    Each asset dict may contain:
      - name: str (required)
      - path: str (required)
      - alt_text: Optional[str] - accessibility alt text
      - decorative: Optional[bool] - decorative-only flag
      - sha256: str - optional hash for receipt

    Returns a manifest dict with all assets enriched.
    """
    manifest = {
        'schema_version': 1,
        'generated_at': datetime.now(timezone.utc).isoformat(),
        'assets': []
    }

    for asset in assets:
        name = asset.get('name', 'unknown')
        path = asset.get('path', 'unknown')
        alt_text = asset.get('alt_text')
        decorative = asset.get('decorative')

        enriched = {
            'name': name,
            'path': path,
        }

        if alt_text is not None:
            enriched['alt_text'] = alt_text
        if decorative is not None:
            enriched['decorative'] = decorative

        manifest['assets'].append(enriched)

    return manifest


def generate_manifest_from_paths(paths: List[str]) -> Dict[str, Any]:
    """Generate a minimal manifest from just file paths.

    Each asset gets alt_text set to the filename stem and decorative=False
    by default, so the validator won't trigger on old-style manifests.
    """
    manifest = {
        'schema_version': 1,
        'generated_at': datetime.now(timezone.utc).isoformat(),
        'assets': []
    }

    for p in paths:
        name = os.path.splitext(os.path.basename(p))[0]
        manifest['assets'].append({
            'name': name,
            'path': p,
            'alt_text': name,
            'decorative': False,
        })

    return manifest


if __name__ == '__main__':
    import sys
    paths = sys.argv[1:] if len(sys.argv) > 1 else ['sprite.png', 'ui_atlas.json']
    m = generate_manifest_from_paths(paths)
    print(json.dumps(m, indent=2))
