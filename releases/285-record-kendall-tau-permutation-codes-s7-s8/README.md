# Sixteen Improved Lower Bounds for Permutation Codes Under the Kendall $\tau$-Metric in $S_7$ and $S_8$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25218996.svg)](https://doi.org/10.5281/zenodo.25218996)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

This repository publishes **16 explicit, independently verified permutation codes** in the symmetric groups $S_7$ (6 codes) and $S_8$ (10 codes) that strictly improve the best published lower bounds for $P(n, d)$, the maximum cardinality of a permutation code of length $n$ with minimum Kendall $\tau$-distance $d$, as compiled in Table II of Parvaresh et al. (*IEEE Transactions on Information Theory*, vol. 71, no. 6, pp. 4156–4166, June 2025) [1].

No claim of global optimality is made for any of these 16 parameters; each explicit code establishes a strict new lower bound $P(n, d) \ge M$ lying strictly between the previously published lower and upper bounds.

---

## 1. Metric Definition and Isometric Structure

Let $S_n$ denote the symmetric group of all $n!$ permutations $\pi = (\pi(0), \pi(1), \dots, \pi(n-1))$ of $\{0, 1, \dots, n-1\}$. The **Kendall $\tau$-distance** $d_K(\pi, \sigma)$ is the minimum number of adjacent position transpositions required to transform $\pi$ into $\sigma$, equivalently the inversion count $\operatorname{inv}(\pi^{-1} \circ \sigma)$:

$$d_K(\pi, \sigma) = \bigl|\{(a, b) : 0 \le a < b < n,\ (\pi^{-1}(a) - \pi^{-1}(b))(\sigma^{-1}(a) - \sigma^{-1}(b)) < 0\}\bigr|.$$

Under the dual convention $d_K'(\pi, \sigma) = \operatorname{inv}(\pi \circ \sigma^{-1})$ (adjacent value swaps), group inversion $\pi \mapsto \pi^{-1}$ is an exact isometry $(S_n, d_K) \xrightarrow{\sim} (S_n, d_K')$, so $P(n, d)$ is identical under both conventions.

### Exact Hypercube Embedding and Intrinsic Symmetries

Define $\mathbf{b}: S_n \hookrightarrow \{0, 1\}^{\binom{n}{2}}$ by setting coordinate $(a, b)$ ($0 \le a < b < n$) to $1$ iff $\pi^{-1}(a) > \pi^{-1}(b)$. Every adjacent position swap flips exactly one coordinate of $\mathbf{b}(\pi)$, yielding the exact isometric embedding

$$d_K(\pi, \sigma) = d_H\bigl(\mathbf{b}(\pi),\ \mathbf{b}(\sigma)\bigr) = \operatorname{wt}_H\bigl(\mathbf{b}(\pi) \oplus \mathbf{b}(\sigma)\bigr).$$

Three intrinsic algebraic invariants govern the structure of the 16 codes in this release:

1. **Left-Translation Isometries $\operatorname{Aut}_L(C)$:** Because left composition $(\tau \circ \pi)(i) = \tau(\pi(i))$ relabels symbol values uniformly, $d_K(\tau \circ \pi, \tau \circ \sigma) = d_K(\pi, \sigma)$ for all $\tau \in S_n$. Twelve of the 16 codes admit non-trivial left-translation automorphism groups $\operatorname{Aut}_L(C) = \{g \in S_n : g \circ C = C\}$ of orders ranging from $3$ to $56$ (forming unions of right cosets $H \pi$), including $\operatorname{AGL}(1, 8)$ ($|H|=56$) for $P(8, 4) \ge 2{,}352$, $\operatorname{AGL}(1, 7) \le S_8$ ($|H|=42$) for $P(8, 3) \ge 4{,}032$, and the Frobenius group $F_{21} = C_7 \rtimes C_3$ ($|H|=21$) for $P(7, 3) \ge 609$, $P(8, 5) \ge 714$, and $P(8, 6) \ge 462$. The remaining four codes ($P(7, 8) \ge 29$, $P(7, 9) \ge 16$, $P(8, 7) \ge 194$, and $P(8, 13) \ge 17$) have trivial left-translation symmetry ($|\operatorname{Aut}_L(C)| = 1$).
2. **Commuting Antipodal Reversal $\rho_n$:** Right composition by the order-reversing involution $\rho_n(i) = n - 1 - i$ commutes with all left translations and complements every bit of $\mathbf{b}(\pi)$, so $d_K(\pi, \pi \circ \rho_n) = \binom{n}{2}$. Three of the $S_8$ record codes ($P(8, 5) \ge 714$, $P(8, 8) \ge 140$, and $P(8, 10) \ge 56$) are strictly reversal-invariant ($C \circ \rho_8 = C$), doubling their verified symmetry group order to $42$, $14$, and $14$, respectively.
3. **Single-Parity Concentration at Even Distances:** Since every adjacent swap is odd, $d_K(\pi, \sigma) \equiv \operatorname{sgn}(\pi) \oplus \operatorname{sgn}(\sigma) \pmod 2$. All seven even-distance record codes ($d \in \{4, 6, 8, 10\}$) lie entirely within a single parity coset ($A_n$ or $S_n \setminus A_n$), where every pairwise distance is automatically even.

---

## 2. Certified Record Table vs. Published Literature

All values below are verified programmatically against `codes/index.json` by `verify_kendall_codes.py`. Published lower bounds (`Prior LB`) and upper bounds (`Published UB`) are taken directly from Table II of Parvaresh et al. (IEEE TIT, June 2025) [1], which incorporates Bereg et al. (2023) [2], Buzaglo & Etzion (2015) [3], Jiang et al. (2010) [4], Wang et al. (2017) [6], and Abdollahi et al. (2023) [7].

| Parameter | Prior LB | Published UB [1] | **New LB ($M$)** | **Improvement** | Exact $d_{\min} / d_{\max}$ | $A_{d_{\min}}$ (pairs) | Parity (Even/Odd) | $|\operatorname{Aut}_L(C)|$ | $C \circ \rho_n = C$ |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | :---: | ---: | :---: |
| $P(7, 3)$ | 588 [3], [1] | 716 | **609** | **+21 (+3.57%)** | 3 / 21 | 2,478 | 294/315 | 21 | No |
| $P(7, 4)$ | 336 [1] | 420 | **357** | **+21 (+6.25%)** | 4 / 20 | 3,290 | 357/0 | 7 | No |
| $P(7, 5)$ | 126 [2], [1] | 186 | **132** | **+6 (+4.76%)** | 5 / 21 | 549 | 66/66 | 6 | No |
| $P(7, 6)$ | 84 [2], [1] | 120 | **87** | **+3 (+3.57%)** | 6 / 18 | 660 | 87/0 | 3 | No |
| $P(7, 8)$ | 28 [2], [1] | 45 | **29** | **+1 (+3.57%)** | 8 / 18 | 159 | 29/0 | 1 | No |
| $P(7, 9)$ | 15 [2], [1] | 28 | **16** | **+1 (+6.67%)** | 9 / 20 | 35 | 7/9 | 1 | No |
| $P(8, 3)$ | 3,752 [1] | 5,039 | **4,032** | **+280 (+7.46%)** | 3 / 28 | 19,866 | 2016/2016 | 42 | No |
| $P(8, 4)$ | 2,240 [1] | 2,880 | **2,352** | **+112 (+5.00%)** | 4 / 28 | 30,380 | 2352/0 | 56 | No |
| $P(8, 5)$ | 672 [2], [1] | 1,152 | **714** | **+42 (+6.25%)** | 5 / 28 | 3,654 | 336/378 | 21 | Yes |
| $P(8, 6)$ | 448 [1] | 720 | **462** | **+14 (+3.12%)** | 6 / 26 | 4,998 | 0/462 | 21 | No |
| $P(8, 7)$ | 168 [2], [1] | 363 | **194** | **+26 (+15.48%)** | 7 / 27 | 879 | 110/84 | 1 | No |
| $P(8, 8)$ | 115 [1] | 242 | **140** | **+25 (+21.74%)** | 8 / 28 | 1,302 | 140/0 | 7 | Yes |
| $P(8, 9)$ | 57 [1] | 141 | **64** | **+7 (+12.28%)** | 9 / 27 | 240 | 32/32 | 8 | No |
| $P(8, 10)$ | 48 [2], [1] | 99 | **56** | **+8 (+16.67%)** | 10 / 28 | 518 | 0/56 | 7 | Yes |
| $P(8, 11)$ | 26 [1] | 64 | **28** | **+2 (+7.69%)** | 11 / 23 | 84 | 14/14 | 7 | No |
| $P(8, 13)$ | 15 [1] | 32 | **17** | **+2 (+13.33%)** | 13 / 28 | 38 | 9/8 | 1 | No |

### Summary Highlights
- **Largest absolute gains:** $P(8, 3) \ge 4{,}032$ improves Parvaresh et al. (2025) ($3{,}752$) by **+280 codewords (+7.46%)**, and $P(8, 4) \ge 2{,}352$ improves $2{,}240$ by **+112 codewords (+5.00%)**.
- **Largest relative gains:** $P(8, 8) \ge 140$ (**+21.74%** over $115$), $P(8, 10) \ge 56$ (**+16.67%** over $48$), $P(8, 7) \ge 194$ (**+15.48%** over $168$), $P(8, 13) \ge 17$ (**+13.33%** over $15$), and $P(8, 9) \ge 64$ (**+12.28%** over $57$).
- **Long-standing $S_7$ improvement:** $P(7, 3) \ge 609$ improves the $588$ lower bound of Buzaglo & Etzion (2015) [3] by **+21 codewords (+3.57%)**, and $P(7, 4) \ge 357$ improves Parvaresh et al. (2025) ($336$) by **+21 codewords (+6.25%)**.

---

## 3. Explicit Small-Code Examples

### Explicit $(n=7, d=9, M=16)$ Code (`codes/pk_n7_d9_m16.txt`)
```text
   1. (0, 2, 1, 4, 5, 6, 3)
   2. (0, 3, 2, 5, 6, 4, 1)
   3. (0, 3, 4, 1, 6, 5, 2)
   4. (0, 6, 5, 4, 2, 1, 3)
   5. (1, 2, 3, 0, 6, 5, 4)
   6. (1, 4, 6, 3, 2, 0, 5)
   7. (1, 5, 4, 3, 0, 2, 6)
   8. (1, 6, 5, 0, 3, 2, 4)
   9. (3, 2, 4, 1, 5, 6, 0)
  10. (3, 5, 6, 1, 4, 2, 0)
  11. (4, 2, 3, 0, 6, 5, 1)
  12. (4, 5, 2, 1, 6, 0, 3)
  13. (4, 6, 5, 3, 0, 1, 2)
  14. (5, 2, 3, 0, 1, 4, 6)
  15. (6, 2, 0, 3, 1, 4, 5)
  16. (6, 2, 5, 1, 4, 3, 0)
```

### Explicit $(n=8, d=13, M=17)$ Code (`codes/pk_n8_d13_m17.txt`)
```text
   1. (0, 1, 4, 5, 6, 7, 3, 2)
   2. (0, 2, 6, 4, 1, 3, 7, 5)
   3. (0, 3, 7, 5, 6, 4, 1, 2)
   4. (1, 2, 0, 3, 5, 7, 4, 6)
   5. (2, 1, 4, 6, 5, 7, 3, 0)
   6. (2, 3, 7, 5, 6, 4, 1, 0)
   7. (3, 4, 1, 6, 0, 2, 5, 7)
   8. (4, 2, 0, 7, 5, 3, 1, 6)
   9. (5, 3, 0, 2, 1, 6, 4, 7)
  10. (5, 6, 4, 1, 2, 0, 3, 7)
  11. (5, 7, 0, 2, 4, 6, 1, 3)
  12. (5, 7, 1, 3, 4, 6, 2, 0)
  13. (6, 1, 3, 7, 5, 0, 2, 4)
  14. (6, 2, 0, 5, 7, 3, 1, 4)
  15. (6, 4, 7, 5, 3, 0, 2, 1)
  16. (7, 3, 0, 2, 1, 4, 6, 5)
  17. (7, 4, 6, 1, 2, 0, 3, 5)
```

---

## 4. Repository Contents

All 16 explicit codeword files are stored in `codes/` (one 0-indexed permutation per line, sorted lexicographically) together with `codes/index.json`:

| File | Group | $d$ | $M$ | SHA-256 (prefix) |
| :--- | :---: | ---: | ---: | :--- |
| `codes/pk_n7_d3_m609.txt` | $S_7$ | 3 | 609 | `ddc100e115ca6e2c...` |
| `codes/pk_n7_d4_m357.txt` | $S_7$ | 4 | 357 | `3b5bd830400fabeb...` |
| `codes/pk_n7_d5_m132.txt` | $S_7$ | 5 | 132 | `bb6839ac8e9ad1d0...` |
| `codes/pk_n7_d6_m87.txt` | $S_7$ | 6 | 87 | `cee878c754dcd1ac...` |
| `codes/pk_n7_d8_m29.txt` | $S_7$ | 8 | 29 | `25077caae96737e8...` |
| `codes/pk_n7_d9_m16.txt` | $S_7$ | 9 | 16 | `1569e348c4f7f9a8...` |
| `codes/pk_n8_d3_m4032.txt` | $S_8$ | 3 | 4,032 | `790907502f6a0de2...` |
| `codes/pk_n8_d4_m2352.txt` | $S_8$ | 4 | 2,352 | `2022215d0a95e8b2...` |
| `codes/pk_n8_d5_m714.txt` | $S_8$ | 5 | 714 | `019757fa21b66add...` |
| `codes/pk_n8_d6_m462.txt` | $S_8$ | 6 | 462 | `52941c2b35a6e99e...` |
| `codes/pk_n8_d7_m194.txt` | $S_8$ | 7 | 194 | `bbc78e7eb40f0c2a...` |
| `codes/pk_n8_d8_m140.txt` | $S_8$ | 8 | 140 | `6a9285a19e61107c...` |
| `codes/pk_n8_d9_m64.txt` | $S_8$ | 9 | 64 | `846fed3368557c8d...` |
| `codes/pk_n8_d10_m56.txt` | $S_8$ | 10 | 56 | `c97845791eb19491...` |
| `codes/pk_n8_d11_m28.txt` | $S_8$ | 11 | 28 | `677ea704b6d7c89e...` |
| `codes/pk_n8_d13_m17.txt` | $S_8$ | 13 | 17 | `534523868d1edaa0...` |

---

## 5. Independent Verification

Run the standalone zero-dependency Python 3 verifier (standard library only; runtime < 1 second) and check file hashes:

```bash
sha256sum -c SHA256SUMS
python3 verify_kendall_codes.py
```

`verify_kendall_codes.py` independently checks:
1. Exact SHA-256 checksums of all 16 codeword files against `codes/index.json`.
2. Valid permutation structure on $\{0, \dots, n-1\}$, exact cardinality $M$, and strict pairwise distinctness.
3. Cross-verification of the direct $O(n^2)$ Kendall $\tau$-distance definition against the hypercube bit-signature embedding and the dual inverse isometry $\pi \mapsto \pi^{-1}$.
4. Exhaustive all-pairs distance verification over all $\binom{M}{2}$ pairs (exact $d_{\min} \ge d$, $d_{\max}$, $A_{d_{\min}}$, parity split, $|\operatorname{Aut}_L(C)|$, and reversal invariance).
5. A fail-closed mutation control applying a single adjacent swap along a shortest geodesic between a minimum-distance pair and asserting strict rejection (`d_min = d - 1`).

---

## 6. References

1. F. Parvaresh, R. Sobhani, A. Abdollahi, J. Bagherian, F. Jafari, and M. Khatami, "Improved Bounds on the Size of Permutation Codes Under Kendall $\tau$-Metric," *IEEE Transactions on Information Theory*, vol. 71, no. 6, pp. 4156–4166, June 2025. DOI: `10.1109/TIT.2025.3561119` (`arXiv:2406.06029`).
2. S. Bereg, W. Bumpass, M. Haghpanah, B. Malouf, and I. H. Sudborough, "Bounds for Permutation Arrays under Kendall Tau Metric," `arXiv:2301.11423`, 2023.
3. S. Buzaglo and T. Etzion, "Bounds on the Size of Permutation Codes With the Kendall $\tau$-Metric," *IEEE Transactions on Information Theory*, vol. 61, no. 6, pp. 3241–3250, June 2015.
4. A. Jiang, R. Mateescu, M. Schwartz, and J. Bruck, "Correcting Charge-Constrained Errors in the Rank-Modulation Scheme," *IEEE Transactions on Information Theory*, vol. 56, no. 5, pp. 2112–2120, May 2010.
5. A. Barg and A. Mazumdar, "Codes in Permutations and Error Correction for Rank Modulation," *IEEE Transactions on Information Theory*, vol. 56, no. 7, pp. 3158–3165, July 2010.
6. X. Wang, Y. Zhang, Y. Yang, and G. Ge, "New Bounds of Permutation Codes under Hamming Metric and Kendall's $\tau$-Metric," *Designs, Codes and Cryptography*, vol. 85, no. 3, pp. 533–545, Nov. 2017.
7. A. Abdollahi, J. Bagherian, F. Jafari, M. Khatami, F. Parvaresh, and R. Sobhani, "New Upper Bounds on the Size of Permutation Codes Under Kendall $\tau$-Metric," *Cryptography and Communications*, vol. 15, pp. 891–903, June 2023.
8. S. Vijayakumaran, "Largest Permutation Codes With the Kendall $\tau$-Metric in $S_5$ and $S_6$," *IEEE Communications Letters*, vol. 20, no. 10, pp. 1912–1915, Oct. 2016.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T02:14:16Z`
- **Strongest Prior Published Record Checked:** Parvaresh, Sobhani, Abdollahi, Bagherian, Jafari, Khatami, 'Improved Bounds on the Size of Permutation Codes Under Kendall tau-Metric', IEEE TIT 71(6):4156–4166, 2025 (arXiv:2406.06029), Table II. Its best lower bounds are P(7,3)>=588, P(7,4)>=336, P(7,5)>=126, P(7,6)>=84, P(7,8)>=28, P(7,9)>=15, P(8,3)>=3752, P(8,4)>=2240, P(8,5)>=672, P(8,6)>=448, P(8,7)>=168, P(8,8)>=115, P(8,9)>=57, P(8,10)>=48, P(8,11)>=26 and P(8,13)>=15. The README's 'Prior LB' and 'Published UB' columns match these values exactly. I found no later publication through 2026 that improves any of these entries.
- **Live External Sources Checked:**
  - https://arxiv.org/html/2406.06029 (Parvaresh et al., Table II; IEEE TIT 71(6) 2025)
  - https://arxiv.org/pdf/2301.11423 (Bereg et al., Bounds for Permutation Arrays under Kendall Tau Metric)
  - https://arxiv.org/pdf/1408.4963 (Buzaglo & Etzion, P(7,3)>=588)
  - https://arxiv.org/pdf/1611.07188 (Wang, Zhang, Yang, Ge, DCC 2017)
  - https://arxiv.org/pdf/2206.10193 (New bounds on P(n,3))
  - https://ieeexplore.ieee.org/document/11155104/ (Bagherian et al., Reed–Solomon lower bound, IEEE Access 2025)
  - https://www.researchgate.net/publication/362629291_Improved_Permutation_Arrays_for_Kendall_Tau_Metric
<!-- VERIFYHASH_PRIOR_ART_END -->
