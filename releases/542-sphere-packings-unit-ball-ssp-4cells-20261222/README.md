# New Exact Rational 3D Equal-Spheres-in-Unit-Ball Packing Lower Bounds (4 Packomania SSP Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25525603.svg)](https://doi.org/10.5281/zenodo.25525603)

Verified lower-bound certificates improving live `packomania.com/ssp/ssp.html` records for packing `N` equal 3D spheres of radius `r` inside the unit 3-ball `||x||_2 <= 1`:

| N | Previous Best | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 234 | 0.135708941417 | **0.135716469993** | **+0.0000075286** |
| 259 | 0.131484524866 | **0.131495161584** | **+0.0000106367** |
| 262 | 0.130974076930 | **0.130975158950** | **+0.0000010820** |
| 285 | 0.127804094630 | **0.127805509553** | **+0.0000014149** |

## Independent Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and certified radius `r` are verified in exact `fractions.Fraction` arithmetic against `||x_i||^2 <= (1-r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
