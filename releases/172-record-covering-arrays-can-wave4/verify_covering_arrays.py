#!/usr/bin/env python3
"""Independent zero-dependency verifier for explicit quinary covering arrays CA(N; t, k, 5).

Checks every array listed in arrays/index.json for:
  1. File SHA-256 digest and exact N x k dimensions over F_5 = {0, 1, 2, 3, 4}.
  2. Absence of duplicate rows and exact constant-row multiplicity (all 5 constant rows).
  3. Global affine invariance under AGL(1, F_5) on symbol values.
  4. Exhaustive strength-t coverage across all C(k, t) column subsets and all 5^t tuples
     via the exact AGL(1, F_5) orbit-representative equivalence theorem (plus direct unreduced
     5^t cross-verification on CA(2205; 4, 28, 5), and optional --unreduced-all).
  5. Mandatory negative (must-fail) mutation controls confirming the checker detects both
     AGL(1, F_5) closure breakage and missing t-tuples after removing a single 20-row orbit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import sys
import time


def load_array(path: pathlib.Path) -> list[tuple[int, ...]]:
    rows: list[tuple[int, ...]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            rows.append(tuple(int(tok) for tok in s.split()))
    return rows


def check_agl5_invariance(rows: list[tuple[int, ...]]) -> bool:
    row_set = set(rows)
    for r in rows:
        for a in (1, 2, 3, 4):
            for b in (0, 1, 2, 3, 4):
                img = tuple((a * x + b) % 5 for x in r)
                if img not in row_set:
                    return False
    return True


def build_column_bitsets(rows: list[tuple[int, ...]], k: int, v: int = 5) -> list[list[int]]:
    cols = [[0] * v for _ in range(k)]
    bit = 1
    for r in rows:
        for c in range(k):
            cols[c][r[c]] |= bit
        bit <<= 1
    return cols


def build_sliced_bitsets(
    rows: list[tuple[int, ...]], start_col: int, k: int
) -> list[list[int]]:
    """Build compact column bitsets for columns start_col..k-1 over a row slice."""
    cols = [[0] * 5 for _ in range(k)]
    bit = 1
    for r in rows:
        for c in range(start_col, k):
            cols[c][r[c]] |= bit
        bit <<= 1
    return cols


def verify_4_5_agl_exact(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    """Exact strength-4 coverage over F_5 for an AGL(1, F_5)-invariant array containing all 5 constant rows.

    Every non-constant tuple in F_5^4 is uniquely AGL(1, F_5)-equivalent to one of
    (5^3 - 1) / 4 = 31 normalized tuples (0, y1, y2, y3) whose first nonzero entry is 1:
      - 25 tuples (0, 1, y2, y3)
      -  5 tuples (0, 0, 1, y3)
      -  1 tuple  (0, 0, 0, 1).
    """
    cols = build_column_bitsets(rows, k, 5)
    c_zero = [cols[c][0] for c in range(k)]
    c_one = [cols[c][1] for c in range(k)]

    for c0 in range(k - 3):
        m0 = c_zero[c0]
        if not m0:
            return False, (c0,)
        for c1 in range(c0 + 1, k - 2):
            m01_0 = m0 & c_zero[c1]
            m01_1 = m0 & c_one[c1]
            if not (m01_0 and m01_1):
                return False, (c0, c1)
            for c2 in range(c1 + 1, k - 1):
                m2_0, m2_1, m2_2, m2_3, m2_4 = cols[c2]
                b2_0 = m01_0 & m2_0
                b2_1 = m01_0 & m2_1
                p2 = (
                    m01_1 & m2_0,
                    m01_1 & m2_1,
                    m01_1 & m2_2,
                    m01_1 & m2_3,
                    m01_1 & m2_4,
                    b2_1,
                )
                if not (b2_0 and all(p2)):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k):
                    m3_0, m3_1, m3_2, m3_3, m3_4 = cols[c3]
                    if not (b2_0 & m3_1):
                        return False, (c0, c1, c2, c3)
                    for x in p2:
                        if not (
                            (x & m3_0)
                            and (x & m3_1)
                            and (x & m3_2)
                            and (x & m3_3)
                            and (x & m3_4)
                        ):
                            return False, (c0, c1, c2, c3)
    return True, None


def verify_6_5_agl_exact(rows: list[tuple[int, ...]], k: int) -> tuple[bool, tuple[int, ...] | None]:
    """Exact strength-6 coverage over F_5 for an AGL(1, F_5)-invariant array containing all 5 constant rows.

    Every non-constant tuple in F_5^6 is uniquely AGL(1, F_5)-equivalent to one of
    (5^5 - 1) / 4 = 781 normalized tuples (0, y1, y2, y3, y4, y5) whose first nonzero entry is 1:
      - 625 tuples (0, 1, y2, y3, y4, y5) checked on the exact slice {r in R : r[c0]=0, r[c1]=1};
      - 156 tuples (0, 0, y2, y3, y4, y5) (with first nonzero entry 1) checked on the exact
        slice {r in R : r[c0]=0, r[c1]=0}.
    Slicing rows by (r[c0], r[c1]) preserves exact equivalence while reducing bitset widths ~25x.
    """
    for c0 in range(k - 5):
        rows_0 = [r for r in rows if r[c0] == 0]
        if not rows_0:
            return False, (c0,)
        for c1 in range(c0 + 1, k - 4):
            rows_01 = [r for r in rows_0 if r[c1] == 1]
            rows_00 = [r for r in rows_0 if r[c1] == 0]
            if not (rows_01 and rows_00):
                return False, (c0, c1)

            # Part A: all 625 tuples (0, 1, y2, y3, y4, y5)
            cols01 = build_sliced_bitsets(rows_01, c1 + 1, k)
            for c2 in range(c1 + 1, k - 3):
                p2 = cols01[c2]
                if not all(p2):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k - 2):
                    m3 = cols01[c3]
                    p3 = [a & b for a in p2 for b in m3]
                    if not all(p3):
                        return False, (c0, c1, c2, c3)
                    for c4 in range(c3 + 1, k - 1):
                        m4 = cols01[c4]
                        p4 = [a & b for a in p3 for b in m4]
                        if not all(p4):
                            return False, (c0, c1, c2, c3, c4)
                        for c5 in range(c4 + 1, k):
                            m5_0, m5_1, m5_2, m5_3, m5_4 = cols01[c5]
                            for x in p4:
                                if not (
                                    (x & m5_0)
                                    and (x & m5_1)
                                    and (x & m5_2)
                                    and (x & m5_3)
                                    and (x & m5_4)
                                ):
                                    return False, (c0, c1, c2, c3, c4, c5)

            # Part B: all 156 normalized non-constant tuples (0, 0, y2, y3, y4, y5)
            cols00 = build_sliced_bitsets(rows_00, c1 + 1, k)
            for c2 in range(c1 + 1, k - 3):
                b2_0 = cols00[c2][0]
                b2_1 = cols00[c2][1]
                if not (b2_0 and b2_1):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k - 2):
                    m3_0, m3_1, m3_2, m3_3, m3_4 = cols00[c3]
                    b3_0 = b2_0 & m3_0
                    b3_1 = b2_0 & m3_1
                    p3 = (
                        b2_1 & m3_0,
                        b2_1 & m3_1,
                        b2_1 & m3_2,
                        b2_1 & m3_3,
                        b2_1 & m3_4,
                    )
                    if not (b3_0 and b3_1 and all(p3)):
                        return False, (c0, c1, c2, c3)
                    for c4 in range(c3 + 1, k - 1):
                        m4_0, m4_1, m4_2, m4_3, m4_4 = cols00[c4]
                        b4_0 = b3_0 & m4_0
                        b4_1 = b3_0 & m4_1
                        p4 = [x & d for x in p3 for d in (m4_0, m4_1, m4_2, m4_3, m4_4)]
                        p4.extend(
                            (b3_1 & m4_0, b3_1 & m4_1, b3_1 & m4_2, b3_1 & m4_3, b3_1 & m4_4)
                        )
                        if not (b4_0 and b4_1 and all(p4)):
                            return False, (c0, c1, c2, c3, c4)
                        p4_all = p4 + [b4_1]
                        for c5 in range(c4 + 1, k):
                            m5_0, m5_1, m5_2, m5_3, m5_4 = cols00[c5]
                            if not (b4_0 & m5_1):
                                return False, (c0, c1, c2, c3, c4, c5)
                            for x in p4_all:
                                if not (
                                    (x & m5_0)
                                    and (x & m5_1)
                                    and (x & m5_2)
                                    and (x & m5_3)
                                    and (x & m5_4)
                                ):
                                    return False, (c0, c1, c2, c3, c4, c5)
    return True, None


def verify_unreduced_direct_4_5(
    rows: list[tuple[int, ...]], k: int
) -> tuple[bool, tuple[int, ...] | None]:
    """Direct unreduced verification of all 5^4 = 625 tuples on every 4-subset (no symmetry used)."""
    cols = build_column_bitsets(rows, k, 5)
    for c0 in range(k - 3):
        for c1 in range(c0 + 1, k - 2):
            p01 = [a & b for a in cols[c0] for b in cols[c1]]
            if not all(p01):
                return False, (c0, c1)
            for c2 in range(c1 + 1, k - 1):
                p012 = [ab & d for ab in p01 for d in cols[c2]]
                if not all(p012):
                    return False, (c0, c1, c2)
                for c3 in range(c2 + 1, k):
                    m0, m1, m2, m3, m4 = cols[c3]
                    for x in p012:
                        if not ((x & m0) and (x & m1) and (x & m2) and (x & m3) and (x & m4)):
                            return False, (c0, c1, c2, c3)
    return True, None


def verify_unreduced_direct_6_5(
    rows: list[tuple[int, ...]], k: int, max_c0: int | None = None
) -> tuple[bool, tuple[int, ...] | None]:
    """Direct unreduced verification of all 5^6 = 15,625 tuples (no symmetry used)."""
    limit_c0 = k - 5 if max_c0 is None else min(k - 5, max_c0)
    for c0 in range(limit_c0):
        by_a = [[r for r in rows if r[c0] == a] for a in range(5)]
        for c1 in range(c0 + 1, k - 4):
            for a in range(5):
                ra = by_a[a]
                for b in range(5):
                    rab = [r for r in ra if r[c1] == b]
                    if not rab:
                        return False, (c0, c1)
                    cols = build_sliced_bitsets(rab, c1 + 1, k)
                    for c2 in range(c1 + 1, k - 3):
                        p2 = cols[c2]
                        if not all(p2):
                            return False, (c0, c1, c2)
                        for c3 in range(c2 + 1, k - 2):
                            p3 = [x & d for x in p2 for d in cols[c3]]
                            if not all(p3):
                                return False, (c0, c1, c2, c3)
                            for c4 in range(c3 + 1, k - 1):
                                p4 = [x & d for x in p3 for d in cols[c4]]
                                if not all(p4):
                                    return False, (c0, c1, c2, c3, c4)
                                for c5 in range(c4 + 1, k):
                                    m0, m1, m2, m3, m4 = cols[c5]
                                    for x in p4:
                                        if not (
                                            (x & m0)
                                            and (x & m1)
                                            and (x & m2)
                                            and (x & m3)
                                            and (x & m4)
                                        ):
                                            return False, (c0, c1, c2, c3, c4, c5)
    return True, None


def verify_exhaustive(rows: list[tuple[int, ...]], t: int, k: int, v: int) -> tuple[bool, tuple[int, ...] | None]:
    if t == 4 and v == 5:
        return verify_4_5_agl_exact(rows, k)
    if t == 6 and v == 5:
        return verify_6_5_agl_exact(rows, k)
    raise ValueError(f"Unsupported parameters (t={t}, v={v})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify all quinary covering arrays in arrays/index.json.")
    parser.add_argument(
        "--unreduced-all",
        action="store_true",
        help="Also run full direct unreduced 5^t verification on every array (slower for t=6).",
    )
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent
    idx_path = root / "arrays" / "index.json"
    meta = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = meta["arrays"]

    t_all = time.perf_counter()
    print(f"Verifying {len(entries)} quinary covering arrays from {idx_path.name}...")
    first_rows_by_tv: dict[tuple[int, int], tuple[list[tuple[int, ...]], int, int, int, str]] = {}

    for entry in entries:
        fpath = root / entry["file"]
        digest = hashlib.sha256(fpath.read_bytes()).hexdigest()
        if digest != entry["sha256"]:
            print(f"[FAIL] SHA-256 mismatch on {entry['file']}", file=sys.stderr)
            return 1

        rows = load_array(fpath)
        N, t, k, v = entry["N"], entry["t"], entry["k"], entry["v"]
        if v != 5:
            print(f"[FAIL] Unexpected alphabet v={v}", file=sys.stderr)
            return 1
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
        if N % 20 != 5:
            print(f"[FAIL] {entry['name']}: N={N} does not satisfy N == 5 (mod 20)", file=sys.stderr)
            return 1

        if math.comb(k, t) != entry["t_subsets"] or math.comb(k, t) * (v ** t) != entry["required_tuples"]:
            print(f"[FAIL] {entry['name']}: index.json tuple count mismatch", file=sys.stderr)
            return 1

        agl_ok = check_agl5_invariance(rows)
        if not agl_ok or agl_ok != entry["agl_invariant"]:
            print(f"[FAIL] {entry['name']}: AGL(1, F_5) invariance check failed", file=sys.stderr)
            return 1

        t0 = time.perf_counter()
        ok, missing = verify_exhaustive(rows, t, k, v)
        dt = time.perf_counter() - t0
        if not ok:
            print(f"[FAIL] {entry['name']}: uncovered subset {missing}", file=sys.stderr)
            return 1

        extra_tag = ""
        if t == 4 and (args.unreduced_all or (t, v) not in first_rows_by_tv):
            t1 = time.perf_counter()
            ok_raw, miss_raw = verify_unreduced_direct_4_5(rows, k)
            dt_raw = time.perf_counter() - t1
            if not ok_raw:
                print(f"[FAIL] {entry['name']}: unreduced direct check failed at {miss_raw}", file=sys.stderr)
                return 1
            extra_tag = f" | unreduced={dt_raw:.2f}s"
        elif t == 6 and args.unreduced_all:
            t1 = time.perf_counter()
            ok_raw, miss_raw = verify_unreduced_direct_6_5(rows, k)
            dt_raw = time.perf_counter() - t1
            if not ok_raw:
                print(f"[FAIL] {entry['name']}: unreduced direct check failed at {miss_raw}", file=sys.stderr)
                return 1
            extra_tag = f" | unreduced={dt_raw:.2f}s"

        print(
            f"  [PASS] {entry['name']:19s} | {entry['t_subsets']:7d} subsets x {v**t:5d} = "
            f"{entry['required_tuples']:10d} tuples | const={const_rows} | AGL(1,F_5)=YES | {dt:.2f}s{extra_tag}"
        )
        if (t, v) not in first_rows_by_tv:
            first_rows_by_tv[(t, v)] = (rows, t, k, v, entry["name"])

    print("Running mandatory must-fail mutation controls...")
    for _, (rows, t, k, v, name) in sorted(first_rows_by_tv.items()):
        # Control 1: removing a single non-constant row must fail AGL(1, F_5) closure
        non_const = [r for r in rows if len(set(r)) > 1]
        const_only = [r for r in rows if len(set(r)) == 1]
        if check_agl5_invariance(const_only + non_const[:-1]):
            print(f"[FAIL] Single-row mutation unexpectedly passed AGL closure on {name}!", file=sys.stderr)
            return 1

        # Control 2: removing one complete 20-row AGL(1, F_5) orbit preserves AGL closure but breaks coverage
        seed_row = non_const[-1]
        orbit_set = {
            tuple((a * x + b) % 5 for x in seed_row)
            for a in (1, 2, 3, 4)
            for b in (0, 1, 2, 3, 4)
        }
        if len(orbit_set) != 20:
            print(f"[FAIL] Unexpected non-constant orbit size {len(orbit_set)} != 20 on {name}", file=sys.stderr)
            return 1
        reduced = [r for r in rows if r not in orbit_set]
        if not check_agl5_invariance(reduced):
            print(f"[FAIL] Orbit-removed mutant lost AGL closure on {name}", file=sys.stderr)
            return 1
        ok_mut, missing_mut = verify_exhaustive(reduced, t, k, v)
        if ok_mut:
            print(f"[FAIL] Must-fail orbit mutation control unexpectedly passed on {name}!", file=sys.stderr)
            return 1
        print(
            f"  [MUTATION PASS] {name}: removing 1 row breaks AGL(1,F_5); removing 1 complete "
            f"20-row orbit preserves AGL(1,F_5) and detects uncovered subset {missing_mut}"
        )

    print(f"ALL {len(entries)} COVERING ARRAYS AND MUTATION CONTROLS VERIFIED EXACTLY ({time.perf_counter() - t_all:.2f}s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
