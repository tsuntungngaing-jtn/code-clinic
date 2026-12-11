import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import clinic_knowledge as k
from import_production_pack import import_pack

class ProductionKnowledgeTests(unittest.TestCase):
    def test_routing_counts_and_source_status(self):
        data=json.loads((ROOT/'references'/'production-integration-knowledge-pack'/'routing-cards.json').read_text(encoding='utf-8'))
        self.assertEqual(len(data['cards']),40)
        self.assertEqual(len(data['sources']),20)
        self.assertEqual(len(data['modules']),6)
        terms=['PSI01','PSI02','PSI03','PSI04','PSI05','PSI06','OPS-R06','RD-C03-02','MS09','NI01','PY02']
        result=k.psi_lookup(terms)
        for term in terms:
            self.assertEqual(len(result[term]),1)
            self.assertEqual(result[term][0]['evidence_level'],'REFERENCE_ONLY')
        self.assertEqual(result['RD-C03-02'][0]['upstream_status'],'verified')
        self.assertEqual(result['RD-C03-02'][0]['status'],'candidate')
        self.assertEqual(result['OPS-R06'][0]['support'],'derived')
        self.assertEqual(result['RD-C03-02'][0]['evidence'][0]['pdf_range'],[58,58])
        self.assertEqual(k.psi_lookup(['NOT_A_REAL_CARD'])['NOT_A_REAL_CARD'],[])
    def test_import_exact_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); archive=root/'pack.zip'; dst=root/'reference';dst.mkdir()
            raw={'README.md':b'fixture','concepts.jsonl':b'fixture2'}
            with zipfile.ZipFile(archive,'w') as z:
                for name,content in raw.items():z.writestr('source/'+name,content)
            sha=lambda x:hashlib.sha256(x).hexdigest()
            manifest=dict(archive_sha256=sha(archive.read_bytes()),prefix='source/',files={n:sha(v) for n,v in raw.items()})
            (dst/'archive-manifest.json').write_text(json.dumps(manifest),encoding='utf-8')
            result=import_pack(archive,dst)
            self.assertEqual(import_pack(archive,dst),result)
            (result/'README.md').write_bytes(b'changed')
            with self.assertRaises(ValueError):import_pack(archive,dst)
            archive.write_bytes(b'wrong')
            with self.assertRaises(ValueError):import_pack(archive,dst)
    def test_corrupt_original_never_falls_back(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'references'
            psi=root/'production-integration-knowledge-pack'
            shutil.copytree(ROOT/'references'/'production-integration-knowledge-pack',psi,ignore=shutil.ignore_patterns('original'))
            (psi/'original').mkdir()
            with patch.object(k,'ROOT',root/'textbook-knowledge-pack'),self.assertRaises(ValueError):
                k.psi_lookup(['PSI04'])
