#!/usr/bin/env python3
"""Zero-dependency exact verifier for covering designs C(v, k, t) <= M."""
from __future__ import annotations
import itertools
import json
import math
import pathlib


def verify_design(v: int, k: int, t: int, blocks: list[list[int]]) -> tuple[int, int]:
    for b in blocks:
        assert len(b) == k, f"Block size {len(b)} != {k}"
        assert len(set(b)) == k, "Duplicate point in block"
        assert all(0 <= x < v for x in b), f"Out-of-range point in block {b}"
    total = math.comb(v, t)
    covered: set[tuple[int, ...]] = set()
    for b in blocks:
        sb = sorted(b)
        for comb in itertools.combinations(sb, t):
            covered.add(comb)
    return len(covered), total


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "designs" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["designs"]:
        obj = json.loads((root / "designs" / entry["file"]).read_text(encoding="utf-8"))
        v, k, t, M = int(obj["v"]), int(obj["k"]), int(obj["t"]), int(obj["M"])
        blocks = obj["blocks_0based"]
        assert len(blocks) == M, f"Block count {len(blocks)} != {M}"
        cov, total = verify_design(v, k, t, blocks)
        assert cov == total, f"Incomplete covering for {entry['label']}: {cov}/{total}"
        assert M < int(obj["prev_ub"]), f"Does not beat previous UB for {entry['label']}"
        # Negative mutation control: drop the last block (if non-redundant, must lose coverage;
        # or shrink point range / mutate duplicate to confirm verifier rejects invalid blocks).
        mut_cov, _ = verify_design(v, k, t, blocks[:-1])
        if mut_cov == total:
            # Rare redundant block: verify dropping first point check catches mutation
            try:
                bad = [list(blocks[0])] + blocks[1:]
                bad[0][1] = bad[0][0]
                verify_design(v, k, t, bad)
            except AssertionError:
                mut_ok = True
            else:
                mut_ok = False
            assert mut_ok, f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: {M} blocks of size {k} on {v} points, "
            f"{cov}/{total} exact {t}-subsets covered (< prev_ub={obj['prev_ub']}), mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['designs'])}/{len(idx['designs'])} COVERING DESIGNS VERIFIED EXACTLY.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
