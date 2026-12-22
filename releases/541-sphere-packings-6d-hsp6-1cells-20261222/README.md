# New Exact Rational 6D Equal-Sphere Packing Lower Bounds (1 Packomania HSP6 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25511112.svg)](https://doi.org/10.5281/zenodo.25511112)

Exact rational lower-bound certificates improving live `packomania.com/hsp6/hsp6.html` records for packing `N` equal 6-dimensional spheres of radius `r` inside the unit 6-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 6 | 187 | 0.287904658978 | **0.288137692695** | **+0.0002330337** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
