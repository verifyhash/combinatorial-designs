#!/usr/bin/env python3
"""Lower matching number a(n) of the n x n torus grid graph: exact values.

Upper bound: the edge list graphs/n{n}_m{m}.txt is checked exhaustively.
Lower bound: graphs/n{n}_lower.xz.hex (hex text of an xz stream) is a clausal refutation; this script builds
the formula itself from the definition and checks every step.
Standard library only.  Usage: python3 -I verify_torus_matching.py
"""
import lzma, os, sys
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphs")
CLAIMS = {17: 98, 19: 122, 20: 135, 22: 163}


def check_witness(n, m, text):
    """text: lines 'h i j' = (i,j)-(i,j+1), 'v i j' = (i,j)-(i+1,j), mod n."""
    used, edges = set(), 0
    for line in text.split("\n"):
        if not line:
            continue
        t, i, j = line.split()
        i, j = int(i), int(j)
        if t not in "hv" or not (0 <= i < n and 0 <= j < n):
            return False
        for p in ((i, j), (i, (j + 1) % n) if t == "h" else ((i + 1) % n, j)):
            if p in used:
                return False
            used.add(p)
        edges += 1
    if edges != m:
        return False
    return all((i, j) in used or ((i, (j + 1) % n) in used and ((i + 1) % n, j) in used
                                  and (i, (j - 1) % n) in used and ((i - 1) % n, j) in used)
               for i in range(n) for j in range(n))


def formula(n, m):
    """Clauses satisfied by a suitable translate of any maximal matching of size <= m.

    Excess: a matching edge has 6 outer neighbours; its two long sides are
    adjacent pairs, each with at least one matched cell.  Its excess is (number
    of matched outer neighbours) - 2 = matched ends + sides with both cells
    matched.  Double counting gives total excess = 12m - 4n^2 =: K.
    Excess is booked on the row and column of the edge's first cell.  By the
    cycle lemma the rows (and, independently, the columns) can be rotated so
    that the first g rows carry at most floor(gK/n), for every g.
    Returns (structural clauses, all clauses, variable maps).
    """
    K = 12 * m - 4 * n * n
    R = range(n)
    nv = 0
    cl = []

    def new():
        nonlocal nv
        nv += 1
        return nv
    h = [[new() for _ in R] for _ in R]
    v = [[new() for _ in R] for _ in R]
    c = [[new() for _ in R] for _ in R]

    def C(i, j):
        return c[i % n][j % n]
    e = [[[new() for _ in range(4)] for _ in R] for _ in R]
    for i in R:
        for j in R:
            L = [h[i][j], h[i][j - 1], v[i][j], v[i - 1][j]]
            cl.append([-c[i][j]] + L)
            for a in range(4):
                cl.append([-L[a], c[i][j]])
                for b in range(a):
                    cl.append([-L[a], -L[b]])
            cl.append([C(i, j), C(i, j + 1)])
            cl.append([C(i, j), C(i + 1, j)])
            E, H, V = e[i][j], h[i][j], v[i][j]
            cl += [[-H, -C(i, j - 1), E[0]], [-H, -C(i, j + 2), E[1]],
                   [-H, -C(i - 1, j), -C(i - 1, j + 1), E[2]],
                   [-H, -C(i + 1, j), -C(i + 1, j + 1), E[3]]]
            cl += [[-V, -C(i - 1, j), E[0]], [-V, -C(i + 2, j), E[1]],
                   [-V, -C(i, j - 1), -C(i + 1, j - 1), E[2]],
                   [-V, -C(i, j + 1), -C(i + 1, j + 1), E[3]]]
    ns = len(cl)

    def counter(groups):          # prev[k] true if the running sum is > k
        prev = []
        for g, xs in enumerate(groups):
            cap = (g + 1) * K // n
            for x in xs:
                cur = [new() for _ in range(min(len(prev) + 1, K + 1))]
                for k in range(len(prev)):
                    cl.append([-prev[k], cur[k]])
                cl.append([-x, cur[0]])
                for k in range(len(prev)):
                    if k + 1 < len(cur):
                        cl.append([-x, -prev[k], cur[k + 1]])
                if len(cur) > K:
                    cl.append([-cur[K]])
                    cur = cur[:K]
                prev = cur
            for k in range(cap, len(prev)):
                cl.append([-prev[k]])
            prev = prev[:cap]
    counter([[x for j in R for x in e[i][j]] for i in R])
    counter([[x for i in R for x in e[i][j]] for j in R])
    return cl[:ns], cl, (h, v, c, e)


def encoding_control(n, m, text):
    """The real matching must satisfy every structural clause, with excess 12m-4n^2."""
    cl, _, (h, v, c, e) = formula(n, m)
    T = set()
    for line in text.split("\n"):
        if line:
            t, i, j = line.split()
            i, j = int(i), int(j)
            T.add((h if t == "h" else v)[i][j])
            T.add(c[i][j])
            T.add(c[i][(j + 1) % n] if t == "h" else c[(i + 1) % n][j])
    E = {x for r in e for q in r for x in q}
    for q in cl:                  # excess variables are exactly the forced ones
        if q[-1] in E and all(-x in T for x in q[:-1]):
            T.add(q[-1])
    ok = all(any((x in T) if x > 0 else (-x not in T) for x in q) for q in cl)
    return ok and len(T & E) == 12 * m - 4 * n * n


def refuted(clauses, proof):
    """Each step: 'literals 0 hints'; hint > 0 = input clause, hint < 0 = offset to an
    earlier step.  Under the negated step, hints must become unit in turn and
    end in a conflict.  True only if the empty clause is reached."""
    db = [None] + clauses
    for line in proof:
        a = line.split()
        z = a.index("0")
        lits = [int(x) for x in a[:z]]
        true = {-x for x in lits}
        here = len(db)
        done = False
        for s in a[z + 1:]:
            r = int(s)
            if r < 0:
                r += here
            elif r > len(clauses):
                return False
            if not 0 < r < here:
                return False
            unit = None
            many = False
            for x in db[r]:
                if -x not in true:
                    if unit is not None and unit != x:
                        many = True
                        break
                    unit = x
            if many:
                return False
            if unit is None:
                done = True
                break
            true.add(unit)
        if not done:
            return False
        if not lits:
            return True
        db.append(lits)
    return False


def main():
    ok = True

    def report(name, good):
        nonlocal ok
        ok = ok and good
        print(("ok   " if good else "FAIL ") + name, flush=True)
    for n, m in CLAIMS.items():
        text = open(os.path.join(HERE, f"n{n}_m{m}.txt")).read()
        report(f"n={n}: maximal matching with {m} edges", check_witness(n, m, text))
        L = text.strip().split("\n")
        t, i, j = L[0].split()
        bad = [(m - 1, L[1:]), (m, L[1:]), (m + 1, L + [L[0]]), (m - 1, L)]
        bad += [(m, [f"{t} {i} {(int(j) + 1) % n}"] + L[1:]), (m - 1, L[:-1])]
        report(f"n={n}: {len(bad)} altered edge lists rejected",
               not any(check_witness(n, k, "\n".join(q)) for k, q in bad))
        report(f"n={n}: formula agrees with the real matching", encoding_control(n, m, text))
        proof = lzma.decompress(bytes.fromhex(
            open(os.path.join(HERE, f"n{n}_lower.xz.hex")).read())).decode().split("\n")
        _, cl, _ = formula(n, m - 1)
        report(f"n={n}: no maximal matching with {m - 1} edges or fewer ({len(proof)} steps)",
               refuted(cl, proof))
        cut = proof[:-1]
        flip = ["0 " + proof[0].split(" 0 ", 1)[1]] + proof[1:]
        report(f"n={n}: truncated and altered refutations rejected",
               not refuted(cl, cut[-1:]) and not refuted(cl, flip) and not refuted(cl, cut[:2000]))
        if n == 17:
            _, weak, _ = formula(n, m)
            report("n=17: refutation does not transfer to 98 edges", not refuted(weak, proof))
    print("[VERIFY PASS]" if ok else "[VERIFY FAIL]")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
