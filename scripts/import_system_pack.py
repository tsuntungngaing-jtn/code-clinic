#!/usr/bin/env python3
"""Import the exact user-provided archive without changing any source bytes."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'references' / 'system-implementation-knowledge-pack'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def import_pack(archive, root=ROOT):
    manifest = json.loads((root / 'archive-manifest.json').read_text(encoding='utf-8'))
    archive = Path(archive)
    if digest(archive.read_bytes()) != manifest['archive_sha256']:
        raise ValueError('archive digest mismatch')
    files = manifest['files']
    prefix = 'textbook-knowledge-pack/'
    with zipfile.ZipFile(archive) as z:
        names = [x.filename for x in z.infolist() if not x.is_dir()]
        if len(names) != len(files) or set(names) != {prefix + name for name in files}:
            raise ValueError('unexpected archive contents')
        data = {name: z.read(prefix + name) for name in files}
    if any(digest(data[name]) != expected for name, expected in files.items()):
        raise ValueError('original file digest mismatch')
    original = root / 'original'
    if original.exists():
        if not original.is_dir() or set(p.name for p in original.iterdir()) != set(files) or any(
                digest((original / name).read_bytes()) != expected for name, expected in files.items()):
            raise ValueError('existing original differs; no overwrite')
        return original
    with tempfile.TemporaryDirectory(dir=root) as work:
        stage = Path(work) / 'original'
        stage.mkdir()
        for name, raw in data.items():
            (stage / name).write_bytes(raw)
        stage.rename(original)
    return original

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    args = p.parse_args()
    print(import_pack(args.archive))
