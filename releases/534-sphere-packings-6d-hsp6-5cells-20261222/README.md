# New Exact Rational 6D Equal-Sphere Packing Lower Bounds (5 Packomania HSP6 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25509579.svg)](https://doi.org/10.5281/zenodo.25509579)

Exact rational lower-bound certificates improving live `packomania.com/hsp6/hsp6.html` records for packing `N` equal 6-dimensional spheres of radius `r` inside the unit 6-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 6 | 129 | 0.304211781456 | **0.304226568424** | **+0.0000147870** |
| 6 | 135 | 0.301871495192 | **0.301889869973** | **+0.0000183748** |
| 6 | 136 | 0.301480400878 | **0.301490187363** | **+0.0000097865** |
| 6 | 150 | 0.296642116556 | **0.296654527050** | **+0.0000124105** |
| 6 | 152 | 0.296541787836 | **0.296547836669** | **+0.0000060488** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
