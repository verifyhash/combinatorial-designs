# Induced cycles of length n(2n-1)/3 in the n x n torus grid graph (OEIS A357358)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25235703.svg)](https://doi.org/10.5281/zenodo.25235703)

## Definition

For the torus grid graph `C_n x C_n` (vertices `Z_n x Z_n`, with `(i,j)` adjacent to
`(i+-1,j)` and `(i,j+-1)` modulo `n`), A357358 gives the number of vertices of a
longest *induced* cycle: a vertex subset whose induced subgraph is a single cycle,
i.e. every chosen vertex has exactly two chosen neighbours and the chosen vertices
are connected.

## Result

For every `n = 2 (mod 3)` the vertex set

```
V_n = { (i,j) in Z_n x Z_n  :  f_n[(j + 2i) mod n] = 1 },
f_n = (110)^k 10   with   n = 3k + 2   (length n, weight (2n-1)/3)
```

induces a single cycle of length `n * (2n-1)/3 = (2n^2 - n)/3`.

This is verified exactly in this dataset for all `n = 2 (mod 3)` with `5 <= n <= 50`,
giving

```
a(n) >= n(2n-1)/3
```

for those `n`. The witnesses are the files `graphs/torus_<n>.txt`.

| n | this dataset | live A357358 (retrieved 2026-12-15) |
|---|---|---|
| 5 | 15 | 15 (equal) |
| 8 | 40 | 40 (equal) |
| **11** | **77** | **73** |
| 14 | 126 | 126 (equal) |
| 17 | 187 | term absent |
| 20 | 260 | term absent |
| 23 | 345 | term absent |
| 26 | 442 | term absent |
| 29 | 551 | term absent |
| 32 | 672 | term absent |
| 35, 38, 41, 44, 47, 50 | 805, 950, 1107, 1276, 1457, 1650 | terms absent |

The live b-less data section of A357358 reads `a(3..14) = 6, 8, 15, 20, 28, 40, 48,
58, 73, 88, 104, 126`, so the published value `a(11) = 73` is contradicted by the
explicit 77-vertex induced cycle in `graphs/torus_11.txt`; the correct value
satisfies `a(11) >= 77`. For `n = 5, 8, 14` the construction attains the published
values exactly, and A357358's own upper bound `a(n) <= A357359(n) + 1` is consistent
with every entry above.

All witnesses obey the global edge count bound `3L <= 2n^2` with slack exactly
`2n^2 - 3L = n`.

## Verification

```
python3 verify_a357358.py
```

Re-reads every witness in `graphs/`, checks the exact degree-2 condition at every
chosen cell, checks single-component connectivity, checks the length equals
`n(2n-1)/3`, and runs four fail-closed mutation tests (cell deletion, cell
addition, a disconnected 2-regular set, and a valid cycle that must be accepted).
Prints `[VERIFY PASS]` and exits 0 only if every check succeeds.

## Data format

`graphs/torus_<n>.txt`: `n` lines of `n` characters, `X` = chosen vertex,
`.` = unchosen; row `i`, column `j` is vertex `(i,j)` of `C_n x C_n`.

## License

MIT, Copyright (c) 2026 VerifyHash.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T11:34:40Z`
- **Strongest Prior Published Record Checked:** Live OEIS A357358 (rev #18, Dec 14 2022, https://oeis.org/A357358 and https://oeis.org/A357358/b357358.txt) lists a(3..14) = 6, 8, 15, 20, 28, 40, 48, 58, 73, 88, 104, 126 (with a(11) = 73 contributed by Elijah Beregovsky, Dec 11 2022) and lists no terms for n >= 15; live OEIS A357359 (https://oeis.org/A357359) gives only asymptotic a(n) ~ 2*n^2/3 and upper bound a(n) <= (2*n^2-1)/3.
- **Live External Sources Checked:**
  - https://oeis.org/A357358
  - https://oeis.org/search?q=id:A357358&fmt=text
  - https://oeis.org/A357358/b357358.txt
  - https://oeis.org/A357359
  - https://oeis.org/A357357
  - https://oeis.org/A297669
  - https://oeis.org/A331968
  - https://oeis.org/A360915
<!-- VERIFYHASH_PRIOR_ART_END -->
