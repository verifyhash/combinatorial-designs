#!/usr/bin/env python3
"""Zero-dependency deterministic verifier for Difference Triangle Sets DTS(n, k)."""
from __future__ import annotations
import json
import pathlib
import sys


def verify_rulers(rulers: list[list[int]], n: int, k: int, scope_m: int) -> tuple[int, int]:
    assert len(rulers) == n, f"Expected {n} rulers, got {len(rulers)}"
    seen: set[int] = set()
    max_val = 0
    total_sum = 0
    for idx, r in enumerate(rulers):
        assert len(r) == k + 1, f"Ruler {idx} expected {k + 1} marks, got {len(r)}"
        assert r[0] == 0, f"Ruler {idx} must start at 0"
        for i in range(k):
            assert r[i] < r[i + 1], f"Ruler {idx} not strictly increasing at {i}"
        assert r[-1] <= scope_m, f"Ruler {idx} exceeds scope_M={scope_m}: {r[-1]}"
        max_val = max(max_val, r[-1])
        total_sum += r[-1]
        for i in range(len(r)):
            for j in range(i + 1, len(r)):
                d = r[j] - r[i]
                assert 1 <= d <= scope_m, f"Out-of-range diff {d}"
                assert d not in seen, f"Duplicate difference {d} in ruler {idx}"
                seen.add(d)
    expected = n * k * (k + 1) // 2
    assert len(seen) == expected, f"Expected {expected} distinct diffs, got {len(seen)}"
    assert max_val == scope_m, f"Reported scope_M={scope_m} != max mark {max_val}"
    return len(seen), total_sum


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "dts" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["sets"]:
        obj = json.loads((root / "dts" / entry["file"]).read_text(encoding="utf-8"))
        n, k, scope_m = int(obj["n"]), int(obj["k"]), int(obj["scope_M"])
        num_diffs, total_sum = verify_rulers(obj["rulers"], n, k, scope_m)
        # Negative mutation control: duplicate a mark difference
        bad = [row[:] for row in obj["rulers"]]
        bad[0][-1] = bad[0][-2]
        mut_ok = False
        try:
            verify_rulers(bad, n, k, scope_m)
        except AssertionError:
            mut_ok = True
        assert mut_ok, f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: {n} rulers, {k + 1} marks/ruler, "
            f"{num_diffs} strictly distinct diffs in [1, {scope_m}], sum={total_sum}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['sets'])}/{len(idx['sets'])} DIFFERENCE TRIANGLE SETS EXHAUSTIVELY VERIFIED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
