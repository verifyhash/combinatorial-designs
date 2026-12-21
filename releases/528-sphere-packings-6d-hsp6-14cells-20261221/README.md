# New Exact Rational 6D Equal-Sphere Packing Lower Bounds (14 Packomania HSP6 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25507376.svg)](https://doi.org/10.5281/zenodo.25507376)

Exact rational lower-bound certificates improving live `packomania.com/hsp6/hsp6.html` records for packing `N` equal 6-dimensional spheres of radius `r` inside the unit 6-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 6 | 171 | 0.291928338673 | **0.291935030425** | **+0.0000066918** |
| 6 | 184 | 0.288293076599 | **0.288299342845** | **+0.0000062662** |
| 6 | 185 | 0.288248311739 | **0.288264075721** | **+0.0000157640** |
| 6 | 186 | 0.287976695205 | **0.288243808119** | **+0.0002671129** |
| 6 | 187 | 0.287904658978 | **0.288134060940** | **+0.0002294020** |
| 6 | 188 | 0.287827561301 | **0.288137692695** | **+0.0003101314** |
| 6 | 189 | 0.287561933898 | **0.288006745679** | **+0.0004448118** |
| 6 | 190 | 0.287473021301 | **0.287800700879** | **+0.0003276796** |
| 6 | 191 | 0.287444914341 | **0.287703805257** | **+0.0002588909** |
| 6 | 192 | 0.287368759701 | **0.287444477075** | **+0.0000757174** |
| 6 | 213 | 0.282646823555 | **0.282652062521** | **+0.0000052390** |
| 6 | 246 | 0.278322075782 | **0.278346396444** | **+0.0000243207** |
| 6 | 251 | 0.277929371031 | **0.277933810517** | **+0.0000044395** |
| 6 | 257 | 0.277509677739 | **0.277516739591** | **+0.0000070619** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
