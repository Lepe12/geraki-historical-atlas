"""Apply reviewed, exact source URL corrections to live output only.

Identity keys are hashes of the original locator: never rewrite them, archival
run snapshots, historical acquisition records, provenance or verification flags.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

REGISTRY = Path(__file__).resolve().parents[2] / 'data/source_link_corrections.json'


def corrected_payload(payload: str, registry: Path = REGISTRY) -> tuple[str, int]:
    data = json.loads(payload)
    corrections = json.loads(registry.read_text(encoding='utf-8'))
    if corrections.get('schema') != 'nabou-live-source-link-corrections-v1':
        raise ValueError('INVALID_SOURCE_LINK_CORRECTION_SCHEMA')
    changed = 0
    for record in corrections['records']:
        old, new = record['old_url'], record['new_url']
        for row in data.get('discoveries', []):
            if row.get('identifier') == record['identifier'] and row.get('url') == old:
                row['url'] = new
                changed += 1
        for row in data.get('evidence_package', {}).get('sources', []):
            bib = row.get('bibliography') or {}
            if (row.get('source_id') == record['source_id']
                    and row.get('canonical_key') == old
                    and bib.get('url') == old):
                bib['url'] = new
                changed += 1
    return (json.dumps(data, ensure_ascii=False, indent=2) + '\n' if changed else payload), changed


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', default='.')
    args = parser.parse_args()
    repo = Path(args.repo).resolve()
    # The CLI cannot target a historical snapshot or arbitrary file.
    latest = repo / 'command-center/live/latest.json'
    payload = latest.read_text(encoding='utf-8')
    corrected, count = corrected_payload(payload, repo / 'data/source_link_corrections.json')
    if count:
        latest.write_text(corrected, encoding='utf-8')
    print(f'LIVE_SOURCE_LINK_CORRECTIONS={count}')
