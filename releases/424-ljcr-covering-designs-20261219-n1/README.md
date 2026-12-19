# Improved Covering Design Upper Bounds: C(34,11,3)<=50

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25429975.svg)](https://doi.org/10.5281/zenodo.25429975)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(34, 11, 3)` | `[44, 51]` | **`[44, 50]`** (`-1`) | `5,984` | ['51', 'Private tools', 'Jan de Heer and Steve Muir', '2009-02-02 13:32:39'] | `designs/C_34_11_3_M50.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
