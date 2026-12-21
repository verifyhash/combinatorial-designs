# New Complex Projective Line Packing Upper Bounds (Game of Sloanes, 7 Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25506110.svg)](https://doi.org/10.5281/zenodo.25506110)

Verified coherence upper-bound certificates improving live `Game of Sloanes` (Jasper–King–Mixon, `CP^{d-1}`) records for packing `N` complex unit lines in `C^d` minimizing `mu = max_{i<j} |<u_i, u_j>|`:

| Space | N | Previous Best `mu` | New Certified Upper Bound | Drop |
|---|---:|---:|---:|---:|
| `C^5` (`CP^4`) | 47 | 0.5366069930 | **0.529191124567** | **-0.0074158684** |
| `C^5` (`CP^4`) | 48 | 0.5409714007 | **0.534966509327** | **-0.0060048914** |
| `C^5` (`CP^4`) | 49 | 0.5416412847 | **0.540442633319** | **-0.0011986514** |
| `C^5` (`CP^4`) | 50 | 0.5468615478039608257803693769485621811313 | **0.543437598281** | **-0.0034239495** |
| `C^6` (`CP^5`) | 40 | 0.4251124348 | **0.424600008307** | **-0.0005124265** |
| `C^6` (`CP^5`) | 41 | 0.4305498690 | **0.429396989276** | **-0.0011528797** |
| `C^16` (`CP^15`) | 80 | 0.2346257540668467557400305827515295784327 | **0.234603739378** | **-0.0000220147** |

## Independent 80-Digit Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_packings.py
```

Every vector is re-normalized in 80-digit `decimal.Decimal` (`|||u_i||_2 - 1| < 1e-75`), all `N(N-1)/2` pairwise Hermitian inner products are checked, `mu` is rounded strictly upward at the 12th decimal place, and a negative mutation control is executed.
