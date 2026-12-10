#!/usr/bin/env python3
"""Exact ID/keyword lookup of bundled candidate cards, no semantic promotion."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'references'/'textbook-knowledge-pack'
def lookup(terms):
    cards=[json.loads(line) for f in ('concepts.jsonl','rules.jsonl','formula-index.jsonl') for line in (ROOT/f).read_text(encoding='utf-8').splitlines() if line.strip()]
    return {term:[c for c in cards if term.casefold() in json.dumps(c,ensure_ascii=False).casefold()] if not any(c['id']==term for c in cards) else [c for c in cards if c['id']==term] for term in terms}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('terms',nargs='+');a=p.parse_args();print(json.dumps(lookup(a.terms),ensure_ascii=False,indent=2))
if __name__=='__main__': main()
