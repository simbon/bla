#!/usr/bin/env python3
"""Install the exact engine assets listed in the committed lock file."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'public' / 'assets' / 'engine'
LOCK = DEST / 'lock.json'
ITEMS = {
    'tinyasr.wasm': 'web/tinyasr.wasm',
    'en-es-it-pt.tzf.gz': 'models/en-es-it-pt.tzf.gz',
    'silero_vad.onnx.gz': 'models/silero_vad.onnx.gz',
}


def verify(name, data, entry):
    magic = b'\x00asm' if name.endswith('.wasm') else b'\x1f\x8b'
    return (data.startswith(magic) and len(data) == entry['bytes']
            and hashlib.sha256(data).hexdigest() == entry['sha256'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify local assets without downloading')
    parser.add_argument('--revision', help='Optional assertion of the locked full commit SHA')
    args = parser.parse_args()
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    revision = lock['revision']
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('Invalid locked revision')
    if args.revision and args.revision != revision:
        raise ValueError('Revision differs from lock.json; update and review the lock separately')
    base = f'https://raw.githubusercontent.com/dkaraush/tinyasr/{revision}/'
    if lock['source'] != base:
        raise ValueError('Unexpected locked source')
    entries = {item['name']: item for item in lock['files']}
    if set(entries) != set(ITEMS) or len(lock['files']) != len(ITEMS):
        raise ValueError('Unexpected lock file entries')
    for item in entries.values():
        if not re.fullmatch(r'[0-9a-f]{64}', item['sha256']) or not isinstance(item['bytes'], int) or item['bytes'] <= 0:
            raise ValueError('Invalid locked hash or size')
    if not (DEST / 'TinyASR-LICENSE.txt').is_file():
        raise ValueError('Missing tracked TinyASR license')
    invalid = []
    for name in ITEMS:
        path = DEST / name
        if path.is_file() and verify(name, path.read_bytes(), entries[name]):
            print('OK:', name, flush=True)
        else:
            invalid.append(name)
    if args.check:
        if invalid:
            raise ValueError('Missing or invalid: ' + ', '.join(invalid))
    elif invalid:
        # Verify every download before replacing any installed asset. Use
        # same-filesystem temporary files and atomic per-file replacement.
        with tempfile.TemporaryDirectory(prefix='.prepare-', dir=DEST) as tmp:
            staging = Path(tmp)
            for name in invalid:
                print('Download:', name, flush=True)
                with urllib.request.urlopen(base + ITEMS[name], timeout=120) as response:
                    data = response.read(entries[name]['bytes'] + 1)
                if not verify(name, data, entries[name]):
                    raise ValueError('Hash, size or format mismatch: ' + name)
                (staging / name).write_bytes(data)
            for name in invalid:
                (staging / name).replace(DEST / name)
    print('Engine ready. Revision:', revision)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f'Engine preparation failed: {exc}') from exc
