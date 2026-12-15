#!/usr/bin/env python3
"""Zero-dependency exact verifier for (K_2,K_{1,n})-URD(K_v; r, s) witnesses.

A (K_2,K_{1,n})-URD(K_v; r, s) is a partition of E(K_v) into r 1-factors
(perfect matchings) and s K_{1,n}-factors (spanning subgraphs whose every
component is a star K_{1,n}).

Each design file stores two base objects over Z_v together with the group
data needed to expand them; this script expands them, then checks the exact
edge partition and the exact type of every single factor from scratch.
"""
import json, os, sys

def expand(d):
    v, n, m = d["v"], d["n"], d["m"]
    G = n + 1
    factors = []  # list of ("star"|"one", list_of_edges)

    # (1) short orbit: translates of the <n+1>-invariant star factor by 0,2,...,n-1
    S = d["short_star"]
    for t in range(0, G, 2):
        edges = []
        for j in range(m):
            sh = (G * j + t) % v
            c = (S[0] + sh) % v
            for x in S[1:]:
                edges.append((c, (x + sh) % v))
        factors.append(("star", edges))

    # (2) full orbit: translates of the generic base star factor by all even shifts
    B = d["base_star_factor"]
    for t in range(0, v, 2):
        edges = []
        for st in B:
            c = (st[0] + t) % v
            for x in st[1:]:
                edges.append((c, (x + t) % v))
        factors.append(("star", edges))

    # (3) the 1-factors: the H-edge-orbits (H = <2> <= Z_v) left unused
    half = v // 2
    used = set()
    for _, es in factors:
        for a, b in es:
            used.add((min(a, b), max(a, b)))
    seen = set()
    for dd in range(1, half + 1):
        for p in range(2):
            key = (dd, p if not (dd == half and half % 2 == 1) else 0)
            if key in seen:
                continue
            seen.add(key)
            es = []
            for i in range(p, v, 2):
                a, b = i % v, (i + dd) % v
                es.append((min(a, b), max(a, b)))
            es = sorted(set(es))
            if any(e in used for e in es):
                continue
            factors.append(("one", es))
    return factors

def check(d, verbose=True):
    v, n, r, s, m = d["v"], d["n"], d["r"], d["s"], d["m"]
    if v != m * (n + 1): return False, "v != m(n+1)"
    if n % 2 == 0 or n < 5: return False, "n must be odd >= 5"
    # necessary conditions (Lemma 2.1 of the live source)
    if s % (n + 1) != 0: return False, "(n+1) does not divide s"
    x = s // (n + 1)
    if r != v - 1 - 2 * n * x: return False, "r != v-1-2nx"
    if r > 0 and v % 2 != 0: return False, "v odd with r>0"
    if s > 0 and v % (n + 1) != 0: return False, "(n+1) does not divide v"
    if not (0 <= x <= (v - 1) // (2 * n)): return False, "x out of range"

    factors = expand(d)
    ns = sum(1 for k, _ in factors if k == "star")
    no = sum(1 for k, _ in factors if k == "one")
    if ns != s: return False, "star-factor count %d != s=%d" % (ns, s)
    if no != r: return False, "1-factor count %d != r=%d" % (no, r)

    allE = {}
    for kind, es in factors:
        deg = [0] * v
        adj = {}
        for a, b in es:
            if a == b or not (0 <= a < v and 0 <= b < v): return False, "bad vertex"
            e = (min(a, b), max(a, b))
            allE[e] = allE.get(e, 0) + 1
            deg[a] += 1; deg[b] += 1
            adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
        if kind == "one":
            if len(es) != v // 2: return False, "1-factor wrong size"
            if any(t != 1 for t in deg): return False, "1-factor not a perfect matching"
        else:
            if len(es) != m * n: return False, "star factor wrong edge count"
            if sorted(deg) != [1] * (m * n) + [n] * m:
                return False, "star factor degree sequence not m*K_{1,n}"
            # explicit component check: each degree-n vertex is a centre of a
            # star whose n neighbours all have degree 1, components disjoint
            covered = set()
            for c in range(v):
                if deg[c] == n:
                    lv = adj[c]
                    if len(set(lv)) != n: return False, "repeated leaf"
                    for l in lv:
                        if deg[l] != 1: return False, "leaf degree != 1"
                    comp = set(lv) | {c}
                    if comp & covered: return False, "stars overlap"
                    covered |= comp
            if len(covered) != v: return False, "star factor not spanning"
    # exact edge partition of K_v
    if any(c != 1 for c in allE.values()): return False, "edge used more than once"
    if len(allE) != v * (v - 1) // 2: return False, "not all edges covered"
    return True, "ok"

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "designs")
    files = sorted(f for f in os.listdir(folder) if f.endswith(".json"))
    if not files:
        print("[VERIFY FAIL] no designs"); sys.exit(1)
    for f in files:
        d = json.load(open(os.path.join(folder, f)))
        ok, msg = check(d)
        print("%-34s v=%-4d n=%-3d r=%-3d s=%-3d  %s" %
              (f, d["v"], d["n"], d["r"], d["s"], "PASS" if ok else "FAIL: " + msg))
        if not ok:
            print("[VERIFY FAIL]"); sys.exit(1)

    # fail-closed mutation tests
    d = json.load(open(os.path.join(folder, files[0])))
    muts = []
    m1 = json.loads(json.dumps(d)); m1["short_star"][1] = (m1["short_star"][1] + 1) % m1["v"]
    muts.append(("perturbed short star", m1))
    m2 = json.loads(json.dumps(d)); m2["base_star_factor"][0][1] = (m2["base_star_factor"][0][1] + 2) % m2["v"]
    muts.append(("perturbed base star factor", m2))
    m3 = json.loads(json.dumps(d)); m3["r"] = m3["r"] + 2
    muts.append(("wrong r", m3))
    m4 = json.loads(json.dumps(d)); m4["s"] = m4["s"] - (m4["n"] + 1)
    muts.append(("wrong s", m4))
    m5 = json.loads(json.dumps(d))
    m5["base_star_factor"][0][1], m5["base_star_factor"][1][1] = \
        m5["base_star_factor"][1][1], m5["base_star_factor"][0][1]
    muts.append(("swapped leaves across stars", m5))
    for name, mm in muts:
        try:
            ok, msg = check(mm)
        except Exception:
            ok, msg = False, "exception"
        print("mutation[%s] -> %s" % (name, "REJECTED (" + msg + ")" if not ok else "ACCEPTED"))
        if ok:
            print("[VERIFY FAIL] mutation accepted"); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

main()
