// Standalone zero-shortcut C++20 verifier for Release 176 covering arrays over GF(8) and GF(9).
// Directly scans EVERY C(k, 4) 4-subset against ALL AGL(1, GF(q)) starter rows without using any
// determinant fast-path, confirming that all q^2 + q + 1 non-constant AGL(1, GF(q)) orbits occur.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

struct GF {
    int q = 0;
    uint8_t add[16][16]{}, sub[16][16]{}, mul[16][16]{}, inv[16]{};
    void init(int q_) {
        q = q_;
        if (q == 8) {
            for (int a = 0; a < 8; ++a)
                for (int b = 0; b < 8; ++b) {
                    add[a][b] = a ^ b; sub[a][b] = a ^ b;
                    int p = 0, aa = a, bb = b;
                    for (int i = 0; i < 3; ++i) {
                        if (bb & 1) p ^= aa;
                        aa <<= 1; if (aa & 8) aa ^= 0b1011; bb >>= 1;
                    }
                    mul[a][b] = p;
                }
        } else if (q == 9) {
            for (int a = 0; a < 9; ++a) {
                int a0 = a % 3, a1 = a / 3;
                for (int b = 0; b < 9; ++b) {
                    int b0 = b % 3, b1 = b / 3;
                    add[a][b] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3);
                    sub[a][b] = ((a0 - b0 + 3) % 3) + 3 * ((a1 - b1 + 3) % 3);
                    mul[a][b] = ((a0 * b0 + 2 * a1 * b1) % 3) + 3 * ((a0 * b1 + a1 * b0) % 3);
                }
            }
        } else { fprintf(stderr, "Unsupported q=%d\n", q); exit(1); }
        for (int a = 1; a < q; ++a)
            for (int b = 1; b < q; ++b)
                if (mul[a][b] == 1) { inv[a] = b; break; }
    }
    inline int canon(uint8_t y0, uint8_t y1, uint8_t y2, uint8_t y3) const {
        uint8_t d1 = sub[y1][y0], d2 = sub[y2][y0], d3 = sub[y3][y0];
        if (d1) { uint8_t iv = inv[d1]; return mul[d2][iv] * q + mul[d3][iv]; }
        if (d2) { uint8_t iv = inv[d2]; return q * q + mul[d3][iv]; }
        if (d3) return q * q + q;
        return -1;
    }
};

struct Spec { const char* path; int q; int k; int expected_starters; int expected_N; };

int main() {
    Spec specs[] = {
        {"arrays/CA_19665_4_47_9.txt", 9, 47, 273, 19665},
        {"arrays/CA_24273_4_49_9.txt", 9, 49, 337, 24273},
        {"arrays/CA_15016_4_43_8.txt", 8, 43, 268, 15016},
        {"arrays/CA_15128_4_45_8.txt", 8, 45, 270, 15128},
        {"arrays/CA_15240_4_46_8.txt", 8, 46, 272, 15240},
    };
    for (const auto& sp : specs) {
        GF F; F.init(sp.q);
        int num_orbs = sp.q * sp.q + sp.q + 1;
        std::ifstream in(sp.path);
        if (!in) { fprintf(stderr, "Missing %s\n", sp.path); return 1; }
        std::vector<std::vector<uint8_t>> rows;
        std::string line;
        while (std::getline(in, line)) {
            if (line.empty() || line[0] == '#') continue;
            std::istringstream iss(line);
            std::vector<uint8_t> r;
            int v;
            while (iss >> v) r.push_back((uint8_t)v);
            if (!r.empty()) {
                if ((int)r.size() != sp.k) { fprintf(stderr, "Bad col count in %s\n", sp.path); return 1; }
                rows.push_back(std::move(r));
            }
        }
        if ((int)rows.size() != sp.expected_starters ||
            (int)rows.size() * sp.q * (sp.q - 1) + sp.q != sp.expected_N) {
            fprintf(stderr, "Row count mismatch in %s\n", sp.path);
            return 1;
        }
        uint32_t stamp = 0;
        std::vector<uint32_t> seen(num_orbs, 0);
        long long subs = 0;
        for (int a = 0; a < sp.k; ++a)
            for (int b = a + 1; b < sp.k; ++b)
                for (int c = b + 1; c < sp.k; ++c)
                    for (int d = c + 1; d < sp.k; ++d) {
                        ++stamp;
                        int cov = 0;
                        for (const auto& r : rows) {
                            int oid = F.canon(r[a], r[b], r[c], r[d]);
                            if (oid >= 0 && seen[oid] != stamp) {
                                seen[oid] = stamp;
                                if (++cov == num_orbs) break;
                            }
                        }
                        if (cov != num_orbs) {
                            fprintf(stderr, "[FAIL] %s subset (%d,%d,%d,%d): %d/%d\n",
                                    sp.path, a, b, c, d, cov, num_orbs);
                            return 1;
                        }
                        ++subs;
                    }
        printf("[EXACT PASS] %s: N=%d, all %lld 4-subsets cover all %d AGL(1,GF(%d)) orbits\n",
               sp.path, sp.expected_N, subs, num_orbs, sp.q);
    }
    printf("[VERIFY PASS] All 5 covering arrays exact-verified.\n");
    return 0;
}
