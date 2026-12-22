# New Exact Rational 4D Equal-Sphere Packing Lower Bounds (13 Packomania HSP4 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25508554.svg)](https://doi.org/10.5281/zenodo.25508554)

Exact rational lower-bound certificates improving live `packomania.com/hsp4/hsp4.html` records for packing `N` equal 4-dimensional spheres of radius `r` inside the unit 4-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 4 | 152 | 0.221021348437 | **0.221050158659** | **+0.0000288102** |
| 4 | 159 | 0.218842806765 | **0.218852429547** | **+0.0000096228** |
| 4 | 160 | 0.218579353637 | **0.218601794465** | **+0.0000224408** |
| 4 | 163 | 0.217156240816 | **0.217157400825** | **+0.0000011600** |
| 4 | 169 | 0.2158232928636097264702310892092130836414 | **0.215840083992** | **+0.0000167911** |
| 4 | 170 | 0.215672640660 | **0.215697862113** | **+0.0000252215** |
| 4 | 171 | 0.2154434317162014287175703001404974384585 | **0.215483476390** | **+0.0000400447** |
| 4 | 172 | 0.215284383388 | **0.215287198195** | **+0.0000028148** |
| 4 | 176 | 0.213585914741 | **0.213594881648** | **+0.0000089669** |
| 4 | 182 | 0.2118915209092442981136470556026654595389 | **0.211960335948** | **+0.0000688150** |
| 4 | 185 | 0.211100268158 | **0.211100361272** | **+0.0000000931** |
| 4 | 188 | 0.210611032370 | **0.210612441896** | **+0.0000014095** |
| 4 | 199 | 0.207342429572 | **0.207344152263** | **+0.0000017227** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
