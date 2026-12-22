# New Exact Rational 4D Equal-Sphere Packing Lower Bounds (3 Packomania HSP4 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25509631.svg)](https://doi.org/10.5281/zenodo.25509631)

Exact rational lower-bound certificates improving live `packomania.com/hsp4/hsp4.html` records for packing `N` equal 4-dimensional spheres of radius `r` inside the unit 4-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 4 | 205 | 0.206513183645 | **0.206531172015** | **+0.0000179884** |
| 4 | 218 | 0.203249406312 | **0.203259375299** | **+0.0000099690** |
| 4 | 232 | 0.200209656235 | **0.200220675697** | **+0.0000110195** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
