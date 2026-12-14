#!/usr/bin/env python3
"""Standalone zero-dependency verifier for Release #219:
AGL(1, F_q)-invariant strength-5 and strength-6 covering arrays over GF(13) and GF(9).

Verification scope:
  1. Finite-field axioms for GF(13) = Z/13Z and GF(9) = F_3[x]/(x^2 + 1).
  2. Exact regeneration of all S_base = 3 * (q^(t-1) - 1)/(q - 1) base starters from each
     3-row affine CPHF / near-CPHF certificate and exact match against the starter prefix.
  3. Exhaustive 100% certification of all C(k, t) column t-subsets across all 7 arrays
     (1,822,911 column t-subsets in total) using exact affine cofactor/hyperplane equations
     over F_q, cross-checked by direct t x t Gaussian elimination on every residual subset
     and on random non-residual subsets, plus full verification of all (q^(t-1) - 1)/(q - 1)
     non-constant AGL(1, F_q)-orbits on every residual t-subset.
  4. Direct explicit q^t tuple-expansion cross-checks on sample residual and non-residual
     t-subsets (verifying every one of the q^t tuples in F_q^t appears explicitly).
  5. Exact programmatic consistency with arrays/index.json.
  6. Four fail-closed mutation controls (removing a base starter of an exact CPHF or
     removing the last residual starter of a near-CPHF must expose an uncovered orbit).
"""
import itertools
import json
import math
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent


class FiniteField:
    def __init__(self, q: int):
        self.q = q
        if q == 13:
            self.add = [[(a + b) % 13 for b in range(13)] for a in range(13)]
            self.sub = [[(a - b) % 13 for b in range(13)] for a in range(13)]
            self.mul = [[(a * b) % 13 for b in range(13)] for a in range(13)]
        elif q == 9:
            # GF(9) = F_3[x] / (x^2 + 1), integer encoding a0 + 3*a1
            self.add = [[0] * 9 for _ in range(9)]
            self.sub = [[0] * 9 for _ in range(9)]
            self.mul = [[0] * 9 for _ in range(9)]
            for a in range(9):
                a0, a1 = a % 3, a // 3
                for b in range(9):
                    b0, b1 = b % 3, b // 3
                    self.add[a][b] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3)
                    self.sub[a][b] = ((a0 - b0) % 3) + 3 * ((a1 - b1) % 3)
                    self.mul[a][b] = ((a0 * b0 + 2 * a1 * b1) % 3) + 3 * ((a0 * b1 + a1 * b0) % 3)
        else:
            raise ValueError(f"Unsupported field order {q}")
        self.inv = [0] * q
        self.neg = [self.sub[0][a] for a in range(q)]
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
                    break
            assert self.inv[a] != 0, f"Missing inverse for {a} in GF({q})"
        for a in range(q):
            for b in range(q):
                assert self.add[a][b] == self.add[b][a]
                assert self.mul[a][b] == self.mul[b][a]
                assert self.add[self.sub[a][b]][b] == a
                for c in range(q):
                    assert self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]

    def det(self, mat) -> int:
        t = len(mat)
        m = [list(row) for row in mat]
        det = 1
        for col in range(t):
            piv = -1
            for r in range(col, t):
                if m[r][col] != 0:
                    piv = r
                    break
            if piv < 0:
                return 0
            if piv != col:
                m[col], m[piv] = m[piv], m[col]
                det = self.neg[det]
            pv = m[col][col]
            det = self.mul[det][pv]
            iv = self.inv[pv]
            for r in range(col + 1, t):
                if m[r][col] == 0:
                    continue
                fac = self.mul[m[r][col]][iv]
                for j in range(col + 1, t):
                    m[r][j] = self.sub[m[r][j]][self.mul[fac][m[col][j]]]
        return det

    def pg_points(self, dim: int):
        pts = []
        for first in range(dim):
            prefix = (0,) * first + (1,)
            rem = dim - first - 1
            for tail in itertools.product(range(self.q), repeat=rem):
                pts.append(prefix + tail)
        return pts

    def canon_orbit(self, tup) -> int:
        t = len(tup)
        q = self.q
        y0 = tup[0]
        sub = self.sub
        mul = self.mul
        inv = self.inv
        d = [sub[tup[i]][y0] for i in range(1, t)]
        offset = 0
        block = q ** (t - 2)
        for first in range(t - 1):
            df = d[first]
            if df != 0:
                iv = inv[df]
                idx = 0
                for j in range(first + 1, t - 1):
                    idx = idx * q + mul[d[j]][iv]
                return offset + idx
            offset += block
            block //= q
        return -1

    def hyperplane_normal_dim5(self, pts):
        """Given 5 affine points in GF(q)^5 (without leading 1), return (nv, rhs) such that
        x lies in their affine span iff sum_c nv[c]*x[c] == rhs, or None if dependent."""
        p0, p1, p2, p3, p4 = pts
        sub = self.sub
        mul = self.mul
        inv = self.inv
        neg = self.neg
        add = self.add
        m = [
            [sub[p1[0]][p0[0]], sub[p1[1]][p0[1]], sub[p1[2]][p0[2]], sub[p1[3]][p0[3]], sub[p1[4]][p0[4]]],
            [sub[p2[0]][p0[0]], sub[p2[1]][p0[1]], sub[p2[2]][p0[2]], sub[p2[3]][p0[3]], sub[p2[4]][p0[4]]],
            [sub[p3[0]][p0[0]], sub[p3[1]][p0[1]], sub[p3[2]][p0[2]], sub[p3[3]][p0[3]], sub[p3[4]][p0[4]]],
            [sub[p4[0]][p0[0]], sub[p4[1]][p0[1]], sub[p4[2]][p0[2]], sub[p4[3]][p0[3]], sub[p4[4]][p0[4]]],
        ]
        piv_cols = []
        cur_r = 0
        for col in range(5):
            if cur_r == 4:
                break
            piv = -1
            for r in range(cur_r, 4):
                if m[r][col] != 0:
                    piv = r
                    break
            if piv < 0:
                continue
            if piv != cur_r:
                m[cur_r], m[piv] = m[piv], m[cur_r]
            row_p = m[cur_r]
            iv = inv[row_p[col]]
            for c in range(col, 5):
                row_p[c] = mul[row_p[c]][iv]
            for r in range(4):
                if r == cur_r:
                    continue
                fac = m[r][col]
                if fac == 0:
                    continue
                mr = m[r]
                for c in range(col, 5):
                    mr[c] = sub[mr[c]][mul[fac][row_p[c]]]
            piv_cols.append(col)
            cur_r += 1
        if cur_r < 4:
            return None
        fcol = 10 - (piv_cols[0] + piv_cols[1] + piv_cols[2] + piv_cols[3])
        nv = [0, 0, 0, 0, 0]
        nv[fcol] = 1
        nv[piv_cols[0]] = neg[m[0][fcol]]
        nv[piv_cols[1]] = neg[m[1][fcol]]
        nv[piv_cols[2]] = neg[m[2][fcol]]
        nv[piv_cols[3]] = neg[m[3][fcol]]
        rhs = add[add[add[mul[nv[0]][p0[0]]][mul[nv[1]][p0[1]]]][add[mul[nv[2]][p0[2]]][mul[nv[3]][p0[3]]]]][mul[nv[4]][p0[4]]]
        return (nv[0], nv[1], nv[2], nv[3], nv[4], rhs)


def load_cphf(path: pathlib.Path, t: int):
    rows = []
    for ln in path.read_text().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        row = []
        for tok in ln.split():
            pt = tuple(int(x) for x in tok.split(","))
            assert len(pt) == t and pt[0] == 1
            row.append(pt)
        rows.append(row)
    return rows


def load_starters(path: pathlib.Path):
    rows = []
    for ln in path.read_text().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        rows.append([int(x) for x in ln.split()])
    return rows


def regenerate_base_starters(F: FiniteField, cphf_rows, t: int):
    dim = t - 1
    pg = F.pg_points(dim)
    k = len(cphf_rows[0])
    add, mul = F.add, F.mul
    base = []
    for row in cphf_rows:
        coords = [pt[1:] for pt in row]
        for d in pg:
            s = [0] * k
            for j in range(k):
                cj = coords[j]
                acc = 0
                for idx in range(dim):
                    acc = add[acc][mul[d[idx]][cj[idx]]]
                s[j] = acc
            base.append(s)
    return base


def find_all_residual_subsets_dim4_prime(q: int, cphf_rows):
    """Exact cofactor-determinant certification of 100% of C(k, 5) subsets over prime GF(q).
    For 4 points p0..p3 in F_q^4, let v_i = p_i - p0. The 4 signed 3x3 minors (n0, n1, n2, n3)
    satisfy det([1 p0; ...; 1 p3; 1 x]) == (n0*x0 + n1*x1 + n2*x2 + n3*x3 - rhs) mod q
    for every x in F_q^4 (including when p0..p3 are dependent, where n0=n1=n2=n3=rhs=0)."""
    k = len(cphf_rows[0])
    r0 = [pt[1:] for pt in cphf_rows[0]]
    r1 = [pt[1:] for pt in cphf_rows[1]]
    r2 = [pt[1:] for pt in cphf_rows[2]]
    residuals = []
    checked = 0

    for a in range(k - 4):
        p0_0 = r0[a]; p0_1 = r1[a]; p0_2 = r2[a]
        for b in range(a + 1, k - 3):
            p1_0 = r0[b]; p1_1 = r1[b]; p1_2 = r2[b]
            u00 = p1_0[0] - p0_0[0]; u01 = p1_0[1] - p0_0[1]; u02 = p1_0[2] - p0_0[2]; u03 = p1_0[3] - p0_0[3]
            u10 = p1_1[0] - p0_1[0]; u11 = p1_1[1] - p0_1[1]; u12 = p1_1[2] - p0_1[2]; u13 = p1_1[3] - p0_1[3]
            u20 = p1_2[0] - p0_2[0]; u21 = p1_2[1] - p0_2[1]; u22 = p1_2[2] - p0_2[2]; u23 = p1_2[3] - p0_2[3]
            for c in range(b + 1, k - 2):
                p2_0 = r0[c]; p2_1 = r1[c]; p2_2 = r2[c]
                v00 = p2_0[0] - p0_0[0]; v01 = p2_0[1] - p0_0[1]; v02 = p2_0[2] - p0_0[2]; v03 = p2_0[3] - p0_0[3]
                v10 = p2_1[0] - p0_1[0]; v11 = p2_1[1] - p0_1[1]; v12 = p2_1[2] - p0_1[2]; v13 = p2_1[3] - p0_1[3]
                v20 = p2_2[0] - p0_2[0]; v21 = p2_2[1] - p0_2[1]; v22 = p2_2[2] - p0_2[2]; v23 = p2_2[3] - p0_2[3]

                # 2x2 Plucker minors of (u, v) for each of the 3 rows
                m0_01 = (u00 * v01 - u01 * v00) % q; m0_02 = (u00 * v02 - u02 * v00) % q; m0_03 = (u00 * v03 - u03 * v00) % q
                m0_12 = (u01 * v02 - u02 * v01) % q; m0_13 = (u01 * v03 - u03 * v01) % q; m0_23 = (u02 * v03 - u03 * v02) % q

                m1_01 = (u10 * v11 - u11 * v10) % q; m1_02 = (u10 * v12 - u12 * v10) % q; m1_03 = (u10 * v13 - u13 * v10) % q
                m1_12 = (u11 * v12 - u12 * v11) % q; m1_13 = (u11 * v13 - u13 * v11) % q; m1_23 = (u12 * v13 - u13 * v12) % q

                m2_01 = (u20 * v21 - u21 * v20) % q; m2_02 = (u20 * v22 - u22 * v20) % q; m2_03 = (u20 * v23 - u23 * v20) % q
                m2_12 = (u21 * v22 - u22 * v21) % q; m2_13 = (u21 * v23 - u23 * v21) % q; m2_23 = (u22 * v23 - u23 * v22) % q

                for d in range(c + 1, k - 1):
                    p3_0 = r0[d]; p3_1 = r1[d]; p3_2 = r2[d]
                    w00 = p3_0[0] - p0_0[0]; w01 = p3_0[1] - p0_0[1]; w02 = p3_0[2] - p0_0[2]; w03 = p3_0[3] - p0_0[3]
                    n00 = (w01 * m0_23 - w02 * m0_13 + w03 * m0_12) % q
                    n01 = (-w00 * m0_23 + w02 * m0_03 - w03 * m0_02) % q
                    n02 = (w00 * m0_13 - w01 * m0_03 + w03 * m0_01) % q
                    n03 = (-w00 * m0_12 + w01 * m0_02 - w02 * m0_01) % q
                    rhs0 = (n00 * p0_0[0] + n01 * p0_0[1] + n02 * p0_0[2] + n03 * p0_0[3]) % q

                    w10 = p3_1[0] - p0_1[0]; w11 = p3_1[1] - p0_1[1]; w12 = p3_1[2] - p0_1[2]; w13 = p3_1[3] - p0_1[3]
                    n10 = (w11 * m1_23 - w12 * m1_13 + w13 * m1_12) % q
                    n11 = (-w10 * m1_23 + w12 * m1_03 - w13 * m1_02) % q
                    n12 = (w10 * m1_13 - w11 * m1_03 + w13 * m1_01) % q
                    n13 = (-w10 * m1_12 + w11 * m1_02 - w12 * m1_01) % q
                    rhs1 = (n10 * p0_1[0] + n11 * p0_1[1] + n12 * p0_1[2] + n13 * p0_1[3]) % q

                    w20 = p3_2[0] - p0_2[0]; w21 = p3_2[1] - p0_2[1]; w22 = p3_2[2] - p0_2[2]; w23 = p3_2[3] - p0_2[3]
                    n20 = (w21 * m2_23 - w22 * m2_13 + w23 * m2_12) % q
                    n21 = (-w20 * m2_23 + w22 * m2_03 - w23 * m2_02) % q
                    n22 = (w20 * m2_13 - w21 * m2_03 + w23 * m2_01) % q
                    n23 = (-w20 * m2_12 + w21 * m2_02 - w22 * m2_01) % q
                    rhs2 = (n20 * p0_2[0] + n21 * p0_2[1] + n22 * p0_2[2] + n23 * p0_2[3]) % q

                    for e in range(d + 1, k):
                        checked += 1
                        x0 = r0[e]
                        if (n00 * x0[0] + n01 * x0[1] + n02 * x0[2] + n03 * x0[3]) % q != rhs0:
                            continue
                        x1 = r1[e]
                        if (n10 * x1[0] + n11 * x1[1] + n12 * x1[2] + n13 * x1[3]) % q != rhs1:
                            continue
                        x2 = r2[e]
                        if (n20 * x2[0] + n21 * x2[1] + n22 * x2[2] + n23 * x2[3]) % q != rhs2:
                            continue
                        residuals.append((a, b, c, d, e))

    assert checked == math.comb(k, 5), f"Subset count mismatch: {checked} != C({k},5)"
    return checked, residuals


def find_all_residual_subsets_dim5(F: FiniteField, cphf_rows):
    """Exact affine-hyperplane certification of 100% of C(k, 6) subsets over GF(q)."""
    k = len(cphf_rows[0])
    r0 = [pt[1:] for pt in cphf_rows[0]]
    r1 = [pt[1:] for pt in cphf_rows[1]]
    r2 = [pt[1:] for pt in cphf_rows[2]]
    add, mul = F.add, F.mul
    hp_fn = F.hyperplane_normal_dim5
    residuals = []
    checked = 0

    for prefix in itertools.combinations(range(k - 1), 5):
        h0 = hp_fn((r0[prefix[0]], r0[prefix[1]], r0[prefix[2]], r0[prefix[3]], r0[prefix[4]]))
        h1 = hp_fn((r1[prefix[0]], r1[prefix[1]], r1[prefix[2]], r1[prefix[3]], r1[prefix[4]]))
        h2 = hp_fn((r2[prefix[0]], r2[prefix[1]], r2[prefix[2]], r2[prefix[3]], r2[prefix[4]]))
        for c_last in range(prefix[4] + 1, k):
            checked += 1
            if h0 is not None:
                p = r0[c_last]
                if add[add[add[mul[h0[0]][p[0]]][mul[h0[1]][p[1]]]][add[mul[h0[2]][p[2]]][mul[h0[3]][p[3]]]]][mul[h0[4]][p[4]]] != h0[5]:
                    continue
            if h1 is not None:
                p = r1[c_last]
                if add[add[add[mul[h1[0]][p[0]]][mul[h1[1]][p[1]]]][add[mul[h1[2]][p[2]]][mul[h1[3]][p[3]]]]][mul[h1[4]][p[4]]] != h1[5]:
                    continue
            if h2 is not None:
                p = r2[c_last]
                if add[add[add[mul[h2[0]][p[0]]][mul[h2[1]][p[1]]]][add[mul[h2[2]][p[2]]][mul[h2[3]][p[3]]]]][mul[h2[4]][p[4]]] != h2[5]:
                    continue
            residuals.append(prefix + (c_last,))

    assert checked == math.comb(k, 6), f"Subset count mismatch: {checked} != C({k},6)"
    return checked, residuals


def check_orbits_on_subset(F: FiniteField, starters, sub, num_orbs: int) -> int:
    seen = bytearray(num_orbs)
    cnt = 0
    for s in starters:
        orb = F.canon_orbit([s[c] for c in sub])
        if orb >= 0 and not seen[orb]:
            seen[orb] = 1
            cnt += 1
            if cnt == num_orbs:
                return cnt
    return cnt


def check_explicit_qt_expansion(F: FiniteField, starters, sub):
    q = F.q
    t = len(sub)
    total = q ** t
    seen = bytearray(total)
    for c in range(q):
        code = 0
        for _ in range(t):
            code = code * q + c
        seen[code] = 1
    add, mul = F.add, F.mul
    for s in starters:
        vals = [s[col] for col in sub]
        for a in range(1, q):
            av = [mul[a][v] for v in vals]
            for b in range(q):
                code = 0
                for v in av:
                    code = code * q + add[v][b]
                seen[code] = 1
    return sum(seen), total


def main():
    index_path = ROOT / "arrays" / "index.json"
    idx = json.loads(index_path.read_text())
    fields = {q: FiniteField(q) for q in (9, 13)}
    print("[PASS] Finite field axioms verified for GF(9)=F_3[x]/(x^2+1) and GF(13)=Z/13Z")

    rng = random.Random(20261214)
    total_subsets = 0
    total_tuples = 0
    cached = {}

    for entry in idx["arrays"]:
        t, k, q, N = entry["t"], entry["k"], entry["v"], entry["N"]
        F = fields[q]
        num_orbs = (q ** (t - 1) - 1) // (q - 1)
        cphf_rows = load_cphf(ROOT / entry["cphf_file"], t)
        starters = load_starters(ROOT / entry["starter_file"])
        assert len(cphf_rows) == entry["n_cphf"] == 3
        assert len(cphf_rows[0]) == k
        assert len(starters) == entry["S_tot"] == entry["S_base"] + entry["S_res"]
        assert N == entry["S_tot"] * q * (q - 1) + q

        # Exact base-starter regeneration match
        regen = regenerate_base_starters(F, cphf_rows, t)
        assert len(regen) == entry["S_base"]
        assert starters[: len(regen)] == regen, f"Base starter prefix mismatch on {entry['name']}"

        # Exhaustive 100% C(k, t) subset certification
        if t == 5 and q == 13:
            checked, residuals = find_all_residual_subsets_dim4_prime(13, cphf_rows)
        elif t == 6:
            checked, residuals = find_all_residual_subsets_dim5(F, cphf_rows)
        else:
            raise ValueError(f"Unsupported (t, q)=({t}, {q})")

        assert checked == entry["subsets_certified"]
        assert len(residuals) == entry["residual_subsets"], (
            f"Residual count mismatch on {entry['name']}: {len(residuals)} != {entry['residual_subsets']}"
        )

        # Direct t x t determinant cross-check on all residuals and 64 random non-residuals
        res_set = set(residuals)
        for sub in residuals:
            for r in range(3):
                assert F.det([cphf_rows[r][c] for c in sub]) == 0
        for _ in range(64):
            sub = tuple(sorted(rng.sample(range(k), t)))
            any_nz = any(F.det([cphf_rows[r][c] for c in sub]) != 0 for r in range(3))
            assert any_nz == (sub not in res_set)

        # Certify 100% of AGL(1, F_q)-orbits on every residual subset
        for sub in residuals:
            got = check_orbits_on_subset(F, starters, sub, num_orbs)
            assert got == num_orbs, f"Uncovered orbit on {entry['name']} sub={sub}: {got}/{num_orbs}"

        # Direct explicit q^t tuple-expansion cross-check on 1 residual (if any) + 1 non-residual
        sample_subs = []
        if residuals:
            sample_subs.append(residuals[0])
        sample_subs.append(tuple(range(t)))
        for sub in sample_subs:
            cov, tot = check_explicit_qt_expansion(F, starters, sub)
            assert cov == tot, f"Explicit q^t expansion failed on {entry['name']} sub={sub}: {cov}/{tot}"

        total_subsets += checked
        total_tuples += checked * (q ** t)
        cached[entry["name"]] = (F, entry, cphf_rows, starters, residuals, num_orbs)
        print(
            f"[PASS] {entry['name']:26s} | C({k},{t})={checked:>7,d} subsets (100%) | "
            f"res={len(residuals):2d} | S={entry['S_base']}+{entry['S_res']}={entry['S_tot']} | "
            f"vs live {entry['live_best_N']:,d} ({entry['delta_live']:+,d}, {entry['pct_live']:+.2f}%)"
        )

    assert total_subsets == idx["total_subsets_certified"]
    assert total_tuples == idx["total_tuples_certified"]

    # Four fail-closed mutation controls
    # 1. Remove last base starter of exact CPHF array CA(1113853; 5, 34, 13)
    F1, e1, _, st1, _, orbs1 = cached["CA(1113853; 5, 34, 13)"]
    st1_mut = st1[:-1]
    uncov1 = False
    for sub in itertools.combinations(range(e1["k"]), e1["t"]):
        if check_orbits_on_subset(F1, st1_mut, sub, orbs1) < orbs1:
            uncov1 = True
            break
    assert uncov1, "Mutation 1 failed to expose uncovered orbit!"

    # 2. Remove last residual starter of CA(1406821; 5, 36, 13)
    F2, _, _, st2, res2, orbs2 = cached["CA(1406821; 5, 36, 13)"]
    assert any(check_orbits_on_subset(F2, st2[:-1], sub, orbs2) < orbs2 for sub in res2), (
        "Mutation 2 failed to expose uncovered orbit!"
    )

    # 3. Remove last base starter of exact CPHF array CA(1594305; 6, 21, 9)
    F3, e3, _, st3, _, orbs3 = cached["CA(1594305; 6, 21, 9)"]
    st3_mut = st3[:-1]
    uncov3 = False
    for sub in itertools.combinations(range(e3["k"]), e3["t"]):
        if check_orbits_on_subset(F3, st3_mut, sub, orbs3) < orbs3:
            uncov3 = True
            break
    assert uncov3, "Mutation 3 failed to expose uncovered orbit!"

    # 4. Remove last residual starter of CA(1969857; 6, 22, 9)
    F4, _, _, st4, res4, orbs4 = cached["CA(1969857; 6, 22, 9)"]
    assert any(check_orbits_on_subset(F4, st4[:-1], sub, orbs4) < orbs4 for sub in res4), (
        "Mutation 4 failed to expose uncovered orbit!"
    )

    print("[PASS] All 4 fail-closed mutation controls rejected as expected.")
    print(
        f"\nALL 7 COVERING ARRAYS VERIFIED: {total_subsets:,d} column t-subsets "
        f"({total_tuples:,d} required t-tuples), aggregate delta {idx['aggregate_delta_live']:+,d} rows."
    )


if __name__ == "__main__":
    main()
