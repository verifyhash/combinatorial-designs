# New Exact Rational 6D Equal-Sphere Packing Lower Bounds (8 Packomania HSP6 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25506718.svg)](https://doi.org/10.5281/zenodo.25506718)

Exact rational lower-bound certificates improving live `packomania.com/hsp6/hsp6.html` records for packing `N` equal 6-dimensional spheres of radius `r` inside the unit 6-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 6 | 64 | 0.3337005175412474079793132505291143688472 | **0.333700967895** | **+0.0000004504** |
| 6 | 88 | 0.321639064020 | **0.321648710158** | **+0.0000096461** |
| 6 | 148 | 0.2973742465613403423628488964025377257356 | **0.297383667983** | **+0.0000094214** |
| 6 | 157 | 0.295759353756 | **0.295764961666** | **+0.0000056079** |
| 6 | 200 | 0.2865911923080787662974547549155871510751 | **0.286591637234** | **+0.0000004449** |
| 6 | 201 | 0.285883779672 | **0.285894892350** | **+0.0000111127** |
| 6 | 202 | 0.285277362934 | **0.285330953674** | **+0.0000535907** |
| 6 | 212 | 0.2827261084014550324488486043885171486926 | **0.282758357775** | **+0.0000322494** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
