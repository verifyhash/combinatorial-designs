// Standalone zero-dependency C++20 exhaustive verifier for exact 3-block affine
// covering arrays of strengths t=5 and t=6 over GF(16), GF(17), GF(19), GF(23), GF(25).
// Compile: g++ -O3 -std=c++20 -fopenmp verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact
// Run:     ./verify_covering_arrays_exact

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

struct GF {
    int q = 0;
    uint8_t add[25][25]{}, sub[25][25]{}, mul[25][25]{}, inv[25]{}, neg[25]{};
    void init(int q_) {
        q = q_;
        memset(add, 0, sizeof(add)); memset(sub, 0, sizeof(sub));
        memset(mul, 0, sizeof(mul)); memset(inv, 0, sizeof(inv)); memset(neg, 0, sizeof(neg));
        if (q == 17 || q == 19 || q == 23) {
            for (int a = 0; a < q; ++a)
                for (int b = 0; b < q; ++b) {
                    add[a][b] = (uint8_t)((a + b) % q);
                    sub[a][b] = (uint8_t)((a - b + q) % q);
                    mul[a][b] = (uint8_t)((a * b) % q);
                }
        } else if (q == 16) {
            for (int a = 0; a < 16; ++a)
                for (int b = 0; b < 16; ++b) {
                    add[a][b] = (uint8_t)(a ^ b); sub[a][b] = (uint8_t)(a ^ b);
                    int p = 0, aa = a, bb = b;
                    for (int i = 0; i < 4; ++i) {
                        if (bb & 1) p ^= aa;
                        aa <<= 1; if (aa & 16) aa ^= 0b10011; bb >>= 1;
                    }
                    mul[a][b] = (uint8_t)p;
                }
        } else if (q == 25) {
            for (int a = 0; a < 25; ++a) {
                int a0 = a % 5, a1 = a / 5;
                for (int b = 0; b < 25; ++b) {
                    int b0 = b % 5, b1 = b / 5;
                    add[a][b] = (uint8_t)(((a0 + b0) % 5) + 5 * ((a1 + b1) % 5));
                    sub[a][b] = (uint8_t)(((a0 - b0 + 5) % 5) + 5 * ((a1 - b1 + 5) % 5));
                    mul[a][b] = (uint8_t)(((a0 * b0 + 2 * a1 * b1) % 5) + 5 * ((a0 * b1 + a1 * b0) % 5));
                }
            }
        } else { fprintf(stderr, "Unsupported q=%d\n", q); exit(1); }
        for (int a = 0; a < q; ++a) neg[a] = sub[0][a];
        for (int a = 1; a < q; ++a) {
            for (int b = 1; b < q; ++b) if (mul[a][b] == 1) { inv[a] = (uint8_t)b; break; }
            assert(inv[a] != 0);
        }
        for (int a = 0; a < q; ++a)
            for (int b = 0; b < q; ++b) {
                assert(add[a][b] == add[b][a] && mul[a][b] == mul[b][a]);
                for (int c = 0; c < q; ++c)
                    assert(mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]);
            }
    }
};

using Col = std::array<uint8_t, 6>;
using Block = std::vector<Col>;

static inline bool full_rank_direct(const GF& F, const Block& B, const uint8_t* idx, int t) {
    uint8_t m[6][6];
    for (int r = 0; r < t; ++r)
        for (int c = 0; c < t; ++c) m[r][c] = B[idx[r]][c];
    for (int col = 0; col < t; ++col) {
        int piv = -1;
        for (int r = col; r < t; ++r) if (m[r][col]) { piv = r; break; }
        if (piv < 0) return false;
        if (piv != col) for (int c = col; c < t; ++c) std::swap(m[col][c], m[piv][c]);
        uint8_t iv = F.inv[m[col][col]];
        for (int r = col + 1; r < t; ++r) {
            uint8_t v = m[r][col]; if (!v) continue;
            uint8_t fac = F.mul[v][iv];
            for (int c = col + 1; c < t; ++c) m[r][c] = F.sub[m[r][c]][F.mul[fac][m[col][c]]];
        }
    }
    return true;
}

static int mat_rank(const GF& F, std::vector<std::vector<uint8_t>> m) {
    int nr = (int)m.size(), nc = (int)m[0].size(), rk = 0;
    for (int c = 0; c < nc && rk < nr; ++c) {
        int piv = -1;
        for (int r = rk; r < nr; ++r) if (m[r][c]) { piv = r; break; }
        if (piv < 0) continue;
        if (piv != rk) std::swap(m[rk], m[piv]);
        uint8_t iv = F.inv[m[rk][c]];
        for (int r = rk + 1; r < nr; ++r) {
            uint8_t v = m[r][c]; if (!v) continue;
            uint8_t fac = F.mul[v][iv];
            for (int cc = c + 1; cc < nc; ++cc) m[r][cc] = F.sub[m[r][cc]][F.mul[fac][m[rk][cc]]];
        }
        ++rk;
    }
    return rk;
}

struct CaseSpec { const char* file; int t, q, k, d01, d02, d12, d012; uint64_t N; };

static const CaseSpec CASES[] = {
    {"arrays/CPHF_3_34_16_6.txt", 6, 16, 34, 4, 1, 1, 1, 50266096ULL},
    {"arrays/CPHF_3_34_17_6.txt", 6, 17, 34, 4, 1, 1, 1, 72329169ULL},
    {"arrays/CPHF_3_37_19_6.txt", 6, 19, 37, 4, 1, 1, 1, 141007303ULL},
    {"arrays/CPHF_3_43_23_6.txt", 6, 23, 43, 4, 1, 1, 1, 443827803ULL},
    {"arrays/CPHF_3_47_25_6.txt", 6, 25, 47, 4, 1, 1, 1, 732031225ULL},
    {"arrays/CPHF_3_53_23_5.txt", 5, 23, 53, 1, 1, 1, 1, 19308983ULL},
    {"arrays/CPHF_3_57_25_5.txt", 5, 25, 57, 1, 1, 1, 1, 29296825ULL},
};

int main() {
    uint64_t total_checked = 0;
    for (const auto& cs : CASES) {
        GF F; F.init(cs.q);
        std::ifstream in(cs.file);
        if (!in) { fprintf(stderr, "Cannot open %s\n", cs.file); return 1; }
        std::vector<Block> blocks;
        std::string line;
        while (std::getline(in, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line);
            std::string tok;
            Block B;
            while (iss >> tok) {
                assert(tok.front() == '(' && tok.back() == ')');
                std::string body = tok.substr(1, tok.size() - 2);
                Col col{}; int d = 0;
                std::istringstream bss(body);
                std::string num;
                while (std::getline(bss, num, ',')) {
                    int v = std::stoi(num);
                    assert(v >= 0 && v < cs.q);
                    col[d++] = (uint8_t)v;
                }
                assert(d == cs.t && col[0] == 1);
                B.push_back(col);
            }
            assert((int)B.size() == cs.k);
            blocks.push_back(B);
        }
        assert(blocks.size() == 3);

        auto to_rows = [&](const Block& B) {
            std::vector<std::vector<uint8_t>> R(cs.t, std::vector<uint8_t>(cs.k));
            for (int r = 0; r < cs.t; ++r)
                for (int j = 0; j < cs.k; ++j) R[r][j] = B[j][r];
            return R;
        };
        auto R0 = to_rows(blocks[0]), R1 = to_rows(blocks[1]), R2 = to_rows(blocks[2]);
        auto cat = [](const auto& A, const auto& B) { auto Z = A; Z.insert(Z.end(), B.begin(), B.end()); return Z; };
        assert(mat_rank(F, R0) == cs.t && mat_rank(F, R1) == cs.t && mat_rank(F, R2) == cs.t);
        int d01 = 2 * cs.t - mat_rank(F, cat(R0, R1));
        int d02 = 2 * cs.t - mat_rank(F, cat(R0, R2));
        int d12 = 2 * cs.t - mat_rank(F, cat(R1, R2));
        assert(d01 == cs.d01 && d02 == cs.d02 && d12 == cs.d12);

        uint64_t checked = 0, bad = 0, bad_no_b2 = 0;
        if (cs.t == 5) {
            #pragma omp parallel for reduction(+:checked,bad,bad_no_b2) schedule(dynamic)
            for (int a = 0; a < cs.k - 4; ++a)
                for (int b = a + 1; b < cs.k - 3; ++b)
                    for (int c = b + 1; c < cs.k - 2; ++c)
                        for (int d = c + 1; d < cs.k - 1; ++d)
                            for (int e = d + 1; e < cs.k; ++e) {
                                uint8_t idx[5] = {(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d, (uint8_t)e};
                                ++checked;
                                if (full_rank_direct(F, blocks[0], idx, 5)) continue;
                                if (full_rank_direct(F, blocks[1], idx, 5)) continue;
                                ++bad_no_b2;
                                if (full_rank_direct(F, blocks[2], idx, 5)) continue;
                                ++bad;
                            }
        } else {
            #pragma omp parallel for reduction(+:checked,bad,bad_no_b2) schedule(dynamic)
            for (int a = 0; a < cs.k - 5; ++a)
                for (int b = a + 1; b < cs.k - 4; ++b)
                    for (int c = b + 1; c < cs.k - 3; ++c)
                        for (int d = c + 1; d < cs.k - 2; ++d)
                            for (int e = d + 1; e < cs.k - 1; ++e)
                                for (int f = e + 1; f < cs.k; ++f) {
                                    uint8_t idx[6] = {(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d, (uint8_t)e, (uint8_t)f};
                                    ++checked;
                                    if (full_rank_direct(F, blocks[0], idx, 6)) continue;
                                    if (full_rank_direct(F, blocks[1], idx, 6)) continue;
                                    ++bad_no_b2;
                                    if (full_rank_direct(F, blocks[2], idx, 6)) continue;
                                    ++bad;
                                }
        }
        assert(bad == 0 && bad_no_b2 > 0);
        total_checked += checked;
        printf("[C++20 PASS] %-26s t=%d k=%2d q=%2d N=%llu | checked=%llu bad=0 (mutation no-B2 bad=%llu)\n",
               cs.file, cs.t, cs.k, cs.q, (unsigned long long)cs.N,
               (unsigned long long)checked, (unsigned long long)bad_no_b2);
    }
    printf("ALL 7 ARRAYS EXHAUSTIVELY CERTIFIED BY DIRECT t x t GAUSSIAN ELIMINATION: %llu SUBSETS\n",
           (unsigned long long)total_checked);
    return 0;
}
