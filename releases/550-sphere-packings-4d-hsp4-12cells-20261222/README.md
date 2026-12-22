# New Exact Rational 4D Equal-Sphere Packing Lower Bounds (12 Packomania HSP4 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25529546.svg)](https://doi.org/10.5281/zenodo.25529546)

Exact rational lower-bound certificates improving live `packomania.com/hsp4/hsp4.html` records for packing `N` equal 4-dimensional spheres of radius `r` inside the unit 4-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 4 | 589 | 0.160137015392 | **0.160509783212** | **+0.0003727678** |
| 4 | 591 | 0.159993483136 | **0.160344166575** | **+0.0003506834** |
| 4 | 592 | 0.159954847855 | **0.160144844288** | **+0.0001899964** |
| 4 | 593 | 0.159871261626 | **0.160171157176** | **+0.0002998956** |
| 4 | 594 | 0.159819544694 | **0.160055462327** | **+0.0002359176** |
| 4 | 595 | 0.159740631620 | **0.160074657938** | **+0.0003340263** |
| 4 | 596 | 0.159687457192 | **0.159781990891** | **+0.0000945337** |
| 4 | 597 | 0.159597980452 | **0.159660330499** | **+0.0000623500** |
| 4 | 598 | 0.159432918428 | **0.159538018289** | **+0.0001050999** |
| 4 | 599 | 0.159341072685 | **0.159535693238** | **+0.0001946206** |
| 4 | 601 | 0.159103632311 | **0.159352380144** | **+0.0002487478** |
| 4 | 900 | 0.143772134858 | **0.143774366838** | **+0.0000022320** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
