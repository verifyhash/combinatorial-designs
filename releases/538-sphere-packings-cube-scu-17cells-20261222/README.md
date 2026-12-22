# New Exact Rational 3D Spheres-in-Unit-Cube Packing Lower Bounds (17 Packomania SCU Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25510712.svg)](https://doi.org/10.5281/zenodo.25510712)

Exact rational lower-bound certificates improving live `packomania.com/scu/scu.html` records for packing `N` equal 3D spheres of radius `r` inside the unit cube `[-1/2, 1/2]^3`:

| N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|
| 450 | 0.068656115698 | **0.068694076225** | **+0.0000379605** |
| 451 | 0.068652025283 | **0.068670097090** | **+0.0000180718** |
| 452 | 0.068514733158 | **0.068579089096** | **+0.0000643559** |
| 453 | 0.068501677443 | **0.068510114519** | **+0.0000084371** |
| 454 | 0.068485838454 | **0.068492701713** | **+0.0000068633** |
| 456 | 0.068175596188 | **0.068185773038** | **+0.0000101769** |
| 457 | 0.068045164275 | **0.068181897041** | **+0.0001367328** |
| 458 | 0.067901135447 | **0.068150233318** | **+0.0002490979** |
| 459 | 0.067900929693 | **0.068131410656** | **+0.0002304810** |
| 460 | 0.067901237806 | **0.068072696600** | **+0.0001714588** |
| 461 | 0.067904350930 | **0.068053237445** | **+0.0001488865** |
| 462 | 0.067900744744 | **0.068021899434** | **+0.0001211547** |
| 463 | 0.067898631737 | **0.067963039072** | **+0.0000644073** |
| 464 | 0.067898631737 | **0.067942715437** | **+0.0000440837** |
| 465 | 0.067898259020 | **0.067924923180** | **+0.0000266642** |
| 466 | 0.067898252119 | **0.067900170347** | **+0.0000019182** |
| 467 | 0.067898252119 | **0.067900337341** | **+0.0000020852** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are verified in exact `fractions.Fraction` arithmetic against `|x_{i,k}| <= 1/2 - r` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
