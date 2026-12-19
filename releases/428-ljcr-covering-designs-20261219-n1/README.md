# Improved Covering Design Upper Bounds: C(39,11,3)<=76

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25430888.svg)](https://doi.org/10.5281/zenodo.25430888)

## Summary

This release provides machine-verified explicit `(v, k, t)` covering designs strictly improving the published upper bounds in Dan Gordon's La Jolla Covering Repository (LJCR).

| Parameter | Previous LJCR Bounds | New Verified Bounds | Total `t`-Subsets | Previous LJCR Record | Witness File |
| --- | :---: | :---: | ---: | --- | --- |
| `C(39, 11, 3)` | `[68, 77]` | **`[68, 76]`** (`-1`) | `9,139` | ['77', '', 'Terenzio Lazzarotto', '2014-09-30 18:41:19'] | `designs/C_39_11_3_M76.txt` |

## Exact Independent Verification

Run the zero-dependency Python 3 verifier included in this release:

```bash
python3 verify_covering_designs.py
```

For each covering design `C(v, k, t) <= M`, `verify_covering_designs.py` parses the standard 1-indexed LJCR block file, checks block sizes and distinctness, deterministically verifies that **100% of all `C(v, t)` `t`-subsets are covered**, and executes a negative mutation control.

## License

MIT License — VerifyHash (`https://verifyhash.com`).
