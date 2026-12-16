# A completely quasi-uniform nested Steiner quadruple system of order 22

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25271719.svg)](https://doi.org/10.5281/zenodo.25271719)

## Definitions

A **Steiner quadruple system** SQS(v) is a pair (V, B) with |V| = v and B a set of
4-subsets (*blocks*) of V such that every 3-subset of V lies in exactly one block.

A **nested SQS(v)** is an SQS(v) in which every block B is partitioned into two
unordered pairs, written {a, b | c, d}; these two pairs are the *nested pairs* of
the block. The **multiplicity** of a pair {x, y} is the number of blocks in which
it occurs as a nested pair.

A nested SQS(v) is **quasi-uniform** if the multiplicities of any two nested pairs
differ by at most one while not all are equal, and **completely quasi-uniform** if,
in addition, every pair in the 2-subsets of V occurs as a nested pair.

Necessary condition (Lu, arXiv:2509.06663v3, Thm. 2.6): if a completely
quasi-uniform nested SQS(v) exists then v ≡ 4 (mod 6) and every pair has
multiplicity (v−4)/6 or (v+2)/6.

## Result

For v = 22 the necessary condition forces each of the 231 pairs to have
multiplicity 3 or 4; counting the 2 · 385 = 770 nested-pair incidences forces
exactly 154 pairs of multiplicity 3 and 77 of multiplicity 4.

This repository contains an explicit **completely quasi-uniform nested SQS(22)**,
the first for this order.

| quantity | value |
|---|---|
| order v | 22 |
| blocks | 385 |
| triples covered, each exactly once | 1540 |
| pairs occurring as nested pairs | 231 / 231 |
| nested-pair multiplicities | 3 and 4 (= (v−4)/6, (v+2)/6) |
| multiplicity profile | 154 × 3 + 77 × 4 = 770 |

## Status against the live table

Live source: <https://arxiv.org/html/2509.06663v3> (retrieved 2026-12-16 UTC).

Admissible orders are v ≡ 4 (mod 6). Completely quasi-uniform nested SQS(v) were
previously known only for

* v = 10 (Example 5.1 of the live source), and
* v = 2^m with m even, i.e. v = 16, 64, 256, … (Theorem 3.7 of the live source).

Order v = 22 is the smallest admissible order for which no example was known;
it is settled here. (For v ≡ 2 (mod 6) the relevant notion is *completely
uniform*, which is known for all v ≤ 50 and is impossible for v = 22.)

## Data

`designs/nsqs_22_base_nested_blocks.txt` — 35 lines, each `a b c d` denoting the
nested block {a, b | c, d}. Points are the 22 integers p = i + 11e encoding
(i, e) in Z_11 × {0, 1}. The full 385-block nested SQS(22) is the union of the 11
translates of these base blocks under sigma : (i, e) -> (i + 1 mod 11, e).

## Verification

```
python3 verify_nsqs22.py
```

Prints `[VERIFY PASS]` and exits 0 only if the expanded 385-block design covers
every 3-subset of a 22-set exactly once and the nested-pair multiplicity profile
is exactly 154 × 3 + 77 × 4 over all 231 pairs. The script additionally applies
five fail-closed mutations (two global re-pairings, a perturbed point, a dropped
base block, a duplicated base block), each of which must be rejected, and one
invariance check that must be accepted.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T06:00:16Z`
- **Strongest Prior Published Record Checked:** Xiao-Nan Lu, 'Completely (Quasi-)Uniform Nested Boolean Steiner Quadruple Systems', arXiv:2509.06663v3 (revised 2025-11-09, https://arxiv.org/html/2509.06663v3) / Journal of Combinatorial Designs 34(3):139-156 (2026, https://doi.org/10.1002/jcd.22016): Section 5 explicitly states that completely quasi-uniform nested SQS(v) for admissible v = 4 (mod 6) were known only for v = 10 (Example 5.1) and Boolean orders v = 2^m with even m >= 4 (v = 16, 64, 256, ..., Theorem 3.7; with v = 16 also constructed in Chee et al., J. Combin. Des. 33(5):177-187, 2025, https://arxiv.org/abs/2410.14417 Example 4.18), leaving v = 22 as the smallest open order.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2509.06663
  - https://arxiv.org/html/2509.06663v3
  - https://doi.org/10.1002/jcd.22016
  - https://arxiv.org/abs/2410.14417
  - https://arxiv.org/html/2410.14417v1
  - https://arxiv.org/abs/2505.23881
  - https://arxiv.org/html/2505.23881v1
  - https://arxiv.org/abs/2610.25951
<!-- VERIFYHASH_PRIOR_ART_END -->
