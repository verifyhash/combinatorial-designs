#!/usr/bin/env python3
"""
Zero-Dependency Exact Verifier for (v, k, t) Covering Designs (La Jolla Covering Repository format).

For every covering design C(v, k, t) <= M in `designs/index.json`:
  1. Parses the standard 1-indexed LJCR `.txt` block file (one k-block per line).
  2. Verifies exact block count M, distinct blocks, exact block size k, and elements in {1..v}.
  3. Deterministically enumerates ALL C(v, t) t-subsets of {1..v} and verifies 100% coverage
     (zero sampling, zero uncovered t-subsets).
  4. Runs a negative mutation control: drops one block and confirms coverage check catches
     the resulting uncovered t-subsets (or flags a redundant block if 0).
"""
from __future__ import annotations

import itertools
import json
import math
import pathlib
import sys
import time


def check_design(v: int, k: int, t: int, blocks: list[tuple[int, ...]]) -> tuple[int, int]:
    total = math.comb(v, t)
    covered: set[tuple[int, ...]] = set()
    for blk in blocks:
        for sub in itertools.combinations(blk, t):
            covered.add(sub)
    return len(covered), total


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "designs" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["designs"]:
        t0 = time.time()
        v, k, t, M = int(entry["v"]), int(entry["k"]), int(entry["t"]), int(entry["M"])
        txt_path = root / entry["txt_file"]
        blocks: list[tuple[int, ...]] = []
        for raw in txt_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            nums = tuple(sorted(int(x) for x in line.split()))
            assert len(nums) == k, f"Block length {len(nums)} != {k}"
            assert len(set(nums)) == k, f"Duplicate element in block {nums}"
            assert all(1 <= x <= v for x in nums), f"Element out of range 1..{v} in {nums}"
            blocks.append(nums)
        assert len(blocks) == M, f"Block count {len(blocks)} != {M}"
        assert len(set(blocks)) == M, "Duplicate blocks found"

        cov, total = check_design(v, k, t, blocks)
        assert cov == total, f"C({v},{k},{t}) M={M}: only {cov}/{total} covered"

        # Negative mutation control: drop block 0 (try others if block 0 were ever redundant)
        mut_uncov = 0
        for drop_idx in range(min(M, 5)):
            c2, _ = check_design(v, k, t, blocks[:drop_idx] + blocks[drop_idx + 1 :])
            if c2 < total:
                mut_uncov = total - c2
                break
        assert mut_uncov > 0, "Mutation control failed: dropping any tested block left 0 uncovered"

        dt = time.time() - t0
        print(
            f"[PASS] C({v}, {k}, {t}) <= {M}: all {cov:,}/{total:,} {t}-subsets covered "
            f"(0 uncovered, mutation FAIL with {mut_uncov} uncovered, {dt:.2f}s)",
            flush=True,
        )

    print(f"ALL {len(idx['designs'])}/{len(idx['designs'])} COVERING DESIGNS EXHAUSTIVELY VERIFIED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
