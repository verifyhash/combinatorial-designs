# New Exact Rational Inv-Sqrt Circle-in-Square Packing Lower Bounds (6 Packomania CSQS Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25525882.svg)](https://doi.org/10.5281/zenodo.25525882)

Verified lower-bound certificates improving live `packomania.com/csqs/csqs.html` records for packing `N` circles of radii `r_k = R / sqrt(k)` (`k = 1..N`) inside the unit square `[-1/2, 1/2]^2`:

| N | Previous Best | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 62 | 0.244690600221 | **0.244949050740** | **+0.0002584505** |
| 75 | 0.240535247836 | **0.240587379227** | **+0.0000521314** |
| 79 | 0.239345824914 | **0.239523949744** | **+0.0001781248** |
| 89 | 0.237064978534 | **0.237109585453** | **+0.0000446069** |
| 96 | 0.235565642816 | **0.235649418961** | **+0.0000837761** |
| 97 | 0.235257043373 | **0.235649418961** | **+0.0003923756** |

## Independent Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate (ordered smallest-first, `k = N..1`) and certified scale `R` are verified in exact `fractions.Fraction` arithmetic via squared-inequality elimination with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus negative mutation controls.
