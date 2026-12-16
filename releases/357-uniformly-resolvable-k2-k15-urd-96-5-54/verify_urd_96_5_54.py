#!/usr/bin/env python3
"""Zero-dependency exact verifier for a (K2,K1,n)-URD(v; r, s).

A (K2,K1,n)-URD(v; r, s) is a decomposition of the edge set of the complete
graph K_v into r parallel classes each a perfect matching (K_2-factor) and
s parallel classes each a spanning K_{1,n}-star factor.
"""
import json, sys, os

def verify(path, v, n, r, s, verbose=True):
    with open(path) as f:
        D = json.load(f)
    errs = []
    def chk(c, m):
        if not c: errs.append(m)
    chk(D.get("v") == v and D.get("n") == n and D.get("r") == r and D.get("s") == s,
        "header parameters mismatch")
    F = D["factors"]
    chk(len(F) == r + s, "factor count != r+s (%d vs %d)" % (len(F), r + s))
    edges = {}
    nk2 = nst = 0
    for fi, fac in enumerate(F):
        seen = []
        if fac["type"] == "K2":
            nk2 += 1
            E = fac["edges"]
            chk(len(E) == v // 2, "factor %d: wrong matching size" % fi)
            for e in E:
                chk(len(e) == 2 and e[0] != e[1], "factor %d: bad edge" % fi)
                seen += list(e)
                a, b = min(e), max(e)
                chk(0 <= a and b < v, "factor %d: vertex out of range" % fi)
                key = (a, b)
                chk(key not in edges, "edge %s repeated (factors %s,%d)" % (key, edges.get(key), fi))
                edges[key] = fi
        elif fac["type"] == "K1n":
            nst += 1
            S = fac["stars"]
            chk(len(S) == v // (n + 1), "factor %d: wrong star count" % fi)
            for st in S:
                chk(len(st) == n + 1, "factor %d: star not K_{1,%d}" % (fi, n))
                c = st[0]
                seen += list(st)
                for lf in st[1:]:
                    chk(0 <= c < v and 0 <= lf < v and c != lf, "factor %d: bad star" % fi)
                    key = (min(c, lf), max(c, lf))
                    chk(key not in edges, "edge %s repeated (factors %s,%d)" % (key, edges.get(key), fi))
                    edges[key] = fi
        else:
            errs.append("factor %d: unknown type" % fi)
            continue
        chk(sorted(seen) == list(range(v)),
            "factor %d: not a spanning parallel class on %d vertices" % (fi, v))
    chk(nk2 == r, "wrong number of K_2-factors: %d != %d" % (nk2, r))
    chk(nst == s, "wrong number of K_{1,%d}-factors: %d != %d" % (n, nst, s))
    full = set((a, b) for a in range(v) for b in range(a + 1, v))
    chk(len(edges) == v * (v - 1) // 2, "edge count %d != %d" % (len(edges), v * (v - 1) // 2))
    chk(set(edges) == full, "edge set is not exactly E(K_%d)" % v)
    if verbose:
        for m in errs[:10]: print("  FAIL:", m)
    return errs

if __name__ == "__main__":
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "designs")
    if not os.path.isdir(base): base = os.path.dirname(os.path.abspath(__file__))
    cells = [("urd_v96_n5_r5_s54.json", 96, 5, 5, 54)]
    bad = 0
    for fn, v, n, r, s in cells:
        e = verify(os.path.join(base, fn), v, n, r, s)
        print("(K2,K1,%d)-URD(%d; %d, %d): %s" % (n, v, r, s, "OK" if not e else "FAILED"))
        bad += len(e)
    # ---- fail-closed mutation tests ----
    import copy, tempfile
    src = json.load(open(os.path.join(base, cells[0][0])))
    muts = []
    m1 = copy.deepcopy(src); m1["factors"][0]["stars"][0][1] = m1["factors"][0]["stars"][1][1]; muts.append(("duplicate leaf", m1))
    m2 = copy.deepcopy(src); m2["factors"][-1]["edges"][0] = [0, 2]; muts.append(("broken matching", m2))
    m3 = copy.deepcopy(src); m3["factors"] = m3["factors"][:-1]; m3["r"] = 4; muts.append(("dropped factor", m3))
    m4 = copy.deepcopy(src)
    m4["factors"][5]["stars"][0][1], m4["factors"][6]["stars"][0][1] = \
        m4["factors"][6]["stars"][0][1], m4["factors"][5]["stars"][0][1]
    muts.append(("swapped leaves", m4))
    for name, obj in muts:
        tf = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump(obj, tf); tf.close()
        e = verify(tf.name, 96, 5, obj.get("r", 5), 54, verbose=False)
        os.unlink(tf.name)
        print("  mutation '%s' rejected: %s" % (name, "yes" if e else "NO -- VERIFIER UNSOUND"))
        if not e: bad += 1
    if bad == 0:
        print("[VERIFY PASS]"); sys.exit(0)
    print("[VERIFY FAIL]"); sys.exit(1)
