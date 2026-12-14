// Standalone Zero-Shortcut Exhaustive Verifier for Release #219 Covering Arrays
// Iterates directly over 100% of C(k, t) column t-subsets (0 <= c_0 < ... < c_{t-1} < k)
// evaluating exact t x t Gaussian-elimination determinants over GF(13) and GF(9) on every subset,
// verifying base-starter regeneration and full AGL(1, F_q)-orbit coverage on every residual subset.
// Build: g++ -O3 -std=c++20 verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact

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
    uint8_t add[16][16]{}, sub[16][16]{}, mul[16][16]{}, inv[16]{};
    void init(int q_) {
        q = q_;
        memset(add, 0, sizeof(add)); memset(sub, 0, sizeof(sub));
        memset(mul, 0, sizeof(mul)); memset(inv, 0, sizeof(inv));
        if (q == 9) {
            for (int a = 0; a < 9; ++a) {
                int a0 = a % 3, a1 = a / 3;
                for (int b = 0; b < 9; ++b) {
                    int b0 = b % 3, b1 = b / 3;
                    add[a][b] = (uint8_t)(((a0 + b0) % 3) + 3 * ((a1 + b1) % 3));
                    sub[a][b] = (uint8_t)(((a0 - b0 + 3) % 3) + 3 * ((a1 - b1 + 3) % 3));
                    mul[a][b] = (uint8_t)(((a0 * b0 + 2 * a1 * b1) % 3) + 3 * ((a0 * b1 + a1 * b0) % 3));
                }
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
    inline int canon_orbit_t(int t, const uint8_t* y) const {
        uint8_t d[6];
        for (int i = 1; i < t; ++i) d[i] = sub[y[i]][y[0]];
        int offset = 0, block = 1;
        for (int i = 0; i < t - 2; ++i) block *= q;
        for (int first = 1; first < t; ++first) {
            if (d[first] != 0) {
                uint8_t iv = inv[d[first]];
                int idx = 0;
                for (int j = first + 1; j < t; ++j) idx = idx * q + (int)mul[d[j]][iv];
                return offset + idx;
            }
            offset += block;
            block /= q;
        }
        return -1;
    }
};

static uint8_t det_t(const GF& F, int t, uint8_t m[6][6]) {
    uint8_t det = 1;
    for (int col = 0; col < t; ++col) {
        int piv = -1;
        for (int r = col; r < t; ++r) if (m[r][col] != 0) { piv = r; break; }
        if (piv < 0) return 0;
        if (piv != col) { for (int j = col; j < t; ++j) std::swap(m[col][j], m[piv][j]); det = F.sub[0][det]; }
        uint8_t pv = m[col][col], iv = F.inv[pv];
        det = F.mul[det][pv];
        for (int r = col + 1; r < t; ++r) {
            if (m[r][col] == 0) continue;
            uint8_t fac = F.mul[m[r][col]][iv];
            for (int j = col + 1; j < t; ++j) m[r][j] = F.sub[m[r][j]][F.mul[fac][m[col][j]]];
        }
    }
    return det;
}

struct Case {
    int t, k, q, expected_S, expected_res;
    const char* cphf_file;
    const char* ca_file;
};

static bool verify_case(const Case& cs) {
    GF F; F.init(cs.q);
    std::vector<std::vector<std::array<uint8_t, 6>>> cphf;
    {
        std::ifstream in(cs.cphf_file);
        if (!in) { fprintf(stderr, "Cannot open %s\n", cs.cphf_file); return false; }
        std::string line;
        while (std::getline(in, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line); std::string tok;
            std::vector<std::array<uint8_t, 6>> row;
            while (iss >> tok) {
                std::array<uint8_t, 6> p{};
                std::stringstream ss(tok); std::string it; int d = 0;
                while (std::getline(ss, it, ',')) p[d++] = (uint8_t)std::atoi(it.c_str());
                if (d != cs.t || p[0] != 1) return false;
                row.push_back(p);
            }
            if (!row.empty()) cphf.push_back(row);
        }
    }
    if ((int)cphf.size() != 3 || (int)cphf[0].size() != cs.k) return false;

    std::vector<std::vector<uint8_t>> starters;
    {
        std::ifstream in(cs.ca_file);
        if (!in) { fprintf(stderr, "Cannot open %s\n", cs.ca_file); return false; }
        std::string line;
        while (std::getline(in, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line); int v;
            std::vector<uint8_t> row;
            while (iss >> v) row.push_back((uint8_t)v);
            if ((int)row.size() != cs.k) return false;
            starters.push_back(std::move(row));
        }
    }
    if ((int)starters.size() != cs.expected_S) return false;

    int dim = cs.t - 1;
    std::vector<std::array<uint8_t, 5>> pg;
    std::function<void(int, int, std::array<uint8_t, 5>&)> gen_pg = [&](int first, int pos, std::array<uint8_t, 5>& cur) {
        if (pos == dim) { pg.push_back(cur); return; }
        for (int v = 0; v < cs.q; ++v) { cur[pos] = (uint8_t)v; gen_pg(first, pos + 1, cur); }
    };
    for (int first = 0; first < dim; ++first) {
        std::array<uint8_t, 5> cur{}; cur[first] = 1; gen_pg(first, first + 1, cur);
    }
    int num_orbs = (int)pg.size();
    int sidx = 0;
    for (int r = 0; r < 3; ++r) {
        for (const auto& dir : pg) {
            for (int j = 0; j < cs.k; ++j) {
                uint8_t v = 0;
                for (int d = 0; d < dim; ++d) v = F.add[v][F.mul[dir[d]][cphf[r][j][d + 1]]];
                if (starters[sidx][j] != v) {
                    fprintf(stderr, "Base starter mismatch at s=%d j=%d\n", sidx, j);
                    return false;
                }
            }
            ++sidx;
        }
    }

    uint64_t checked = 0;
    int res_cnt = 0;
    std::array<int, 6> sub{};
    std::vector<uint8_t> seen(num_orbs, 0);
    bool ok_all = true;

    std::function<void(int, int)> dfs = [&](int start, int depth) {
        if (!ok_all) return;
        if (depth == cs.t) {
            ++checked;
            for (int r = 0; r < 3; ++r) {
                uint8_t m[6][6];
                for (int i = 0; i < cs.t; ++i)
                    for (int d = 0; d < cs.t; ++d) m[i][d] = cphf[r][sub[i]][d];
                if (det_t(F, cs.t, m) != 0) return;
            }
            ++res_cnt;
            std::fill(seen.begin(), seen.end(), 0);
            int cov = 0;
            uint8_t y[6];
            for (const auto& s : starters) {
                for (int i = 0; i < cs.t; ++i) y[i] = s[sub[i]];
                int orb = F.canon_orbit_t(cs.t, y);
                if (orb >= 0 && !seen[orb]) { seen[orb] = 1; if (++cov == num_orbs) break; }
            }
            if (cov != num_orbs) {
                fprintf(stderr, "FAIL uncovered orbit on %s (%d/%d)\n", cs.ca_file, cov, num_orbs);
                ok_all = false;
            }
            return;
        }
        for (int c = start; c <= cs.k - (cs.t - depth); ++c) {
            sub[depth] = c;
            dfs(c + 1, depth + 1);
        }
    };
    dfs(0, 0);

    if (!ok_all || res_cnt != cs.expected_res) {
        fprintf(stderr, "FAIL %s: res=%d (expected %d)\n", cs.ca_file, res_cnt, cs.expected_res);
        return false;
    }
    long long N = (long long)cs.expected_S * cs.q * (cs.q - 1) + cs.q;
    printf("[PASS] CA(%lld; %d, %d, %d) | checked=%llu subsets (100%%) | residual=%d | S=%d\n",
           N, cs.t, cs.k, cs.q, (unsigned long long)checked, res_cnt, cs.expected_S);
    return true;
}

int main() {
    const Case cases[] = {
        {5, 34, 13, 7140, 0, "cphf/CPHF_3_34_13_5.txt", "arrays/CA_1113853_5_34_13.txt"},
        {5, 36, 13, 9018, 5, "cphf/near_CPHF_3_36_13_5.txt", "arrays/CA_1406821_5_36_13.txt"},
        {5, 37, 13, 9035, 10, "cphf/near_CPHF_3_37_13_5.txt", "arrays/CA_1409473_5_37_13.txt"},
        {5, 38, 13, 9095, 19, "cphf/near_CPHF_3_38_13_5.txt", "arrays/CA_1418833_5_38_13.txt"},
        {6, 21, 9, 22143, 0, "cphf/CPHF_3_21_9_6.txt", "arrays/CA_1594305_6_21_9.txt"},
        {6, 22, 9, 27359, 4, "cphf/near_CPHF_3_22_9_6.txt", "arrays/CA_1969857_6_22_9.txt"},
        {6, 23, 9, 27853, 14, "cphf/near_CPHF_3_23_9_6.txt", "arrays/CA_2005425_6_23_9.txt"},
    };
    for (const auto& cs : cases) {
        if (!verify_case(cs)) return 1;
    }
    printf("\nALL 7 COVERING ARRAYS EXHAUSTIVELY CERTIFIED BY DIRECT C++20 DETERMINANT CHECKER.\n");
    return 0;
}
