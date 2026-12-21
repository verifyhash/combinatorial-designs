# New Exact Covering Design Upper Bounds C(v, k, t) (2 LJCR Cells)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25506485.svg)](https://doi.org/10.5281/zenodo.25506485)

Exact covering design upper-bound certificates improving frozen March 2026 La Jolla Covering Repository (`dmgordo/LJCR`, Zenodo `10.5281/zenodo.10779736`) records for `C(v, k, t)`:

| Design | Previous `[LB, UB]` (Last Updated) | New Certified UB | Delta |
|---|---|---:|---:|
| `C(47, 18, 3)` | [29, 34] (2017-10-26 12:01:45) | **33** | **-1** |
| `C(47, 21, 3)` | [18, 22] (2010-11-11 12:41:48) | **21** | **-1** |

## Prior-Art Note

All records were checked against the frozen March 2026 `dmgordo/LJCR` archive (Zenodo `10.5281/zenodo.10779736`) and public web search. Note that `coveringrepository.com` was Cloudflare-gated at verification time and could not be queried automatically.

## Exact Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_designs.py
```

Every `t`-subset of `{0, ..., v-1}` is verified to appear in at least one `k`-element block, alongside block-size/range checks and a negative mutation control.
