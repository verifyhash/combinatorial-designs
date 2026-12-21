#!/usr/bin/env python3
"""Zero-dependency 80-digit Decimal verifier for complex projective line packings in C^d."""
from __future__ import annotations
from decimal import Decimal, ROUND_CEILING, getcontext
import json
import pathlib

getcontext().prec = 80


def load_complex_vecs(path: pathlib.Path, d: int, N: int) -> list[tuple[list[Decimal], list[Decimal]]]:
    nums: list[Decimal] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        for tok in s.replace(",", " ").split():
            nums.append(Decimal(tok))
    assert len(nums) == 2 * d * N, f"Expected {2*d*N} numbers, got {len(nums)}"
    vecs = []
    for i in range(N):
        re = nums[i * d:(i + 1) * d]
        im = nums[d * N + i * d:d * N + (i + 1) * d]
        nrm = (sum(x * x for x in re) + sum(y * y for y in im)).sqrt()
        assert nrm > 0, f"Zero vector {i}"
        vecs.append(([x / nrm for x in re], [y / nrm for y in im]))
    return vecs


def max_coherence(vecs: list[tuple[list[Decimal], list[Decimal]]], d: int) -> tuple[Decimal, tuple[int, int]]:
    N = len(vecs)
    best_s = Decimal(-1)
    wp = (0, 1)
    for i in range(N):
        ai, bi = vecs[i]
        for j in range(i + 1, N):
            aj, bj = vecs[j]
            re = sum(ai[k] * aj[k] + bi[k] * bj[k] for k in range(d))
            im = sum(ai[k] * bj[k] - bi[k] * aj[k] for k in range(d))
            s = re * re + im * im
            if s > best_s:
                best_s = s
                wp = (i, j)
    return best_s.sqrt(), wp


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "packings" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["packings"]:
        d, N = int(entry["d"]), int(entry["N"])
        vecs = load_complex_vecs(root / "packings" / entry["file"], d, N)
        max_norm_err = max(
            abs((sum(x * x for x in re) + sum(y * y for y in im)).sqrt() - Decimal(1))
            for re, im in vecs
        )
        assert max_norm_err < Decimal("1e-75"), f"Norm err too large: {max_norm_err}"
        mu, wp = max_coherence(vecs, d)
        ub12 = mu.quantize(Decimal("1e-12"), rounding=ROUND_CEILING)
        assert ub12 <= Decimal(entry["certified_ub_12"]), (
            f"UB mismatch for {entry['label']}: {ub12} > {entry['certified_ub_12']}"
        )
        assert ub12 < Decimal(entry["baseline_mu"]), (
            f"Does not beat baseline for {entry['label']}: {ub12} >= {entry['baseline_mu']}"
        )
        # Negative mutation control: nudge wp[0] toward wp[1] -> coherence must strictly increase
        i0, i1 = wp
        eps = Decimal("1e-4")
        mut = list(vecs)
        re0 = [vecs[i0][0][k] + eps * vecs[i1][0][k] for k in range(d)]
        im0 = [vecs[i0][1][k] + eps * vecs[i1][1][k] for k in range(d)]
        nrm = (sum(x * x for x in re0) + sum(y * y for y in im0)).sqrt()
        mut[i0] = ([x / nrm for x in re0], [y / nrm for y in im0])
        mu_mut, _ = max_coherence(mut, d)
        assert mu_mut > mu, f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: max_norm_err={max_norm_err:.2e}, "
            f"mu_ub12={ub12} < prev={entry['baseline_mu']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['packings'])}/{len(idx['packings'])} COMPLEX PROJECTIVE PACKINGS VERIFIED (80-DIGIT DECIMAL).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
