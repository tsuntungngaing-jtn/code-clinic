#!/usr/bin/env python3
"""Exact ID/keyword lookup of bundled knowledge, without evidence promotion."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'references'/'textbook-knowledge-pack'
RUNTIME=ROOT.parent/'agent-runtime-knowledge-pack'
AGENT=ROOT.parent/'agent-engineering-knowledge-pack'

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

def agent_lookup(terms):
    import hashlib
    original=AGENT/'original'
    if original.exists():
        manifest=json.loads((AGENT/'archive-manifest.json').read_text(encoding='utf-8'))
        expected=manifest['files']
        if not original.is_dir() or set(p.name for p in original.iterdir())!=set(expected) or any(
                hashlib.sha256((original/name).read_bytes()).hexdigest()!=digest for name,digest in expected.items()):
            raise ValueError('original agent knowledge pack integrity mismatch')
        cards=[json.loads(line) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl')
               for line in (original/f).read_text(encoding='utf-8').splitlines() if line.strip()]
        source_list=json.loads((original/'source-index.json').read_text(encoding='utf-8'))['sources']
        sources={s['id']:s for s in source_list}
        if len(cards)!=81 or len(sources)!=22 or len(source_list)!=22 or len({c['id'] for c in cards})!=81:
            raise ValueError('original agent card or source count differs')
        for c in cards:
            if c['status']!='candidate' or not c['evidence']:
                raise ValueError('invalid original agent evidence status')
            c['sources']=[sources[e['source_id']] for e in c['evidence']]
            c['evidence_level']='REFERENCE_ONLY'
        return _match(cards,terms)
    cards=[json.loads(line) for line in (AGENT/'routing-cards.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
    if len(cards)!=18 or len({c['id'] for c in cards})!=18 or any(c['status']!='candidate' or
            c['evidence_level']!='REFERENCE_ONLY' for c in cards):
        raise ValueError('invalid agent routing card')
    return _match(cards,terms)

def system_lookup(terms):
    root=ROOT.parent/'system-implementation-knowledge-pack'
    data=json.loads((root/'routing-cards.json').read_text(encoding='utf-8'))
    sources={x['id']:x for x in data['sources']}
    cards=data['cards']
    original=root/'original'
    if original.exists():
        import hashlib
        manifest=json.loads((root/'archive-manifest.json').read_text(encoding='utf-8'))
        files=manifest['files']
        if not original.is_dir() or set(p.name for p in original.iterdir())!=set(files) or any(
                hashlib.sha256((original/name).read_bytes()).hexdigest()!=expected for name,expected in files.items()):
            raise ValueError('original system textbook pack integrity mismatch')
        cards=[json.loads(line) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl')
               for line in (original/f).read_text(encoding='utf-8').splitlines() if line.strip()]
        sources={x['id']:x for x in json.loads((original/'source-index.json').read_text(encoding='utf-8'))['sources']}
        for card in cards:
            card['upstream_status']=card['status']
            card['status']='candidate'
            card['evidence_level']='REFERENCE_ONLY'
    if len(sources)!=3 or len(cards)!=31 or len({c['id'] for c in cards})!=31:
        raise ValueError('system routing coverage differs')
    for card in cards:
        if card['status']!='candidate' or card['evidence_level']!='REFERENCE_ONLY' or not card['evidence']:
            raise ValueError('system routing evidence must remain reference only')
        card['sources']=[sources[e['source_id']] for e in card['evidence']]
    return _match(cards,terms)

def psi_lookup(terms):
    from import_production_pack import check_original
    root=ROOT.parent/'production-integration-knowledge-pack'
    data=json.loads((root/'routing-cards.json').read_text(encoding='utf-8'))
    sources={s['id']:s for s in data['sources']}
    cards=data['cards']
    modules=data['modules']
    original=root/'original'
    if original.exists() or original.is_symlink():
        manifest=json.loads((root/'archive-manifest.json').read_text(encoding='utf-8'))
        check_original(root,manifest)
        cards=[json.loads(line) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl')
               for line in (original/f).read_text(encoding='utf-8').splitlines() if line.strip()]
        for c in cards:
            c['upstream_status']=c['status']
            c['status']='candidate'
            c['evidence_level']='REFERENCE_ONLY'
            c['representation']='exact imported card; upstream evidence not independently verified'
        source_list=json.loads((original/'source-index.json').read_text(encoding='utf-8'))['sources']
        if len(source_list)!=3 or {s['id'] for s in source_list}!={'RI','PSNA','RD'}:
            raise ValueError('original production source coverage differs')
        for s in source_list:
            sources[s['id']]=dict(s,status='REFERENCE_ONLY')
    if len(sources)!=20 or len(data['sources'])!=20 or len(cards)!=40 or len(modules)!=6:
        raise ValueError('production integration coverage differs')
    ids={c['id'] for c in cards}
    if len(ids)!=40 or len({m['id'] for m in modules})!=6:
        raise ValueError('duplicate production card ID')
    for c in cards:
        if c['status']!='candidate' or c['evidence_level']!='REFERENCE_ONLY' or not c['evidence']:
            raise ValueError('production evidence must remain reference only')
        c['sources']=[sources[e['source_id']] for e in c['evidence']]
    for m in modules:
        if m['status']!='engineering_adaptation' or m['evidence_level']!='REFERENCE_ONLY' or not set(m['card_ids'])<=ids:
            raise ValueError('invalid PSI module mapping')
        m['sources']=[sources[s] for s in m['source_ids']]
    source_cards=[dict(s,evidence_level='REFERENCE_ONLY') for s in sources.values()]
    return _match(cards+modules+source_cards,terms)

def main():
    p=argparse.ArgumentParser(description=__doc__);group=p.add_mutually_exclusive_group()
    group.add_argument('--runtime',action='store_true',help='query official runtime engineering adaptations')
    group.add_argument('--agent',action='store_true',help='query uploaded agent engineering reference or bundled routing cards')
    group.add_argument('--system',action='store_true',help='query system implementation textbook routing cards')
    group.add_argument('--psi',action='store_true',help='query production integration and operations reference knowledge')
    p.add_argument('terms',nargs='+');a=p.parse_args()
    print(json.dumps((runtime_lookup if a.runtime else agent_lookup if a.agent else system_lookup if a.system else psi_lookup if a.psi else lookup)(a.terms),ensure_ascii=False,indent=2))
if __name__=='__main__': main()
