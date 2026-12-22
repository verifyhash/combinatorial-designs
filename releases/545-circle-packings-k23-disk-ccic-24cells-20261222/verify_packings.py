#!/usr/bin/env python3
"""Zero-dependency 80-digit conservative Decimal verifier for r_k = R * k^(-2/3) circles in unit disk."""
from __future__ import annotations
from decimal import Decimal, getcontext
import json
import pathlib

getcontext().prec = 80


def upper_cbrt(q: Decimal) -> Decimal:
    x = Decimal(str(float(q) ** (1.0 / 3.0)))
    for _ in range(12):
        x = (2 * x + q / (x * x)) / 3
    return x * (Decimal(1) + Decimal("1e-65"))


def upper_inv_k23(k: int) -> Decimal:
    return upper_cbrt(Decimal(1) / Decimal(k * k))


def load_pts(path: pathlib.Path, N: int) -> list[tuple[Decimal, Decimal]]:
    pts = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if not s:
            continue
        toks = s.split()
        if len(toks) == 2:
            pts.append((Decimal(toks[0]), Decimal(toks[1])))
    assert len(pts) == N, f"Expected {N} points, got {len(pts)}"
    return pts


def check_feasible(pts: list[tuple[Decimal, Decimal]], N: int, R: Decimal, w_up: list[Decimal]) -> bool:
    one = Decimal(1)
    eps = Decimal("1e-65")
    for idx, (x, y) in enumerate(pts):
        n2 = x * x + y * y
        r_hi = R * w_up[idx]
        lim = one - r_hi
        if lim < 0 or n2 > lim * lim * (one - eps):
            return False
    for i in range(N):
        xi, yi = pts[i]
        wi = w_up[i]
        for j in range(i + 1, N):
            dx = xi - pts[j][0]
            dy = yi - pts[j][1]
            d2 = dx * dx + dy * dy
            need = R * (wi + w_up[j])
            if d2 < need * need * (one + eps):
                return False
    return True


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "packings" / "index.json").read_text(encoding="utf-8"))
    for entry in idx["packings"]:
        N = int(entry["N"])
        pts = load_pts(root / "packings" / entry["file"], N)
        w_up = [upper_inv_k23(N - i) for i in range(N)]
        r_cert = Decimal(entry["certified_lb_12"])
        assert check_feasible(pts, N, r_cert, w_up), f"Decimal80 check failed for {entry['label']}"
        assert r_cert > Decimal(str(entry["baseline_r"])), f"Does not beat baseline for {entry['label']}"
        mut = list(pts)
        mut[0] = (mut[0][0] + Decimal("0.5"), mut[0][1])
        assert not check_feasible(mut, N, r_cert, w_up), f"Shift mutation failed for {entry['label']}"
        assert not check_feasible(pts, N, r_cert + Decimal("1e-8"), w_up), f"Radius mutation failed for {entry['label']}"
        print(
            f"[PASS] {entry['label']}: N={N}, exact_decimal80_pass=True, "
            f"R_lb12={entry['certified_lb_12']} > prev={entry['baseline_r']}, mutation FAIL",
            flush=True,
        )
    print(f"ALL {len(idx['packings'])}/{len(idx['packings'])} CONSERVATIVE 80-DIGIT DECIMAL CCIC CIRCLE PACKINGS VERIFIED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
