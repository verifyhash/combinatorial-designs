# New Upper Bounds for Higher-Strength Covering Arrays $\mathrm{CAN}(6, k, 4)$ and $\mathrm{CAN}(5, k, 5)$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25155423.svg)](https://doi.org/10.5281/zenodo.25155423)

This release provides **13 explicit, independently verified higher-strength covering arrays** that establish **13 new best-known upper bounds** on covering array numbers $\mathrm{CAN}(t, k, v)$:

- **10 strength-6 quaternary parameters** $\mathrm{CAN}(6, k, 4)$ for $k \in \{13, 16, 17, 18, 19, 20, 21, 22, 23, 24\}$ (reducing the best-known row counts by **9 to 1677 rows** relative to the live December 13, 2026 `ca-tools` catalogue [2], by up to **1788 rows** relative to Colbourn's Covering Array Tables [1], and by up to **3244 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]). Notably, $\mathrm{CA}(16372; 6, 18, 4)$ and $\mathrm{CA}(20464; 6, 22, 4)$ attain exact multiples $n(4^6 - 4) + 4$ for $n = 4$ and $n = 5$, respectively.
- **3 strength-5 quinary parameters** $\mathrm{CAN}(5, k, 5)$ for $k \in \{20, 28, 29\}$ (reducing the best-known row counts by **20 to 440 rows** relative to both Colbourn's tables [1] and the live December 13, 2026 `ca-tools` catalogue [2], and by up to **6758 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]).

Every array is archived in plain space-separated integer format over $\{0, \dots, v - 1\}$, carries exact SHA-256 checksums, and is verified exhaustively across all **2,655,802,071** required $t$-tuples (**703,515** column $t$-subsets) by the standalone zero-dependency script [`verify_covering_arrays.py`](verify_covering_arrays.py).

> **Scope note:** These explicit arrays establish improved constructive upper bounds on $\mathrm{CAN}(t, k, v)$; no claim of global optimality is made. The best-known proven lower bounds in the December 13, 2026 `ca-tools` table [2] are $\mathrm{CAN}(6, k, 4) \ge 5376$ ($13 \le k \le 24$) and $\mathrm{CAN}(5, k, 5) \ge 3750$ ($20 \le k \le 29$).

## Summary of New Upper Bounds

| Array | Parameters $(t, k, v)$ | Explicit $N$ | Constant Rows | $\mathrm{AGL}(1, \mathbb{F}_v)$ | Colbourn Table (2024) | Live `ca-tools` Bound (2026-12-13) | Prior Smallest Explicit Array | $\Delta$ vs. Live | $\Delta$ vs. Colbourn | $\Delta$ vs. Explicit |
|---|---|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| [`CA(10684; 6, 13, 4)`](arrays/CA_10684_6_13_4.txt) | $(6, 13, 4)$ | **10684** | 4 | Yes | 12028 | 11776 | 11776 | **-1092** | **-1344** | **-1092** |
| [`CA(14632; 6, 16, 4)`](arrays/CA_14632_6_16_4.txt) | $(6, 16, 4)$ | **14632** | 4 | Yes | 16120 | 15616 | 15616 | **-984** | **-1488** | **-984** |
| [`CA(16000; 6, 17, 4)`](arrays/CA_16000_6_17_4.txt) | $(6, 17, 4)$ | **16000** | 4 | Yes | 16372 | 16372 | 19244 | **-372** | **-372** | **-3244** |
| [`CA(16372; 6, 18, 4)`](arrays/CA_16372_6_18_4.txt) | $(6, 18, 4)$ | **16372** | 4 | Yes | 16381 | 16381 | 19244 | **-9** | **-9** | **-2872** |
| [`CA(17812; 6, 19, 4)`](arrays/CA_17812_6_19_4.txt) | $(6, 19, 4)$ | **17812** | 4 | Yes | 19568 | 19244 | 19244 | **-1432** | **-1756** | **-1432** |
| [`CA(18616; 6, 20, 4)`](arrays/CA_18616_6_20_4.txt) | $(6, 20, 4)$ | **18616** | 4 | Yes | 20404 | 20293 | 20293 | **-1677** | **-1788** | **-1677** |
| [`CA(19708; 6, 21, 4)`](arrays/CA_19708_6_21_4.txt) | $(6, 21, 4)$ | **19708** | 4 | Yes | 20476 | 20476 | 20476 | **-768** | **-768** | **-768** |
| [`CA(20464; 6, 22, 4)`](arrays/CA_20464_6_22_4.txt) | $(6, 22, 4)$ | **20464** | 4 | Yes | 21512 | 21512 | 22532 | **-1048** | **-1048** | **-2068** |
| [`CA(21568; 6, 23, 4)`](arrays/CA_21568_6_23_4.txt) | $(6, 23, 4)$ | **21568** | 4 | Yes | 22548 | 22532 | 22532 | **-964** | **-980** | **-964** |
| [`CA(22216; 6, 24, 4)`](arrays/CA_22216_6_24_4.txt) | $(6, 24, 4)$ | **22216** | 4 | Yes | 23499 | 23431 | 23431 | **-1215** | **-1283** | **-1215** |
| [`CA(11125; 5, 20, 5)`](arrays/CA_11125_5_20_5.txt) | $(5, 20, 5)$ | **11125** | 5 | Yes | 11245 | 11245 | 17883 | **-120** | **-120** | **-6758** |
| [`CA(13925; 5, 28, 5)`](arrays/CA_13925_5_28_5.txt) | $(5, 28, 5)$ | **13925** | 5 | Yes | 14365 | 14365 | 17883 | **-440** | **-440** | **-3958** |
| [`CA(14345; 5, 29, 5)`](arrays/CA_14345_5_29_5.txt) | $(5, 29, 5)$ | **14345** | 5 | Yes | 14365 | 14365 | 17883 | **-20** | **-20** | **-3538** |

## Intrinsic Algebraic Properties

Every array $A \in \mathbb{F}_v^{N \times k}$ in this archive satisfies the following exact structural invariants (all verified programmatically by [`verify_covering_arrays.py`](verify_covering_arrays.py)):

1. **Exact strength-$t$ coverage:** For every $t$-subset of columns $\{c_1, \dots, c_t\} \subseteq \{0, \dots, k - 1\}$, the projected $N \times t$ subarray contains every tuple in $\mathbb{F}_v^t$ at least once.
2. **Global affine invariance under $\mathrm{AGL}(1, \mathbb{F}_v)$:** Identifying the alphabet $\{0, \dots, v - 1\}$ with $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$ via $0 \leftrightarrow 0, 1 \leftrightarrow 1, 2 \leftrightarrow x, 3 \leftrightarrow x + 1$ (for $v = 4$) or $\mathbb{F}_5 = \mathbb{Z}/5\mathbb{Z}$ (for $v = 5$), the row set of $A$ is closed under every global affine map $r \mapsto a \cdot r + b$ ($a \in \mathbb{F}_v^\times$, $b \in \mathbb{F}_v$).
3. **Full constant-row multiplicity:** Every array contains all $v$ constant rows $(c, c, \dots, c)$ for $c \in \mathbb{F}_v$, and zero duplicate rows. Because $\mathrm{AGL}(1, \mathbb{F}_v)$ acts freely on non-constant rows over the field $\mathbb{F}_v$, every non-constant orbit has size exactly $v(v - 1)$, so $N \equiv v \pmod{v(v - 1)}$ (i.e., $N \equiv 4 \pmod{12}$ for $v = 4$ and $N \equiv 5 \pmod{20}$ for $v = 5$). Retaining all $v$ constant rows makes every array directly compatible with recursive and product constructions that exploit constant rows.
4. **Exact canonical-orbit coverage equivalence:** Because the row set $R \subseteq \mathbb{F}_v^k$ is $\mathrm{AGL}(1, \mathbb{F}_v)$-invariant and contains all $v$ constant rows, a $t$-subset $S$ covers all $v^t$ tuples in $\mathbb{F}_v^t$ if and only if $R|_S$ contains all $(v^{t - 1} - 1) / (v - 1)$ canonical non-constant tuples $(0, y_1, \dots, y_{t - 1})$ whose first nonzero coordinate equals $1$ (341 canonical orbits for $(t, v) = (6, 4)$ and 156 canonical orbits for $(t, v) = (5, 5)$).

## Independent Verification

Run the zero-dependency Python 3 verifier from the repository root:

```bash
python3 verify_covering_arrays.py
sha256sum -c SHA256SUMS
```

The verifier checks SHA-256 digests, dimensions, symbol ranges, uniqueness of rows, exact constant-row counts, full $\mathrm{AGL}(1, \mathbb{F}_v)$ closure on all $N$ rows, exhaustive strength-$t$ coverage over all $\binom{k}{t} v^t$ required $t$-tuples (plus direct unreduced $v^t$ cross-verification on the smallest array of each family; pass `--unreduced-all` to run direct unreduced checks on every array), and mandatory negative (must-fail) mutation controls confirming that removing a single row breaks $\mathrm{AGL}(1, \mathbb{F}_v)$ closure and removing a single complete non-constant $\mathrm{AGL}(1, \mathbb{F}_v)$ orbit preserves affine closure while breaking strength-$t$ coverage.

## Repository Contents

- `arrays/CA_<N>_<t>_<k>_<v>.txt`: 13 explicit covering arrays (one row per line, space-separated symbols in `0..v-1`).
- `arrays/index.json`: Machine-readable catalogue of parameters, verified invariants, baseline comparisons, and SHA-256 digests.
- `verify_covering_arrays.py`: Standalone zero-dependency exhaustive verifier and mutation test.
- `SHA256SUMS`, `CITATION.cff`, `.zenodo.json`, `LICENSE`.

## References

1. C. J. Colbourn, *Covering Array Tables for $t = 2, 3, 4, 5, 6$*, Arizona State University (`catable.html`, November 2024 snapshot archived in `chrispbsmolen/ca-tools` and `ugroempi/CAs`).
2. C. Smolen, *Covering Array Tools (`ca-tools` / `coveringarraytools.org`)*, live verified covering array catalogue (`table/ca_frame.csv`, `table/wanted.csv`, and `table/lower_bounds.csv`, commit `875c226d`, checked 2026-12-13; including the December 8, 2026 verified explicit entries for $\mathrm{CA}(11776; 6, 13, 4)$, $\mathrm{CA}(15616; 6, 16, 4)$, $\mathrm{CA}(19244; 6, 19, 4)$, $\mathrm{CA}(20293; 6, 20, 4)$, $\mathrm{CA}(22532; 6, 23, 4)$, and $\mathrm{CA}(23431; 6, 24, 4)$).
3. C. J. Colbourn and E. Lanus, *"Subspace restrictions and affine composition for covering perfect hash families"*, The Art of Discrete and Applied Mathematics 1(2) (2018), #P2.03, DOI: `10.26493/2590-9770.1220.3a1`.
4. I. Izquierdo-Marquez, J. Torres-Jimenez, B. Acevedo-Juarez, and H. Avila-George, *Information Sciences* 460–461 (2018), 172–189, DOI: `10.1016/j.ins.2018.05.047` (covering array upper bounds for $\mathrm{CAN}(6, k, 4)$, as recorded in [1, 2]).
5. J. Torres-Jimenez and I. Izquierdo-Marquez, *Mathematical Problems in Engineering* 2018 (2018), Article ID 1860673, DOI: `10.1155/2018/1860673` (covering array upper bound for $\mathrm{CAN}(6, 18, 4)$, as recorded in [1, 2]).
6. J. Torres-Jimenez and I. Izquierdo-Marquez, *"Improved covering arrays using covering perfect hash families with groups of restricted entries"*, Applied Mathematics and Computation 369 (2020), 124826, DOI: `10.1016/j.amc.2019.124826`.
7. M. Wagner, C. J. Colbourn, and D. E. Simos, *"In-parameter-order strategies for covering perfect hash families"*, Applied Mathematics and Computation 421 (2022), 126952, DOI: `10.1016/j.amc.2022.126952`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T13:17:57Z`
- **Strongest Prior Published Record Checked:** The strongest prior results are in the live ca-tools table (C. Smolen, commit 875c226d, 2026-12-13). For CAN(6,k,4) with k=13,16,17,18,19,20,21,22,23,24 the prior bounds are 11776, 15616, 16372, 16381, 19244, 20293, 20476, 21512, 22532 and 23431. The 16372 and 21512 entries are CITED to the 3-stage CPHF construction of Izquierdo-Marquez, Torres-Jimenez, Acevedo-Juarez and Avila-George (Inf. Sci. 2018). The 16381 entry is CITED to Torres-Jimenez and Izquierdo-Marquez (2018). The 20476 entry is CITED to the IPO-for-CPHF work of Wagner, Colbourn and Simos (2022). The remaining entries are VERIFIED aligned-CPHF arrays entered 2026-12-08. For CAN(5,k,5), the prior bound for k=20 is 11245, taken from the k=21 entry (Colbourn and Lanus, 4,4-restricted SCPHF). For k=28 and k=29 it is 14365, taken from the k=31 entry (Torres-Jimenez and Izquierdo-Marquez, restricted CPHF). I found no published array that ties or beats any of the 13 claimed sizes.
- **Live External Sources Checked:**
  - https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_frame.csv (live ca-tools table; latest commit 875c226d, 2026-12-13, fetched via GitHub API)
  - https://github.com/chrispbsmolen/ca-tools/blob/main/table/README.md
  - https://math.nist.gov/coveringarrays/ipof/tables/table.6.4.html (NIST IPOG-F CA(6,k,4))
  - https://math.nist.gov/coveringarrays/ipof/tables/table.5.5.html (NIST IPOG-F CA(5,k,5))
  - https://www.mdpi.com/2227-7390/12/12/1908 (Torres-Jimenez & Izquierdo-Marquez 2024, CPHF, v=7)
  - https://arxiv.org/pdf/2211.01209 (Upper bounds for covering arrays of higher index)
  - https://arxiv.org/pdf/1711.10040 (New Covering Array Numbers)
  - https://unpaywall.org/10.1007%2FS10623-011-9505-1 (Ji, Li, Yin, strength-5 CAs, DCC 2012)
<!-- VERIFYHASH_PRIOR_ART_END -->
