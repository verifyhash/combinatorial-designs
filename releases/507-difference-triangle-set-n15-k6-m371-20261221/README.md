# New Difference Triangle Set Upper Bound: m(15, 6) <= 371

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25498858.svg)](https://doi.org/10.5281/zenodo.25498858)

Verified constructive upper bound for the Difference Triangle Set scope function `m(n, k)` at `(n, k) = (15, 6)`:

| Parameter | Previous Best | New Upper Bound | Improvement | Distinct Differences |
|---|---:|---:|---:|---:|
| `m(15, 6)` | 372 (Dec 19, 2026) / 373 (JCD 2026) | **371** | **-1** / **-2** | 315 |

## Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_dts.py
```

## References

- Shehadeh, Kingsford, Kschischang, *J. Combin. Des.* 34 (2026), 37–50 (`arXiv:2502.19517v2`).
- `fly-ctrl/difference-triangle-bounds` (Dec 19, 2026).
