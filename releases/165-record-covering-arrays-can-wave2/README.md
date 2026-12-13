# New Upper Bounds for Higher-Strength Covering Arrays $\mathrm{CAN}(5, k, 4)$ and $\mathrm{CAN}(6, k, 3)$

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25152369.svg)](https://doi.org/10.5281/zenodo.25152369)

This release provides **12 explicit, independently verified higher-strength covering arrays** that establish **12 new best-known upper bounds** on covering array numbers $\mathrm{CAN}(t, k, v)$:

- **8 strength-5 quaternary parameters** $\mathrm{CAN}(5, k, 4)$ for $k \in \{17, 18, 19, 20, 23, 24, 25, 26\}$ (reducing the best-known row counts by **12 to 248 rows** relative to the live December 13, 2026 `ca-tools` catalogue [2], by up to **360 rows** relative to Colbourn's Covering Array Tables [1], and by up to **561 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]).
- **4 strength-6 ternary parameters** $\mathrm{CAN}(6, k, 3)$ for $k \in \{15, 19, 20, 21\}$ (reducing the best-known row counts by **37 to 154 rows** relative to the live December 13, 2026 `ca-tools` catalogue [2] and by up to **469 rows** relative to the smallest previously archived explicit arrays in `ca-tools` [2]).

Every array is archived in plain space-separated integer format over $\{0, \dots, v - 1\}$, carries exact SHA-256 checksums, and is verified exhaustively across all **333,880,193** required $t$-tuples (**362,112** column $t$-subsets) by the standalone zero-dependency script [`verify_covering_arrays.py`](verify_covering_arrays.py).

> **Scope note:** These explicit arrays establish improved constructive upper bounds on $\mathrm{CAN}(t, k, v)$; no claim of global optimality is made. The best-known proven lower bounds in the December 13, 2026 `ca-tools` table [2] are $\mathrm{CAN}(5, k, 4) \ge 1344$ ($17 \le k \le 26$) and $\mathrm{CAN}(6, k, 3) \ge 1215$ ($15 \le k \le 21$).

## Summary of New Upper Bounds

| Array | Parameters $(t, k, v)$ | Explicit $N$ | Constant Rows | $\mathrm{AGL}(1, \mathbb{F}_v)$ | Colbourn Table (2024) | Live `ca-tools` Bound (2026-12-13) | Prior Smallest Explicit Array | $\Delta$ vs. Live | $\Delta$ vs. Colbourn | $\Delta$ vs. Explicit |
|---|---|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| [`CA(3532; 5, 17, 4)`](arrays/CA_3532_5_17_4.txt) | $(5, 17, 4)$ | **3532** | 4 | Yes | 3580 | 3580 | 4093 | **-48** | **-48** | **-561** |
| [`CA(3640; 5, 18, 4)`](arrays/CA_3640_5_18_4.txt) | $(5, 18, 4)$ | **3640** | 4 | Yes | 3820 | 3820 | 4093 | **-180** | **-180** | **-453** |
| [`CA(3844; 5, 19, 4)`](arrays/CA_3844_5_19_4.txt) | $(5, 19, 4)$ | **3844** | 4 | Yes | 3964 | 3964 | 4093 | **-120** | **-120** | **-249** |
| [`CA(4048; 5, 20, 4)`](arrays/CA_4048_5_20_4.txt) | $(5, 20, 4)$ | **4048** | 4 | Yes | 4060 | 4060 | 4093 | **-12** | **-12** | **-45** |
| [`CA(4456; 5, 23, 4)`](arrays/CA_4456_5_23_4.txt) | $(5, 23, 4)$ | **4456** | 4 | Yes | 4600 | 4600 | 4600 | **-144** | **-144** | **-144** |
| [`CA(4588; 5, 24, 4)`](arrays/CA_4588_5_24_4.txt) | $(5, 24, 4)$ | **4588** | 4 | Yes | 4847 | 4775 | 4775 | **-187** | **-259** | **-187** |
| [`CA(4684; 5, 25, 4)`](arrays/CA_4684_5_25_4.txt) | $(5, 25, 4)$ | **4684** | 4 | Yes | 5044 | 4932 | 4932 | **-248** | **-360** | **-248** |
| [`CA(4864; 5, 26, 4)`](arrays/CA_4864_5_26_4.txt) | $(5, 26, 4)$ | **4864** | 4 | Yes | 5092 | 5080 | 5080 | **-216** | **-228** | **-216** |
| [`CA(2835; 6, 15, 3)`](arrays/CA_2835_6_15_3.txt) | $(6, 15, 3)$ | **2835** | 3 | Yes | 2901 | 2872 | 2872 | **-37** | **-66** | **-37** |
| [`CA(3807; 6, 19, 3)`](arrays/CA_3807_6_19_3.txt) | $(6, 19, 3)$ | **3807** | 3 | Yes | 3961 | 3961 | 4050 | **-154** | **-154** | **-243** |
| [`CA(3945; 6, 20, 3)`](arrays/CA_3945_6_20_3.txt) | $(6, 20, 3)$ | **3945** | 3 | Yes | 4006 | 4006 | 4359 | **-61** | **-61** | **-414** |
| [`CA(4065; 6, 21, 3)`](arrays/CA_4065_6_21_3.txt) | $(6, 21, 3)$ | **4065** | 3 | Yes | 4200 | 4200 | 4534 | **-135** | **-135** | **-469** |

## Intrinsic Algebraic Properties

Every array $A \in \mathbb{F}_v^{N \times k}$ in this archive satisfies the following exact structural invariants (all verified programmatically by [`verify_covering_arrays.py`](verify_covering_arrays.py)):

1. **Exact strength-$t$ coverage:** For every $t$-subset of columns $\{c_1, \dots, c_t\} \subseteq \{0, \dots, k - 1\}$, the projected $N \times t$ subarray contains every tuple in $\mathbb{F}_v^t$ at least once.
2. **Global affine invariance under $\mathrm{AGL}(1, \mathbb{F}_v)$:** Identifying the alphabet $\{0, \dots, v - 1\}$ with $\mathbb{F}_3$ (for $v = 3$) or $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$ with $0 \leftrightarrow 0, 1 \leftrightarrow 1, 2 \leftrightarrow x, 3 \leftrightarrow x + 1$ (for $v = 4$), the row set of $A$ is closed under every global affine map $r \mapsto a \cdot r + b$ ($a \in \mathbb{F}_v^\times$, $b \in \mathbb{F}_v$).
3. **Full constant-row multiplicity:** Every array contains all $v$ constant rows $(c, c, \dots, c)$ for $c \in \mathbb{F}_v$, and zero duplicate rows. Because $\mathrm{AGL}(1, \mathbb{F}_v)$ acts freely on non-constant rows over the field $\mathbb{F}_v$, every non-constant orbit has size exactly $v(v - 1)$, so $N \equiv v \pmod{v(v - 1)}$ (i.e., $N \equiv 4 \pmod{12}$ for $v = 4$ and $N \equiv 3 \pmod{6}$ for $v = 3$). Retaining all $v$ constant rows makes every array directly compatible with recursive and product constructions that exploit constant rows.

## Independent Verification

Run the zero-dependency Python 3 verifier from the repository root:

```bash
python3 verify_covering_arrays.py
sha256sum -c SHA256SUMS
```

The verifier checks SHA-256 digests, dimensions, symbol ranges, uniqueness of rows, exact constant-row counts, $\mathrm{AGL}(1, \mathbb{F}_v)$ closure, exhaustive coverage over all $\binom{k}{t} v^t$ required $t$-tuples, and mandatory negative (must-fail) mutation controls confirming that removing a single non-constant $\mathrm{AGL}(1, \mathbb{F}_v)$ orbit breaks strength-$t$ coverage.

## Repository Contents

- `arrays/CA_<N>_<t>_<k>_<v>.txt`: 12 explicit covering arrays (one row per line, space-separated symbols in `0..v-1`).
- `arrays/index.json`: Machine-readable catalogue of parameters, verified invariants, baseline comparisons, and SHA-256 digests.
- `verify_covering_arrays.py`: Standalone zero-dependency exhaustive verifier and mutation test.
- `SHA256SUMS`, `CITATION.cff`, `.zenodo.json`, `LICENSE`.

## References

1. C. J. Colbourn, *Covering Array Tables for $t = 2, 3, 4, 5, 6$*, Arizona State University (`catable.html`, November 2024 snapshot archived in `chrispbsmolen/ca-tools` and `ugroempi/CAs`).
2. C. Smolen, *Covering Array Tools (`ca-tools` / `coveringarraytools.org`)*, live verified covering array catalogue (`table/ca_frame.csv`, `table/wanted.csv`, and `table/lower_bounds.csv`, commit `875c226d`, checked 2026-12-13; including the December 6–8, 2026 verified explicit entries for $\mathrm{CA}(4775; 5, 24, 4)$, $\mathrm{CA}(4932; 5, 25, 4)$, $\mathrm{CA}(5080; 5, 26, 4)$, and $\mathrm{CA}(2872; 6, 15, 3)$).
3. C. J. Colbourn and E. Lanus, *"Subspace restrictions and affine composition for covering perfect hash families"*, The Art of Discrete and Applied Mathematics 1(2) (2018), #P2.03, DOI: `10.26493/2590-9770.1220.3a1`.
4. I. Izquierdo-Marquez, J. Torres-Jimenez, B. Acevedo-Juarez, and H. Avila-George, *"A greedy-metaheuristic 3-stage approach to construct covering arrays"*, Information Sciences 460–461 (2018), 172–189, DOI: `10.1016/j.ins.2018.05.047`.
5. J. Torres-Jimenez and I. Izquierdo-Marquez, *Mathematical Problems in Engineering* 2018 (2018), Article ID 1860673, DOI: `10.1155/2018/1860673` (covering perfect hash family upper bounds `CPHF 3-stage (TJ-IM)` for $\mathrm{CAN}(6, k, 3)$, as recorded in [1, 2]).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T11:30:55Z`
- **Strongest Prior Published Record Checked:** Live ca-tools catalogue (Smolen, table/ca_frame.csv, checked 2026-12-13): CAN(5,k,4) ≤ 3580/3820/3964/4060/4600/4775/4932/5080 for k=17,18,19,20,23,24,25,26 (Colbourn–Lanus restricted SCPHF constructions and Dec 6–8 2026 entries), and CAN(6,k,3) ≤ 2872/3961/4006/4200 for k=15,19,20,21 (A7-orbit entry of 2026-12-06 and CPHF 3-stage by Torres-Jimenez & Izquierdo-Marquez). Minimum over all k' ≥ k matches these values, so deleting columns from a larger array gives nothing better. The NIST IPOG-F tables are much weaker (for example 5214 at (5,17,4) and 3623 at (6,15,3)).
- **Live External Sources Checked:**
  - https://raw.githubusercontent.com/chrispbsmolen/ca-tools/main/table/ca_frame.csv (live ca-tools catalogue, fetched 2026-12-13)
  - https://math.nist.gov/coveringarrays/ipof/tables/table.5.4.html (NIST IPOG-F CA(5,k,4))
  - https://math.nist.gov/coveringarrays/ipof/tables/table.6.3.html (NIST IPOG-F CA(6,k,3))
  - https://rdrr.io/cran/CAs/man/colbournBigFrame.html (Colbourn table snapshot in CAs R package)
  - https://doi.org/10.1155/2018/1860673 (Torres-Jimenez & Izquierdo-Marquez CPHF 3-stage)
  - https://arxiv.org/pdf/1711.10040 (New Covering Array Numbers)
  - https://arxiv.org/pdf/2510.13122 (strength-4 CAs from Mobius planes, 2025)
  - https://www.arxiv.org/pdf/1603.07809
<!-- VERIFYHASH_PRIOR_ART_END -->
