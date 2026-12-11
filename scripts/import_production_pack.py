#!/usr/bin/env python3
"""Import the exact supplied production operations archive, never overwrite."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/'references'/'production-integration-knowledge-pack'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def check_original(root,manifest):
    original=root/'original'
    files=manifest['files']
    if not original.is_dir() or set(p.name for p in original.iterdir())!=set(files) or any(
            not (original/name).is_file() or (original/name).is_symlink()
            or sha((original/name).read_bytes())!=expected for name,expected in files.items()):
        raise ValueError('original production pack integrity mismatch')
    return original

def import_pack(archive,root=ROOT):
    root=Path(root)
    manifest=json.loads((root/'archive-manifest.json').read_text(encoding='utf-8'))
    archive=Path(archive)
    if sha(archive.read_bytes())!=manifest['archive_sha256']:
        raise ValueError('archive digest mismatch')
    files=manifest['files']
    if any(Path(name).name!=name or name in ('','.','..') for name in files):
        raise ValueError('invalid manifest filename')
    prefix=manifest['prefix']
    with zipfile.ZipFile(archive) as z:
        names=[x.filename for x in z.infolist() if not x.is_dir()]
        if len(names)!=len(files) or set(names)!={prefix+name for name in files}:
            raise ValueError('unexpected archive contents')
        data={name:z.read(prefix+name) for name in files}
    if any(sha(data[name])!=expected for name,expected in files.items()):
        raise ValueError('original file digest mismatch')
    original=root/'original'
    if original.exists() or original.is_symlink():
        return check_original(root,manifest)
    with tempfile.TemporaryDirectory(dir=root) as work:
        stage=Path(work)/'original'
        stage.mkdir()
        for name,raw in data.items():
            (stage/name).write_bytes(raw)
        stage.rename(original)
    return check_original(root,manifest)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive',type=Path)
    print(import_pack(p.parse_args().archive))
