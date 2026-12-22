# New Exact Rational 5D Equal-Sphere Packing Lower Bounds (4 Packomania HSP5 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25509210.svg)](https://doi.org/10.5281/zenodo.25509210)

Exact rational lower-bound certificates improving live `packomania.com/hsp5/hsp5.html` records for packing `N` equal 5-dimensional spheres of radius `r` inside the unit 5-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 5 | 235 | 0.244838695233 | **0.244845426461** | **+0.0000067312** |
| 5 | 240 | 0.243872013593 | **0.243873972197** | **+0.0000019586** |
| 5 | 272 | 0.238819695531 | **0.238826963814** | **+0.0000072683** |
| 5 | 285 | 0.237773241240 | **0.237777775586** | **+0.0000045343** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
