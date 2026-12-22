# New Exact Rational Inv-Sqrt Circle-in-Disk Packing Lower Bounds (4 Packomania CCIS Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25526189.svg)](https://doi.org/10.5281/zenodo.25526189)

Verified lower-bound certificates improving live `packomania.com/ccis/ccis.html` records for packing `N` circles of radii `r_k = R / sqrt(k)` (`k = 1..N`) inside the unit disk `x^2 + y^2 <= 1`:

| N | Previous Best | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 76 | 0.426290730296 | **0.426297383481** | **+0.0000066532** |
| 92 | 0.419553943941 | **0.419572382134** | **+0.0000184382** |
| 97 | 0.417423017002 | **0.417482038579** | **+0.0000590216** |
| 99 | 0.416650703753 | **0.416776062424** | **+0.0001253587** |

## Independent Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate (ordered smallest-first, `k = N..1`) and certified scale `R` are verified in exact `fractions.Fraction` arithmetic via squared-inequality elimination with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus negative mutation controls.
