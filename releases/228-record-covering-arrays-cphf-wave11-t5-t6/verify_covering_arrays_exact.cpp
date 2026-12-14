// Standalone zero-shortcut C++20 exhaustive verifier for Release #228.
// Evaluates direct t x t Gaussian elimination over GF(q) on every t-subset 0 <= c_0 < ... < c_{t-1} < k
// across all 11 arrays (7,680,605 subsets in total), verifies exact base starter regeneration,
// and certifies 100% of non-constant AGL(1, F_q)-orbits on every residual t-subset.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

struct GF {
    int q = 0;
    uint8_t add[24][24]{}, sub[24][24]{}, mul[24][24]{}, inv[24]{};
    void init(int q_) {
        q = q_;
        memset(add, 0, sizeof(add)); memset(sub, 0, sizeof(sub));
        memset(mul, 0, sizeof(mul)); memset(inv, 0, sizeof(inv));
        if (q == 16) {
            for (int a = 0; a < 16; ++a)
                for (int b = 0; b < 16; ++b) {
                    add[a][b] = (uint8_t)(a ^ b);
                    sub[a][b] = (uint8_t)(a ^ b);
                    int p = 0, aa = a, bb = b;
                    for (int i = 0; i < 4; ++i) {
                        if (bb & 1) p ^= aa;
                        aa <<= 1;
                        if (aa & 16) aa ^= 0b10011;
                        bb >>= 1;
                    }
                    mul[a][b] = (uint8_t)p;
                }
        } else {
            for (int a = 0; a < q; ++a)
                for (int b = 0; b < q; ++b) {
                    add[a][b] = (uint8_t)((a + b) % q);
                    sub[a][b] = (uint8_t)((a - b + q) % q);
                    mul[a][b] = (uint8_t)((a * b) % q);
                }
        }
        for (int a = 1; a < q; ++a)
            for (int b = 1; b < q; ++b)
                if (mul[a][b] == 1) { inv[a] = (uint8_t)b; break; }
    }
};

static inline bool det_nonzero(const GF& F, int t, uint8_t m[6][6]) {
    for (int col = 0; col < t; ++col) {
        int piv = -1;
        for (int r = col; r < t; ++r) if (m[r][col] != 0) { piv = r; break; }
        if (piv < 0) return false;
        if (piv != col) {
            for (int j = col; j < t; ++j) std::swap(m[col][j], m[piv][j]);
        }
        uint8_t iv = F.inv[m[col][col]];
        for (int r = col + 1; r < t; ++r) {
            if (m[r][col] == 0) continue;
            uint8_t fac = F.mul[m[r][col]][iv];
            for (int j = col + 1; j < t; ++j) m[r][j] = F.sub[m[r][j]][F.mul[fac][m[col][j]]];
        }
    }
    return true;
}

static inline int canon_orbit(const GF& F, int t, const uint8_t* y) {
    uint8_t d[6];
    for (int i = 1; i < t; ++i) d[i] = F.sub[y[i]][y[0]];
    int q = F.q, offset = 0, block = 1;
    for (int i = 0; i < t - 2; ++i) block *= q;
    for (int first = 1; first < t; ++first) {
        if (d[first] != 0) {
            uint8_t iv = F.inv[d[first]];
            int idx = 0;
            for (int j = first + 1; j < t; ++j) idx = idx * q + (int)F.mul[d[j]][iv];
            return offset + idx;
        }
        offset += block;
        block /= q;
    }
    return -1;
}

struct CaseSpec {
    int t, k, q;
    long long N;
    int expected_res;
    const char* cphf_file;
    const char* ca_file;
};

static const CaseSpec CASES[] = {
    {5, 39, 16, 3145696LL, 0, "cphf/CPHF_3_39_16_5.txt", "arrays/CA_3145696_5_39_16.txt"},
    {5, 40, 16, 4009696LL, 1, "cphf/near_CPHF_3_40_16_5.txt", "arrays/CA_4009696_5_40_16.txt"},
    {5, 42, 16, 4017376LL, 9, "cphf/near_CPHF_3_42_16_5.txt", "arrays/CA_4017376_5_42_16.txt"},
    {5, 43, 17, 5443281LL, 3, "cphf/near_CPHF_3_43_17_5.txt", "arrays/CA_5443281_5_43_17.txt"},
    {5, 44, 17, 5448721LL, 7, "cphf/near_CPHF_3_44_17_5.txt", "arrays/CA_5448721_5_44_17.txt"},
    {5, 46, 19, 9536005LL, 4, "cphf/near_CPHF_3_46_19_5.txt", "arrays/CA_9536005_5_46_19.txt"},
    {5, 47, 19, 9540109LL, 8, "cphf/near_CPHF_3_47_19_5.txt", "arrays/CA_9540109_5_47_19.txt"},
    {6, 23, 11, 5314661LL, 0, "cphf/CPHF_3_23_11_6.txt", "arrays/CA_5314661_6_23_11.txt"},
    {6, 24, 11, 6648411LL, 2, "cphf/near_CPHF_3_24_11_6.txt", "arrays/CA_6648411_6_24_11.txt"},
    {6, 25, 13, 14480401LL, 0, "cphf/CPHF_3_25_13_6.txt", "arrays/CA_14480401_6_25_13.txt"},
    {6, 26, 13, 18276817LL, 1, "cphf/near_CPHF_3_26_13_6.txt", "arrays/CA_18276817_6_26_13.txt"},
};

int main() {
    uint64_t grand_subsets = 0;
    for (const auto& cs : CASES) {
        GF F; F.init(cs.q);
        // Load CPHF
        std::vector<std::vector<std::array<uint8_t, 6>>> cphf;
        std::ifstream fin(cs.cphf_file);
        if (!fin) { fprintf(stderr, "Cannot open %s\n", cs.cphf_file); return 1; }
        std::string line;
        while (std::getline(fin, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line);
            std::vector<std::array<uint8_t, 6>> row;
            std::string tok;
            while (iss >> tok) {
                std::array<uint8_t, 6> p{};
                int idx = 0;
                std::stringstream ss(tok);
                std::string item;
                while (std::getline(ss, item, ',')) p[idx++] = (uint8_t)std::atoi(item.c_str());
                if (idx != cs.t || p[0] != 1) { fprintf(stderr, "Bad point in %s\n", cs.cphf_file); return 1; }
                row.push_back(p);
            }
            cphf.push_back(std::move(row));
        }
        if (cphf.size() != 3 || (int)cphf[0].size() != cs.k) { fprintf(stderr, "Dim mismatch in %s\n", cs.cphf_file); return 1; }

        // Load starters
        std::vector<std::vector<uint8_t>> starters;
        std::ifstream fca(cs.ca_file);
        if (!fca) { fprintf(stderr, "Cannot open %s\n", cs.ca_file); return 1; }
        while (std::getline(fca, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line);
            std::vector<uint8_t> row;
            int v;
            while (iss >> v) row.push_back((uint8_t)v);
            if ((int)row.size() != cs.k) { fprintf(stderr, "Row len mismatch in %s\n", cs.ca_file); return 1; }
            starters.push_back(std::move(row));
        }
        long long N_calc = (long long)starters.size() * cs.q * (cs.q - 1) + cs.q;
        if (N_calc != cs.N) { fprintf(stderr, "N mismatch: %lld vs %lld\n", N_calc, cs.N); return 1; }

        // Verify base starter regeneration
        int dim = cs.t - 1;
        std::vector<std::array<uint8_t, 5>> pg;
        std::function<void(int, std::array<uint8_t, 5>&)> gen_pg = [&](int pos, std::array<uint8_t, 5>& cur) {
            if (pos == dim) { pg.push_back(cur); return; }
            for (int v = 0; v < cs.q; ++v) { cur[pos] = (uint8_t)v; gen_pg(pos + 1, cur); }
        };
        for (int first = 0; first < dim; ++first) {
            std::array<uint8_t, 5> cur{};
            cur[first] = 1;
            gen_pg(first + 1, cur);
        }
        int num_orbs = (int)pg.size();
        size_t s_idx = 0;
        for (int r = 0; r < 3; ++r) {
            for (const auto& dir : pg) {
                for (int j = 0; j < cs.k; ++j) {
                    uint8_t acc = 0;
                    for (int d = 0; d < dim; ++d) acc = F.add[acc][F.mul[dir[d]][cphf[r][j][d + 1]]];
                    if (starters[s_idx][j] != acc) { fprintf(stderr, "Base starter mismatch\n"); return 1; }
                }
                ++s_idx;
            }
        }

        // Zero-shortcut exhaustive t x t Gaussian elimination on EVERY t-subset
        std::vector<std::array<int, 6>> residuals;
        std::array<int, 6> sub{};
        uint64_t checked = 0;
        std::function<void(int, int)> dfs = [&](int start, int depth) {
            if (depth == cs.t) {
                ++checked;
                for (int r = 0; r < 3; ++r) {
                    uint8_t m[6][6];
                    for (int i = 0; i < cs.t; ++i)
                        for (int d = 0; d < cs.t; ++d) m[i][d] = cphf[r][sub[i]][d];
                    if (det_nonzero(F, cs.t, m)) return;
                }
                residuals.push_back(sub);
                return;
            }
            for (int c = start; c <= cs.k - (cs.t - depth); ++c) {
                sub[depth] = c;
                dfs(c + 1, depth + 1);
            }
        };
        dfs(0, 0);

        if ((int)residuals.size() != cs.expected_res) {
            fprintf(stderr, "Residual count mismatch for %s: %zu vs %d\n", cs.ca_file, residuals.size(), cs.expected_res);
            return 1;
        }
        for (const auto& rs : residuals) {
            std::vector<uint8_t> seen(num_orbs, 0);
            int cov = 0;
            uint8_t y[6];
            for (const auto& s : starters) {
                for (int i = 0; i < cs.t; ++i) y[i] = s[rs[i]];
                int o = canon_orbit(F, cs.t, y);
                if (o >= 0 && !seen[o]) { seen[o] = 1; ++cov; }
            }
            if (cov != num_orbs) {
                fprintf(stderr, "Residual orbit check FAILED: %d/%d\n", cov, num_orbs);
                return 1;
            }
        }
        grand_subsets += checked;
        printf("[EXACT C++20 PASS] CA(%lld; %d, %d, %d): %llu subsets checked directly, %zu residuals certified\n",
               cs.N, cs.t, cs.k, cs.q, (unsigned long long)checked, residuals.size());
    }
    printf("[ALL EXACT C++20 PASS] 11 arrays | %llu column t-subsets directly certified!\n",
           (unsigned long long)grand_subsets);
    return 0;
}
