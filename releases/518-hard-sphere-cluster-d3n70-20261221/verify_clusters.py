#!/usr/bin/env python3
"""Zero-dependency exact rational verifier for minimal-energy hard-sphere clusters."""
from __future__ import annotations
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
import json
import pathlib

getcontext().prec = 80


def check_cluster(pts: list[list[Fraction]], d: int) -> tuple[Fraction, Fraction]:
    n = len(pts)
    min_d2 = None
    sum_d2 = Fraction(0)
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            d2 = Fraction(0)
            for k in range(d):
                diff = pi[k] - pj[k]
                d2 += diff * diff
            if min_d2 is None or d2 < min_d2:
                min_d2 = d2
            sum_d2 += d2
    mean = [sum(p[k] for p in pts) / n for k in range(d)]
    m2_cen = Fraction(0)
    for p in pts:
        for k in range(d):
            diff = p[k] - mean[k]
            m2_cen += diff * diff
    m2_pair = sum_d2 / n
    assert m2_cen == m2_pair, f"Formula mismatch: {m2_cen} != {m2_pair}"
    return min_d2, m2_pair


def frac_ub_str(fr: Fraction, digits: int = 10) -> str:
    val = Decimal(fr.numerator) / Decimal(fr.denominator)
    q = Decimal(10) ** (-digits)
    return str(val.quantize(q, rounding=ROUND_CEILING))


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "clusters" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["clusters"]:
        obj = json.loads((root / "clusters" / entry["file"]).read_text(encoding="utf-8"))
        d = int(obj["d"])
        n = int(obj["n"])
        pts = [[Fraction(c) for c in row] for row in obj["points_exact_rational"]]
        assert len(pts) == n and all(len(row) == d for row in pts)
        min_d2, m2 = check_cluster(pts, d)
        assert min_d2 >= 4, f"Non-overlap failed for {entry['label']}: min_d2={float(min_d2)}"
        ub10 = frac_ub_str(m2, 10)
        assert Decimal(ub10) == Decimal(obj["new_certified_ub_10"]), (
            f"UB mismatch for {entry['label']}: {ub10} != {obj['new_certified_ub_10']}"
        )
        assert Decimal(ub10) < Decimal(str(obj["previous_record_m2"])), (
            f"Does not beat previous record for {entry['label']}"
        )
        # Negative mutation control: shrink slightly must break min_d2 >= 4
        shrink = Fraction(999999, 1000000)
        mut_pts = [[c * shrink for c in row] for row in pts]
        mut_min_d2, _ = check_cluster(mut_pts, d)
        assert mut_min_d2 < 4, f"Mutation control not caught for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: d={d}, n={n}, min_d2_exact>=4, "
            f"M2_ub10={ub10} < prev={obj['previous_record_m2']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['clusters'])}/{len(idx['clusters'])} EXACT RATIONAL HARD-SPHERE CLUSTERS VERIFIED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
