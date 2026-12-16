#!/usr/bin/env python3
"""Exact verifier for Honeymoon Oberwolfach Problem solutions.

A solution to HOP(2m_1,...,2m_t), n = m_1+...+m_t, is a decomposition of
K_{2n} + (2n-3)I (I = the perfect matching of the n couples) into 2n-2
2-factors, each a disjoint union of I-alternating cycles of lengths
2m_1,...,2m_t.

Each record in designs/ gives the full 2n-2 2-factors explicitly as edge
lists.  This script checks, with no shortcuts:
  (1) every 2-factor has every vertex of degree exactly 2,
  (2) its cycle lengths are exactly the multiset (2m_1,...,2m_t),
  (3) every cycle alternates I-edge / non-I-edge,
  (4) the union of all 2n-2 2-factors is exactly K_{2n} + (2n-3)I, i.e.
      each couple edge has multiplicity 2n-2 and each other edge
      multiplicity exactly 1.
"""
import json, sys, os, collections

def check(rec, verbose=True):
    n = rec["n"]; mult = rec["cycle_lengths"]   # the 2m_i
    couples = [tuple(c) for c in rec["couples"]]
    factors = rec["factors"]
    V = 2*n
    assert sorted(mult) == sorted(mult)
    if sum(mult) != 2*n: return False, "cycle lengths do not sum to 2n"
    if any(L % 2 or L < 4 for L in mult): return False, "bad cycle length"
    # couples form a perfect matching
    seen = set()
    for a,b in couples:
        if a==b or a in seen or b in seen or not(0<=a<V and 0<=b<V):
            return False, "couples not a perfect matching"
        seen.add(a); seen.add(b)
    if len(couples) != n or len(seen) != V: return False, "couples not spanning"
    I = set(frozenset(c) for c in couples)
    if len(factors) != 2*n-2: return False, "wrong number of 2-factors"
    tally = collections.Counter()
    for fi, F in enumerate(factors):
        adj = collections.defaultdict(list)
        if len(F) != V: return False, f"factor {fi}: wrong edge count"
        for a,b in F:
            if a==b or not(0<=a<V and 0<=b<V): return False, f"factor {fi}: bad edge"
            adj[a].append(b); adj[b].append(a)
            tally[frozenset((a,b))] += 1
        for v in range(V):
            if len(adj[v]) != 2: return False, f"factor {fi}: vertex {v} degree {len(adj[v])}"
        # walk cycles
        vis = [False]*V; lens = []
        for s in range(V):
            if vis[s]: continue
            cyc = []; prev=-1; cur=s
            while not vis[cur]:
                vis[cur]=True; cyc.append(cur)
                nxt = adj[cur][0] if adj[cur][0]!=prev else adj[cur][1]
                prev, cur = cur, nxt
            if cur != s: return False, f"factor {fi}: not a disjoint cycle union"
            L = len(cyc)
            if L < 4 or L % 2: return False, f"factor {fi}: cycle length {L}"
            # alternation: edges cyc[i]-cyc[i+1]; must alternate in/out of I
            flags = [frozenset((cyc[i], cyc[(i+1)%L])) in I for i in range(L)]
            if sum(flags) != L//2: return False, f"factor {fi}: not I-alternating (count)"
            for i in range(L):
                if flags[i] == flags[(i+1)%L]:
                    return False, f"factor {fi}: not I-alternating at {i}"
            lens.append(L)
        if sorted(lens) != sorted(mult):
            return False, f"factor {fi}: cycle type {sorted(lens)} != {sorted(mult)}"
    # global multiplicity check
    for a in range(V):
        for b in range(a+1, V):
            e = frozenset((a,b))
            want = 2*n-2 if e in I else 1
            if tally.get(e,0) != want:
                return False, f"edge {a}-{b}: multiplicity {tally.get(e,0)} != {want}"
    if sum(tally.values()) != V*(2*n-2): return False, "stray edges"
    return True, "ok"

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    d = os.path.join(here, "designs")
    files = sorted(f for f in os.listdir(d) if f.endswith(".json"))
    if not files: print("[VERIFY FAIL] no designs"); sys.exit(1)
    total = 0
    for fn in files:
        recs = json.load(open(os.path.join(d, fn)))
        if isinstance(recs, dict): recs = [recs]
        for rec in recs:
            ok, msg = check(rec)
            lbl = "HOP(" + ",".join(str(x) for x in rec["cycle_lengths"]) + ")"
            if not ok:
                print(f"[VERIFY FAIL] {fn} {lbl}: {msg}"); sys.exit(1)
            total += 1
    # ---- fail-closed mutation tests ----
    recs = json.load(open(os.path.join(d, files[0])))
    if isinstance(recs, dict): recs = [recs]
    import copy
    muts = []
    m = copy.deepcopy(recs[0]); m["factors"][0][0] = [m["factors"][0][0][0], m["factors"][0][1][1]]
    muts.append(("swap endpoint", m))
    m = copy.deepcopy(recs[0]); m["factors"].pop()
    muts.append(("drop a factor", m))
    m = copy.deepcopy(recs[0]); m["factors"][1] = [list(e) for e in m["factors"][0]]
    muts.append(("duplicate factor", m))
    m = copy.deepcopy(recs[0]); m["cycle_lengths"] = m["cycle_lengths"][:]
    m["cycle_lengths"][0] += 2; m["cycle_lengths"][-1] -= 2
    muts.append(("perturb cycle type", m))
    m = copy.deepcopy(recs[0]); m["couples"][0] = [m["couples"][0][0], m["couples"][1][1]]
    muts.append(("break couples", m))
    for name, mm in muts:
        ok, _ = check(mm)
        if ok: print(f"[VERIFY FAIL] mutation '{name}' accepted"); sys.exit(1)
    print(f"verified {total} HOP solutions; {len(muts)}/{len(muts)} mutation tests rejected")
    print("[VERIFY PASS]")

main()
