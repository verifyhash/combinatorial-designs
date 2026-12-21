# New Exact Rational 5D Equal-Sphere Packing Lower Bounds (15 Packomania HSP5 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25508001.svg)](https://doi.org/10.5281/zenodo.25508001)

Exact rational lower-bound certificates improving live `packomania.com/hsp5/hsp5.html` records for packing `N` equal 5-dimensional spheres of radius `r` inside the unit 5-ball:

| d | N | Previous Best `r` | New Certified Lower Bound | Gain |
|---:|---:|---:|---:|---:|
| 5 | 191 | 0.255177954119 | **0.255212105433** | **+0.0000341513** |
| 5 | 192 | 0.255112899704 | **0.255156453909** | **+0.0000435542** |
| 5 | 195 | 0.254339746609 | **0.254368423410** | **+0.0000286768** |
| 5 | 196 | 0.253388750741 | **0.253428395137** | **+0.0000396444** |
| 5 | 197 | 0.253061025828 | **0.253133188843** | **+0.0000721630** |
| 5 | 198 | 0.252631329651 | **0.252922015409** | **+0.0002906858** |
| 5 | 199 | 0.252406848263 | **0.252808629387** | **+0.0004017811** |
| 5 | 200 | 0.252102964625 | **0.252662984131** | **+0.0005600195** |
| 5 | 201 | 0.251837066118 | **0.252301875716** | **+0.0004648096** |
| 5 | 202 | 0.251669151755 | **0.251767904569** | **+0.0000987528** |
| 5 | 213 | 0.249040219165 | **0.249045103372** | **+0.0000048842** |
| 5 | 214 | 0.248702787190 | **0.248709461273** | **+0.0000066741** |
| 5 | 263 | 0.239909481921 | **0.239917495947** | **+0.0000080140** |
| 5 | 264 | 0.239757430712 | **0.239769445804** | **+0.0000120151** |
| 5 | 265 | 0.239687464721 | **0.239687691987** | **+0.0000002273** |

## Exact Zero-`sqrt` Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every center coordinate and the certified radius `r` are parsed as exact `fractions.Fraction` values and verified against `||x_i||^2 <= (1 - r)^2` and `||x_i - x_j||^2 >= 4r^2` with zero `sqrt`, zero trig, and zero floating-point arithmetic, plus a negative mutation control.
