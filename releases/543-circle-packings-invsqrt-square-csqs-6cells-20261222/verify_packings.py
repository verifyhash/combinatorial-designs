#!/usr/bin/env python3
"""Zero-dependency exact rational Fraction verifier (ZERO sqrt, ZERO trig) for r_k = R / sqrt(k) circle packings."""
from __future__ import annotations
from fractions import Fraction
import json
import pathlib


def load_pts_frac(path: pathlib.Path, N: int) -> list[tuple[Fraction, Fraction]]:
    pts = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        toks = s.split()
        if len(toks) == 2:
            pts.append((Fraction(toks[0]), Fraction(toks[1])))
    assert len(pts) == N, f"Expected {N} points, got {len(pts)}"
    return pts


def check_feasible(pts: list[tuple[Fraction, Fraction]], mode: str, N: int, R: Fraction) -> bool:
    half = Fraction(1, 2)
    one = Fraction(1, 1)
    R2 = R * R
    R4 = R2 * R2
    for idx, (x, y) in enumerate(pts):
        k = N - idx
        if mode == "csqs":
            mx = half - abs(x)
            my = half - abs(y)
            if mx < 0 or my < 0 or mx * mx * k < R2 or my * my * k < R2:
                return False
        elif mode == "ccis":
            n2 = x * x + y * y
            if R2 > k or n2 > one:
                return False
            B = one + R2 / k - n2
            if B < 0 or B * B * k < 4 * R2:
                return False
        else:
            raise ValueError(mode)
    for i in range(N):
        xi, yi = pts[i]
        ki = N - i
        for j in range(i + 1, N):
            kj = N - j
            dx = xi - pts[j][0]
            dy = yi - pts[j][1]
            d2 = dx * dx + dy * dy
            A = d2 - R2 * Fraction(ki + kj, ki * kj)
            if A < 0 or A * A * (ki * kj) < 4 * R4:
                return False
    return True


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "packings" / "index.json").read_text(encoding="utf-8"))
    mode = idx["mode"]
    for entry in idx["packings"]:
        N = int(entry["N"])
        pts = load_pts_frac(root / "packings" / entry["file"], N)
        r_cert = Fraction(entry["certified_lb_12"])
        assert check_feasible(pts, mode, N, r_cert), f"Exact Fraction check failed for {entry['label']}"
        assert r_cert > Fraction(str(entry["baseline_r"])), f"Does not beat baseline for {entry['label']}"
        mut = list(pts)
        mut[0] = (mut[0][0] + Fraction(1, 2), mut[0][1])
        assert not check_feasible(mut, mode, N, r_cert), f"Shift mutation failed for {entry['label']}"
        assert not check_feasible(pts, mode, N, r_cert + Fraction(1, 10**8)), f"Radius mutation failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: N={N}, exact_zero_sqrt_pass=True, "
            f"R_lb12={entry['certified_lb_12']} > prev={entry['baseline_r']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['packings'])}/{len(idx['packings'])} EXACT RATIONAL {mode.upper()} CIRCLE PACKINGS VERIFIED (ZERO SQRT).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
