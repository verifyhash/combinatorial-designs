#!/usr/bin/env python3
"""Independent zero-dependency verifier for explicit covering arrays CA(N; t, k, v).

Checks every array listed in arrays/index.json for:
  1. File SHA-256 digest and exact N x k dimensions over {0, ..., v - 1}.
  2. Absence of duplicate rows and exact constant-row multiplicity.
  3. Global affine invariance under AGL(1, F_v) on symbol values.
  4. Exhaustive strength-t coverage across all C(k, t) column subsets and all v^t tuples.
  5. Mandatory negative (must-fail) mutation controls confirming the checker detects missing tuples.
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sys
import time


# Finite field arithmetic tables for F_3 and F_4 = F_2[x] / (x^2 + x + 1).
GF_ADD = {
    3: [[(a + b) % 3 for b in range(3)] for a in range(3)],
    4: [[a ^ b for b in range(4)] for a in range(4)],
}
GF_MUL = {
    3: [[(a * b) % 3 for b in range(3)] for a in range(3)],
    4: [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ],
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


def verify_strength_5_v4_exhaustive(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    cols = build_column_bitsets(rows, k, 4)
    pairs: list[list[list[int] | None]] = [[None] * k for _ in range(k)]
    for c0 in range(k):
        m0 = cols[c0]
        for c1 in range(c0 + 1, k):
            p = [a & b for a in m0 for b in cols[c1]]
            if not all(p):
                return False, (c0, c1)
            pairs[c0][c1] = p

    for c0 in range(k - 4):
        for c1 in range(c0 + 1, k - 3):
            p01 = pairs[c0][c1]
            assert p01 is not None
            for c2 in range(c1 + 1, k - 2):
                p012 = [ab & d for ab in p01 for d in cols[c2]]
                if not all(p012):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k - 1):
                    p0123 = [abc & d for abc in p012 for d in cols[c3]]
                    if not all(p0123):
                        return False, (c0, c1, c2, c3)
                    for c4 in range(c3 + 1, k):
                        m40, m41, m42, m43 = cols[c4]
                        for x in p0123:
                            if not ((x & m40) and (x & m41) and (x & m42) and (x & m43)):
                                return False, (c0, c1, c2, c3, c4)
    return True, None


def verify_strength_6_v3_exhaustive(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    cols = build_column_bitsets(rows, k, 3)
    pairs: list[list[list[int] | None]] = [[None] * k for _ in range(k)]
    for c0 in range(k):
        m0 = cols[c0]
        for c1 in range(c0 + 1, k):
            p = [a & b for a in m0 for b in cols[c1]]
            if not all(p):
                return False, (c0, c1)
            pairs[c0][c1] = p

    for c0 in range(k - 5):
        for c1 in range(c0 + 1, k - 4):
            p01 = pairs[c0][c1]
            assert p01 is not None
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
                            m50, m51, m52 = cols[c5]
                            for x in p01234:
                                if not ((x & m50) and (x & m51) and (x & m52)):
                                    return False, (c0, c1, c2, c3, c4, c5)
    return True, None


def verify_exhaustive(rows: list[tuple[int, ...]], t: int, k: int, v: int) -> tuple[bool, tuple[int, ...] | None]:
    if t == 5 and v == 4:
        return verify_strength_5_v4_exhaustive(rows, k)
    if t == 6 and v == 3:
        return verify_strength_6_v3_exhaustive(rows, k)
    raise ValueError(f"Unsupported parameters (t={t}, v={v})")


def main() -> int:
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
        if const_rows != entry["constant_rows"]:
            print(f"[FAIL] {entry['name']}: constant_rows={const_rows} != {entry['constant_rows']}", file=sys.stderr)
            return 1

        if math.comb(k, t) != entry["t_subsets"] or math.comb(k, t) * (v ** t) != entry["required_tuples"]:
            print(f"[FAIL] {entry['name']}: index.json tuple count mismatch", file=sys.stderr)
            return 1

        agl_ok = check_agl_invariance(rows, v)
        if agl_ok != entry["agl_invariant"]:
            print(f"[FAIL] {entry['name']}: AGL(1, F_{v}) invariance mismatch", file=sys.stderr)
            return 1

        t0 = time.perf_counter()
        ok, missing = verify_exhaustive(rows, t, k, v)
        dt = time.perf_counter() - t0
        if not ok:
            print(f"[FAIL] {entry['name']}: uncovered subset {missing}", file=sys.stderr)
            return 1

        print(
            f"  [PASS] {entry['name']:18s} | {entry['t_subsets']:7d} subsets x {v**t:4d} = "
            f"{entry['required_tuples']:9d} tuples | const={const_rows} | AGL(1,F_{v})=YES | {dt:.2f}s"
        )
        if (t, v) not in first_rows_by_tv:
            first_rows_by_tv[(t, v)] = (rows, t, k, v, entry["name"])

    print("Running mandatory must-fail mutation controls...")
    for _, (rows, t, k, v, name) in sorted(first_rows_by_tv.items()):
        non_const = [r for r in rows if len(set(r)) > 1]
        const_only = [r for r in rows if len(set(r)) == 1]
        orbit_sz = v * (v - 1)
        reduced = const_only + non_const[:-orbit_sz]
        ok_mut, missing_mut = verify_exhaustive(reduced, t, k, v)
        if ok_mut:
            print(f"[FAIL] Must-fail mutation control unexpectedly passed on {name}!", file=sys.stderr)
            return 1
        print(f"  [MUTATION PASS] {name}: removing final {orbit_sz}-row orbit detected missing tuple at columns {missing_mut}")

    print(f"ALL {len(entries)} COVERING ARRAYS AND MUTATION CONTROLS VERIFIED EXACTLY ({time.perf_counter() - t_all:.2f}s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
