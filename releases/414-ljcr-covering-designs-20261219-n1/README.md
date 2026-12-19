# Improved Covering Design Upper Bounds: C(56,19,3)<=41

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25425327.svg)](https://doi.org/10.5281/zenodo.25425327)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(56, 19, 3)` | `[39, 42]` | **`[39, 41]`** (`-1`) | `27,720` | ['42', 'Private Tools', 'Jan de Heer and Steve Muir', '2010-03-10 14:43:14'] | `designs/C_56_19_3_M41.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
