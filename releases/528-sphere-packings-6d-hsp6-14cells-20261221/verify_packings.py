#!/usr/bin/env python3
"""Zero-dependency exact rational Fraction verifier (ZERO sqrt, ZERO trig) for d-ball sphere packings."""
from __future__ import annotations
from fractions import Fraction
import json
import pathlib


def load_pts_frac(path: pathlib.Path, d: int, N: int) -> list[list[Fraction]]:
    pts = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        toks = s.replace(",", " ").split()
        if len(toks) == 1 and not pts:
            continue
        if len(toks) == d + 1:
            toks = toks[1:]
        assert len(toks) == d, f"Expected {d} coords, got {toks}"
        pts.append([Fraction(t) for t in toks])
    assert len(pts) == N, f"Expected {N} points, got {len(pts)}"
    return pts


def check_exact_frac(pts: list[list[Fraction]], d: int, r: Fraction) -> bool:
    assert 0 <= r <= 1
    lim_wall = (Fraction(1) - r) ** 2
    lim_pair = 4 * r * r
    for xi in pts:
        if sum(c * c for c in xi) > lim_wall:
            return False
    n = len(pts)
    for i in range(n):
        xi = pts[i]
        for j in range(i + 1, n):
            xj = pts[j]
            if sum((xi[k] - xj[k]) ** 2 for k in range(d)) < lim_pair:
                return False
    return True


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "packings" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["packings"]:
        d, N = int(entry["d"]), int(entry["N"])
        pts = load_pts_frac(root / "packings" / entry["file"], d, N)
        r_cert = Fraction(entry["certified_lb_12"])
        assert check_exact_frac(pts, d, r_cert), f"Exact Fraction check failed for {entry['label']}"
        assert r_cert > Fraction(str(entry["baseline_r"])), f"Does not beat baseline for {entry['label']}"
        # Negative mutation control: inflating r by 10001/10000 must fail
        r_bad = r_cert * Fraction(10001, 10000)
        assert not check_exact_frac(pts, d, r_bad), f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: d={d}, N={N}, exact_zero_sqrt_pass=True, "
            f"r_lb12={entry['certified_lb_12']} > prev={entry['baseline_r']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['packings'])}/{len(idx['packings'])} EXACT RATIONAL {idx['packings'][0]['d']}D SPHERE PACKINGS VERIFIED (ZERO SQRT).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
