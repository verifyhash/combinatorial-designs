#!/usr/bin/env python3
"""Zero-dependency exact rational Fraction verifier (ZERO sqrt, ZERO trig) for 3D spheres in [-1/2, 1/2]^3."""
from __future__ import annotations
from fractions import Fraction
import json
import pathlib


def load_pts_frac(path: pathlib.Path, N: int) -> list[list[Fraction]]:
    pts = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        toks = s.replace(",", " ").split()
        if len(toks) == 1 and not pts:
            continue
        if len(toks) == 4:
            toks = toks[1:]
        assert len(toks) == 3, f"Expected 3 coords, got {toks}"
        pts.append([Fraction(t) for t in toks])
    assert len(pts) == N, f"Expected {N} points, got {len(pts)}"
    return pts


def check_exact_scu(pts: list[list[Fraction]], r: Fraction) -> bool:
    assert 0 <= r <= Fraction(1, 2)
    hi = Fraction(1, 2) - r
    lo = -hi
    lim_pair = 4 * r * r
    for xi in pts:
        for c in xi:
            if c < lo or c > hi:
                return False
    n = len(pts)
    for i in range(n):
        xi = pts[i]
        for j in range(i + 1, n):
            xj = pts[j]
            if (xi[0] - xj[0]) ** 2 + (xi[1] - xj[1]) ** 2 + (xi[2] - xj[2]) ** 2 < lim_pair:
                return False
    return True


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "packings" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["packings"]:
        N = int(entry["N"])
        pts = load_pts_frac(root / "packings" / entry["file"], N)
        r_cert = Fraction(entry["certified_lb_12"])
        assert check_exact_scu(pts, r_cert), f"Exact Fraction check failed for {entry['label']}"
        assert r_cert > Fraction(str(entry["baseline_r"])), f"Does not beat baseline for {entry['label']}"
        r_bad = r_cert * Fraction(10001, 10000)
        assert not check_exact_scu(pts, r_bad), f"Mutation control failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: N={N}, exact_zero_sqrt_pass=True, "
            f"r_lb12={entry['certified_lb_12']} > prev={entry['baseline_r']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['packings'])}/{len(idx['packings'])} EXACT RATIONAL 3D CUBE SPHERE PACKINGS VERIFIED (ZERO SQRT).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
