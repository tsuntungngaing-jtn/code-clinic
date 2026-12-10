import copy
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from clinic_scan import scan,components
from clinic_db import inspect_db
from clinic_model import check
from clinic_knowledge import lookup
from clinic_validate import validate

class ClinicTests(unittest.TestCase):
    def test_import_cycle_and_duplicate_names(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'pkg';p.mkdir();(p/'__init__.py').write_text('')
            (p/'a.py').write_text('from . import b\ndef run(): pass\n')
            (p/'b.py').write_text('from . import a\ndef run(): pass\n')
            r=scan(d)
            self.assertIn(['pkg.a','pkg.b'],r['cycles'])
            self.assertEqual(len(r['duplicate_top_level_function_names']['run']),2)
            self.assertEqual(r['modules_parsed'],3)

    def test_dynamic_hint_and_syntax_error(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'a.py').write_text('import importlib\nimportlib.import_module("x")\n');(p/'b.py').write_text('def (')
            r=scan(d);self.assertEqual(len(r['dynamic_import_or_execution_hints']),1);self.assertEqual(len(r['omitted']),1)

    def test_src_layout_alias(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'src'/'pkg';p.mkdir(parents=True);(p/'__init__.py').write_text('');(p/'a.py').write_text('import pkg.b');(p/'b.py').write_text('')
            self.assertIn(['src.pkg.a','src.pkg.b'],scan(d)['edges'])

    def test_scan_limit(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/'a.py').write_text('');(p/'b.py').write_text('')
            self.assertTrue(scan(d,max_files=1)['truncated'])

    def test_scc_iterative_long_chain(self):
        nodes=[str(i) for i in range(3000)];edges=list(zip(nodes,nodes[1:]));self.assertEqual(len(components(nodes,edges)),3000)

    def test_sqlite_metadata_does_not_modify_or_expose_rows(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'copy.sqlite'
            with closing(sqlite3.connect(p)) as c,c:
                c.execute('CREATE TABLE jobs (id INTEGER PRIMARY KEY, status TEXT UNIQUE)');c.execute('INSERT INTO jobs VALUES(1,?)',('private-row-value',));c.execute('PRAGMA user_version=7')
            digest=lambda:hashlib.sha256(p.read_bytes()).hexdigest();before=digest()
            r=inspect_db(p,True);self.assertEqual(r['user_version'],7);self.assertEqual(r['quick_check'],['ok']);self.assertEqual(r['objects'][0]['name'],'jobs');self.assertNotIn('private-row-value',json.dumps(r));self.assertEqual(digest(),before);self.assertEqual(list(Path(d).iterdir()),[p])

    def test_db_absent_not_created(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'missing.sqlite'
            with self.assertRaises(FileNotFoundError):inspect_db(p)
            self.assertFalse(p.exists())

    def test_db_sidecar_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.sqlite';p.touch();Path(str(p)+'-wal').touch()
            with self.assertRaisesRegex(ValueError,'sidecar'):inspect_db(p)

    def model(self):return json.loads((ROOT/'examples/entry-model.json').read_text())
    def test_model_progress_possible_but_cycle_reported(self):
        r=check(self.model());self.assertEqual(r['status'],'CONTROLLED_PASS');self.assertIn(['UNKNOWN'],r['non_goal_cycles']);self.assertFalse(r['cannot_reach_goal_traces'])

    def test_model_safety_counterexample(self):
        m=self.model();m['bad']=['UNKNOWN'];r=check(m);self.assertEqual(r['status'],'FAIL');self.assertEqual(r['reachable_bad_state_traces']['UNKNOWN'][-1]['event'],'lost_ack')

    def test_model_missing_recovery(self):
        m=self.model();m['transitions']=[t for t in m['transitions'] if t['event']!='verified_original_result'];r=check(m);self.assertEqual(r['status'],'FAIL');self.assertIn('UNKNOWN',r['cannot_reach_goal_traces'])

    def test_model_invalid_endpoint(self):
        m=self.model();m['transitions'].append({'from':'MISSING','event':'e','to':'DONE'})
        with self.assertRaises(ValueError):check(m)

    def test_exact_knowledge_card_keeps_status(self):
        r=lookup(['dd-rule-02','not-a-real-card'])
        self.assertEqual(len(r['dd-rule-02']),1);self.assertEqual(r['dd-rule-02'][0]['status'],'candidate');self.assertEqual(r['not-a-real-card'],[])

    def test_all_knowledge_cards_candidate_and_source_resolved(self):
        p=ROOT/'references'/'textbook-knowledge-pack';sources={x['id'] for x in json.loads((p/'source-index.json').read_text())['sources']};cards=[json.loads(x) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl') for x in (p/f).read_text().splitlines() if x.strip()];self.assertEqual(len(cards),64);self.assertEqual(len({c['id'] for c in cards}),64);self.assertEqual(len(sources),4)
        for c in cards:
            self.assertEqual(c['status'],'candidate');self.assertTrue(c['evidence']);self.assertTrue(all(e['source_id'] in sources for e in c['evidence']))

    def report(self):return json.loads((ROOT/'examples/clinic-report.json').read_text())
    def test_report_example_valid(self):self.assertEqual(validate(self.report()),[])
    def test_report_missing_check(self):
        r=self.report();r['checks'].pop();self.assertTrue(any('missing checks' in e for e in validate(r)))
    def test_field_pass_requires_field_evidence(self):
        r=self.report();r['evidence']=[dict(id='e1',level='CONTROLLED',locator='log',target_ref='rev',description='fixture')];r['checks'][0].update(status='FIELD_PASS',evidence_ids=['e1']);self.assertTrue(any('FIELD evidence required' in e for e in validate(r)))
        r['checks'][0]['status']='CONTROLLED_PASS';self.assertEqual(validate(r),[])
    def test_report_unknown_reference_rejected(self):
        r=self.report();r['checks'][0]['evidence_ids']=['missing'];self.assertTrue(any('invalid evidence references' in e for e in validate(r)))

if __name__=='__main__':unittest.main()
