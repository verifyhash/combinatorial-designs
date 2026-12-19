# Improved Covering Design Upper Bounds: C(30,12,3)<=29

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25420318.svg)](https://doi.org/10.5281/zenodo.25420318)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(30, 12, 3)` | `[25, 30]` | **`[25, 29]`** (`-1`) | `4,060` | JCD article, 1996-11-14 17:08:00 | `designs/C_30_12_3_M29.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
