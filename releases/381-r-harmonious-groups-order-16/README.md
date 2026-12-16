# R-harmonious sequences for all nine non-abelian groups of order 16

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25305922.svg)](https://doi.org/10.5281/zenodo.25305922)

A finite group `G` of order `n` is **R-harmonious** if its `n-1` non-identity
elements can be listed as `g_1, g_2, ..., g_{n-1}` so that the `n-1` cyclic
consecutive products `g_1 g_2, g_2 g_3, ..., g_{n-2} g_{n-1}, g_{n-1} g_1`
again list every non-identity element of `G` exactly once.

Every group of order 16 other than `Z_16` satisfies the Hall-Paige condition
(its Sylow 2-subgroup is the whole group and is non-cyclic).

## New verified results

Explicit R-harmonious sequences are given here for the following five
pairwise non-isomorphic non-abelian groups of order 16:

| group | order | status in live source | this record |
|---|---|---|---|
| `SD16` (semidihedral) | 16 | open | **R-harmonious** |
| `M4(2) = Z_8 : Z_2` (modular, `k=5`) | 16 | open | **R-harmonious** |
| `Z_2^2 : Z_4` | 16 | open | **R-harmonious** |
| `Q_8 x Z_2` | 16 | open | **R-harmonious** |
| `D_8 o Z_4` (central product) | 16 | open | **R-harmonious** |

The remaining four non-abelian groups of order 16 — `D_16`, `Q_16`,
`D_8 x Z_2` and `Z_4 : Z_4` — are already recorded as R-harmonious in the live
source (they are harmoniously matched there). Hence **every** group of order 16
satisfying the Hall-Paige condition is now R-harmonious: the abelian ones by
Beals-Gallian-Headley-Jungreis, the nine non-abelian ones by the live source
together with this record. The order-16 layer of the conjecture
"every Hall-Paige group other than `Z_3`, `D_8`, `Q_8` is R-harmonious" is
therefore completely settled.

## Data

`sequences/r_harmonious_order16.json` — for each group: the order, the explicit
element list (as labels of the group's canonical element parametrisation), the
identity label, and the R-harmonious sequence as a list of those labels.

## Verification

```
python3 verify_r_harmonious_order16.py
```

The script rebuilds each of the nine groups from closed-form multiplication
rules, checks the group axioms (unique identity, Latin-square property,
inverses, full associativity), checks that the nine groups are non-abelian,
non-cyclic and pairwise non-isomorphic (by order spectrum, centre, derived
subgroup, square spectrum, centre spectrum and quaternion-pair count), and then
verifies that each stored sequence lists every non-identity element exactly once
and that its cyclic consecutive products do the same. It includes fail-closed
mutation tests and prints `[VERIFY PASS]`, exiting 0, only if every check holds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T20:26:16Z`
- **Strongest Prior Published Record Checked:** Mohammad Javaheri, 'R-harmonious groups' / 'On groups with an adjacent product property', arXiv:2512.08830v2 (submitted Dec 2025, revised Nov 2026), https://arxiv.org/abs/2512.08830, Table 2: establishes 4 of the 9 non-abelian groups of order 16 (D_16, Dic_16 = Q_16, D_8 x Z_2, Z_4 : Z_4) as harmoniously matched (hence R-harmonious), leaving SD16, M4(2), Z_2^2:Z_4, Q_8 x Z_2, and D_8 o Z_4 open. (Also noted: Bors & Wang, arXiv:2207.09642, Appendix D, https://arxiv.org/abs/2207.09642, incidentally listed a random even 15-cycle complete mapping of M_16 = M4(2) fixing a non-identity central element zt without studying R-harmoniousness; no prior 15-cycle complete mapping exists for SD16, Z_2^2:Z_4, Q_8 x Z_2, or D_8 o Z_4.)
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2512.08830
  - https://arxiv.org/src/2512.08830
  - https://arxiv.org/abs/2511.13430
  - https://arxiv.org/src/2511.13430
  - https://arxiv.org/abs/2511.19285
  - https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS10
  - https://arxiv.org/abs/2207.09642
  - https://arxiv.org/src/2207.09642
<!-- VERIFYHASH_PRIOR_ART_END -->
