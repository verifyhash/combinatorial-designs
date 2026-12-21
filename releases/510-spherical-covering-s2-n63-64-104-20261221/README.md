# New Exact Rational S^2 Spherical Covering Upper Bounds (N = 63, 64, 104)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25500116.svg)](https://doi.org/10.5281/zenodo.25500116)

Exact rational upper-bound certificates improving live MIT / Hardin–Sloane–Smith (`https://cohn.mit.edu/sloane/#cov`) records for covering the unit 2-sphere `S^2` with `N` congruent spherical caps:

| N | Previous Record | New Certified Upper Bound | Improvement | Hull Faces |
|---:|---|---:|---:|---:|
| 63 | 16.364768° (Henry Cohn (2026)) | **16.363558849577°** | **-0.0012091504°** | 122 |
| 64 | 16.1940191° (Hardin, Sloane, and Smith (1994)) | **16.177313044246°** | **-0.0167060558°** | 124 |
| 104 | 12.6710008° (Hardin, Sloane, and Smith (1994)) | **12.661729810833°** | **-0.0092709892°** | 204 |

## Exact Rational Verification

Every point `(x, y, z)` is stored as an exact rational triple satisfying `x^2 + y^2 + z^2 == 1` identically. Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_coverings.py
```

The verifier builds the exact 3D convex hull in `fractions.Fraction`, verifies all supporting halfspaces, checks closed oriented manifold topology, validates `cos^2(r_ub) <= min_f cos^2(r_f)` in 60-digit `decimal.Decimal`, and includes a negative mutation control.
