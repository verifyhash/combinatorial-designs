# New Exact Covering Design Upper Bounds C(v, k, t) (6 LJCR Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25504960.svg)](https://doi.org/10.5281/zenodo.25504960)

Exact covering design upper-bound certificates improving frozen March 2026 La Jolla Covering Repository (`dmgordo/LJCR`, Zenodo `10.5281/zenodo.10779736`) records for `C(v, k, t)`:

| Design | Previous `[LB, UB]` (Last Updated) | New Certified UB | Delta |
|---|---|---:|---:|
| `C(32, 19, 3)` | [9, 11] (2009-01-20 16:08:51) | **10** | **-1** |
| `C(53, 10, 2)` | [35, 37] (2008-11-25 22:54:04) | **36** | **-1** |
| `C(66, 12, 2)` | [37, 39] (2009-01-08 14:09:38) | **38** | **-1** |
| `C(71, 16, 2)` | [24, 27] (2009-01-08 21:14:37) | **26** | **-1** |
| `C(75, 17, 2)` | [23, 27] (2011-03-16 12:02:10) | **26** | **-1** |
| `C(76, 14, 2)` | [36, 39] (2009-01-08 20:56:24) | **38** | **-1** |

## Prior-Art Note

All records were checked against the frozen March 2026 `dmgordo/LJCR` archive (Zenodo `10.5281/zenodo.10779736`) and public web search. Note that `coveringrepository.com` was Cloudflare-gated at verification time and could not be queried automatically.

## Exact Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_designs.py
```

Every `t`-subset of `{0, ..., v-1}` is verified to appear in at least one `k`-element block, alongside block-size/range checks and a negative mutation control.
