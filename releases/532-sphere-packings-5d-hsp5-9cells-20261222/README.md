# New Exact Rational 5D Equal-Sphere Packing Lower Bounds (9 Packomania HSP5 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25508951.svg)](https://doi.org/10.5281/zenodo.25508951)

Exact rational lower-bound certificates improving live `packomania.com/hsp5/hsp5.html` records for packing `N` equal 5-dimensional spheres of radius `r` inside the unit 5-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 5 | 170 | 0.260058823847 | **0.260066652110** | **+0.0000078283** |
| 5 | 173 | 0.258885570473 | **0.259622142400** | **+0.0007365719** |
| 5 | 174 | 0.258594306850 | **0.258595566752** | **+0.0000012599** |
| 5 | 177 | 0.257413517898 | **0.257464813300** | **+0.0000512954** |
| 5 | 180 | 0.256745083763 | **0.256745685842** | **+0.0000006021** |
| 5 | 181 | 0.256552830819 | **0.256574339879** | **+0.0000215091** |
| 5 | 184 | 0.255746665288 | **0.255756697304** | **+0.0000100320** |
| 5 | 187 | 0.255400211295 | **0.255425139996** | **+0.0000249287** |
| 5 | 188 | 0.255338697097 | **0.255338868782** | **+0.0000001717** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
