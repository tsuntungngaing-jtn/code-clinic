#!/usr/bin/env python3
"""Explicit finite graph checks: reachable bad states, completion reachability."""
import argparse,json
from collections import deque
from pathlib import Path
from clinic_scan import components

def check(model):
    if set(model)!={'states','initial','goals','bad','transitions'}: raise ValueError('exact model fields required')
    states=model['states']; init=model['initial']; goals=model['goals']; bad=model['bad']; ts=model['transitions']
    if not isinstance(states,list) or not states or not all(isinstance(x,str) and x for x in states) or len(set(states))!=len(states): raise ValueError('unique state names required')
    universe=set(states)
    if init not in universe or not isinstance(goals,list) or not goals or not isinstance(bad,list) or not set(goals+bad)<=universe: raise ValueError('invalid initial, goal or bad states')
    graph={n:[] for n in states}; rev={n:[] for n in states}; edges=set()
    for t in ts:
        if not isinstance(t,dict) or set(t)!={'from','event','to'} or t['from'] not in universe or t['to'] not in universe or not isinstance(t['event'],str) or not t['event']: raise ValueError('invalid transition')
        graph[t['from']].append(t);rev[t['to']].append(t['from']);edges.add((t['from'],t['to']))
    prior={init:None}; q=deque([init])
    while q:
        n=q.popleft()
        for t in graph[n]:
            if t['to'] not in prior: prior[t['to']]=t;q.append(t['to'])
    can=set(goals);q=deque(goals)
    while q:
        for n in rev[q.popleft()]:
            if n not in can: can.add(n);q.append(n)
    def trace(n):
        out=[]
        while prior[n] is not None:
            t=prior[n];out.append(t);n=t['from']
        return list(reversed(out))
    reached=set(prior);non_goal=reached-set(goals)
    subedges={(a,b) for a,b in edges if a in non_goal and b in non_goal}
    cycles=[g for g in components(non_goal,subedges) if len(g)>1 or (g[0],g[0]) in subedges]
    bad_traces={n:trace(n) for n in sorted(reached&set(bad))}
    stuck={n:trace(n) for n in sorted(reached-can)}
    return {'status':'FAIL' if bad_traces or stuck else 'CONTROLLED_PASS','reachable':sorted(reached),
            'unreachable':sorted(universe-reached),'reachable_bad_state_traces':bad_traces,'cannot_reach_goal_traces':stuck,
            'non_goal_cycles':cycles,'non_goal_dead_ends':sorted(n for n in non_goal if not graph[n]),
            'scope':'Explicit finite model only: safety reachability and existential completion reachability.',
            'limitations':['A reachable non-goal cycle may prevent completion on some paths; no fairness or universal liveness proof.','Model correspondence to actual code and environment not checked.']}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('model');a=p.parse_args()
    r=check(json.loads(Path(a.model).read_text(encoding='utf-8')));print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(int(r['status']=='FAIL'))
if __name__=='__main__': main()
