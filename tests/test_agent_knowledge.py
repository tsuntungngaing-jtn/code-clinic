import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import clinic_knowledge as k
from clinic_import_agent import import_pack, PREFIX

class AgentKnowledgeTests(unittest.TestCase):
    def test_route_and_separate_status(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/'routing-cards.jsonl').write_bytes((k.AGENT/'routing-cards.jsonl').read_bytes())
            with patch.object(k,'AGENT',root):
                result=k.agent_lookup(['r-route','book-prompt-rule-02','ARE01'])
                self.assertEqual(result['r-route'][0]['status'],'candidate')
                self.assertEqual(result['book-prompt-rule-02'][0]['evidence_level'],'REFERENCE_ONLY')
                self.assertEqual(result['ARE01'],[])
    def test_import_exact_archive_and_reject_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); archive=root/'source.zip'; target=root/'references';target.mkdir()
            content={'README.md':b'fixture','rules.jsonl':b'fixture2'}
            with zipfile.ZipFile(archive,'w') as z:
                for name,raw in content.items():z.writestr(PREFIX+name,raw)
            sha=lambda data:hashlib.sha256(data).hexdigest()
            manifest=dict(archive_sha256=sha(archive.read_bytes()),files={n:sha(v) for n,v in content.items()})
            (target/'archive-manifest.json').write_text(json.dumps(manifest),encoding='utf-8')
            self.assertEqual(import_pack(archive,target)['status'],'IMPORTED')
            self.assertEqual(import_pack(archive,target)['status'],'ALREADY_IMPORTED')
            (target/'original'/'README.md').write_bytes(b'changed')
            with self.assertRaises(ValueError):import_pack(archive,target)
            archive.write_bytes(b'wrong')
            with self.assertRaises(ValueError):import_pack(archive,target)
    def test_existing_corrupt_original_never_falls_back(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'original').mkdir()
            (root/'archive-manifest.json').write_text(json.dumps({'files':{'a':'wrong'}}),encoding='utf-8')
            with patch.object(k,'AGENT',root),self.assertRaises(ValueError):
                k.agent_lookup(['r-route'])
