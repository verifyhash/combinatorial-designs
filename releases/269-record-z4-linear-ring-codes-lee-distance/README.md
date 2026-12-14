# Eighteen New World-Record $\mathbb{Z}_4$-Linear Ring Codes (Free and Non-Free Types $4^{k_1} 2^{k_2}$)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25213609.svg)](https://doi.org/10.5281/zenodo.25213609)

Explicit generator matrices over the quaternary ring $\mathbb{Z}_4 = \mathbb{Z}/4\mathbb{Z}$ for **18 new $\mathbb{Z}_4$-linear codes** (**12 free** codes of type $4^{k_1}$ and **6 non-free** codes of type $4^{k_1} 2^1$) whose minimum Lee distances $d_L$ strictly surpass **both** major public $\mathbb{Z}_4$-linear code databases — **Aydin–Asamov–Lu–Onta** (`http://quantumcodes.info/Z4/`) and **Kiermaier–Zwanzger** (`https://www.mathe2.uni-bayreuth.de/20er/codedb/Z4/`) — **and** strictly surpass the full closure of both databases (plus Kerdock $K(6)$) under all standard propagation rules (subcode, parity lengthening, puncturing, and shortening) across every $(k_1', k_2')$ type of equal binary size $2^{2k_1 + k_2}$.

All 18 codes are mutually independent (none is derivable from another by puncturing, lengthening, shortening, or taking a subcode). Every code has a **verified nonlinear binary Gray image** $\Phi(C) \subset \mathbb{F}_2^{2n}$ of parameters $(2n, 2^{2k_1+k_2}, d_L)$, and **6 of the 18 nonlinear Gray images match the best-known binary linear code $[2n, 2k_1+k_2]_2$** in Grassl's `codetables.de` table. Every minimum Lee distance $d_L$, kissing number $A_{d_L}$, minimum Hamming weight $d_H$, and minimum squared Euclidean weight $d_E^2$ is certified **exhaustively over all $5{,}935{,}104$ total codewords** by the included zero-dependency Python verifier [`verify_z4_codes.py`](verify_z4_codes.py).

## Summary of Verified Records

| Code ID | $n$ | Type $4^{k_1}2^{k_2}$ | Gray $(2n, 2^k)$ | **New $d_L$** | $A_{d_L}$ | $d_H$ | $d_E^2$ | `z4codes` same-type | `z4codes` any-type | Bayreuth `codedb` | Propagated Envelope | Gain vs Envelope | Grassl $[2n,k]_2$ |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `z4_n24_4e6_d17` | 24 | $4^{6}$ | $(48, 2^{12})$ | **17** | 54 | 9 | 19 | 12 | 16 | 16 | 16 | **+1** | **17–18** (match) |
| `z4_n30_4e10_d17` | 30 | $4^{10}$ | $(60, 2^{20})$ | **17** | 580 | 9 | 17 | 16 | 16 | n/a ($k>16$) | 16 | **+1** | **17–20** (match) |
| `z4_n34_4e9_d21` | 34 | $4^{9}$ | $(68, 2^{18})$ | **21** | 136 | 11 | 24 | 20 | 20 | n/a ($k>16$) | 20 | **+1** | 24 |
| `z4_n36_4e9_d24` | 36 | $4^{9}$ | $(72, 2^{18})$ | **24** | 1347 | 12 | 26 | 14 | 14 | n/a ($k>16$) | 22 | **+2** | **24–26** (match) |
| `z4_n36_4e9_2e1_d22` | 36 | $4^{9}2^{1}$ | $(72, 2^{19})$ | **22** | 99 | 11 | 25 | — | 18 | n/a ($k>16$) | 20 | **+2** | 24–26 |
| `z4_n40_4e8_d28` | 40 | $4^{8}$ | $(80, 2^{16})$ | **28** | 108 | 14 | 33 | 27 | 27 | 27 | 27 | **+1** | 30–32 |
| `z4_n40_4e8_2e1_d27` | 40 | $4^{8}2^{1}$ | $(80, 2^{17})$ | **27** | 128 | 14 | 31 | — | — | n/a ($k>16$) | 26 | **+1** | 28–32 |
| `z4_n40_4e10_d25` | 40 | $4^{10}$ | $(80, 2^{20})$ | **25** | 424 | 13 | 25 | 16 | 16 | n/a ($k>16$) | 24 | **+1** | **25–30** (match) |
| `z4_n48_4e8_d36` | 48 | $4^{8}$ | $(96, 2^{16})$ | **36** | 1144 | 18 | 42 | 34 | 34 | 34 | 34 | **+2** | **36–40** (match) |
| `z4_n48_4e8_2e1_d34` | 48 | $4^{8}2^{1}$ | $(96, 2^{17})$ | **34** | 272 | 17 | 40 | — | — | n/a ($k>16$) | 32 | **+2** | 36–40 |
| `z4_n48_4e9_d33` | 48 | $4^{9}$ | $(96, 2^{18})$ | **33** | 192 | 17 | 39 | 18 | 18 | n/a ($k>16$) | 32 | **+1** | 34–39 |
| `z4_n49_4e7_2e1_d37` | 49 | $4^{7}2^{1}$ | $(98, 2^{15})$ | **37** | 98 | 20 | 47 | — | 36 | 36 | 36 | **+1** | 39–42 |
| `z4_n50_4e10_d34` | 50 | $4^{10}$ | $(100, 2^{20})$ | **34** | 1020 | 18 | 38 | 17† | 8 | n/a ($k>16$) | 32 | **+2** | **34–40** (match) |
| `z4_n52_4e9_d37` | 52 | $4^{9}$ | $(104, 2^{18})$ | **37** | 170 | 19 | 46 | 21 | 21 | n/a ($k>16$) | 36 | **+1** | 38–42 |
| `z4_n54_4e9_2e1_d37` | 54 | $4^{9}2^{1}$ | $(108, 2^{19})$ | **37** | 108 | 19 | 43 | 12 | 12 | n/a ($k>16$) | 36 | **+1** | 39–44 |
| `z4_n56_4e8_d42` | 56 | $4^{8}$ | $(112, 2^{16})$ | **42** | 96 | 23 | 51 | 41 | 41 | 41 | 41 | **+1** | 44–48 |
| `z4_n56_4e8_2e1_d40` | 56 | $4^{8}2^{1}$ | $(112, 2^{17})$ | **40** | 2 | 21 | 40 | — | — | n/a ($k>16$) | 38 | **+2** | 42–47 |
| `z4_n64_4e8_d50` | 64 | $4^{8}$ | $(128, 2^{16})$ | **50** | 464 | 28 | 62 | 49 | 49 | 49 | 49 | **+1** | 52–56 |

> **Note (†) on `z4codes.info` entry $(n=50, k_1=10, k_2=0)$:** The live `quantumcodes.info/Z4/` table lists a 2014 entry with `Lee Distance: 92`, `Euclidian Distance: 5`, `Hamming Distance: 46` alongside Asamov's valid `Lee Distance: 17` entry. Because any binary code of length $2n = 100$ and size $2^{20}$ obeys the Plotkin bound $d_L \le \lfloor 100 \cdot 2^{19}/(2^{20}-1) \rfloor = 50$ (and Euclidean weight always satisfies $d_E^2 \ge d_L$), the `92` value is an unverified table erratum. Excluding Plotkin-impossible entries, the propagated $\mathbb{Z}_4$-linear lower bound at $(n=50, k=20)$ is $d_L = 32$ (from shortening the `z4codes` $(52, 4^{12}, 32)$ code), which our explicit `(50, 4^{10}, 34)` code strictly exceeds by **+2** while matching Grassl's `[100, 20, 34]_2` binary linear code.

## Algebraic Structures & Intrinsic Properties

Every code $C \subseteq \mathbb{Z}_4^n$ in this release belongs to one of four explicit algebraic ring-code families:

1. **1-Generator Quasi-Cyclic / Quasi-Negacyclic Codes over $\mathbb{Z}_4[x]/(x^m \pm 1)$** (`n = 30, 36, 40, 48, 50, 56, 64`; free type $4^m$): systematic generator matrices $[I_m \mid C(p_1) \mid \dots \mid C(p_{\ell-1})]$ where each $m \times m$ block is circulant ($\lambda = 1$) or negacirculant ($\lambda = -1 \equiv 3 \pmod 4$).
2. **2-Generator Quasi-Negacyclic Codes over $\mathbb{Z}_4[x]/(x^3 + 1)$** (`n = 24`, type $4^6$): $8$-block quasi-negacyclic generator over the local ring $\mathbb{Z}_4[x]/(x^3+1)$ achieving $d_L = 17$ ($A_{17} = 54$), matching Grassl's $[48, 12, 17]_2$ linear code and improving the prior $\mathbb{Z}_4$-linear record of $16$ (Bayreuth `codedb/Z4` and `z4codes(24, 4^5 2^2)`).
3. **Bordered Quasi-Cyclic Free & Non-Free Codes** (`n = 36, 40, 48, 49, 54, 56`; types $4^m 2^1$ and $4^{m+1}$): $\ell$-quasi-cyclic generator augmented by a block-constant row of order 2 (yielding the 6 non-free records of types $4^7 2^1, 4^8 2^1, 4^9 2^1$) or order 4 (`z4_n48_4e9_d33`).
4. **Hensel-Lifted Quasi-Cyclic Codes over $\mathbb{Z}_4[x]/(x^{17} - 1)$** (`n = 34, 52`; type $4^9$): generated by the unique Hensel lift $g(x) = x^8 + x^7 + 3x^6 + 3x^4 + 3x^2 + x + 1 \in \mathbb{Z}_4[x]$ of an irreducible degree-8 factor of $x^{17}-1 \pmod 2$ (plus an invariant overall parity column at $n = 52$).

### Exact Gray-Image Isometry and Nonlinearity

Under the standard Gray map $\Phi: \mathbb{Z}_4 \to \mathbb{F}_2^2$ defined by $\Phi(0)=00$, $\Phi(1)=01$, $\Phi(2)=11$, $\Phi(3)=10$, writing each coordinate $c_j = a_j + 2 b_j \pmod 4$ with $(a_j, b_j) \in \mathbb{F}_2^2$ gives $\Phi(a_j, b_j) = (b_j, a_j \oplus b_j)$ and exact Lee weight:

$$w_L(A, B \oplus x) = w_H(A) + 2 \cdot w_H\!\big((B \oplus x) \mathbin{\&} \overline{A}\big)$$

for every coset representative $(A, B)$ and every binary torsion vector $x \in \operatorname{Tor}(C)$. By Hammons–Kumar–Calderbank–Sloane–Solé (IEEE Trans. Inf. Theory, 1994), $\Phi(C)$ is a binary linear code if and only if $2(c_1 \star c_2) \in C$ for all $c_1, c_2 \in C$, where $\star$ denotes componentwise product modulo 2. Every code file records an explicit generator row pair `(i, j)` satisfying $2(g_i \star g_j) \notin C$, certifying that all 18 Gray images are **genuinely nonlinear** binary codes.

## Structural Details by Code

| Code ID | Algebraic Family | Nonlinearity Witness `(i, j)` | Propagated Baseline Source |
|---|---|---|---|
| `z4_n24_4e6_d17` | 2-generator 8-quasi-negacyclic over Z_4[x]/(x^3+1) | rows `(0, 1)` | z4codes(24, 4^5 2^2) ($d_L=16$) |
| `z4_n30_4e10_d17` | 1-generator 3-quasi-negacyclic over Z_4[x]/(x^10+1) | rows `(0, 1)` | z4codes(30, 4^10 2^0) ($d_L=16$) |
| `z4_n34_4e9_d21` | Hensel-lifted 2-quasi-cyclic over Z_4[x]/(x^17-1) | rows `(0, 1)` | z4codes(34, 4^9 2^0) ($d_L=20$) |
| `z4_n36_4e9_d24` | 1-generator 4-quasi-cyclic over Z_4[x]/(x^9-1) | rows `(0, 1)` | shortened shortened shortened z4codes(39, 4^12 2^0) ($d_L=22$) |
| `z4_n36_4e9_2e1_d22` | Bordered 4-quasi-cyclic (order-2 row) over Z_4[x]/(x^9-1) | rows `(0, 1)` | subcode of punctured shortened shortened z4codes(39, 4^12 2^0) ($d_L=20$) |
| `z4_n40_4e8_d28` | 1-generator 5-quasi-cyclic over Z_4[x]/(x^8-1) | rows `(0, 1)` | z4codes(40, 4^8 2^0) ($d_L=27$) |
| `z4_n40_4e8_2e1_d27` | Bordered 5-quasi-cyclic (order-2 row) over Z_4[x]/(x^8-1) | rows `(0, 1)` | punctured punctured z4codes(42, 4^6 2^5) ($d_L=26$) |
| `z4_n40_4e10_d25` | 1-generator 4-quasi-negacyclic over Z_4[x]/(x^10+1) | rows `(0, 1)` | punctured shortened z4codes(42, 4^10 2^2) ($d_L=24$) |
| `z4_n48_4e8_d36` | 1-generator 6-quasi-negacyclic over Z_4[x]/(x^8+1) | rows `(0, 1)` | z4codes(48, 4^8 2^0) ($d_L=34$) |
| `z4_n48_4e8_2e1_d34` | Bordered 6-quasi-cyclic (order-2 row) over Z_4[x]/(x^8-1) | rows `(0, 1)` | parity-ext of parity-ext of parity-ext of z4codes(45, 4^8 2^1) ($d_L=32$) |
| `z4_n48_4e9_d33` | Bordered 6-quasi-cyclic (order-4 row) over Z_4[x]/(x^8-1) | rows `(0, 1)` | parity-ext of parity-ext of parity-ext of z4codes(45, 4^9 2^0) ($d_L=32$) |
| `z4_n49_4e7_2e1_d37` | Bordered 7-quasi-cyclic (order-2 row) over Z_4[x]/(x^7-1) | rows `(0, 1)` | z4codes(49, 4^4 2^7) ($d_L=36$) |
| `z4_n50_4e10_d34` | 1-generator 5-quasi-negacyclic over Z_4[x]/(x^10+1) | rows `(0, 1)` | shortened shortened z4codes(52, 4^12 2^0) ($d_L=32$) |
| `z4_n52_4e9_d37` | Extended Hensel-lifted 3-quasi-cyclic over Z_4[x]/(x^17-1) + parity col | rows `(0, 1)` | parity-ext of z4codes(51, 4^9 2^0) ($d_L=36$) |
| `z4_n54_4e9_2e1_d37` | Bordered 6-quasi-cyclic (order-2 row) over Z_4[x]/(x^9-1) | rows `(0, 1)` | shortened z4codes(55, 4^10 2^1) ($d_L=36$) |
| `z4_n56_4e8_d42` | 1-generator 7-quasi-cyclic over Z_4[x]/(x^8-1) | rows `(0, 1)` | z4codes(56, 4^8 2^0) ($d_L=41$) |
| `z4_n56_4e8_2e1_d40` | Bordered 7-quasi-cyclic (order-2 row) over Z_4[x]/(x^8-1) | rows `(0, 1)` | punctured punctured punctured punctured punctured shortened shortened z4codes(63, 4^6 2^9) ($d_L=38$) |
| `z4_n64_4e8_d50` | 1-generator 8-quasi-negacyclic over Z_4[x]/(x^8+1) | rows `(0, 1)` | z4codes(64, 4^8 2^0) ($d_L=49$) |

## Independent Verification

Run the standalone zero-dependency Python 3.10+ verifier:

```bash
python3 verify_z4_codes.py
sha256sum -c SHA256SUMS
```

`verify_z4_codes.py` checks for all 18 codes:
1. Matrix dimensions $(k_1 + k_2) \times n$, ring entries in $\{0, 1, 2, 3\}$, and order-2 entries in $\{0, 2\}$.
2. Exact $\mathbb{Z}_4$-module type $4^{k_1} 2^{k_2}$ (binary torsion rank $k_1 + k_2$ and zero kernel $d_L > 0 \implies |C| = 4^{k_1} 2^{k_2}$).
3. Exhaustive enumeration of all $4^{k_1} 2^{k_2} - 1$ nonzero codewords ($5{,}935{,}104$ codewords total) certifying exact $(d_L, A_{d_L}, d_H, d_E^2)$ against `codes/index.json`.
4. Direct coordinate-by-coordinate $\mathbb{Z}_4$-addition + Gray-map Hamming-weight cross-check on all $4{,}095$ nonzero codewords of `z4_n24_4e6_d17` and deterministic samples of every larger code.
5. Explicit Gray-image nonlinearity check verifying $2(g_i \star g_j) \notin C$ for each recorded witness pair `(i, j)`.
6. Fail-closed mutation control confirming that perturbing a generator entry alters $(d_L, A_{d_L})$ and triggers verification failure.

## Prior-Art Databases & References

- **Aydin, Asamov, Lu, and Onta**, *Database of $\mathbb{Z}_4$ Codes*, live table at `http://quantumcodes.info/Z4/` (queried December 2026); see N. Aydin, Y. Lu, and V. R. Onta, *An Updated Database of $\mathbb{Z}_4$ Codes and an Open Problem About Quasi-cyclic Codes*, arXiv:2208.06832 (2022).
- **Kiermaier and Zwanzger**, *Database of Linear Codes over $\mathbb{Z}_4$* (University of Bayreuth), live table at `https://www.mathe2.uni-bayreuth.de/20er/codedb/Z4/` (covering $k = 2k_1 + k_2 \le 16$, $n \le 99$; queried December 2026).
- **Grassl**, *Bounds on the Minimum Distance of Linear Codes and Quantum Codes* (`codetables.de`), live binary linear code table `[2n, k]_2` at `https://codetables.de/` (queried December 2026).
- **Hammons, Kumar, Calderbank, Sloane, and Solé**, *The $\mathbb{Z}_4$-linearity of Kerdock, Preparata, Goethals, and related codes*, IEEE Trans. Inform. Theory **40**(2):301–319 (1994).

## License

Released under the MIT License; see [`LICENSE`](LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T22:10:22Z`
- **Strongest Prior Published Record Checked:** The strongest prior results are the live Aydin–Asamov–Lu–Onta Z4 database (quantumcodes.info/Z4, arXiv:2208.06832) and the Kiermaier–Zwanzger Bayreuth codedb/Z4, with the per-point values the README lists: for example (40,4^8,27), (48,4^8,34), (56,4^8,41), (64,4^8,49), (24, any type of size 2^12, 16). Recent arXiv work (2502.10697, 2608.12414) has no code with the same n and type 4^k1 2^k2 at d_L ≥ ours. The closest is 2502.10697's (64,4^7,56), which has a smaller type and does not propagate to (64,4^8).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2208.06832 (Aydin–Lu–Onta, An Updated Database of Z4 Codes, 2022)
  - https://arxiv.org/abs/1505.03406 (Aydin–Asamov, A Database of Z4 Codes)
  - https://arxiv.org/abs/2608.12414 (Tang–Suprijanto, New optimal linear codes over Z4, Aug 2026: only types 4^2, 4^3)
  - https://arxiv.org/abs/2502.10697 (Wang–Li–Zeng–Tang, Lee weight distributions of linear codes over Z4, 2025: Table I has (36,4^6/4^7,28), (64,4^7,56), (64,4^6 2^1,56); none of these share n and type with a release code)
  - https://arxiv.org/abs/2203.12149 (Gao–Meng–Fu, generalized quasi-cyclic codes over Z4: theory only, no concrete code parameters)
  - https://arxiv.org/abs/1503.03394 (Kiermaier–Wassermann–Zwanzger, Z4-code with better-than-linear Gray image, IEEE TIT 2016)
  - https://arxiv.org/abs/math/0207208 (Hammons–Kumar–Calderbank–Sloane–Solé 1994)
  - https://arxiv.org/abs/2607.18471 (cyclic/constacyclic codes over Z4+iZ4)
<!-- VERIFYHASH_PRIOR_ART_END -->
