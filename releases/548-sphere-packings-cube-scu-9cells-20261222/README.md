# New Exact Rational 3D Spheres-in-Unit-Cube Packing Lower Bounds (9 Packomania SCU Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25527614.svg)](https://doi.org/10.5281/zenodo.25527614)

Exact rational lower-bound certificates improving live `packomania.com/scu/scu.html` records for packing `N` equal 3D spheres of radius `r` inside the unit cube `[-1/2, 1/2]^3`:

| N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 501 | 0.066066638399 | **0.066080657683** | **+0.0000140193** |
| 502 | 0.066032444723 | **0.066079184478** | **+0.0000467398** |
| 507 | 0.065945970535 | **0.065957837288** | **+0.0000118668** |
| 559 | 0.064079422310 | **0.064098938410** | **+0.0000195161** |
| 560 | 0.064072448172 | **0.064095717060** | **+0.0000232689** |
| 609 | 0.062446196809 | **0.062488152575** | **+0.0000419558** |
| 682 | 0.060313168969 | **0.060330442144** | **+0.0000172732** |
| 684 | 0.060227353034 | **0.060259062132** | **+0.0000317091** |
| 729 | 0.058821869381 | **0.058972634111** | **+0.0001507647** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are verified in exact `fractions.Fraction` arithmetic against `|x_{i,k}| <= 1/2 - r` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
