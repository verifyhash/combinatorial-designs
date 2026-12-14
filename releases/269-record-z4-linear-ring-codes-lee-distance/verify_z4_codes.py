#!/usr/bin/env python3
"""
Standalone zero-dependency verifier for 18 Z_4-linear ring codes (type 4^{k_1} 2^{k_2}).

Checks for every code listed in codes/index.json:
  1. Generator matrix dimensions (k_1 + k_2) x n, entries in {0,1,2,3}, order-2 rows in {0,2}.
  2. Exact Z_4-module type 4^{k_1} 2^{k_2}: binary torsion rank = k_1 + k_2 and kernel = {0} (d_L > 0).
  3. Exhaustive Lee, Hamming, and squared-Euclidean weight enumeration over all 4^{k_1} 2^{k_2} - 1
     nonzero codewords matching exact (d_L, A_{d_L}, d_H, d_E^2) recorded in codes/index.json.
  4. Independent coordinate-by-coordinate Z_4 addition and Gray-map Hamming-weight cross-check
     (exhaustive on z4_n24_4e6_d17 and 512 deterministic codewords on every larger code).
  5. Explicit Gray-image nonlinearity certificate: verifies 2*(g_i * g_j) not in C (equivalently
     Phi(g_i) XOR Phi(g_j) not in Phi(C)) for the recorded witness row pair (i, j).
  6. Fail-closed mutation control: perturbing one generator entry over Z_4 must fail verification.
"""

import json
import pathlib
import sys
import time

GRAY_BITS = {0: (0, 0), 1: (0, 1), 2: (1, 1), 3: (1, 0)}
LEE_W = (0, 1, 2, 1)
EUCL2_W = (0, 1, 4, 1)


def direct_gray_hamming_weight(vec):
    """Coordinate-by-coordinate Gray map Phi: Z_4^n -> F_2^{2n} Hamming weight."""
    w = 0
    for c in vec:
        b0, b1 = GRAY_BITS[c & 3]
        w += b0 + b1
    return w


def direct_z4_comb(rows, k1, k2, coeffs1, coeffs2):
    """Direct mod-4 linear combination over Z_4^n."""
    n = len(rows[0])
    out = [0] * n
    for r, a in enumerate(coeffs1):
        if a:
            row = rows[r]
            for j in range(n):
                out[j] = (out[j] + a * row[j]) & 3
    for r, b in enumerate(coeffs2):
        if b:
            row = rows[k1 + r]
            for j in range(n):
                out[j] = (out[j] + row[j]) & 3
    return out


def exhaustive_verify_code(n, k1, k2, rows):
    """Exhaustively enumerate all 4^k1 * 2^k2 - 1 nonzero codewords over Z_4^n."""
    if len(rows) != k1 + k2:
        raise ValueError(f"Expected {k1 + k2} rows, got {len(rows)}")
    for r, row in enumerate(rows):
        if len(row) != n:
            raise ValueError(f"Row {r} length {len(row)} != {n}")
        for v in row:
            if v not in (0, 1, 2, 3):
                raise ValueError(f"Invalid Z_4 entry {v}")
            if r >= k1 and v not in (0, 2):
                raise ValueError(f"Order-2 row {r} has non-even entry {v}")

    rowA = [sum(((rows[r][j] & 1) << j) for j in range(n)) for r in range(k1)]
    rowB = [sum((((rows[r][j] >> 1) & 1) << j) for j in range(n)) for r in range(k1)]
    torB = [sum((((rows[k1 + r][j] >> 1) & 1) << j) for j in range(n)) for r in range(k2)]

    # Build full torsion subspace Tor(C) of expected size 2^(k1 + k2)
    tor = [0]
    for b in rowA + torB:
        tor += [x ^ b for x in tor]
    tor_set = set(tor)
    if len(tor_set) != (1 << (k1 + k2)):
        raise ValueError(f"Torsion rank deficiency: |Tor(C)| = {len(tor_set)} != {1 << (k1 + k2)}")

    # Check residue rank = k1
    res = [0]
    for b in rowA:
        res += [x ^ b for x in res]
    if len(set(res)) != (1 << k1):
        raise ValueError(f"Residue rank deficiency: |Res(C)| = {len(set(res))} != {1 << k1}")

    full_mask = (1 << n) - 1
    d_L = 2 * n + 1
    A_dL = 0
    d_H = n + 1
    d_E2 = 4 * n + 1

    # Coset u = 0 (nonzero 2-torsion vectors)
    for x in tor[1:]:
        p = x.bit_count()
        wL = 2 * p
        if wL < d_L:
            d_L, A_dL = wL, 1
        elif wL == d_L:
            A_dL += 1
        if p < d_H:
            d_H = p
        if 4 * p < d_E2:
            d_E2 = 4 * p

    # Build all 2^k1 residue-coset representatives (uA, uB)
    uA = [0]
    uB = [0]
    for i in range(k1):
        rA, rB = rowA[i], rowB[i]
        uA_new = [a ^ rA for a in uA]
        uB_new = [b ^ rB ^ (a & rA) for a, b in zip(uA, uB)]
        uA += uA_new
        uB += uB_new

    # Exhaustive sweep over all u != 0 and all x in Tor(C)
    for idx in range(1, 1 << k1):
        a, b = uA[idx], uB[idx]
        wA = a.bit_count()
        mask = (~a) & full_mask
        bm = b & mask
        for x in tor:
            p = ((bm ^ x) & mask).bit_count()
            wL = wA + 2 * p
            if wL < d_L:
                d_L, A_dL = wL, 1
            elif wL == d_L:
                A_dL += 1
            wH = wA + p
            if wH < d_H:
                d_H = wH
            wE2 = wA + 4 * p
            if wE2 < d_E2:
                d_E2 = wE2

    if d_L <= 0:
        raise ValueError("Zero nonzero codeword detected (module kernel nontrivial)")

    return d_L, A_dL, d_H, d_E2, rowA, tor_set


def cross_check_direct_gray(n, k1, k2, rows, exhaustive_small=False):
    """Direct coordinate-by-coordinate Z_4 arithmetic vs bit-sliced Lee/Gray identity."""
    rowA = [sum(((rows[r][j] & 1) << j) for j in range(n)) for r in range(k1)]
    rowB = [sum((((rows[r][j] >> 1) & 1) << j) for j in range(n)) for r in range(k1)]
    torB = [sum((((rows[k1 + r][j] >> 1) & 1) << j) for j in range(n)) for r in range(k2)]

    def eval_one(c1, c2):
        vec = direct_z4_comb(rows, k1, k2, c1, c2)
        w_gray = direct_gray_hamming_weight(vec)
        w_lee = sum(LEE_W[v] for v in vec)
        assert w_gray == w_lee, f"Gray isometry failure: {w_gray} != {w_lee}"
        # Bit-sliced check
        A, B = 0, 0
        for r, a in enumerate(c1):
            for _ in range(a):
                carry = A & rowA[r]
                A ^= rowA[r]
                B ^= rowB[r] ^ carry
        for r, b in enumerate(c2):
            if b:
                B ^= torB[r]
        w_bs = A.bit_count() + 2 * (B & (~A & ((1 << n) - 1))).bit_count()
        assert w_bs == w_gray, f"Bit-sliced identity mismatch: {w_bs} != {w_gray}"
        return w_gray

    if exhaustive_small:
        d_dir = 2 * n + 1
        a_dir = 0
        total = (4 ** k1) * (2 ** k2)
        for m in range(1, total):
            tmp = m
            c1 = []
            for _ in range(k1):
                c1.append(tmp & 3)
                tmp >>= 2
            c2 = []
            for _ in range(k2):
                c2.append(tmp & 1)
                tmp >>= 1
            w = eval_one(c1, c2)
            if w < d_dir:
                d_dir, a_dir = w, 1
            elif w == d_dir:
                a_dir += 1
        return d_dir, a_dir
    else:
        # 512 deterministic pseudo-random nonzero coefficient tuples
        state = 0x5A17C0DE12345678
        for _ in range(512):
            state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            c1 = [(state >> (2 * r)) & 3 for r in range(k1)]
            c2 = [(state >> (32 + r)) & 1 for r in range(k2)]
            if any(c1) or any(c2):
                eval_one(c1, c2)
        return None, None


def main():
    base = pathlib.Path(__file__).resolve().parent
    idx = json.loads((base / "codes" / "index.json").read_text())
    codes = idx["codes"]
    assert len(codes) == idx["code_count"], "index.json code_count mismatch"

    t0 = time.time()
    total_cw = 0
    first_code_for_mutation = None

    for entry in codes:
        cpath = base / entry["file"]
        cobj = json.loads(cpath.read_text())
        for field in ("id", "n", "k1", "k2", "k_bin", "size", "d_L", "A_dL", "d_H", "d_E2", "gray_image_linear"):
            if cobj[field] != entry[field]:
                raise AssertionError(f"{entry['id']}: index mismatch on {field}")

        n, k1, k2 = cobj["n"], cobj["k1"], cobj["k2"]
        rows = cobj["G_rows"]
        assert cobj["binary_length"] == 2 * n
        assert cobj["k_bin"] == 2 * k1 + k2
        assert cobj["size"] == (1 << (2 * k1 + k2))

        d_L, A_dL, d_H, d_E2, rowA, tor_set = exhaustive_verify_code(n, k1, k2, rows)
        assert (d_L, A_dL, d_H, d_E2) == (cobj["d_L"], cobj["A_dL"], cobj["d_H"], cobj["d_E2"]), (
            f"{entry['id']}: invariant mismatch got {(d_L, A_dL, d_H, d_E2)} "
            f"expected {(cobj['d_L'], cobj['A_dL'], cobj['d_H'], cobj['d_E2'])}"
        )

        # Verify explicit Gray-image nonlinearity witness
        wi, wj = cobj["nonlinearity_witness_rows"]
        assert 0 <= wi < wj < k1, f"{entry['id']}: invalid witness row indices"
        schur = rowA[wi] & rowA[wj]
        assert schur not in tor_set, f"{entry['id']}: witness pair ({wi},{wj}) failed nonlinearity check"
        assert cobj["gray_image_linear"] is False

        # Direct coordinate-by-coordinate Gray-map cross-check
        if cobj["size"] <= 4096:
            dd, da = cross_check_direct_gray(n, k1, k2, rows, exhaustive_small=True)
            assert (dd, da) == (d_L, A_dL), f"{entry['id']}: direct Gray exhaustive mismatch"
            first_code_for_mutation = (entry["id"], n, k1, k2, rows, d_L, A_dL)
        else:
            cross_check_direct_gray(n, k1, k2, rows, exhaustive_small=False)

        total_cw += cobj["size"]
        print(
            f"[PASS] {entry['id']:20s} n={n:2d} (2n={2*n:3d}) 4^{k1:<2d}2^{k2} "
            f"d_L={d_L:2d} A_dL={A_dL:4d} d_H={d_H:2d} d_E2={d_E2:2d} nonlinear=True"
        )

    assert total_cw == idx["total_codewords_exhaustively_verified"]

    # Fail-closed mutation control: perturb one Z_4 generator entry and assert (d_L, A_dL) fails
    cid, n, k1, k2, rows, orig_dL, orig_AdL = first_code_for_mutation
    mut_rows = [list(r) for r in rows]
    mut_rows[0][-1] = (mut_rows[0][-1] + 1) & 3
    md_L, mA_dL, _, _, _, _ = exhaustive_verify_code(n, k1, k2, mut_rows)
    assert (md_L, mA_dL) != (orig_dL, orig_AdL), "Mutation control failed to alter code invariants!"
    print(
        f"[MUTATION CONTROL PASS] {cid}: perturbing G[0][{n-1}] changed "
        f"(d_L, A_dL) from ({orig_dL}, {orig_AdL}) -> ({md_L}, {mA_dL}) [REJECTED as expected]"
    )

    print(
        f"\nALL {len(codes)} Z_4-LINEAR CODES EXHAUSTIVELY VERIFIED "
        f"({total_cw:,} total codewords, 0 errors, {time.time() - t0:.2f}s)."
    )


if __name__ == "__main__":
    main()
