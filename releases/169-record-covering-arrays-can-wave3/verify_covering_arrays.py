#!/usr/bin/env python3
"""Independent zero-dependency verifier for explicit covering arrays CA(N; t, k, v).

Checks every array listed in arrays/index.json for:
  1. File SHA-256 digest and exact N x k dimensions over {0, ..., v - 1}.
  2. Absence of duplicate rows and exact constant-row multiplicity (all v constant rows).
  3. Global affine invariance under AGL(1, F_v) on symbol values.
  4. Exhaustive strength-t coverage across all C(k, t) column subsets and all v^t tuples
     via the exact AGL(1, F_v) canonical-orbit equivalence theorem (plus direct unreduced
     v^t cross-verification on the smallest array of each (t, v) family).
  5. Mandatory negative (must-fail) mutation controls confirming the checker detects both
     AGL(1, F_v) closure breakage and missing t-tuples after removing a single orbit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys
import time


# Finite field arithmetic tables for F_4 = F_2[x] / (x^2 + x + 1) and F_5 = Z / 5Z.
GF_ADD = {
    4: [[a ^ b for b in range(4)] for a in range(4)],
    5: [[(a + b) % 5 for b in range(5)] for a in range(5)],
}
GF_MUL = {
    4: [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ],
    5: [[(a * b) % 5 for b in range(5)] for a in range(5)],
}


def load_array(path: pathlib.Path) -> list[tuple[int, ...]]:
    rows: list[tuple[int, ...]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            rows.append(tuple(int(tok) for tok in s.split()))
    return rows


def check_agl_invariance(rows: list[tuple[int, ...]], v: int) -> bool:
    if v not in GF_ADD:
        return False
    add = GF_ADD[v]
    mul = GF_MUL[v]
    row_set = set(rows)
    for r in rows:
        for a in range(1, v):
            for b in range(v):
                img = tuple(add[mul[a][x]][b] for x in r)
                if img not in row_set:
                    return False
    return True


def build_column_bitsets(rows: list[tuple[int, ...]], k: int, v: int) -> list[list[int]]:
    cols = [[0] * v for _ in range(k)]
    bit = 1
    for r in rows:
        for c in range(k):
            cols[c][r[c]] |= bit
        bit <<= 1
    return cols


def verify_6_4_agl_exact(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    """Exact strength-6 coverage over F_4 for an AGL(1, F_4)-invariant array containing 0^k.

    Since the row set R is closed under r -> a*r + b (a in F_4*, b in F_4) and contains all
    4 constant rows, every tuple x in F_4^6 is either constant (covered by constant rows) or
    uniquely AGL(1, F_4)-equivalent to a canonical tuple (0, y1, y2, y3, y4, y5) whose first
    nonzero coordinate equals 1. There are (4^5 - 1) / 3 = 341 such non-constant orbits; checking
    all 341 canonical tuples on every 6-subset is mathematically equivalent to checking all 4096.
    """
    cols = build_column_bitsets(rows, k, 4)
    c_zero = [cols[c][0] for c in range(k)]
    c_one = [cols[c][1] for c in range(k)]

    for c0 in range(k - 5):
        m0 = c_zero[c0]
        if not m0:
            return False, (c0,)
        for c1 in range(c0 + 1, k - 4):
            m01_0 = m0 & c_zero[c1]
            m01_1 = m0 & c_one[c1]
            if not (m01_0 and m01_1):
                return False, (c0, c1)
            for c2 in range(c1 + 1, k - 3):
                m2_0, m2_1, m2_2, m2_3 = cols[c2]
                b2_0 = m01_0 & m2_0
                b2_1 = m01_0 & m2_1
                p2 = (m01_1 & m2_0, m01_1 & m2_1, m01_1 & m2_2, m01_1 & m2_3)
                if not (b2_0 and b2_1 and all(p2)):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k - 2):
                    m3_0, m3_1, m3_2, m3_3 = cols[c3]
                    b3_0 = b2_0 & m3_0
                    b3_1 = b2_0 & m3_1
                    p3 = [x & d for x in p2 for d in (m3_0, m3_1, m3_2, m3_3)]
                    p3.extend((b2_1 & m3_0, b2_1 & m3_1, b2_1 & m3_2, b2_1 & m3_3))
                    if not (b3_0 and b3_1 and all(p3)):
                        return False, (c0, c1, c2, c3)
                    for c4 in range(c3 + 1, k - 1):
                        m4_0, m4_1, m4_2, m4_3 = cols[c4]
                        b4_0 = b3_0 & m4_0
                        b4_1 = b3_0 & m4_1
                        p4 = [x & d for x in p3 for d in (m4_0, m4_1, m4_2, m4_3)]
                        p4.extend((b3_1 & m4_0, b3_1 & m4_1, b3_1 & m4_2, b3_1 & m4_3))
                        if not (b4_0 and b4_1 and all(p4)):
                            return False, (c0, c1, c2, c3, c4)
                        p4_all = p4 + [b4_1]
                        for c5 in range(c4 + 1, k):
                            m5_0, m5_1, m5_2, m5_3 = cols[c5]
                            if not (b4_0 & m5_1):
                                return False, (c0, c1, c2, c3, c4, c5)
                            for x in p4_all:
                                if not ((x & m5_0) and (x & m5_1) and (x & m5_2) and (x & m5_3)):
                                    return False, (c0, c1, c2, c3, c4, c5)
    return True, None


def verify_5_5_agl_exact(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    """Exact strength-5 coverage over F_5 for an AGL(1, F_5)-invariant array containing 0^k.

    Checks all (5^4 - 1) / 4 = 156 canonical non-constant AGL(1, F_5) orbit representatives
    (0, y1, y2, y3, y4) with first nonzero coordinate equal to 1 across every 5-subset, which
    is mathematically equivalent to checking all 5^5 = 3125 tuples given AGL(1, F_5) closure.
    """
    cols = build_column_bitsets(rows, k, 5)
    c_zero = [cols[c][0] for c in range(k)]
    c_one = [cols[c][1] for c in range(k)]

    for c0 in range(k - 4):
        m0 = c_zero[c0]
        if not m0:
            return False, (c0,)
        for c1 in range(c0 + 1, k - 3):
            m01_0 = m0 & c_zero[c1]
            m01_1 = m0 & c_one[c1]
            if not (m01_0 and m01_1):
                return False, (c0, c1)
            for c2 in range(c1 + 1, k - 2):
                m2_0, m2_1, m2_2, m2_3, m2_4 = cols[c2]
                b2_0 = m01_0 & m2_0
                b2_1 = m01_0 & m2_1
                p2 = (m01_1 & m2_0, m01_1 & m2_1, m01_1 & m2_2, m01_1 & m2_3, m01_1 & m2_4)
                if not (b2_0 and b2_1 and all(p2)):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k - 1):
                    m3_0, m3_1, m3_2, m3_3, m3_4 = cols[c3]
                    b3_0 = b2_0 & m3_0
                    b3_1 = b2_0 & m3_1
                    p3 = [x & d for x in p2 for d in (m3_0, m3_1, m3_2, m3_3, m3_4)]
                    p3.extend((b2_1 & m3_0, b2_1 & m3_1, b2_1 & m3_2, b2_1 & m3_3, b2_1 & m3_4))
                    if not (b3_0 and b3_1 and all(p3)):
                        return False, (c0, c1, c2, c3)
                    p3_all = p3 + [b3_1]
                    for c4 in range(c3 + 1, k):
                        m4_0, m4_1, m4_2, m4_3, m4_4 = cols[c4]
                        if not (b3_0 & m4_1):
                            return False, (c0, c1, c2, c3, c4)
                        for x in p3_all:
                            if not (
                                (x & m4_0) and (x & m4_1) and (x & m4_2) and (x & m4_3) and (x & m4_4)
                            ):
                                return False, (c0, c1, c2, c3, c4)
    return True, None


def verify_unreduced_direct(rows: list[tuple[int, ...]], t: int, k: int, v: int) -> tuple[bool, tuple[int, ...] | None]:
    """Direct unreduced check of all v^t tuples (without using symmetry)."""
    cols = build_column_bitsets(rows, k, v)
    if t == 6 and v == 4:
        for c0 in range(k - 5):
            for c1 in range(c0 + 1, k - 4):
                p01 = [a & b for a in cols[c0] for b in cols[c1]]
                if not all(p01):
                    return False, (c0, c1)
                for c2 in range(c1 + 1, k - 3):
                    p012 = [ab & d for ab in p01 for d in cols[c2]]
                    if not all(p012):
                        return False, (c0, c1, c2)
                    for c3 in range(c2 + 1, k - 2):
                        p0123 = [abc & d for abc in p012 for d in cols[c3]]
                        if not all(p0123):
                            return False, (c0, c1, c2, c3)
                        for c4 in range(c3 + 1, k - 1):
                            p01234 = [abcd & e for abcd in p0123 for e in cols[c4]]
                            if not all(p01234):
                                return False, (c0, c1, c2, c3, c4)
                            for c5 in range(c4 + 1, k):
                                m0, m1, m2, m3 = cols[c5]
                                for x in p01234:
                                    if not ((x & m0) and (x & m1) and (x & m2) and (x & m3)):
                                        return False, (c0, c1, c2, c3, c4, c5)
        return True, None
    if t == 5 and v == 5:
        for c0 in range(k - 4):
            for c1 in range(c0 + 1, k - 3):
                p01 = [a & b for a in cols[c0] for b in cols[c1]]
                if not all(p01):
                    return False, (c0, c1)
                for c2 in range(c1 + 1, k - 2):
                    p012 = [ab & d for ab in p01 for d in cols[c2]]
                    if not all(p012):
                        return False, (c0, c1, c2)
                    for c3 in range(c2 + 1, k - 1):
                        p0123 = [abc & d for abc in p012 for d in cols[c3]]
                        if not all(p0123):
                            return False, (c0, c1, c2, c3)
                        for c4 in range(c3 + 1, k):
                            m0, m1, m2, m3, m4 = cols[c4]
                            for x in p0123:
                                if not ((x & m0) and (x & m1) and (x & m2) and (x & m3) and (x & m4)):
                                    return False, (c0, c1, c2, c3, c4)
        return True, None
    raise ValueError(f"Unsupported parameters (t={t}, v={v})")


def verify_exhaustive(rows: list[tuple[int, ...]], t: int, k: int, v: int) -> tuple[bool, tuple[int, ...] | None]:
    if t == 6 and v == 4:
        return verify_6_4_agl_exact(rows, k)
    if t == 5 and v == 5:
        return verify_5_5_agl_exact(rows, k)
    raise ValueError(f"Unsupported parameters (t={t}, v={v})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify all covering arrays in arrays/index.json.")
    parser.add_argument(
        "--unreduced-all",
        action="store_true",
        help="Also run direct unreduced v^t verification on every array (slower).",
    )
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent
    idx_path = root / "arrays" / "index.json"
    meta = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = meta["arrays"]

    t_all = time.perf_counter()
    print(f"Verifying {len(entries)} covering arrays from {idx_path.name}...")
    first_rows_by_tv: dict[tuple[int, int], tuple[list[tuple[int, ...]], int, int, int, str]] = {}

    for entry in entries:
        fpath = root / entry["file"]
        digest = hashlib.sha256(fpath.read_bytes()).hexdigest()
        if digest != entry["sha256"]:
            print(f"[FAIL] SHA-256 mismatch on {entry['file']}", file=sys.stderr)
            return 1

        rows = load_array(fpath)
        N, t, k, v = entry["N"], entry["t"], entry["k"], entry["v"]
        if len(rows) != N:
            print(f"[FAIL] {entry['name']}: expected {N} rows, got {len(rows)}", file=sys.stderr)
            return 1
        if any(len(r) != k for r in rows):
            print(f"[FAIL] {entry['name']}: ragged row length", file=sys.stderr)
            return 1
        if any(x < 0 or x >= v for r in rows for x in r):
            print(f"[FAIL] {entry['name']}: out-of-range symbol", file=sys.stderr)
            return 1
        if len(set(rows)) != N:
            print(f"[FAIL] {entry['name']}: duplicate rows detected", file=sys.stderr)
            return 1

        const_rows = sum(1 for r in rows if len(set(r)) == 1)
        if const_rows != entry["constant_rows"] or const_rows != v:
            print(f"[FAIL] {entry['name']}: constant_rows={const_rows} != {v}", file=sys.stderr)
            return 1
        if N % (v * (v - 1)) != v:
            print(f"[FAIL] {entry['name']}: N={N} does not satisfy N == {v} (mod {v*(v-1)})", file=sys.stderr)
            return 1

        if math.comb(k, t) != entry["t_subsets"] or math.comb(k, t) * (v ** t) != entry["required_tuples"]:
            print(f"[FAIL] {entry['name']}: index.json tuple count mismatch", file=sys.stderr)
            return 1

        agl_ok = check_agl_invariance(rows, v)
        if not agl_ok or agl_ok != entry["agl_invariant"]:
            print(f"[FAIL] {entry['name']}: AGL(1, F_{v}) invariance check failed", file=sys.stderr)
            return 1

        t0 = time.perf_counter()
        ok, missing = verify_exhaustive(rows, t, k, v)
        dt = time.perf_counter() - t0
        if not ok:
            print(f"[FAIL] {entry['name']}: uncovered subset {missing}", file=sys.stderr)
            return 1

        extra_tag = ""
        if args.unreduced_all or (t, v) not in first_rows_by_tv:
            t1 = time.perf_counter()
            ok_raw, miss_raw = verify_unreduced_direct(rows, t, k, v)
            dt_raw = time.perf_counter() - t1
            if not ok_raw:
                print(f"[FAIL] {entry['name']}: unreduced direct check failed at {miss_raw}", file=sys.stderr)
                return 1
            extra_tag = f" | unreduced={dt_raw:.2f}s"

        print(
            f"  [PASS] {entry['name']:19s} | {entry['t_subsets']:7d} subsets x {v**t:4d} = "
            f"{entry['required_tuples']:10d} tuples | const={const_rows} | AGL(1,F_{v})=YES | {dt:.2f}s{extra_tag}"
        )
        if (t, v) not in first_rows_by_tv:
            first_rows_by_tv[(t, v)] = (rows, t, k, v, entry["name"])

    print("Running mandatory must-fail mutation controls...")
    for _, (rows, t, k, v, name) in sorted(first_rows_by_tv.items()):
        # Control 1: removing a single non-constant row must fail AGL(1, F_v) closure
        non_const = [r for r in rows if len(set(r)) > 1]
        const_only = [r for r in rows if len(set(r)) == 1]
        if check_agl_invariance(const_only + non_const[:-1], v):
            print(f"[FAIL] Single-row mutation unexpectedly passed AGL closure on {name}!", file=sys.stderr)
            return 1

        # Control 2: removing one complete AGL(1, F_v) orbit keeps AGL closure but breaks coverage
        add = GF_ADD[v]
        mul = GF_MUL[v]
        seed_row = non_const[-1]
        orbit_set = {
            tuple(add[mul[a][x]][b] for x in seed_row)
            for a in range(1, v)
            for b in range(v)
        }
        orbit_sz = v * (v - 1)
        if len(orbit_set) != orbit_sz:
            print(f"[FAIL] Unexpected non-constant orbit size {len(orbit_set)} != {orbit_sz} on {name}", file=sys.stderr)
            return 1
        reduced = [r for r in rows if r not in orbit_set]
        if not check_agl_invariance(reduced, v):
            print(f"[FAIL] Orbit-removed mutant lost AGL closure on {name}", file=sys.stderr)
            return 1
        ok_mut, missing_mut = verify_exhaustive(reduced, t, k, v)
        if ok_mut:
            print(f"[FAIL] Must-fail orbit mutation control unexpectedly passed on {name}!", file=sys.stderr)
            return 1
        print(
            f"  [MUTATION PASS] {name}: removing 1 row breaks AGL(1,F_{v}); removing 1 complete "
            f"{orbit_sz}-row orbit preserves AGL(1,F_{v}) and detects uncovered subset {missing_mut}"
        )

    print(f"ALL {len(entries)} COVERING ARRAYS AND MUTATION CONTROLS VERIFIED EXACTLY ({time.perf_counter() - t_all:.2f}s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
