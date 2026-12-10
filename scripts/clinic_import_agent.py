#!/usr/bin/env python3
"""Import the exact user-supplied reference archive into this Skill only."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]/"references"/"agent-engineering-knowledge-pack"
PREFIX="agent-engineering-knowledge-pack/"
def sha(data):
    return hashlib.sha256(data).hexdigest()

def import_pack(archive,root=ROOT):
    root=Path(root)
    manifest=json.loads((root/"archive-manifest.json").read_text(encoding="utf-8"))
    data=Path(archive).read_bytes()
    if sha(data)!=manifest["archive_sha256"]:
        raise ValueError("original agent archive SHA-256 mismatch")
    expected=manifest["files"]
    with zipfile.ZipFile(archive) as z:
        names=z.namelist()
        if len(names)!=len(expected) or set(names)!={PREFIX+n for n in expected}:
            raise ValueError("unexpected archive members")
        members={n:z.read(PREFIX+n) for n in expected}
    if any(sha(raw)!=expected[n] for n,raw in members.items()):
        raise ValueError("original archive member SHA-256 mismatch")
    target=root/"original"
    if target.exists():
        if not target.is_dir() or set(p.name for p in target.iterdir())!=set(expected) or any(
                not (target/n).is_file() or sha((target/n).read_bytes())!=expected[n] for n in expected):
            raise ValueError("existing original pack differs; no overwrite")
        return {"status":"ALREADY_IMPORTED","files":len(expected),"path":str(target)}
    with tempfile.TemporaryDirectory(dir=root,prefix=".agent-import-") as tmp:
        stage=Path(tmp)/"original";stage.mkdir()
        for n,raw in members.items():
            (stage/n).write_bytes(raw)
        stage.rename(target)
    return {"status":"IMPORTED","files":len(expected),"path":str(target)}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("archive")
    print(json.dumps(import_pack(p.parse_args().archive),ensure_ascii=False))
if __name__=="__main__":main()
