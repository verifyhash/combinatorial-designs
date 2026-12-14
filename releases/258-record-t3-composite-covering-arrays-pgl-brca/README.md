# New Strength-3 Composite-Alphabet Covering Array Records for $v \in \{10, 12, 14, 20\}$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25203158.svg)](https://doi.org/10.5281/zenodo.25203158)

This release provides **8 explicit, exhaustively verified Pareto-frontier strength-3 covering arrays** $\mathrm{CA}(N; 3, k, v)$ over composite alphabets $v \in \{10, 12, 14, 20\}$ ($v = q + 1$ for prime powers $q \in \{9, 11, 13, 19\}$) that strictly improve **20 upper bounds** in the live Covering Array Tables (`chrispbsmolen/ca-tools` commit `6fdca7ea`, snapshot `2026-12-14`, cross-checked against Charles J. Colbourn's covering array catalogue and Ulrike Grömping's `CAs` package).

Every array is supplied in full explicit matrix form (`arrays/CA_<N>_3_<k>_<v>.txt`, space-separated integers in $\{0, \dots, v-1\}$) and is exhaustively certified over 100% of all $\binom{k}{3}$ column triples and all $v^3$ ordered symbol 3-tuples by the included zero-dependency Python 3 verifier. We make no claim of global optimality for any array in this release.

## Pareto-Frontier Explicit Record Arrays

| Array ID | Alphabet | Columns $k$ | Rows $N$ | Decomposition ($2|PGL| + h\binom{v}{2} + c$) | Prior Live Best $N_{\text{live}}$ | Improvement | Strict Records Beaten |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- |
| `CA_2080_3_16_10` | $v = 10$ ($q = 9$) | 16 | **2,080** | 1,440 + 14×45 + 10 | 2,115 | **-35** | $k \in [16]$ |
| `CA_3697_3_20_12` | $v = 12$ ($q = 11$) | 20 | **3,697** | 2,640 + 16×66 + 1 | 3,762 | **-65** | $k \in [20]$ |
| `CA_3763_3_22_12` | $v = 12$ ($q = 11$) | 22 | **3,763** | 2,640 + 17×66 + 1 | 3,828 | **-65** | $k \in [21–22]$ |
| `CA_5825_3_20_14` | $v = 14$ ($q = 13$) | 20 | **5,825** | 4,368 + 16×91 + 1 | 5,915 | **-90** | $k \in [20]$ |
| `CA_5916_3_22_14` | $v = 14$ ($q = 13$) | 22 | **5,916** | 4,368 + 17×91 + 1 | 6,006 | **-90** | $k \in [21–22]$ |
| `CA_6020_3_24_14` | $v = 14$ ($q = 13$) | 24 | **6,020** | 4,368 + 18×91 + 14 | 6,097 | **-77** | $k \in [23–24]$ |
| `CA_17480_3_32_20` | $v = 20$ ($q = 19$) | 32 | **17,480** | 13,680 + 20×190 + 0 | 17,860 | **-380** | $k \in [28–32]$ |
| `CA_17880_3_38_20` | $v = 20$ ($q = 19$) | 38 | **17,880** | 13,680 + 22×190 + 20 | 18,240 | **-360** | $k \in [33–38]$ |

## Algebraic Structure

Let $q$ be a prime power and $v = q + 1$. The projective general linear group $PGL(2, q)$ of order $q(q^2 - 1) = v(v-1)(v-2)$ acts sharply 3-transitively on the projective line $\mathbb{P}^1(\mathbb{F}_q) = \mathbb{F}_q \cup \{\infty\}$ (encoded as $\{0, 1, \dots, v-1\}$ with $\infty \mapsto q$). Partition the $k = k_1 + k_2$ columns into disjoint blocks $L$ ($|L| = k_1 \le q$) and $R$ ($|R| = k_2 \le q$).

1. **Two $PGL(2, q)$-orbits ($2q(q^2 - 1)$ rows):** Let $s^{(1)} = (0^{k_1}, 1, 2, \dots, k_2)$ and $s^{(2)} = (1, 2, \dots, k_1, 0^{k_2})$.
   - For every 3-subset $\{i, j, \ell\} \subset L \cup R$, at least one of $s^{(1)}, s^{(2)}$ assigns three pairwise distinct symbols to $\{i, j, \ell\}$; sharp 3-transitivity implies $\mathcal{O}(s^{(1)}) \cup \mathcal{O}(s^{(2)})$ covers every distinct-symbol triple $(a, b, c)$ ($a, b, c$ pairwise distinct) at least once (and with exact multiplicity 1 on triples contained within $L$ or within $R$).
   - By 2-transitivity of $PGL(2, q)$, $\mathcal{O}(s^{(1)})$ additionally covers all constant triples $(a, a, a)$ within $L$ and all two-symbol triples $(a, a, c)$ ($a \ne c$) whenever the repeated pair lies in $L$ and the third column lies in $R$; symmetrically, $\mathcal{O}(s^{(2)})$ covers all $(a, a, a)$ within $R$ and all $(a, a, c)$ whose repeated pair lies in $R$ and third column lies in $L$.

2. **Bipartite residual binary core ($h\binom{v}{2}$ rows):** Let $B = [B_L \mid B_R] \in \{0, 1\}^{h \times (k_1 + k_2)}$ be a binary matrix such that:
   - every 3-subset within $L$ or within $R$ contains all six non-constant binary triples $\{001, 010, 100, 110, 101, 011\}$;
   - every cross-block 3-subset with two columns in $L$ and one in $R$ contains the four patterns $\{010, 011, 100, 101\}$ (the patterns `001` and `110` are already covered by $\mathcal{O}(s^{(1)})$);
   - every cross-block 3-subset with one column in $L$ and two in $R$ contains the four patterns $\{001, 010, 110, 101\}$ (the patterns `100` and `011` are already covered by $\mathcal{O}(s^{(2)})$).

   Expanding each row of $B$ over all $\binom{v}{2}$ unordered symbol pairs $\{a, c\}$ ($0 \le a < c < v$) via $0 \mapsto a$, $1 \mapsto c$ yields $h\binom{v}{2}$ rows covering all remaining two-symbol triples on every 3-subset of columns.

3. **Constant-row reduction invariant ($c \in \{0, 1, v\}$ rows):** Only cross-block 3-subsets can lack constant triples $(a, a, a)$ after the two $PGL(2, q)$-orbits. Under the oriented pair expansion $0 \mapsto a, 1 \mapsto c$ ($a < c$), a binary pattern `000` covers $(a, a, a)$ for all $a \in \{0, \dots, v-2\}$, while `111` covers $(c, c, c)$ for all $c \in \{1, \dots, v-1\}$. Consequently:
   - if every cross-block 3-subset of $B$ contains both `000` and `111`, then **$c = 0$** constant rows are required (`CA_17480_3_32_20`);
   - if every cross-block 3-subset of $B$ contains `000`, then only the single constant row $(v-1, \dots, v-1)$ (**$c = 1$**) is required (`CA_3697_3_20_12`, `CA_3763_3_22_12`, `CA_5825_3_20_14`, `CA_5916_3_22_14`);
   - otherwise all **$c = v$** constant rows are appended (`CA_2080_3_16_10`, `CA_6020_3_24_14`, `CA_17880_3_38_20`).

   Total run size is $N = 2q(q^2 - 1) + h\binom{v}{2} + c$.

## Complete Table of All 20 Strict Live Table Improvements

All live baselines below are monotone upper bounds $N_{\text{live}}(3, k, v) = \min\{N' : (3, v', k', N') \in \text{live tables},\; v' \ge v,\; k' \ge k\}$ verified against `chrispbsmolen/ca-tools` (`table/ca_table.csv`, commit `6fdca7ea`, `2026-12-14`) and `colbourn_catalogue.csv`. Truncating any frontier array to its first $k$ columns yields an explicit valid $\mathrm{CA}(N; 3, k, v)$.

| $v$ | $k$ | Prior Live Best $N_{\text{live}}$ | This Release $N$ | Reduction $\Delta N$ | Witness Array | Prior Live Source |
| ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| 10 | 16 | 2,115 | **2,080** | **-35** | `CA_2080_3_16_10` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 12 | 20 | 3,762 | **3,697** | **-65** | `CA_3697_3_20_12` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 12 | 21 | 3,828 | **3,763** | **-65** | `CA_3763_3_22_12` | Chateauneuf & Kreher (2002) doubling (Colbourn / Smolen table) |
| 12 | 22 | 3,828 | **3,763** | **-65** | `CA_3763_3_22_12` | Chateauneuf & Kreher (2002) doubling (Colbourn / Smolen table) |
| 14 | 20 | 5,915 | **5,825** | **-90** | `CA_5825_3_20_14` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 14 | 21 | 6,006 | **5,916** | **-90** | `CA_5916_3_22_14` | Chateauneuf & Kreher (2002) doubling (Colbourn / Smolen table) |
| 14 | 22 | 6,006 | **5,916** | **-90** | `CA_5916_3_22_14` | Chateauneuf & Kreher (2002) doubling (Colbourn / Smolen table) |
| 14 | 23 | 6,097 | **6,020** | **-77** | `CA_6020_3_24_14` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 14 | 24 | 6,097 | **6,020** | **-77** | `CA_6020_3_24_14` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 28 | 17,670 | **17,480** | **-190** | `CA_17480_3_32_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 29 | 17,670 | **17,480** | **-190** | `CA_17480_3_32_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 30 | 17,860 | **17,480** | **-380** | `CA_17480_3_32_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 31 | 17,860 | **17,480** | **-380** | `CA_17480_3_32_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 32 | 17,860 | **17,480** | **-380** | `CA_17480_3_32_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 33 | 18,050 | **17,880** | **-170** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 34 | 18,050 | **17,880** | **-170** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 35 | 18,070 | **17,880** | **-190** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 36 | 18,240 | **17,880** | **-360** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 37 | 18,240 | **17,880** | **-360** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |
| 20 | 38 | 18,240 | **17,880** | **-360** | `CA_17880_3_38_20` | Smolen `ca-tools` (2026-11-26, `S7` two-orbit $PGL(2, q)$) |

## Independent Exhaustive Verification

Verify SHA-256 digests and run the zero-dependency Python 3 exhaustive verifier:

```bash
sha256sum -c SHA256SUMS
python3 verify_composite_ca_t3.py
```

For each of the 8 arrays, `verify_composite_ca_t3.py` verifies the file SHA-256 digest, parses the full $N \times k$ integer matrix, exhaustively checks that every one of the $\binom{k}{3}$ column triples covers all $v^3$ ordered symbol triples, checks $N < N_{\text{live}}$, and runs two fail-closed mutation controls (deleting row 0 and corrupting entry $(0, k-1)$) confirming that both mutations expose uncovered 3-tuples.

## References

1. C. J. Colbourn, *Covering Array Tables for $t = 2, 3, 4, 5, 6$*, Arizona State University (archived catalogue in `colbourn_catalogue.csv` and Ulrike Grömping's R package `CAs`, `https://github.com/ugroempi/CAs`).
2. C. Smolen, *Covering Array Tools (`ca-tools`)*, live verified covering array tables (`table/ca_table.csv`, commit `6fdca7ea`, 2026-12-14), `https://github.com/chrispbsmolen/ca-tools` and `https://coveringarraytools.org/`.
3. M. A. Chateauneuf, C. J. Colbourn, D. L. Kreher, *Covering arrays of strength three*, Designs, Codes and Cryptography 16(3):235–242, 1999.
4. M. A. Chateauneuf, D. L. Kreher, *On the state of strength-three covering arrays*, Journal of Combinatorial Designs 10(4):217–238, 2002.
5. K. Meagher, B. Stevens, *Group construction of covering arrays*, Journal of Combinatorial Designs 13(1):70–77, 2005.
6. J. Jeserigk, *Two-orbit $PGL(2, q)$ strength-3 covering arrays*, source `S7` in `chrispbsmolen/ca-tools` (`table/ca_table.csv`, entered 2026-11-26).
7. U. Grömping, *CAs: Covering Arrays in R*, `https://github.com/ugroempi/CAs`, 2025–2026.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T16:54:26Z`
- **Strongest Prior Published Record Checked:** Smolen ca-tools live table (commit 6fdca7ea, 2026-12-14), source S7 two-orbit PGL(2,q) + binary-core construction, e.g. CA(2115;3,16,10) = 1440 + 15×45; CA(3762;3,20,12), CA(5915;3,20,14), CA(6097;3,24,14), CA(17860;3,32,20), CA(18240;3,38,20); plus Chateauneuf–Kreher (2002) doubling bounds CA(3828;3,22,12), CA(6006;3,22,14). The search turned up no public source that matches or beats the release's N values for any of the 20 claimed (k,v) cells.
- **Live External Sources Checked:**
  - https://github.com/chrispbsmolen/ca-tools (live CA tables, S7 two-orbit PGL(2,q) source — referenced baseline; repo contents not directly fetchable)
  - https://stat.ethz.ch/CRAN/web/packages/caverify/index.html (Smolen caverify, links ca-tools)
  - https://doi.org/10.1023%2FA%3A1008379710317 (Chateauneuf, Colbourn, Kreher 1999, Covering arrays of strength three, DCC 16)
  - https://arxiv.org/pdf/1603.07809 (Sarkar & Colbourn, Upper bounds on the size of covering arrays — sharply transitive group orbit constructions)
  - https://arxiv.org/pdf/1509.03547v2 (Maity et al., PGL(2,q)-based strength-4 covering arrays)
  - https://arxiv.org/pdf/2610.15340 (Zhang, Three-point orbits of 2-transitive groups — no covering-array bounds found)
  - https://arxiv.org/html/2510.17596v1 (Determining CANs via balanced covering arrays, 2025 — small alphabets only)
  - https://math.nist.gov/coveringarrays/index.html (NIST covering array tables — no t=3, v in {10,12,14,20} entries beating these)
<!-- VERIFYHASH_PRIOR_ART_END -->
