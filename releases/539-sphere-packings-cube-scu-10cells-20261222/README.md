# New Exact Rational 3D Spheres-in-Unit-Cube Packing Lower Bounds (10 Packomania SCU Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25511047.svg)](https://doi.org/10.5281/zenodo.25511047)

Exact rational lower-bound certificates improving live `packomania.com/scu/scu.html` records for packing `N` equal 3D spheres of radius `r` inside the unit cube `[-1/2, 1/2]^3`:

| N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 264 | 0.081426305401 | **0.081464483473** | **+0.0000381781** |
| 265 | 0.081426324492 | **0.081464195721** | **+0.0000378712** |
| 266 | 0.081368061514 | **0.081463266745** | **+0.0000952052** |
| 267 | 0.081367530069 | **0.081421228351** | **+0.0000536983** |
| 379 | 0.072640891040 | **0.072644298047** | **+0.0000034070** |
| 380 | 0.072625936768 | **0.072626773194** | **+0.0000008364** |
| 506 | 0.065968074965 | **0.065970575602** | **+0.0000025006** |
| 539 | 0.065307667610 | **0.065368990550** | **+0.0000613229** |
| 551 | 0.064848646558 | **0.064937441209** | **+0.0000887947** |
| 553 | 0.064681759475 | **0.064683294487** | **+0.0000015350** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are verified in exact `fractions.Fraction` arithmetic against `|x_{i,k}| <= 1/2 - r` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
