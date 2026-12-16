# Quaternary conference matrix of order 58

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25297699.svg)](https://doi.org/10.5281/zenodo.25297699)

A **quaternary conference matrix** of order `n` is an `n x n` matrix `C` with entries in
`{0, 1, -1, i, -i}` such that

* every diagonal entry is `0`,
* every off-diagonal entry has modulus `1`, and
* `C C^* = (n - 1) I_n`, where `C^*` is the conjugate transpose.

This record contains an explicit quaternary conference matrix of order **58**
(`C C^* = 57 I_58`), given exactly over the Gaussian integers `Z[i]`.

## Result

| order `n` | quaternary conference matrix |
|---|---|
| 58 | **exists** (`matrices/C58.txt`) |

## Prior art

Live source: *Recent progress in the construction of Hadamard matrices*,
arXiv:2610.27175v3 (retrieved 2026-12-16), Table 3 "Ingredients of the recursive
constructions of Hadamard matrices", row "Quaternary conference":

* **Smallest open: 58.**

Orders 22 and 34 are recorded as known in the same source (Appendix B / Table 7).
Order 58 is listed there as the smallest order for which existence was undecided.
This record settles that cell affirmatively.

## Data

`matrices/C58.txt` -- 58 lines of 58 whitespace-separated tokens from
`{0, 1, -1, i, -i}`, row by row.

## Verification

```
python3 verify_quaternary_conference_58.py
```

Prints `[VERIFY PASS]` and exits `0` only if the matrix satisfies the definition
above with exact integer arithmetic (no floating point, no dependencies).
The script additionally runs fail-closed mutation tests: five corrupted copies of
the matrix must all be rejected.

## License

MIT -- see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T15:28:16Z`
- **Strongest Prior Published Record Checked:** R. Egan, I. Kotsireas, S. London, and P. O Cathain, 'Recent progress in the construction of Hadamard matrices', arXiv:2610.27175v3 (revised 13 Dec 2026), https://arxiv.org/html/2610.27175v3 — Table 3 ('Quaternary conference' row) and Table 7 list orders 22 and 34 (Hermitian, constructed in that paper), 66, 86, 118, 322, 430, 478, 526, 850 (plus classical Paley/Mathon/Seberry-Whiteman real symmetric families and H-I for skew Hadamard H), with smallest open order explicitly recorded as 58 (no real conference matrix of order 58 can exist since 57 = 3*19 is not a sum of two squares).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2610.27175
  - https://arxiv.org/html/2610.27175v3
  - https://arxiv.org/abs/2612.12658
  - https://arxiv.org/html/2612.12658v1
  - https://arxiv.org/abs/2608.16116
  - https://arxiv.org/abs/1409.5720
  - https://www.math74.com/Hadamard/
  - https://www.math74.com/Hadamard/Data/index.html
<!-- VERIFYHASH_PRIOR_ART_END -->
