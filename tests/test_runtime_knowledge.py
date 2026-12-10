import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import clinic_knowledge as k

class RuntimeKnowledgeTests(unittest.TestCase):
    def test_exact_ids_and_source_resolution(self):
        terms=[f'ARE{i:02}' for i in range(1,9)]
        result=k.runtime_lookup(terms)
        sources=set()
        for term in terms:
            self.assertEqual(len(result[term]),1)
            card=result[term][0]
            self.assertEqual(card['id'],term)
            self.assertEqual(card['status'],'engineering_adaptation')
            self.assertEqual(card['evidence_level'],'REFERENCE_ONLY')
            self.assertTrue(card['rule'] and card['tests'] and card['limits'])
            self.assertEqual([s['id'] for s in card['sources']],card['source_ids'])
            self.assertTrue(all(s['url'].startswith('https://') and s['checked_on'] for s in card['sources']))
            sources.update(card['source_ids'])
        self.assertEqual(len(sources),15)
    def test_keyword_and_unknown(self):
        r=k.runtime_lookup(['FIRST','not-a-real-runtime-rule'])
        self.assertIn('ARE02',[c['id'] for c in r['FIRST']])
        self.assertEqual(r['not-a-real-runtime-rule'],[])
    def test_textbook_default_separate(self):
        self.assertEqual(k.lookup(['ARE01'])['ARE01'],[])
        self.assertEqual(k.lookup(['dd-rule-02'])['dd-rule-02'][0]['status'],'candidate')
    def test_rule_rejects_evidence_promotion(self):
        self.bad_pack(lambda c,s:c[0].update(evidence_level='FIELD_PASS'),ValueError)
    def test_rule_rejects_unknown_source(self):
        self.bad_pack(lambda c,s:c[0].update(source_ids=['MISSING']),KeyError)
    def test_rule_rejects_duplicate_id(self):
        self.bad_pack(lambda c,s:c.append(dict(c[0])),ValueError)
    def test_source_rejects_duplicate_id(self):
        self.bad_pack(lambda c,s:s['sources'].append(dict(s['sources'][0])),ValueError)
    def bad_pack(self,mutate,error):
        cards=[json.loads(x) for x in (k.RUNTIME/'rules.jsonl').read_text(encoding='utf-8').splitlines()]
        sources=json.loads((k.RUNTIME/'source-index.json').read_text(encoding='utf-8'))
        mutate(cards,sources)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/'rules.jsonl').write_text('\n'.join(json.dumps(c) for c in cards),encoding='utf-8')
            (p/'source-index.json').write_text(json.dumps(sources),encoding='utf-8')
            with patch.object(k,'RUNTIME',p),self.assertRaises(error):
                k.runtime_lookup(['ARE01'])

if __name__=='__main__': unittest.main()
