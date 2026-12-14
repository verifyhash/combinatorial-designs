#!/usr/bin/env python3
"""
Standalone Zero-Dependency Exhaustive Verifier for Strength-3 Composite-Alphabet
Covering Arrays CA(N; 3, k, v) (v in {10, 12, 14, 20}).

Checks performed on every array in arrays/index.json:
  1. SHA-256 digest matches arrays/index.json.
  2. Exact dimensions (N rows, k columns) and symbol range 0 <= x < v.
  3. Exact exhaustive strength-3 coverage: every one of the C(k, 3) column
     triples covers all v^3 ordered symbol 3-tuples at least once.
  4. Strict improvement over recorded live baseline N < live_best_N.
  5. Fail-closed mutation controls:
     (a) Deleting row 0 MUST expose >= 1 uncovered 3-tuple.
     (b) Corrupting entry (0, k-1) MUST expose >= 1 uncovered 3-tuple.
"""
import hashlib
import json
import pathlib
import sys
import time


def parse_array(path: pathlib.Path, expected_N: int, expected_k: int, v: int):
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, 1):
            s = raw.strip()
            if not s or s.startswith("#"):
                continue
            vals = [int(tok) for tok in s.split()]
            if len(vals) != expected_k:
                raise ValueError(f"{path.name} line {line_no}: expected {expected_k} cols, got {len(vals)}")
            for x in vals:
                if x < 0 or x >= v:
                    raise ValueError(f"{path.name} line {line_no}: symbol {x} out of [0, {v - 1}]")
            rows.append(vals)
    if len(rows) != expected_N:
        raise ValueError(f"{path.name}: expected {expected_N} rows, got {len(rows)}")
    return rows


def check_strength3_exhaustive(rows, k: int, v: int):
    """Return (True, None) iff all C(k, 3) triples cover all v^3 tuples."""
    cols = [[row[c] for row in rows] for c in range(k)]
    v2 = v * v
    v2_cols = [[x * v2 for x in col] for col in cols]
    target = v * v * v
    add = int.__add__
    for i in range(k):
        ci_v = [x * v for x in cols[i]]
        for j in range(i + 1, k):
            p_ij = list(map(add, ci_v, cols[j]))
            for l in range(j + 1, k):
                if len(set(map(add, p_ij, v2_cols[l]))) != target:
                    return False, (i, j, l)
    return True, None


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx_path = root / "arrays" / "index.json"
    data = json.loads(idx_path.read_text(encoding="utf-8"))
    entries = data["arrays"]
    t_start = time.time()

    total_triples = 0
    for e in entries:
        t0 = time.time()
        fpath = root / e["file"]
        sha = hashlib.sha256(fpath.read_bytes()).hexdigest()
        if sha != e["sha256"]:
            print(f"[FAIL] SHA-256 mismatch for {e['file']}: got {sha}, expected {e['sha256']}")
            return 1

        N, k, v = int(e["N"]), int(e["k"]), int(e["v"])
        if int(e["t"]) != 3:
            print(f"[FAIL] Expected t=3 for {e['id']}")
            return 1
        if N >= int(e["live_best_N"]):
            print(f"[FAIL] {e['id']}: N={N} does not strictly beat live_best_N={e['live_best_N']}")
            return 1

        rows = parse_array(fpath, N, k, v)
        ok, bad = check_strength3_exhaustive(rows, k, v)
        if not ok:
            print(f"[FAIL] {e['id']}: uncovered 3-tuple on columns {bad}")
            return 1

        # Mutation control 1: deleting row 0 must fail
        ok_del, bad_del = check_strength3_exhaustive(rows[1:], k, v)
        if ok_del:
            print(f"[FAIL] {e['id']}: mutation control (delete row 0) unexpectedly passed!")
            return 1

        # Mutation control 2: corrupting entry (0, k-1) must fail
        mut_rows = [list(rows[0])] + rows[1:]
        mut_rows[0][k - 1] = (mut_rows[0][k - 1] + 1) % v
        ok_cor, bad_cor = check_strength3_exhaustive(mut_rows, k, v)
        if ok_cor:
            print(f"[FAIL] {e['id']}: mutation control (corrupt entry (0, {k-1})) unexpectedly passed!")
            return 1

        triples = k * (k - 1) * (k - 2) // 6
        total_triples += triples
        dt = time.time() - t0
        print(
            f"[PASS] {e['id']:18s} | CA({N:5d}; 3, {k:2d}, {v:2d}) | "
            f"C(k,3)={triples:4d} x {v**3:4d} tuples 100% covered | "
            f"vs live {e['live_best_N']:5d} ({e['delta_vs_live']:+4d}) | "
            f"mut_del={bad_del} mut_cor={bad_cor} | {dt:.2f}s"
        )

    elapsed = time.time() - t_start
    print(
        f"\nVERIFIED ALL {len(entries)}/{len(entries)} PARETO-FRONTIER ARRAYS "
        f"({data['strict_record_count']} strict live table records, {total_triples:,} column triples exhaustively checked, "
        f"{2 * len(entries)}/{2 * len(entries)} mutation controls caught) in {elapsed:.2f}s!"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
