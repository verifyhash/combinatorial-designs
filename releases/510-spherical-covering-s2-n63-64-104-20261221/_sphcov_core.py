#!/usr/bin/env python3
"""Independent zero-dependency exact rational verifier for spherical coverings of S^2.

Given n points on S^2 (exact Fraction triples x/y/z with x^2+y^2+z^2 == 1, or floats
converted cleanly via exact rational stereographic projection onto S^2):
1. Builds the exact 3D convex hull using exact Fraction arithmetic (zero float drift).
2. Verifies:
   - Every point satisfies x^2 + y^2 + z^2 == 1 strictly.
   - All n points are distinct.
   - Every face outward normal N_f has N_f . p_i > 0 (origin strictly inside hull => r < 90 deg).
   - Every point p_m satisfies N_f . (p_m - p_i) <= 0 (exact supporting halfspace).
   - Every oriented edge (u, v) on the merged polygonal faces has its exact opposite (v, u)
     (closed manifold => radial projection tiles S^2 completely with zero gaps).
3. Computes exact rational min_f cos^2(r_f) = min_f (N_f . p_i)^2 / (N_f . N_f)
   (since every point on a spherical polygon face achieves its minimum dot product with
   the nearest generator at a Voronoi vertex = face circumcenter!).
4. Independently checks Decimal 60-digit cos^2(r_ub_deg) <= min_f cos^2(r_f).
5. Includes a built-in negative mutation control (rejects a tighter claimed bound).
"""
from fractions import Fraction
from decimal import Decimal, getcontext
import json, math, sys, os

getcontext().prec = 60


def dec_pi():
    # Machin's formula: pi/4 = 4*atan(1/5) - atan(1/239)
    def atan_inv(m):
        m2 = m * m
        t = Decimal(1) / Decimal(m)
        s = t
        k = 1
        while True:
            t = -t / m2
            term = t / (2 * k + 1)
            if term == 0:
                break
            s += term
            k += 1
        return s
    return Decimal(4) * (Decimal(4) * atan_inv(5) - atan_inv(239))


def dec_cos(x):
    x2 = x * x
    term = Decimal(1)
    s = term
    k = 1
    while True:
        term = -term * x2 / ((2 * k - 1) * (2 * k))
        if term == 0:
            break
        s += term
        k += 1
    return s


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def orient3d(a, b, c, d):
    return dot(cross(sub(b, a), sub(c, a)), sub(d, a))


def stereo_to_exact_s2(x, y, z, max_den=10**8):
    # Rotate away from north pole if z > 0.9
    flip = False
    if z > 0.9:
        z = -z
        flip = True
    nrm = math.sqrt(x * x + y * y + z * z)
    x, y, z = x / nrm, y / nrm, z / nrm
    u = Fraction(x / (1.0 - z)).limit_denominator(max_den)
    v = Fraction(y / (1.0 - z)).limit_denominator(max_den)
    s2 = u * u + v * v
    den = s2 + 1
    px = (2 * u) / den
    py = (2 * v) / den
    pz = (s2 - 1) / den
    if flip:
        pz = -pz
    assert px * px + py * py + pz * pz == 1
    return (px, py, pz)


def build_exact_hull_faces(pts):
    """Exact incremental 3D convex hull returning triangular faces (i, j, k) with outward normals."""
    n = len(pts)
    if n < 4:
        raise ValueError("Need at least 4 non-coplanar points")
    # Pick initial non-coplanar tetrahedron
    i0 = 0
    i1 = next(i for i in range(n) if pts[i] != pts[i0])
    i2 = next(i for i in range(n) if cross(sub(pts[i1], pts[i0]), sub(pts[i], pts[i0])) != (0, 0, 0))
    i3 = next(i for i in range(n) if orient3d(pts[i0], pts[i1], pts[i2], pts[i]) != 0)
    if orient3d(pts[i0], pts[i1], pts[i2], pts[i3]) > 0:
        i1, i2 = i2, i1
    faces = [
        (i0, i1, i2),
        (i0, i3, i1),
        (i0, i2, i3),
        (i1, i3, i2),
    ]
    used = {i0, i1, i2, i3}
    # Verify initial faces point outward from interior point (average of tet)
    cen = tuple(sum(pts[i][c] for i in (i0, i1, i2, i3)) / 4 for c in range(3))
    checked = []
    for a, b, c in faces:
        if orient3d(pts[a], pts[b], pts[c], cen) > 0:
            checked.append((a, c, b))
        else:
            checked.append((a, b, c))
    faces = checked

    for idx in range(n):
        if idx in used:
            continue
        p = pts[idx]
        vis = []
        keep = []
        for f in faces:
            a, b, c = f
            # strictly visible if point is strictly outside plane
            if dot(cross(sub(pts[b], pts[a]), sub(pts[c], pts[a])), sub(p, pts[a])) > 0:
                vis.append(f)
            else:
                keep.append(f)
        if not vis:
            continue
        # Horizon edges: directed edges (u, v) in vis whose opposite (v, u) is NOT in vis
        vis_edges = set()
        for a, b, c in vis:
            vis_edges.add((a, b))
            vis_edges.add((b, c))
            vis_edges.add((c, a))
        for (u, v) in vis_edges:
            if (v, u) not in vis_edges:
                keep.append((u, v, idx))
        faces = keep
        used.add(idx)
    return faces


def verify_covering(pts_frac, claimed_ub_deg=None, run_mutation=True):
    n = len(pts_frac)
    if len(set(pts_frac)) != n:
        return {"ok": False, "error": "duplicate points"}
    for i, p in enumerate(pts_frac):
        if p[0] * p[0] + p[1] * p[1] + p[2] * p[2] != 1:
            return {"ok": False, "error": f"point {i} not exact unit vector"}

    faces = build_exact_hull_faces(pts_frac)

    # Check manifold (every directed edge has its opposite)
    edge_cnt = {}
    for a, b, c in faces:
        for e in ((a, b), (b, c), (c, a)):
            edge_cnt[e] = edge_cnt.get(e, 0) + 1
    for (u, v), cnt in edge_cnt.items():
        if cnt != 1 or edge_cnt.get((v, u), 0) != 1:
            return {"ok": False, "error": f"non-manifold edge {(u, v)}"}

    # Check every face supports the whole hull and origin is strictly inside; compute exact min cos^2(r_f)
    min_cos2 = None
    worst_face = None
    for f in faces:
        a, b, c = f
        nf = cross(sub(pts_frac[b], pts_frac[a]), sub(pts_frac[c], pts_frac[a]))
        h = dot(nf, pts_frac[a])
        if h <= 0:
            return {"ok": False, "error": f"origin not strictly inside face {f}"}
        # Confirm every point lies on or behind supporting plane
        for m in range(n):
            if dot(nf, pts_frac[m]) > h:
                return {"ok": False, "error": f"face {f} violated by point {m}"}
        cos2 = (h * h) / dot(nf, nf)
        if min_cos2 is None or cos2 < min_cos2:
            min_cos2 = cos2
            worst_face = f

    # Convert exact min_cos2 to rigorous float/Decimal radius upper bound
    r_approx_deg = math.degrees(math.acos(math.sqrt(float(min_cos2))))
    pi = dec_pi()
    # Confirm r_ub_deg is strictly valid in 60-digit Decimal arithmetic
    if claimed_ub_deg is None:
        # Round up cleanly to 10 decimal places
        r_ub_dec = (Decimal(str(r_approx_deg)) + Decimal("1e-9")).quantize(Decimal("0.0000000001"))
    else:
        r_ub_dec = Decimal(str(claimed_ub_deg))

    def check_deg_valid(deg_val):
        rad = deg_val * pi / Decimal(180)
        c = dec_cos(rad)
        if c <= 0:
            return False
        lhs = c * c
        rhs = Decimal(min_cos2.numerator) / Decimal(min_cos2.denominator)
        return lhs <= rhs

    ub_ok = check_deg_valid(r_ub_dec)
    if not ub_ok:
        return {
            "ok": False,
            "error": f"claimed ub {r_ub_dec} too tight (approx exact {r_approx_deg:.12f})",
        }

    # Find tightest 12-decimal valid upper bound via binary search? Simple step-down from r_approx_deg + 1e-11
    tight_deg = Decimal(f"{r_approx_deg:.12f}")
    while not check_deg_valid(tight_deg):
        tight_deg += Decimal("1e-12")

    mut_caught = None
    if run_mutation:
        mut_deg = tight_deg - Decimal("1e-10")
        mut_caught = (not check_deg_valid(mut_deg))

    return {
        "ok": True,
        "n": n,
        "num_faces": len(faces),
        "worst_face": list(worst_face),
        "radius_deg_approx": r_approx_deg,
        "certified_ub_deg": str(tight_deg),
        "claimed_ub_deg": str(r_ub_dec),
        "mutation_caught": mut_caught,
    }


def load_pts_file(path, rational=False):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.replace(",", " ").split()
            if len(parts) == 1 and parts[0].isdigit():
                continue
            if len(parts) == 3:
                if rational or "/" in parts[0]:
                    pts.append((Fraction(parts[0]), Fraction(parts[1]), Fraction(parts[2])))
                else:
                    pts.append(stereo_to_exact_s2(float(parts[0]), float(parts[1]), float(parts[2])))
    return pts


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: verify_sphcov.py <pts_file> [claimed_ub_deg]")
        sys.exit(2)
    pts = load_pts_file(sys.argv[1])
    ub = sys.argv[2] if len(sys.argv) >= 3 else None
    res = verify_covering(pts, ub)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res.get("ok") else 1)
