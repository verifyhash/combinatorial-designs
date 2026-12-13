#!/usr/bin/env python3
"""Independent zero-dependency verifier for Release 187 covering arrays over GF(11) and GF(13).

Verifies:
1. Every CPHF / near-CPHF witness lies strictly on the canonical affine elliptic quadric
   Q^-(3, q) minus {inf} in AG(3, q) (z = x^2 + y^2 mod 11; z = x^2 + 2*y^2 mod 13) with k distinct
   points per row.
2. Exact algebraic expansion of the 3 ovoid rows over PG(2, q) reproduces the base starter rows
   of each AGL(1, GF(q))-invariant covering array verbatim.
3. Exhaustive 3x3 affine determinant check over ALL C(k, 4) 4-subsets of every witness
   (confirming 0 residual coplanar 4-subsets for CPHF(3; 64, 11, 4) and CPHF(3; 87, 13, 4),
   and exact residual coplanar subset counts for the three hybrid ovoid + residual arrays).
4. Exhaustive AGL(1, GF(q)) orbit coverage (all q^2 + q + 1 non-constant orbits, hence all q^4
   4-tuples together with the q constant rows) on every residual 4-subset, PLUS direct unreduced
   full-starter orbit cross-checks on 500 deterministic 4-subsets of every array, PLUS full
   q^4 explicit tuple expansion check on the leading 4-subset of every array.
5. Four fail-closed mutation controls confirming that corrupting any witness triggers failure.
"""
import json
import pathlib
import sys
from itertools import combinations


class PrimeGF:
    def __init__(self, q: int):
        if q not in (11, 13):
            raise ValueError(f"Unsupported prime field q={q}")
        self.q = q
        self.inv = [0] + [pow(a, q - 2, q) for a in range(1, q)]
        self.d_coeff = 1 if q == 11 else 2

    def quad_z(self, x: int, y: int) -> int:
        return (x * x + self.d_coeff * y * y) % self.q

    def canon_orbit(self, y0: int, y1: int, y2: int, y3: int) -> int:
        q = self.q
        d1 = (y1 - y0) % q
        d2 = (y2 - y0) % q
        d3 = (y3 - y0) % q
        if d1:
            iv = self.inv[d1]
            return ((d2 * iv) % q) * q + ((d3 * iv) % q)
        if d2:
            iv = self.inv[d2]
            return q * q + ((d3 * iv) % q)
        if d3:
            return q * q + q
        return -1


def pg2_vectors(q: int):
    vecs = []
    for x2 in range(q):
        for x3 in range(q):
            vecs.append((1, x2, x3))
    for x3 in range(q):
        vecs.append((0, 1, x3))
    vecs.append((0, 0, 1))
    return vecs


def load_cphf(path: pathlib.Path, q: int):
    rows = []
    for ln in path.read_text().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        pts = []
        for tok in ln.split():
            c0, x, y, z = (int(v) for v in tok.split(","))
            if c0 != 1 or not (0 <= x < q and 0 <= y < q and 0 <= z < q):
                raise ValueError(f"Invalid affine point {tok} in {path}")
            pts.append((x, y, z))
        rows.append(pts)
    return rows


def load_starters(path: pathlib.Path, q: int):
    rows = []
    for ln in path.read_text().splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        vals = [int(v) for v in ln.split()]
        if any(not (0 <= v < q) for v in vals):
            raise ValueError(f"Symbol out of range in {path}")
        rows.append(vals)
    return rows


def find_coplanar_4subsets(cphf, k: int, q: int):
    """Exact exhaustive scan over all C(k, 4) 4-subsets using plane normals (b - a) x (c - a) mod q."""
    r0, r1, r2 = cphf[0], cphf[1], cphf[2]
    bad = []
    total = 0
    for a in range(k - 3):
        x0a, y0a, z0a = r0[a]
        x1a, y1a, z1a = r1[a]
        x2a, y2a, z2a = r2[a]
        for b in range(a + 1, k - 2):
            x0b, y0b, z0b = r0[b]
            x1b, y1b, z1b = r1[b]
            x2b, y2b, z2b = r2[b]
            u0x, u0y, u0z = x0b - x0a, y0b - y0a, z0b - z0a
            u1x, u1y, u1z = x1b - x1a, y1b - y1a, z1b - z1a
            u2x, u2y, u2z = x2b - x2a, y2b - y2a, z2b - z2a
            for c in range(b + 1, k - 1):
                x0c, y0c, z0c = r0[c]
                v0x, v0y, v0z = x0c - x0a, y0c - y0a, z0c - z0a
                n0x = (u0y * v0z - u0z * v0y) % q
                n0y = (u0z * v0x - u0x * v0z) % q
                n0z = (u0x * v0y - u0y * v0x) % q
                d0 = (n0x * x0a + n0y * y0a + n0z * z0a) % q

                x1c, y1c, z1c = r1[c]
                v1x, v1y, v1z = x1c - x1a, y1c - y1a, z1c - z1a
                n1x = (u1y * v1z - u1z * v1y) % q
                n1y = (u1z * v1x - u1x * v1z) % q
                n1z = (u1x * v1y - u1y * v1x) % q
                d1 = (n1x * x1a + n1y * y1a + n1z * z1a) % q

                x2c, y2c, z2c = r2[c]
                v2x, v2y, v2z = x2c - x2a, y2c - y2a, z2c - z2a
                n2x = (u2y * v2z - u2z * v2y) % q
                n2y = (u2z * v2x - u2x * v2z) % q
                n2z = (u2x * v2y - u2y * v2x) % q
                d2 = (n2x * x2a + n2y * y2a + n2z * z2a) % q

                total += (k - 1 - c)
                for d in range(c + 1, k):
                    p0 = r0[d]
                    if (n0x * p0[0] + n0y * p0[1] + n0z * p0[2] - d0) % q != 0:
                        continue
                    p1 = r1[d]
                    if (n1x * p1[0] + n1y * p1[1] + n1z * p1[2] - d1) % q != 0:
                        continue
                    p2 = r2[d]
                    if (n2x * p2[0] + n2y * p2[1] + n2z * p2[2] - d2) % q != 0:
                        continue
                    bad.append((a, b, c, d))
    return total, bad


def verify_entry(root: pathlib.Path, entry: dict, fields: dict, mutate: str = "") -> None:
    q = entry["v"]
    k = entry["k"]
    N = entry["N"]
    F = fields[q]
    num_orbs = q * q + q + 1

    cphf = load_cphf(root / entry["cphf_file"], q)
    starters = load_starters(root / entry["starter_file"], q)

    if mutate == "drop_starter":
        starters = starters[:-1]
    elif mutate == "corrupt_cphf":
        cphf[0][0] = (cphf[0][0][0], cphf[0][0][1], (cphf[0][0][2] + 1) % q)
    elif mutate == "corrupt_starter":
        starters[-1] = [0] * k
    elif mutate == "dup_col":
        cphf[0][1] = cphf[0][0]

    assert len(cphf) == entry["n_cphf_rows"], "CPHF row count mismatch"
    for r, row in enumerate(cphf):
        assert len(row) == k, f"CPHF row {r} column count mismatch"
        assert len(set(row)) == k, f"CPHF row {r} has duplicate ovoid points"
        for x, y, z in row:
            assert z == F.quad_z(x, y), f"Point {(x, y, z)} not on affine elliptic quadric Q^-(3, {q})"

    expected_base = []
    pg2 = pg2_vectors(q)
    assert len(pg2) == num_orbs
    for row in cphf:
        for c1, c2, c3 in pg2:
            expected_base.append([(c1 * x + c2 * y + c3 * z) % q for (x, y, z) in row])

    assert len(expected_base) == entry["base_starters"]
    if mutate == "":
        assert len(starters) == entry["total_starters"], "Starter count mismatch"
        assert len(starters) * q * (q - 1) + q == N, "Row count formula mismatch"
    assert starters[: len(expected_base)] == expected_base, "Base starter rows do not match ovoid CPHF expansion"

    total_subs, bad_subs = find_coplanar_4subsets(cphf, k, q)
    assert total_subs == entry["subsets_4"]
    assert len(bad_subs) == entry["residual_coplanar_4subsets"], (
        f"Residual subset count {len(bad_subs)} != {entry['residual_coplanar_4subsets']}"
    )

    canon = F.canon_orbit
    for a, b, c, d in bad_subs:
        seen = set()
        for row in starters:
            oid = canon(row[a], row[b], row[c], row[d])
            if oid >= 0:
                seen.add(oid)
        assert len(seen) == num_orbs, f"Uncovered AGL orbits on {(a, b, c, d)}: {len(seen)}/{num_orbs}"

    # Direct unreduced cross-check on 500 deterministic 4-subsets spanning C(k, 4)
    stride = max(1, total_subs // 500)
    for idx, (a, b, c, d) in enumerate(combinations(range(k), 4)):
        if idx % stride != 0:
            continue
        seen = set()
        for row in starters:
            oid = canon(row[a], row[b], row[c], row[d])
            if oid >= 0:
                seen.add(oid)
        assert len(seen) == num_orbs, f"Direct orbit check failed on {(a, b, c, d)}"

    # Full AGL(1, F_q) explicit q^4 tuple check on leading 4-subset (0, 1, 2, 3)
    full_tuples = set((c_sym, c_sym, c_sym, c_sym) for c_sym in range(q))
    for row in starters:
        y0, y1, y2, y3 = row[0], row[1], row[2], row[3]
        for mul_a in range(1, q):
            ay0, ay1, ay2, ay3 = mul_a * y0, mul_a * y1, mul_a * y2, mul_a * y3
            for sh_b in range(q):
                full_tuples.add(((ay0 + sh_b) % q, (ay1 + sh_b) % q, (ay2 + sh_b) % q, (ay3 + sh_b) % q))
    assert len(full_tuples) == q ** 4, f"Full AGL tuple expansion mismatch: {len(full_tuples)}/{q**4}"


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "arrays" / "index.json").read_text())
    fields = {11: PrimeGF(11), 13: PrimeGF(13)}

    for entry in idx["arrays"]:
        verify_entry(root, entry, fields)
        print(
            f"[PASS] {entry['name']}: C({entry['k']},4)={entry['subsets_4']:,} subsets, "
            f"{entry['required_4tuples']:,} 4-tuples certified "
            f"(starters={entry['base_starters']}+{entry['residual_starters']}={entry['total_starters']}, "
            f"residual_4subs={entry['residual_coplanar_4subsets']}, delta_live={entry['delta_vs_live_best']:+,})"
        )

    controls = [
        ("corrupt_cphf", idx["arrays"][0], "off-quadric CPHF coordinate corruption"),
        ("dup_col", idx["arrays"][0], "duplicate ovoid point within a row"),
        ("drop_starter", idx["arrays"][1], "dropping final residual AGL starter row"),
        ("corrupt_starter", idx["arrays"][1], "zeroing final residual starter row"),
    ]
    for mode, target, desc in controls:
        failed = False
        try:
            verify_entry(root, target, fields, mutate=mode)
        except AssertionError:
            failed = True
        assert failed, f"Mutation control {mode} unexpectedly passed!"
        print(f"[PASS] Mutation control ({mode}): rejected {desc}")

    print(
        f"ALL VERIFICATIONS PASSED: {idx['total_explicit_witnesses']} explicit arrays, "
        f"{idx['total_improved_bounds']} improved CAN(4,k,v) bounds, "
        f"{idx['total_4subsets_certified']:,} 4-subsets, "
        f"{idx['total_4tuples_certified']:,} 4-tuples certified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
