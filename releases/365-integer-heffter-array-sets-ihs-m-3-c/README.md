# Integer Heffter array sets IHS(5,3;4) and IHS(7,3;3)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25278267.svg)](https://doi.org/10.5281/zenodo.25278267)

## Definition

An **integer Heffter array set** `IHS(m,n;c)` (Morini & Pellegrini, Definition 1.4)
is a collection of `c` arrays of size `m x n` such that

* the entries are the elements of a set `Omega` of integers with `{Omega,-Omega}`
  a partition of `{+-1, +-2, ..., +-mnc}` — equivalently, the absolute values of
  all entries are exactly `1, 2, ..., mnc`, each occurring once;
* every element of `Omega` occurs exactly once, in a unique array;
* in every array, the sum of the entries in each row and in each column is `0`.

Necessary conditions: `m, n >= 3` and `mnc = 0, 3 (mod 4)`.

## New verified configurations

| m | n | c | support | status |
|---|---|---|---------|--------|
| 5 | 3 | 4 | {1,...,60} | **constructed (this dataset)** |
| 7 | 3 | 3 | {1,...,63} | **constructed (this dataset)** |

Both parameter sets satisfy the hypotheses of Problem 1 of arXiv:2510.08302
(`n = 3`, `m` odd, `gcd(m,3) = 1`, `mc = 0,1 (mod 4)`, `c >= 2`).

## Prior art

Live source: *An update on the existence of integer Heffter arrays*,
Morini & Pellegrini, arXiv:2510.08302v1 (retrieved 2026-12-16).

Its Theorem B establishes the existence of an `IHS(m,n;c)` for
(1) `m,n` even; (2) `m = 0 (mod 4)`, `n` odd; (3) `m = 2 (mod 4)`, `n >= 7` odd;
(4) `m,n >= 7` odd. None of these cases covers `n = 3` with `m` odd, and the
paper's Problem 1 asks explicitly for an `IHS(m,3;c)` for every `c >= 1` and every
odd `m` with `gcd(m,3) = 1` and `mc = 0,1 (mod 4)`. For `c = 1` an `IHS(m,3;1)`
is a tight integer Heffter array and is known. The two parameter sets above have
`c >= 2` and are, to our knowledge, the first explicitly recorded members of the
Problem 1 family.

## Verification

```
python3 verify_ihs_m3c.py
```

Prints `[VERIFY PASS]` and exits 0 only if every array in `designs/` satisfies the
full definition (support exactly `{1,...,3mc}` with one entry per absolute value,
each occurring in a unique array, and all row and column sums equal to `0`), and
if four fail-closed mutations of a design are rejected.

## Data

`designs/ihs_<m>_3_<c>.json` — JSON object `{"m":m, "n":3, "c":c, "arrays":[...]}`
where `arrays[j]` is the `j`-th `m x 3` array given as a list of rows of signed
integers.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T08:50:17Z`
- **Strongest Prior Published Record Checked:** Morini & Pellegrini, 'An update on the existence of integer Heffter arrays' (arXiv:2510.08302v1, Oct 2025, https://arxiv.org/abs/2510.08302), building on Pellegrini & Traetta (J. Combin. Des. 33, 2025, https://arxiv.org/abs/2407.15183, https://doi.org/10.1002/jcd.21983): Theorem B proves IHS(m,n;c) exists for (1) m,n even, (2) m=0 (mod 4) and n odd, (3) m=2 (mod 4) and n>=7 odd, (4) m,n>=7 odd; Problem 1 explicitly leaves open constructing IHS(m,3;c) for odd m with gcd(m,3)=1, mc=0,1 (mod 4), with only c=1 (tight integer Heffter arrays) previously known and no c>=2 instances recorded in subsequent 2025-2026 arXiv or Crossref literature.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2510.08302
  - https://arxiv.org/html/2510.08302v1
  - https://arxiv.org/abs/2407.15183
  - https://doi.org/10.1002/jcd.21983
  - https://export.arxiv.org/api/query?search_query=all:Heffter&sortBy=submittedDate&sortOrder=descending&max_results=20
  - https://api.crossref.org/works?query.title=Heffter&sort=published&order=desc&rows=20
<!-- VERIFYHASH_PRIOR_ART_END -->
