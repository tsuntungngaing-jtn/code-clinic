#!/usr/bin/env python3
"""Structural checks of the Code Clinic report; never certifies evidence truth."""
import argparse,json
from pathlib import Path
STATES={'NOT_RUN','UNTESTABLE','BLOCKED','FAIL','STATIC_FINDING','IMPLEMENTED','CONTROLLED_PASS','FIELD_PASS'}
IDS={f'AUD{i:02d}' for i in range(1,9)}|{f'L{i:02d}' for i in range(1,9)}
LEVELS={'USER_REPORT','STATIC','CONTROLLED','FIELD','CHANGE','MODEL'}

def validate(r):
    errors=[]
    def required_text(obj,fields,where):
        for f in fields:
            if not isinstance(obj.get(f),str) or not obj[f].strip(): errors.append(f'{where}.{f}: nonempty text required')
    if not isinstance(r,dict): return ['report object required']
    required_text(r,('target','baseline','expected','observed','oracle','scope','conclusion'),'report')
    for f in ('checks','evidence','findings','limitations'):
        if not isinstance(r.get(f),list): errors.append(f'{f}: list required')
    if errors: return errors
    if not all(isinstance(x,str) and x.strip() for x in r['limitations']): errors.append('limitations: nonempty text entries required')
    ev={}
    for i,e in enumerate(r['evidence']):
        if not isinstance(e,dict): errors.append(f'evidence[{i}]: object required');continue
        required_text(e,('id','level','locator','target_ref','description'),'evidence')
        if not isinstance(e.get('level'),str) or e['level'] not in LEVELS: errors.append('invalid evidence level')
        if isinstance(e.get('id'),str):
            if e['id'] in ev: errors.append('duplicate evidence id '+e['id'])
            ev[e['id']]=e
    def refs(obj,where):
        ids=obj.get('evidence_ids')
        if not isinstance(ids,list) or not all(isinstance(i,str) and i in ev for i in ids):
            errors.append(where+': invalid evidence references');return []
        return [ev[i] for i in ids]
    seen=set()
    for c in r['checks']:
        if not isinstance(c,dict): errors.append('check: object required');continue
        required_text(c,('id','status','method','limitations'),'check')
        key=c.get('id');status=c.get('status')
        if not isinstance(key,str) or key not in IDS or key in seen: errors.append('invalid/duplicate check id '+str(key))
        if isinstance(key,str): seen.add(key)
        if not isinstance(status,str) or status not in STATES: errors.append('invalid check status '+str(status))
        sources=refs(c,str(key))
        if status in ('CONTROLLED_PASS','FIELD_PASS','STATIC_FINDING','IMPLEMENTED','FAIL') and not sources: errors.append(str(key)+': evidence required')
        if status=='FIELD_PASS' and not any(e.get('level')=='FIELD' for e in sources): errors.append(str(key)+': FIELD evidence required')
        if status=='CONTROLLED_PASS' and not any(e.get('level') in ('CONTROLLED','MODEL') for e in sources): errors.append(str(key)+': CONTROLLED or MODEL evidence required')
    if IDS-seen: errors.append('missing checks '+','.join(sorted(IDS-seen)))
    for f in r['findings']:
        if not isinstance(f,dict): errors.append('finding: object required');continue
        required_text(f,('id','location','requirement','observation','decision','remaining_risk'),'finding');refs(f,str(f.get('id')))
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('report');a=p.parse_args();errors=validate(json.loads(Path(a.report).read_text(encoding='utf-8')));print(json.dumps({'status':'FAIL' if errors else 'STRUCTURE_PASS','errors':errors,'limitation':'References and assertions are not independently verified.'},ensure_ascii=False,indent=2));raise SystemExit(bool(errors))
if __name__=='__main__': main()
