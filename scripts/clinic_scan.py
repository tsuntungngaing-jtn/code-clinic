#!/usr/bin/env python3
"""Bounded, read-only Python import inventory; never imports target code."""
import argparse
import ast
from collections import Counter, defaultdict
import json
import os
from pathlib import Path

SKIP={'.git','.venv','venv','node_modules','__pycache__','build','dist','.tox','.mypy_cache','.pytest_cache','vendor'}

def components(nodes, edges):
    """Iterative Kosaraju SCC, including isolated nodes."""
    graph={n:[] for n in nodes}; reverse={n:[] for n in nodes}
    for a,b in edges:
        graph[a].append(b); reverse[b].append(a)
    seen=set(); order=[]
    for root in sorted(nodes):
        if root in seen: continue
        seen.add(root); stack=[(root,iter(graph[root]))]
        while stack:
            n,it=stack[-1]
            try: v=next(it)
            except StopIteration:
                order.append(n); stack.pop(); continue
            if v not in seen:
                seen.add(v); stack.append((v,iter(graph[v])))
    seen.clear(); result=[]
    for root in reversed(order):
        if root in seen: continue
        seen.add(root); stack=[root]; group=[]
        while stack:
            n=stack.pop(); group.append(n)
            for v in reverse[n]:
                if v not in seen: seen.add(v); stack.append(v)
        result.append(sorted(group))
    return sorted(result)

def scan(root, max_files=5000, max_bytes=2_000_000):
    root=Path(root).resolve(strict=True)
    if not root.is_dir(): raise ValueError('repository directory required')
    paths=[]; omitted=[]; truncated=False
    for d,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=sorted(x for x in dirs if x not in SKIP and not (Path(d)/x).is_symlink())
        for f in sorted(files):
            p=Path(d)/f
            if p.suffix!='.py' or p.is_symlink(): continue
            if len(paths)>=max_files:
                truncated=True; break
            paths.append(p)
        if truncated: break
    module_paths={}; aliases=defaultdict(set)
    for p in paths:
        parts=list(p.relative_to(root).with_suffix('').parts)
        is_pkg=parts[-1]=='__init__'
        if is_pkg: parts.pop()
        mod='.'.join(parts) or '__root__'
        if mod in module_paths:
            omitted.append({'path':str(p.relative_to(root)), 'reason':'module-name collision'}); continue
        module_paths[mod]=(p,is_pkg)
        aliases[mod].add(mod)
        if parts and parts[0]=='src' and len(parts)>1: aliases['.'.join(parts[1:])].add(mod)
        if root.joinpath('__init__.py').is_file(): aliases[root.name+('.'+mod if mod!='__root__' else '')].add(mod)
    roots={a.split('.')[0] for a in aliases}
    edges=set(); evidence=[]; unresolved=[]; dynamic=[]; dup=defaultdict(list); parsed=set()
    def resolve(name):
        # Do not guess missing descendants or ambiguous aliases.
        found=aliases.get(name,set())
        return next(iter(found)) if len(found)==1 else None
    for mod,(p,pkg) in sorted(module_paths.items()):
        rel=str(p.relative_to(root))
        try:
            if p.stat().st_size>max_bytes: raise ValueError('file exceeds size limit')
            tree=ast.parse(p.read_bytes(),filename=rel)
        except (OSError,SyntaxError,ValueError) as exc:
            omitted.append({'path':rel,'reason':str(exc)}); continue
        parsed.add(mod)
        for node in ast.walk(tree):
            names=[]
            if isinstance(node,ast.Import): names=[a.name for a in node.names]
            elif isinstance(node,ast.ImportFrom):
                if node.level:
                    parts=mod.split('.') if pkg else mod.split('.')[:-1]
                    if mod=='__root__': parts=[]
                    up=node.level-1
                    if up>len(parts):
                        unresolved.append({'module':mod,'line':node.lineno,'import':'relative beyond root'}); continue
                    if up: parts=parts[:-up]
                    base='.'.join(parts+([node.module] if node.module else []))
                else: base=node.module or ''
                if base: names.append(base)
                names.extend((base+'.' if base else '')+a.name for a in node.names if a.name!='*' and resolve((base+'.' if base else '')+a.name))
            for name in names:
                target=resolve(name)
                if target:
                    edges.add((mod,target)); evidence.append({'from':mod,'to':target,'line':node.lineno})
                elif name.split('.')[0] in roots:
                    unresolved.append({'module':mod,'line':node.lineno,'import':name})
            if isinstance(node,ast.Call):
                f=node.func
                if isinstance(f,ast.Name) and f.id in {'__import__','import_module','eval','exec'} or isinstance(f,ast.Attribute) and f.attr in {'import_module','exec_module'}:
                    dynamic.append({'module':mod,'line':node.lineno})
        for n in tree.body:
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
                dup[n.name].append({'module':mod,'line':n.lineno})
    groups=components(module_paths,edges)
    return {'status':'STATIC_FINDING','root':str(root),'files_discovered':len(paths),'modules_parsed':len(parsed),
            'modules':sorted(module_paths),'edges':sorted([list(e) for e in edges]),'edge_evidence':evidence,
            'cycles':[g for g in groups if len(g)>1 or (g[0],g[0]) in edges],
            'duplicate_top_level_function_names':{k:v for k,v in sorted(dup.items()) if len(v)>1},
            'dynamic_import_or_execution_hints':dynamic,'unresolved_internal_candidates':unresolved,'omitted':omitted,'truncated':truncated,
            'limitations':['Static Python imports only, including conditional/local imports; not a call graph.','External imports, custom package roots, plugins, dynamic imports and skipped directories may be incomplete.','Repeated function names and cycles are inspection leads, not proof of defects.']}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root');p.add_argument('--max-files',type=int,default=5000);p.add_argument('--max-bytes',type=int,default=2_000_000);a=p.parse_args()
    if a.max_files<1 or a.max_bytes<1: p.error('limits must be positive')
    print(json.dumps(scan(a.root,a.max_files,a.max_bytes),ensure_ascii=False,indent=2))
if __name__=='__main__': main()
