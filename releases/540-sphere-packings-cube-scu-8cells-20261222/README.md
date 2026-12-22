# New Exact Rational 3D Spheres-in-Unit-Cube Packing Lower Bounds (8 Packomania SCU Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25511078.svg)](https://doi.org/10.5281/zenodo.25511078)

Exact rational lower-bound certificates improving live `packomania.com/scu/scu.html` records for packing `N` equal 3D spheres of radius `r` inside the unit cube `[-1/2, 1/2]^3`:

| N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 300 | 0.077973429717 | **0.078009961401** | **+0.0000365317** |
| 301 | 0.077976106152 | **0.077979475062** | **+0.0000033689** |
| 302 | 0.077948392224 | **0.077953945583** | **+0.0000055534** |
| 303 | 0.077919970063 | **0.077920333391** | **+0.0000003633** |
| 323 | 0.076281229477 | **0.076283209607** | **+0.0000019801** |
| 446 | 0.069283715726 | **0.069288117675** | **+0.0000044019** |
| 447 | 0.069165552515 | **0.069165688881** | **+0.0000001364** |
| 449 | 0.068757559218 | **0.068757797607** | **+0.0000002384** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are verified in exact `fractions.Fraction` arithmetic against `|x_{i,k}| <= 1/2 - r` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
