#!/usr/bin/env python3
"""Read-only finite graph candidate generation. Never executes the target."""
import argparse
from collections import defaultdict, deque
import hashlib
import json
from pathlib import Path

FIELDS = {"id", "from", "event", "to", "requirements", "oracle", "binding"}
BINDING = {"entry", "producer", "artifact", "consumer", "observer", "test", "source"}

def name(value):
    return isinstance(value, str) and bool(value.strip())

def names(values, empty=False):
    return (isinstance(values, list) and (empty or bool(values))
            and all(name(v) for v in values) and len(set(values)) == len(values))

def plan(model):
    if not isinstance(model, dict) or set(model) != {"schema", "states", "initial", "requirements", "transitions", "journeys"} or model["schema"] != "clinic-mbt/1":
        raise ValueError("exact clinic-mbt/1 fields required")
    states, requirements = model["states"], model["requirements"]
    if not names(states) or not names(requirements) or model["initial"] not in states:
        raise ValueError("unique states, requirements and valid initial required")
    graph = defaultdict(list)
    edges = {}
    if not isinstance(model["transitions"], list) or not model["transitions"]:
        raise ValueError("transitions required")
    for t in model["transitions"]:
        if not isinstance(t, dict) or set(t) != FIELDS or not all(name(t[k]) for k in ("id", "event", "oracle")):
            raise ValueError("invalid transition fields")
        if t["id"] in edges or t["from"] not in states or t["to"] not in states:
            raise ValueError("duplicate transition or invalid endpoint")
        if not names(t["requirements"]) or not set(t["requirements"]) <= set(requirements):
            raise ValueError("unknown or invalid requirements")
        b = t["binding"]
        if b is not None and (not isinstance(b, dict) or set(b) != BINDING or not all(name(v) for v in b.values())):
            raise ValueError("binding must be null or complete reference mapping")
        edges[t["id"]] = t
        graph[t["from"]].append(t)
    for group in graph.values():
        group.sort(key=lambda t: t["id"])
    initial = model["initial"]
    prefix = {initial: []}
    queue = deque([initial])
    while queue:
        state = queue.popleft()
        for t in graph[state]:
            if t["to"] not in prefix:
                prefix[t["to"]] = prefix[state] + [t["id"]]
                queue.append(t["to"])
    candidates = {}
    def add(path, objective):
        candidates.setdefault(tuple(path), []).append(objective)
    reachable = set()
    for tid, t in sorted(edges.items()):
        if t["from"] not in prefix:
            continue
        reachable.add(tid)
        path = prefix[t["from"]] + [tid]
        add(path, "edge:" + tid)
        for u in graph[t["to"]]:
            add(path + [u["id"]], "pair:" + tid + "/" + u["id"])
    journey_ids = set()
    if not isinstance(model["journeys"], list) or not model["journeys"]:
        raise ValueError("explicit mandatory journeys required")
    for j in model["journeys"]:
        if not isinstance(j, dict) or set(j) != {"id", "steps", "goal"} or not name(j["id"]) or j["id"] in journey_ids:
            raise ValueError("invalid or duplicate journey")
        journey_ids.add(j["id"])
        if not isinstance(j["steps"], list) or not j["steps"] or not all(name(t) for t in j["steps"]):
            raise ValueError("journey steps required")
        state = initial
        for tid in j["steps"]:
            if tid not in edges or edges[tid]["from"] != state:
                raise ValueError("discontinuous journey: " + j["id"])
            state = edges[tid]["to"]
        if state != j["goal"]:
            raise ValueError("journey goal mismatch: " + j["id"])
        add(j["steps"], "journey:" + j["id"])
    covered_requirements = {req for tid in reachable for req in edges[tid]["requirements"]}
    missing = sorted(tid for tid in edges if edges[tid]["binding"] is None)
    unreachable = sorted(set(edges) - reachable)
    uncovered = sorted(set(requirements) - covered_requirements)
    return {
        "status": "MODEL_GAPS" if missing or unreachable or uncovered or set(states)-set(prefix) else "CANDIDATES_GENERATED",
        "execution": "NOT_RUN",
        "model_sha256": hashlib.sha256(json.dumps(model, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest(),
        "reachable_states": sorted(prefix),
        "unreachable_states": sorted(set(states)-set(prefix)),
        "planned_edges": sorted(reachable),
        "unreachable_edges": unreachable,
        "unmapped_edges": missing,
        "uncovered_requirements": uncovered,
        "candidates": [{"steps": list(path), "objectives": sorted(objectives)} for path, objectives in sorted(candidates.items())],
        "limitations": ["Finite explicit graph, shortest-prefix edge/pair candidates; not exhaustive paths.",
                        "Mappings and oracles are declarations, not verified implementation evidence.",
                        "No target execution, guard evaluation, concurrency scheduling or field evidence."]
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("model")
    a = p.parse_args()
    result = plan(json.loads(Path(a.model).read_text(encoding="utf-8")))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(int(result["status"] == "MODEL_GAPS"))

if __name__ == "__main__":
    main()
