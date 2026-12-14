// Standalone zero-shortcut C++20 verifier for Release 208 covering arrays over GF(16), GF(17), and GF(19).
// Default mode: iterates directly over EVERY 0 <= a < b < c < d < k across all 9 arrays (263,801,182
// 4-subsets, without using the secant-plane partition), verifies exact 4x4 affine determinants over GF(q)
// in rows 0..2, verifies PG(2, q) base-starter expansion verbatim, and checks all q^2 + q + 1 AGL(1, GF(q))
// orbits directly against the starter rows on every residual coplanar 4-subset.
// Optional --full-starters mode: additionally bypasses the determinant identity and checks all 263,801,182
// 4-subsets directly against the AGL(1, GF(q)) starter rows using std::thread.

#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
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
        if (q == 16) {
            for (int a = 0; a < 16; ++a)
                for (int b = 0; b < 16; ++b) {
                    add[a][b] = (uint8_t)(a ^ b);
                    sub[a][b] = (uint8_t)(a ^ b);
                    int p = 0, aa = a, bb = b;
                    for (int i = 0; i < 4; ++i) {
                        if (bb & 1) p ^= aa;
                        aa <<= 1; if (aa & 16) aa ^= 0b10011; bb >>= 1;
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
    uint8_t eval_z(uint8_t x, uint8_t y) const {
        uint8_t x2 = mul[x][x], y2 = mul[y][y];
        if (q == 16) return add[add[x2][mul[x][y]]][mul[8][y2]];
        if (q == 17) return add[x2][mul[3][y2]];
        return add[x2][y2];
    }
    inline int canon(uint8_t y0, uint8_t y1, uint8_t y2, uint8_t y3) const {
        uint8_t d1 = sub[y1][y0], d2 = sub[y2][y0], d3 = sub[y3][y0];
        if (d1) { uint8_t iv = inv[d1]; return (int)mul[d2][iv] * q + (int)mul[d3][iv]; }
        if (d2) { uint8_t iv = inv[d2]; return q * q + (int)mul[d3][iv]; }
        if (d3) return q * q + q;
        return -1;
    }
};

struct Pt3 { uint8_t x, y, z; };
struct Spec {
    const char* cphf_path;
    const char* arr_path;
    int q;
    int k;
    int expected_starters;
    int expected_N;
    int expected_res4;
};

int main(int argc, char** argv) {
    bool full_starters = false;
    for (int i = 1; i < argc; ++i) {
        if (std::string(argv[i]) == "--full-starters") full_starters = true;
    }
    Spec specs[] = {
        {"cphf/CPHF_3_107_16_4.txt",      "arrays/CA_196576_4_107_16.txt", 16, 107,  819, 196576,   0},
        {"cphf/CPHF_3_146_17_4.txt",      "arrays/CA_250529_4_146_17.txt", 17, 146,  921, 250529,   0},
        {"cphf/near_CPHF_3_147_17_4.txt", "arrays/CA_322065_4_147_17.txt", 17, 147, 1184, 322065,  40},
        {"cphf/near_CPHF_3_148_17_4.txt", "arrays/CA_325057_4_148_17.txt", 17, 148, 1195, 325057,  83},
        {"cphf/near_CPHF_3_149_17_4.txt", "arrays/CA_328593_4_149_17.txt", 17, 149, 1208, 328593, 133},
        {"cphf/CPHF_3_182_19_4.txt",      "arrays/CA_390925_4_182_19.txt", 19, 182, 1143, 390925,   0},
        {"cphf/near_CPHF_3_183_19_4.txt", "arrays/CA_505495_4_183_19.txt", 19, 183, 1478, 505495,  67},
        {"cphf/near_CPHF_3_184_19_4.txt", "arrays/CA_512335_4_184_19.txt", 19, 184, 1498, 512335, 137},
        {"cphf/near_CPHF_3_185_19_4.txt", "arrays/CA_517807_4_185_19.txt", 19, 185, 1514, 517807, 205},
    };

    long long grand_subs = 0;
    for (const auto& sp : specs) {
        GF F; F.init(sp.q);
        const int q = sp.q, k = sp.k, num_orbs = q * q + q + 1;

        // Load CPHF
        std::vector<std::vector<Pt3>> cphf;
        {
            std::ifstream in(sp.cphf_path);
            if (!in) { fprintf(stderr, "Missing %s\n", sp.cphf_path); return 1; }
            std::string line;
            while (std::getline(in, line)) {
                if (line.empty() || line[0] == '#') continue;
                std::istringstream iss(line);
                std::vector<Pt3> row;
                std::string tok;
                while (iss >> tok) {
                    int c0, x, y, z;
                    if (sscanf(tok.c_str(), "%d,%d,%d,%d", &c0, &x, &y, &z) != 4 ||
                        c0 != 1 || F.eval_z((uint8_t)x, (uint8_t)y) != (uint8_t)z) {
                        fprintf(stderr, "Invalid ovoid point in %s\n", sp.cphf_path);
                        return 1;
                    }
                    row.push_back({(uint8_t)x, (uint8_t)y, (uint8_t)z});
                }
                if (!row.empty()) cphf.push_back(std::move(row));
            }
            if (cphf.size() != 3 || (int)cphf[0].size() != k) {
                fprintf(stderr, "Bad CPHF dims in %s\n", sp.cphf_path);
                return 1;
            }
        }

        // Load starters
        std::vector<std::vector<uint8_t>> rows;
        {
            std::ifstream in(sp.arr_path);
            if (!in) { fprintf(stderr, "Missing %s\n", sp.arr_path); return 1; }
            std::string line;
            while (std::getline(in, line)) {
                if (line.empty() || line[0] == '#') continue;
                std::istringstream iss(line);
                std::vector<uint8_t> r;
                int v;
                while (iss >> v) r.push_back((uint8_t)v);
                if (!r.empty()) {
                    if ((int)r.size() != k) { fprintf(stderr, "Bad col width in %s\n", sp.arr_path); return 1; }
                    rows.push_back(std::move(r));
                }
            }
            if ((int)rows.size() != sp.expected_starters ||
                (int)rows.size() * q * (q - 1) + q != sp.expected_N) {
                fprintf(stderr, "Starter/N mismatch in %s\n", sp.arr_path);
                return 1;
            }
        }

        // Verify PG(2, q) base starter expansion verbatim
        int sidx = 0;
        for (int r = 0; r < 3; ++r) {
            auto check_dir = [&](uint8_t c1, uint8_t c2, uint8_t c3) -> bool {
                for (int j = 0; j < k; ++j) {
                    uint8_t v = F.add[F.add[F.mul[c1][cphf[r][j].x]][F.mul[c2][cphf[r][j].y]]][F.mul[c3][cphf[r][j].z]];
                    if (rows[sidx][j] != v) return false;
                }
                ++sidx;
                return true;
            };
            for (int x2 = 0; x2 < q; ++x2)
                for (int x3 = 0; x3 < q; ++x3)
                    if (!check_dir(1, (uint8_t)x2, (uint8_t)x3)) { fprintf(stderr, "Base mismatch %s\n", sp.arr_path); return 1; }
            for (int x3 = 0; x3 < q; ++x3)
                if (!check_dir(0, 1, (uint8_t)x3)) { fprintf(stderr, "Base mismatch %s\n", sp.arr_path); return 1; }
            if (!check_dir(0, 0, 1)) { fprintf(stderr, "Base mismatch %s\n", sp.arr_path); return 1; }
        }

        // Exhaustive O(k^4) scan over ALL 0 <= a < b < c < d < k (zero secant-plane shortcut!)
        long long subs = 0;
        int res4 = 0;
        const auto& r0 = cphf[0];
        const auto& r1 = cphf[1];
        const auto& r2 = cphf[2];
        std::vector<uint32_t> seen(num_orbs, 0);
        uint32_t stamp = 0;

        for (int a = 0; a < k - 3; ++a) {
            for (int b = a + 1; b < k - 2; ++b) {
                uint8_t u0x = F.sub[r0[b].x][r0[a].x], u0y = F.sub[r0[b].y][r0[a].y], u0z = F.sub[r0[b].z][r0[a].z];
                uint8_t u1x = F.sub[r1[b].x][r1[a].x], u1y = F.sub[r1[b].y][r1[a].y], u1z = F.sub[r1[b].z][r1[a].z];
                uint8_t u2x = F.sub[r2[b].x][r2[a].x], u2y = F.sub[r2[b].y][r2[a].y], u2z = F.sub[r2[b].z][r2[a].z];
                for (int c = b + 1; c < k - 1; ++c) {
                    uint8_t v0x = F.sub[r0[c].x][r0[a].x], v0y = F.sub[r0[c].y][r0[a].y], v0z = F.sub[r0[c].z][r0[a].z];
                    uint8_t n0x = F.sub[F.mul[u0y][v0z]][F.mul[u0z][v0y]];
                    uint8_t n0y = F.sub[F.mul[u0z][v0x]][F.mul[u0x][v0z]];
                    uint8_t n0z = F.sub[F.mul[u0x][v0y]][F.mul[u0y][v0x]];
                    uint8_t d0 = F.add[F.add[F.mul[n0x][r0[a].x]][F.mul[n0y][r0[a].y]]][F.mul[n0z][r0[a].z]];

                    uint8_t v1x = F.sub[r1[c].x][r1[a].x], v1y = F.sub[r1[c].y][r1[a].y], v1z = F.sub[r1[c].z][r1[a].z];
                    uint8_t n1x = F.sub[F.mul[u1y][v1z]][F.mul[u1z][v1y]];
                    uint8_t n1y = F.sub[F.mul[u1z][v1x]][F.mul[u1x][v1z]];
                    uint8_t n1z = F.sub[F.mul[u1x][v1y]][F.mul[u1y][v1x]];
                    uint8_t d1 = F.add[F.add[F.mul[n1x][r1[a].x]][F.mul[n1y][r1[a].y]]][F.mul[n1z][r1[a].z]];

                    uint8_t v2x = F.sub[r2[c].x][r2[a].x], v2y = F.sub[r2[c].y][r2[a].y], v2z = F.sub[r2[c].z][r2[a].z];
                    uint8_t n2x = F.sub[F.mul[u2y][v2z]][F.mul[u2z][v2y]];
                    uint8_t n2y = F.sub[F.mul[u2z][v2x]][F.mul[u2x][v2z]];
                    uint8_t n2z = F.sub[F.mul[u2x][v2y]][F.mul[u2y][v2x]];
                    uint8_t d2 = F.add[F.add[F.mul[n2x][r2[a].x]][F.mul[n2y][r2[a].y]]][F.mul[n2z][r2[a].z]];

                    subs += (k - 1 - c);
                    for (int d = c + 1; d < k; ++d) {
                        uint8_t s0 = F.add[F.add[F.mul[n0x][r0[d].x]][F.mul[n0y][r0[d].y]]][F.mul[n0z][r0[d].z]];
                        if (s0 != d0) continue;
                        uint8_t s1 = F.add[F.add[F.mul[n1x][r1[d].x]][F.mul[n1y][r1[d].y]]][F.mul[n1z][r1[d].z]];
                        if (s1 != d1) continue;
                        uint8_t s2 = F.add[F.add[F.mul[n2x][r2[d].x]][F.mul[n2y][r2[d].y]]][F.mul[n2z][r2[d].z]];
                        if (s2 != d2) continue;
                        ++res4;
                        ++stamp;
                        int cov = 0;
                        for (const auto& sr : rows) {
                            int oid = F.canon(sr[a], sr[b], sr[c], sr[d]);
                            if (oid >= 0 && seen[oid] != stamp) {
                                seen[oid] = stamp;
                                if (++cov == num_orbs) break;
                            }
                        }
                        if (cov != num_orbs) {
                            fprintf(stderr, "[FAIL] %s residual (%d,%d,%d,%d): %d/%d\n",
                                    sp.arr_path, a, b, c, d, cov, num_orbs);
                            return 1;
                        }
                    }
                }
            }
        }
        if (res4 != sp.expected_res4) {
            fprintf(stderr, "[FAIL] %s res4=%d != expected %d\n", sp.arr_path, res4, sp.expected_res4);
            return 1;
        }

        if (full_starters) {
            int nthr = std::max(1u, std::min(8u, std::thread::hardware_concurrency()));
            std::atomic<int> next_a{0};
            std::atomic<bool> fail_flag{false};
            std::vector<std::thread> pool;
            for (int t = 0; t < nthr; ++t) {
                pool.emplace_back([&]() {
                    std::vector<uint32_t> lseen(num_orbs, 0);
                    uint32_t lstamp = 0;
                    while (!fail_flag.load(std::memory_order_relaxed)) {
                        int a = next_a.fetch_add(1);
                        if (a >= k - 3) break;
                        for (int b = a + 1; b < k - 2; ++b)
                            for (int c = b + 1; c < k - 1; ++c)
                                for (int d = c + 1; d < k; ++d) {
                                    ++lstamp;
                                    int cov = 0;
                                    for (const auto& sr : rows) {
                                        int oid = F.canon(sr[a], sr[b], sr[c], sr[d]);
                                        if (oid >= 0 && lseen[oid] != lstamp) {
                                            lseen[oid] = lstamp;
                                            if (++cov == num_orbs) break;
                                        }
                                    }
                                    if (cov != num_orbs) { fail_flag.store(true); return; }
                                }
                    }
                });
            }
            for (auto& th : pool) th.join();
            if (fail_flag.load()) { fprintf(stderr, "[FAIL full-starters] %s\n", sp.arr_path); return 1; }
        }

        grand_subs += subs;
        printf("[EXACT PASS] %-30s | N=%6d | 4-subsets=%10lld | res4=%3d | AGL(1,GF(%d))=%d orbits%s\n",
               sp.arr_path, sp.expected_N, subs, res4, q, num_orbs,
               full_starters ? " [FULL-STARTERS]" : "");
    }
    printf("\nTOTAL ZERO-SHORTCUT 4-SUBSETS CERTIFIED: %lld\n", grand_subs);
    return 0;
}
