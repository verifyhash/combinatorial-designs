"""Verifier for: 0 <= a(n) - (2n(n-1)/3 - 1) <= floor((2n+4)/5), n = 1 (mod 3).

Standard library only. Checks the path files (lower bounds), and tests every step of the written
proof of the upper bound exhaustively for small sizes and on many induced paths.
"""
import glob, itertools, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIZES = [19, 22, 25, 28, 31, 34, 37, 40]


def fail(m):
    sys.exit("[VERIFY FAIL] " + m)


def low(n):
    return 2 * n * (n - 1) // 3 - 1


def upper(n):
    return low(n) + (2 * n + 4) // 5


def check_path(n, k, P):
    """P is an induced path with k cells: adjacent exactly when consecutive."""
    if len(P) != k or len(set(P)) != k:
        return False
    if any(len(p) != 2 or not all(0 <= x < n for x in p) for p in P):
        return False
    for i in range(k):
        for j in range(i + 1, k):
            dr = (P[i][0] - P[j][0]) % n
            dc = (P[i][1] - P[j][1]) % n
            adj = (dr == 0 and dc in (1, n - 1)) or (dc == 0 and dr in (1, n - 1))
            if adj != (j == i + 1):
                return False
    return True


def runs(row):
    """number of maximal cyclic runs of occupied cells in a row that is not full"""
    return sum(1 for c in range(len(row)) if row[c] and not row[c - 1])


def side(n, occ, ends):
    """check all row statements; return (H, V, A)"""
    m = (n - 1) // 3
    G = [[(r, c) in occ for c in range(n)] for r in range(n)]
    e = [n - sum(x) for x in G]
    if 0 in e:
        fail("full row")
    h = [sum(1 for c in range(n) if not x[c] and not x[c - 1]) for x in G]
    rho = [runs(x) for x in G]
    v = [sum(1 for c in range(n) if not G[r][c] and not G[(r + 1) % n][c]) for r in range(n)]
    t = [sum(1 for p in ends if p[0] == r) for r in range(n)]
    for r in range(n):
        s = (r + 1) % n
        if rho[r] != e[r] - h[r]:
            fail("run count")
        if v[r - 1] + v[r] + t[r] != 2 * e[r] + e[r - 1] + e[s] + 2 * rho[r] - 2 * n:
            fail("row identity")
        if abs(rho[s] - rho[r]) > v[r]:
            fail("run lemma")
    A = sum(rho) - n * m
    if sum(v) < 2 * A - 1:
        fail("V >= 2A-1")
    return sum(h), sum(v), A


def check_steps(n, P):
    occ, ends, k = set(P), (P[0], P[-1]), len(P)
    H, V, A = side(n, occ, ends)
    H2, V2, B = side(n, {(c, r) for r, c in occ}, [(c, r) for r, c in ends])
    m = (n - 1) // 3
    if (H2, V2) != (V, H):
        fail("transpose")
    if k + 1 != 2 * n * m + A + B:
        fail("run total")
    if H + V != 2 * n * n - 3 * k - 1 or H + V != 2 * n + 2 - 3 * (A + B):
        fail("slack")
    if k > upper(n):
        fail("upper bound")


def extend(n, P, occ):
    r, c = P[-1]
    out = []
    for q in ((r + 1) % n, c), ((r - 1) % n, c), (r, (c + 1) % n), (r, (c - 1) % n):
        if q in occ:
            continue
        x, y = q
        near = {((x + 1) % n, y), ((x - 1) % n, y), (x, (y + 1) % n), (x, (y - 1) % n)}
        if len(near & occ) == 1:
            out.append(q)
    return out


def exhaust(n):
    """all induced paths with at least 2 cells that start at (0,0); returns (maximum, number)"""
    best = cnt = 0
    P, occ = [(0, 0)], {(0, 0)}
    stack = [extend(n, P, occ)]
    while stack:
        if stack[-1]:
            q = stack[-1].pop()
            P.append(q)
            occ.add(q)
            cnt += 1
            best = max(best, len(P))
            check_steps(n, P)
            stack.append(extend(n, P, occ))
        else:
            stack.pop()
            occ.discard(P.pop())
    return best, cnt


def run_lemma_all(n):
    """all pairs of rows, not full, in which inner cells of runs face empty cells"""
    rows = [x for x in itertools.product((0, 1), repeat=n) if 0 in x]
    inner = [[c for c in range(n) if x[c - 1] and x[c] and x[(c + 1) % n]] for x in rows]
    rho = [runs(x) for x in rows]
    cnt = 0
    for i, x in enumerate(rows):
        for j, y in enumerate(rows):
            if any(y[c] for c in inner[i]) or any(x[c] for c in inner[j]):
                continue
            cnt += 1
            v = sum(1 for c in range(n) if not x[c] and not y[c])
            if abs(rho[i] - rho[j]) > v:
                fail("run lemma, all pairs")
    return cnt


def arithmetic():
    """the final inequality: T integer and 2n+2-3T >= 2T-2 gives T <= floor((2n+4)/5)"""
    for n in range(4, 3001, 3):
        T = max(T for T in range(0, n + 2) if 2 * n + 2 - 3 * T >= 2 * T - 2)
        if 2 * n * ((n - 1) // 3) + T - 1 != upper(n):
            fail("arithmetic")
        if upper(n) != (10 * n * n - 4 * n - 3) // 15:
            fail("closed form")
        if upper(n) > (2 * n * n - 1) // 3 or (n >= 10 and upper(n) >= (2 * n * n - 1) // 3):
            fail("not below the general bound")


def load(n):
    with open(os.path.join(HERE, "sets", "n%d.txt" % n)) as f:
        return [tuple(map(int, s.split())) for s in f if s.strip()]


def main():
    names = sorted(os.path.basename(x) for x in glob.glob(os.path.join(HERE, "sets", "*")))
    if names != sorted("n%d.txt" % n for n in SIZES):
        fail("unexpected file list")
    arithmetic()
    known = {4: 8, 7: 28}
    if any(known[n] > upper(n) for n in known):
        fail("contradicts a known value")
    for n in range(3, 9):
        print("run lemma, n=%d: %d row pairs" % (n, run_lemma_all(n)))
    best, cnt = exhaust(4)
    if best != 8:
        fail("a(4)")
    print("n=4: all %d induced paths from a fixed start satisfy every step; maximum 8" % cnt)
    rng = random.Random(1)
    for n in (7, 10, 13, 16, 19):
        for _ in range(400):
            P = [(0, 0)]
            occ = {(0, 0)}
            while True:
                q = extend(n, P, occ)
                if not q:
                    break
                P.append(rng.choice(q))
                occ.add(P[-1])
            check_steps(n, P)
    print("2000 further induced paths, n = 7..19: every step holds")
    for n in SIZES:
        P, k = load(n), low(n)
        if not check_path(n, k, P):
            fail("path n=%d" % n)
        check_steps(n, P)
        bad = [P[:-1], P[:-1] + [P[0]], P[:5] + [P[6], P[5]] + P[7:], P[:-1] + [(n, 0)]]
        used = set(P)
        r, c = P[0]
        chord = [q for q in (((r + 1) % n, c), ((r - 1) % n, c), (r, (c + 1) % n), (r, (c - 1) % n))
                 if q not in used][0]
        bad.append(P[:-1] + [chord])
        bad.append(P + [chord])
        for b in bad:
            if check_path(n, k, b):
                fail("damaged path accepted, n=%d" % n)
        if check_path(n, k + 1, P):
            fail("wrong count accepted")
        print("n=%d: %d <= a(n) <= %d (general upper bound %d)" % (n, k, upper(n), (2 * n * n - 1) // 3))
    print("[VERIFY PASS]")


if __name__ == "__main__":
    main()
