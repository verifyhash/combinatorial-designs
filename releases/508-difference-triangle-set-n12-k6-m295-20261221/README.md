# New Difference Triangle Set Upper Bound: m(12, 6) <= 295

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25500006.svg)](https://doi.org/10.5281/zenodo.25500006)

Verified constructive upper bound for the Difference Triangle Set scope function `m(n, k)` at `(n, k) = (12, 6)`:

| Parameter | Previous Best | New Upper Bound | Improvement | Distinct Differences |
|---|---:|---:|---:|---:|
| `m(12, 6)` | 297 (Dec 19, 2026) / 298 (JCD 2026) | **295** | **-2** / **-3** | 252 |

## Verification

Run the bundled zero-dependency verifier (Python 3.10+):

```bash
python3 verify_dts.py
```

## References

- Shehadeh, Kingsford, Kschischang, *J. Combin. Des.* 34 (2026), 37–50 (`arXiv:2502.19517v2`).
- `fly-ctrl/difference-triangle-bounds` (Dec 19, 2026).
