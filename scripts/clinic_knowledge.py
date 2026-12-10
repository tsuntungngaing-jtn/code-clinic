#!/usr/bin/env python3
"""Exact ID/keyword lookup of bundled knowledge, without evidence promotion."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'references'/'textbook-knowledge-pack'
RUNTIME=ROOT.parent/'agent-runtime-knowledge-pack'

def _match(cards,terms):
    return {term:[c for c in cards if term.casefold() in json.dumps(c,ensure_ascii=False).casefold()] if not any(c['id']==term for c in cards) else [c for c in cards if c['id']==term] for term in terms}

def lookup(terms):
    cards=[json.loads(line) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl') for line in (ROOT/f).read_text(encoding='utf-8').splitlines() if line.strip()]
    return _match(cards,terms)

def runtime_lookup(terms):
    cards=[json.loads(line) for line in (RUNTIME/'rules.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
    source_list=json.loads((RUNTIME/'source-index.json').read_text(encoding='utf-8'))['sources']
    sources={s['id']:s for s in source_list}
    if len(sources)!=len(source_list) or len({c['id'] for c in cards})!=len(cards):
        raise ValueError('duplicate runtime rule or source ID')
    for c in cards:
        if c['status']!='engineering_adaptation' or c['evidence_level']!='REFERENCE_ONLY' or not c['source_ids']:
            raise ValueError('invalid reference evidence status or missing sources')
        c['sources']=[sources[s] for s in c['source_ids']]
    return _match(cards,terms)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--runtime',action='store_true',help='query official engineering adaptations instead of textbook cards');p.add_argument('terms',nargs='+');a=p.parse_args();print(json.dumps((runtime_lookup if a.runtime else lookup)(a.terms),ensure_ascii=False,indent=2))
if __name__=='__main__': main()
