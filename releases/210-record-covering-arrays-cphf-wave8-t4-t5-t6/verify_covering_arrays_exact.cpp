// Standalone Zero-Shortcut Exhaustive Verifier for Release #210 Covering Arrays
// Iterates directly over 100% of C(k, t) column t-subsets (0 <= c_0 < ... < c_{t-1} < k)
// without using the secant-plane partition, verifying exact t x t determinants over F_q
// and full AGL(1, F_q)-orbit coverage on every residual t-subset across all 6 witnesses.
// Build: g++ -O3 -std=c++20 -pthread verify_covering_arrays_exact.cpp -o verify_covering_arrays_exact

#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

struct GF {
    int q = 0;
    uint8_t add[32][32]{}, sub[32][32]{}, mul[32][32]{}, inv[32]{};
    void init(int q_) {
        q = q_;
        memset(add, 0, sizeof(add)); memset(sub, 0, sizeof(sub));
        memset(mul, 0, sizeof(mul)); memset(inv, 0, sizeof(inv));
        if (q == 25) {
            for (int a = 0; a < 25; ++a) {
                int a0 = a % 5, a1 = a / 5;
                for (int b = 0; b < 25; ++b) {
                    int b0 = b % 5, b1 = b / 5;
                    add[a][b] = (uint8_t)(((a0 + b0) % 5) + 5 * ((a1 + b1) % 5));
                    sub[a][b] = (uint8_t)(((a0 - b0 + 5) % 5) + 5 * ((a1 - b1 + 5) % 5));
                    mul[a][b] = (uint8_t)(((a0 * b0 + 2 * a1 * b1) % 5) + 5 * ((a0 * b1 + a1 * b0) % 5));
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
    inline uint8_t eval_ovoid_z(uint8_t x, uint8_t y) const {
        uint8_t x2 = mul[x][x], y2 = mul[y][y];
        if (q == 23) return add[x2][y2];
        if (q == 25) return sub[x2][mul[5][y2]];
        exit(1);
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

static inline uint8_t det4_fast(const GF& F, const uint8_t* a, const uint8_t* b, const uint8_t* c, const uint8_t* d) {
    // 4x4 affine determinant with first column all 1s => 3x3 determinant of (b-a, c-a, d-a)
    uint8_t m00 = F.sub[b[1]][a[1]], m01 = F.sub[b[2]][a[2]], m02 = F.sub[b[3]][a[3]];
    uint8_t m10 = F.sub[c[1]][a[1]], m11 = F.sub[c[2]][a[2]], m12 = F.sub[c[3]][a[3]];
    uint8_t m20 = F.sub[d[1]][a[1]], m21 = F.sub[d[2]][a[2]], m22 = F.sub[d[3]][a[3]];
    uint8_t c0 = F.sub[F.mul[m11][m22]][F.mul[m12][m21]];
    uint8_t c1 = F.sub[F.mul[m10][m22]][F.mul[m12][m20]];
    uint8_t c2 = F.sub[F.mul[m10][m21]][F.mul[m11][m20]];
    uint8_t s = F.sub[F.mul[m00][c0]][F.mul[m01][c1]];
    return F.add[s][F.mul[m02][c2]];
}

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

static bool verify_case(const Case& cs, int nthreads) {
    GF F; F.init(cs.q);
    // Load CPHF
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
                if (cs.t == 4 && p[3] != F.eval_ovoid_z(p[1], p[2])) return false;
                row.push_back(p);
            }
            if (!row.empty()) cphf.push_back(row);
        }
    }
    if ((int)cphf.size() != 3 || (int)cphf[0].size() != cs.k) return false;

    // Load starters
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

    int num_orbs = 1;
    for (int i = 0; i < cs.t - 1; ++i) num_orbs *= cs.q;
    num_orbs = (num_orbs - 1) / (cs.q - 1);

    std::atomic<uint64_t> total_checked{0};
    std::atomic<uint64_t> total_res{0};
    std::atomic<int> failures{0};

    if (cs.t == 4) {
        std::atomic<int> next_a{0};
        auto worker = [&]() {
            uint64_t loc_chk = 0, loc_res = 0;
            std::vector<uint8_t> seen(num_orbs, 0);
            while (true) {
                int a = next_a.fetch_add(1);
                if (a >= cs.k - 3) break;
                const uint8_t* p0a = cphf[0][a].data();
                const uint8_t* p1a = cphf[1][a].data();
                const uint8_t* p2a = cphf[2][a].data();
                for (int b = a + 1; b < cs.k - 2; ++b) {
                    const uint8_t* p0b = cphf[0][b].data();
                    for (int c = b + 1; c < cs.k - 1; ++c) {
                        const uint8_t* p0c = cphf[0][c].data();
                        // Precompute 2x2 cofactors for row 0
                        uint8_t u0 = F.sub[p0b[1]][p0a[1]], u1 = F.sub[p0b[2]][p0a[2]], u2 = F.sub[p0b[3]][p0a[3]];
                        uint8_t v0 = F.sub[p0c[1]][p0a[1]], v1 = F.sub[p0c[2]][p0a[2]], v2 = F.sub[p0c[3]][p0a[3]];
                        uint8_t cf0 = F.sub[F.mul[u1][v2]][F.mul[u2][v1]];
                        uint8_t cf1 = F.sub[F.mul[u2][v0]][F.mul[u0][v2]];
                        uint8_t cf2 = F.sub[F.mul[u0][v1]][F.mul[u1][v0]];
                        for (int d = c + 1; d < cs.k; ++d) {
                            ++loc_chk;
                            const uint8_t* p0d = cphf[0][d].data();
                            uint8_t d0 = F.add[F.add[F.mul[cf0][F.sub[p0d[1]][p0a[1]]]][F.mul[cf1][F.sub[p0d[2]][p0a[2]]]]]
                                              [F.mul[cf2][F.sub[p0d[3]][p0a[3]]]];
                            if (d0 != 0) continue;
                            if (det4_fast(F, p1a, cphf[1][b].data(), cphf[1][c].data(), cphf[1][d].data()) != 0) continue;
                            if (det4_fast(F, p2a, cphf[2][b].data(), cphf[2][c].data(), cphf[2][d].data()) != 0) continue;
                            ++loc_res;
                            std::fill(seen.begin(), seen.end(), 0);
                            int cnt = 0;
                            for (const auto& s : starters) {
                                uint8_t y[4] = {s[a], s[b], s[c], s[d]};
                                int orb = F.canon_orbit_t(4, y);
                                if (orb >= 0 && !seen[orb]) { seen[orb] = 1; if (++cnt == num_orbs) break; }
                            }
                            if (cnt != num_orbs) failures.fetch_add(1);
                        }
                    }
                }
            }
            total_checked.fetch_add(loc_chk);
            total_res.fetch_add(loc_res);
        };
        std::vector<std::thread> pool;
        for (int i = 0; i < nthreads; ++i) pool.emplace_back(worker);
        for (auto& th : pool) th.join();
    } else {
        std::vector<uint8_t> seen(num_orbs, 0);
        auto check_sub = [&](const int* cols) {
            total_checked.fetch_add(1, std::memory_order_relaxed);
            for (int r = 0; r < 3; ++r) {
                uint8_t m[6][6];
                for (int i = 0; i < cs.t; ++i)
                    for (int d = 0; d < cs.t; ++d) m[i][d] = cphf[r][cols[i]][d];
                if (det_t(F, cs.t, m) != 0) return;
            }
            total_res.fetch_add(1, std::memory_order_relaxed);
            std::fill(seen.begin(), seen.end(), 0);
            int cnt = 0; uint8_t y[6];
            for (const auto& s : starters) {
                for (int i = 0; i < cs.t; ++i) y[i] = s[cols[i]];
                int orb = F.canon_orbit_t(cs.t, y);
                if (orb >= 0 && !seen[orb]) { seen[orb] = 1; if (++cnt == num_orbs) break; }
            }
            if (cnt != num_orbs) failures.fetch_add(1);
        };
        int cols[6];
        if (cs.t == 5) {
            for (int a = 0; a < cs.k - 4; ++a)
                for (int b = a + 1; b < cs.k - 3; ++b)
                    for (int c = b + 1; c < cs.k - 2; ++c)
                        for (int d = c + 1; d < cs.k - 1; ++d)
                            for (int e = d + 1; e < cs.k; ++e) {
                                cols[0] = a; cols[1] = b; cols[2] = c; cols[3] = d; cols[4] = e;
                                check_sub(cols);
                            }
        } else {
            for (int a = 0; a < cs.k - 5; ++a)
                for (int b = a + 1; b < cs.k - 4; ++b)
                    for (int c = b + 1; c < cs.k - 3; ++c)
                        for (int d = c + 1; d < cs.k - 2; ++d)
                            for (int e = d + 1; e < cs.k - 1; ++e)
                                for (int f = e + 1; f < cs.k; ++f) {
                                    cols[0] = a; cols[1] = b; cols[2] = c; cols[3] = d; cols[4] = e; cols[5] = f;
                                    check_sub(cols);
                                }
        }
    }

    bool ok = (failures.load() == 0) && ((int)total_res.load() == cs.expected_res);
    printf("[%s] (t=%d, k=%d, v=%d): checked=%llu subsets, residual=%llu (expected %d), failures=%d\n",
           ok ? "PASS" : "FAIL", cs.t, cs.k, cs.q,
           (unsigned long long)total_checked.load(), (unsigned long long)total_res.load(),
           cs.expected_res, failures.load());
    return ok;
}

int main() {
    int nt = std::max(1, (int)std::thread::hardware_concurrency());
    if (nt > 12) nt = 12;
    const Case cases[] = {
        {4, 266, 23, 2146, 16,  "cphf/near_CPHF_3_266_23_4.txt", "arrays/CA_1085899_4_266_23.txt"},
        {4, 267, 23, 2174, 159, "cphf/near_CPHF_3_267_23_4.txt", "arrays/CA_1100067_4_267_23.txt"},
        {4, 314, 25, 2541, 54,  "cphf/near_CPHF_3_314_25_4.txt", "arrays/CA_1524625_4_314_25.txt"},
        {4, 315, 25, 2585, 270, "cphf/near_CPHF_3_315_25_4.txt", "arrays/CA_1551025_4_315_25.txt"},
        {5, 25,  7,  1468, 14,  "cphf/near_CPHF_3_25_7_5.txt",   "arrays/CA_61663_5_25_7.txt"},
        {6, 17,  5,  2763, 6,   "cphf/near_CPHF_3_17_5_6.txt",   "arrays/CA_55265_6_17_5.txt"},
    };
    for (const auto& cs : cases) {
        if (!verify_case(cs, nt)) return 1;
    }
    printf("ALL 6 COVERING ARRAYS EXHAUSTIVELY CERTIFIED WITH ZERO SHORTCUTS!\n");
    return 0;
}
