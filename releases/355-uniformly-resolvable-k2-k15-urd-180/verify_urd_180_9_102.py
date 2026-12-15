#!/usr/bin/env python3
"""Zero-dependency exact verifier for (K_2,K_{1,5})-URD(180;9,102).

The witness file in designs/ is a compact specification.  This verifier expands it
into the FULL explicit list of 9 one-factors and 102 K_{1,5}-factors of K_180 and
then checks, with no structural shortcuts:
  * every class is a spanning vertex-disjoint factor of the declared type,
  * the 111 classes partition the edge set of K_180 exactly (16110 edges),
  * the declared (v,n,r,s) satisfy the necessary conditions r=v-1-2nx, s=(n+1)x.
"""
import json, os, sys, itertools


def expand_inner(base, v):
    """Expand a (K_2,K_{1,n})-URD(v;r,s) given by a base star class and <2> <= Z_v."""
    half = v // 2
    base = [(b["center"], list(b["leaves"])) for b in base]
    star_classes = []
    for t in range(0, v, 2):
        star_classes.append([((c + t) % v, [(x + t) % v for x in lv]) for c, lv in base])

    def oidx(a, b):
        dd = (b - a) % v
        if dd == half:
            return ("short",)
        if dd % 2 == 0:
            e = dd if dd < half else v - dd
            return ("even", e, a % 2)
        return ("odd", dd if a % 2 == 0 else (v - dd) % v)

    used = set()
    for c, lv in base:
        for x in lv:
            used.add(oidx(c, x))
    onefactors = [[(x, (x + half) % v) for x in range(half)]]
    for dz in range(1, v, 2):
        if ("odd", dz) not in used:
            onefactors.append([(a, (a + dz) % v) for a in range(0, v, 2)])
    return star_classes, onefactors


def expand(d):
    V = d["v"]
    n = d["n"]
    pm = d["part_modulus"]
    w = d["ingredient_v"]
    assert V == pm * w, "v != part_modulus * ingredient_v"
    SCin, OFin = expand_inner(d["ingredient_base_star_class"], w)

    # --- intra-part classes: the p-th part is {x : x = p (mod pm)}, x = pm*y + p
    def lift(y, p):
        return (pm * (y % w) + p) % V

    star_classes = []
    for cls in SCin:
        big = []
        for p in range(pm):
            for c, lv in cls:
                big.append((lift(c, p), [lift(x, p) for x in lv]))
        star_classes.append(big)
    onefactors = []
    for F in OFin:
        big = []
        for p in range(pm):
            for a, b in F:
                big.append((lift(a, p), lift(b, p)))
        onefactors.append(big)

    # --- cross-part classes: orbits of base solutions under <step> <= Z_V, then cosets
    step = d["cross_orbit_step"]
    for sol in d["cross_base_solutions"]:
        for t in range(step):
            big = []
            for h in range(0, V, step):
                for st in sol:
                    c = (st["center"] + h + t) % V
                    lv = [(x + h + t) % V for x in st["leaves"]]
                    big.append((c, lv))
            star_classes.append(big)
    return V, n, d["r"], d["s"], star_classes, onefactors


def check(path):
    d = json.load(open(path))
    V, n, r, s, SC, OF = expand(d)
    m = V // (n + 1)
    assert V == m * (n + 1), "v != m(n+1)"
    assert n % 2 == 1 and n >= 5, "n must be odd >= 5"
    assert d["m"] == m and d["v"] == V
    x = s // (n + 1)
    assert s == (n + 1) * x, "s not a multiple of n+1"
    assert r == V - 1 - 2 * n * x, "r != v-1-2nx"
    assert 0 <= x <= (V - 1) // (2 * n), "x out of range"
    assert V % 2 == 0 and V % (n + 1) == 0, "divisibility"
    assert len(SC) == s, "wrong number of star classes: %d vs %d" % (len(SC), s)
    assert len(OF) == r, "wrong number of one-factors: %d vs %d" % (len(OF), r)

    edges = {}

    def put(e, tag):
        key = (e[0], e[1]) if e[0] < e[1] else (e[1], e[0])
        assert key[0] != key[1], "loop edge"
        assert 0 <= key[0] < V and 0 <= key[1] < V, "vertex out of range"
        assert key not in edges, "EDGE REUSED %s by %s and %s" % (key, edges[key], tag)
        edges[key] = tag

    for i, cls in enumerate(SC):
        assert len(cls) == m, "star class %d has %d stars (want %d)" % (i, len(cls), m)
        cover = []
        for c, lv in cls:
            assert len(lv) == n and len(set(lv)) == n and c not in lv, "degenerate star"
            cover.append(c)
            cover.extend(lv)
            for y in lv:
                put((c, y), "S%d" % i)
        assert sorted(cover) == list(range(V)), "star class %d not a spanning factor" % i

    for j, F in enumerate(OF):
        assert len(F) == V // 2, "one-factor %d has %d edges" % (j, len(F))
        cover = []
        for a, b in F:
            cover.append(a)
            cover.append(b)
            put((a, b), "F%d" % j)
        assert sorted(cover) == list(range(V)), "one-factor %d not perfect" % j

    assert len(edges) == V * (V - 1) // 2, "edge count %d != C(v,2)" % len(edges)
    for a, b in itertools.combinations(range(V), 2):
        assert (a, b) in edges, "edge (%d,%d) uncovered" % (a, b)
    return V, n, r, s


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ddir = os.path.join(here, "designs")
    files = sorted(f for f in os.listdir(ddir) if f.endswith(".json"))
    assert files, "no designs found"
    rows = [check(os.path.join(ddir, f)) for f in files]
    for V, n, r, s in sorted(rows):
        print("  (K_2,K_{1,%d})-URD(%d;%d,%d)  VERIFIED" % (n, V, r, s))
    assert len(rows) == 1, "expected 1 witness, got %d" % len(rows)

    # ---- fail-closed mutation tests (each MUST raise) ----
    import copy
    d0 = json.load(open(os.path.join(ddir, files[0])))

    def must_fail(mut, label):
        d = copy.deepcopy(d0)
        mut(d)
        tmp = os.path.join(here, "_mut.json")
        json.dump(d, open(tmp, "w"))
        ok = False
        try:
            check(tmp)
        except Exception:
            ok = True
        os.remove(tmp)
        if not ok:
            print("  MUTATION NOT DETECTED: " + label)
            sys.exit(1)

    must_fail(lambda d: d["cross_base_solutions"][0][0]["leaves"].__setitem__(0, 3),
              "cross leaf moved to an intra-part difference")
    must_fail(lambda d: d["cross_base_solutions"][0][1]["leaves"].__setitem__(
        0, d["cross_base_solutions"][0][0]["leaves"][0]), "duplicate cross leaf")
    must_fail(lambda d: d["cross_base_solutions"][0][0]["leaves"].pop(),
              "cross star with n-1 leaves")
    must_fail(lambda d: d["ingredient_base_star_class"][0]["leaves"].__setitem__(0, 30),
              "intra leaf at difference v/2")
    must_fail(lambda d: d.__setitem__("cross_orbit_step", 6), "wrong orbit step")
    must_fail(lambda d: d.__setitem__("r", 10), "wrong declared r")
    must_fail(lambda d: d.__setitem__("s", 101), "wrong declared s")
    print("  7 structural + parameter mutation tests all failed closed")
    print("[VERIFY PASS]")


main()
