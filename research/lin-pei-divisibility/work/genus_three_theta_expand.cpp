// clang-format off
/* Exact raw genus-three theta expansion, restricted to diagonal cutoff <= 3.
 *
 * Build from the repository root:
 *   clang++ -O3 -std=c++17 research/lin-pei-divisibility/work/genus_three_theta_expand.cpp -o /tmp/genus_three_theta_expand
 * Run:
 *   /tmp/genus_three_theta_expand 3 300 /tmp/genus_three_raw_box3.json research/lin-pei-divisibility/work/genus_three_theta_orbit.txt all
 * Positional arguments: cutoff, wall-clock cap in seconds, output JSON,
 * certified orbit input, comma-separated generator names (or all).
 * Completed individual generator files are also saved under /tmp, so a capped
 * run can be resumed by selecting only the unfinished generator names.
 *
 * Input is the independently certified signed source-orbit decomposition from
 * genus_three_theta_orbit.py. No generator is divided by its Fourier content.
 * The final JSON uses the six index coordinates
 * (T11,T22,T33,2T12,2T13,2T23), followed by its exact integer coefficient.
 *
 * Internally S=8T. A theta[a;b] has vectors v congruent to a modulo 2,
 * coefficient i^(v.b), and S=vv^t. Subtracting e*a from the diagonal of each
 * theta power makes residual exponents nonnegative. A monomial is computed
 * only within 8*cutoff minus the minimum diagonal of the entire monomial;
 * hence all truncations preserve exactly the requested box.
 *
 * Each cached partial product has degree <=60 and actual diagonal <=24.
 * The companion genus_three_theta_bound.json certifies signed-128-bit safety:
 * theta partial products <2^95, raw source sums <2^112, and orbit numerators
 * before exact division by six <2^115. Rejecting diagonal bucket pairs before
 * coefficient multiplication is essential to this bound.
 *
 * The source and orbit certificates are mathematical inputs to this engine;
 * a box-three calculation alone is not an integral-ring saturation theorem.
 */
// clang-format on

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using I = __int128_t;
using U = uint64_t;
using Bound = std::array<int, 3>;
// Six 8-bit fields; off-diagonal fields have bias 64. Accepted partial
// Gram matrices have |Sij|<=24, so key addition has no field carry/borrow.
constexpr U BIAS = (U(64) << 24) | (U(64) << 32) | (U(64) << 40);
struct Entry {
  U key;
  I value;
};
struct Bucket {
  Bound diag;
  std::vector<Entry> rows;
};
struct Poly {
  std::vector<Bucket> buckets;
  size_t size = 0;
};
using P = std::shared_ptr<Poly>;
auto start = std::chrono::steady_clock::now();
double wall_limit = 300;
size_t mul_count = 0;
double elapsed() {
  return std::chrono::duration<double>(std::chrono::steady_clock::now() - start)
      .count();
}
void check_time() {
  if (elapsed() > wall_limit)
    throw std::runtime_error("wall_limit");
}
std::string number(I x) {
  if (!x)
    return "0";
  bool n = x < 0;
  if (n)
    x = -x;
  std::string s;
  while (x) {
    s.push_back('0' + x % 10);
    x /= 10;
  }
  if (n)
    s.push_back('-');
  std::reverse(s.begin(), s.end());
  return s;
}
U pack(const std::array<int, 6> &v) {
  U k = 0;
  for (int i = 0; i < 6; i++) {
    int t = v[i] + (i >= 3 ? 64 : 0);
    if (t < 0 || t > 255)
      throw std::runtime_error("key_range");
    k |= U(t) << (8 * i);
  }
  return k;
}
std::array<int, 6> unpack(U k) {
  std::array<int, 6> v;
  for (int i = 0; i < 6; i++)
    v[i] = int((k >> (8 * i)) & 255) - (i >= 3 ? 64 : 0);
  return v;
}
Bound upper(int c) { return {(c >> 5) & 1, (c >> 4) & 1, (c >> 3) & 1}; }
P poly(std::unordered_map<U, I> &m) {
  auto p = std::make_shared<Poly>();
  std::map<U, std::vector<Entry>> groups;
  for (const auto &[k, v] : m)
    if (v)
      groups[k & 0xffffff].push_back({k, v});
  for (auto &[d, rows] : groups) {
    p->size += rows.size();
    p->buckets.push_back(
        {{int(d & 255), int((d >> 8) & 255), int((d >> 16) & 255)},
         std::move(rows)});
  }
  return p;
}
P unit() {
  std::unordered_map<U, I> m{{BIAS, 1}};
  return poly(m);
}
uint64_t cost(P a, P b, Bound r) {
  uint64_t count = 0;
  for (auto &x : a->buckets)
    for (auto &y : b->buckets)
      if (x.diag[0] + y.diag[0] <= r[0] && x.diag[1] + y.diag[1] <= r[1] &&
          x.diag[2] + y.diag[2] <= r[2])
        count += x.rows.size() * y.rows.size();
  return count;
}
P multiply(P a, P b, Bound r, const std::string &label, bool log = true) {
  check_time();
  auto tick = elapsed();
  std::unordered_map<U, I> m;
  auto estimate = cost(a, b, r);
  m.reserve(std::min<uint64_t>(estimate, 500000));
  uint64_t used = 0;
  for (auto &x : a->buckets)
    for (auto &y : b->buckets) {
      if (x.diag[0] + y.diag[0] > r[0] || x.diag[1] + y.diag[1] > r[1] ||
          x.diag[2] + y.diag[2] > r[2])
        continue;
      for (auto &v : x.rows)
        for (auto &w : y.rows) {
          m[v.key + w.key - BIAS] += v.value * w.value;
          if ((++used & 262143) == 0)
            check_time();
        }
    }
  auto p = poly(m);
  ++mul_count;
  if (log)
    std::cerr << "{\"stage\":\"" << label << "\",\"left\":" << a->size
              << ",\"right\":" << b->size << ",\"accepted\":" << used
              << ",\"support\":" << p->size
              << ",\"seconds\":" << elapsed() - tick
              << ",\"elapsed\":" << elapsed() << "}\n";
  return p;
}
P theta(int characteristic, Bound r) {
  auto a = upper(characteristic);
  Bound b = {(characteristic >> 2) & 1, (characteristic >> 1) & 1,
             characteristic & 1};
  std::unordered_map<U, I> m;
  for (int x = -5; x <= 5; x++)
    for (int y = -5; y <= 5; y++)
      for (int z = -5; z <= 5; z++) {
        Bound v = {x, y, z};
        bool ok = true;
        for (int j = 0; j < 3; j++)
          if ((v[j] - a[j]) % 2 || v[j] * v[j] - a[j] > r[j])
            ok = false;
        if (!ok)
          continue;
        int phase = (x * b[0] + y * b[1] + z * b[2]) % 4;
        if (phase < 0)
          phase += 4;
        if (phase % 2)
          throw std::runtime_error("odd_phase");
        m[pack({x * x - a[0], y * y - a[1], z * z - a[2], x * y, x * z,
                y * z})] += phase == 0 ? 1 : -1;
      }
  return poly(m);
}
// Changing lower characteristic only changes a coefficient sign. For an
// even coordinate, v_i/2 == v_i^2/4 (mod 2). If b meets the odd upper
// coordinates i,j, (v_i+v_j)/2 == (v_i*v_j+1)/2 (mod 2); summing over
// the power gives the exponent (Sij+power)/2. In genus three an even
// characteristic has either zero or two such odd-coordinate positions.
P signs(P p, int characteristic, int power, Bound r) {
  auto a = upper(characteristic);
  Bound b = {(characteristic >> 2) & 1, (characteristic >> 1) & 1,
             characteristic & 1};
  std::vector<int> odd;
  for (int i = 0; i < 3; i++)
    if (a[i] && b[i])
      odd.push_back(i);
  if (odd.size() != 0 && odd.size() != 2)
    throw std::runtime_error("odd_characteristic");
  std::unordered_map<U, I> m;
  for (auto &bucket : p->buckets) {
    if (bucket.diag[0] > r[0] || bucket.diag[1] > r[1] || bucket.diag[2] > r[2])
      continue;
    for (auto &e : bucket.rows) {
      auto s = unpack(e.key);
      int phase = 0;
      for (int i = 0; i < 3; i++)
        if (b[i] && !a[i]) {
          if (s[i] % 4)
            throw std::runtime_error("even_coordinate_square");
          phase += s[i] / 4;
        }
      if (odd.size() == 2) {
        int pos = odd[0] == 0 ? (odd[1] == 1 ? 3 : 4) : 5;
        if ((s[pos] + power) % 2)
          throw std::runtime_error("odd_coordinate_pair");
        phase += (s[pos] + power) / 2;
      }
      m[e.key] = (phase % 2) ? -e.value : e.value;
    }
  }
  return poly(m);
}
std::map<std::vector<int>, P> base_cache, block_cache, product_cache;
P theta_power(int characteristic, int exponent, Bound r) {
  std::vector<int> key = {characteristic, exponent, r[0], r[1], r[2]};
  if (block_cache.count(key))
    return block_cache.at(key);
  auto bk = key;
  bk[0] &= 56;
  P base;
  if (base_cache.count(bk))
    base = base_cache.at(bk);
  else {
    auto t = theta(characteristic & 56, r);
    base = unit();
    int e = exponent;
    while (e) {
      if (e & 1)
        base = multiply(base, t, r, "theta_power");
      e >>= 1;
      if (e)
        t = multiply(t, t, r, "theta_square");
    }
    base_cache[bk] = base;
  }
  auto p = signs(base, characteristic, exponent, r);
  block_cache[key] = p;
  return p;
}
std::unordered_map<U, I> flatten(P p) {
  std::unordered_map<U, I> m;
  for (auto &b : p->buckets)
    for (auto &e : b.rows)
      m[e.key] = e.value;
  return m;
}
void validate_signs() {
  Bound r = {4, 4, 4};
  for (int c = 0; c < 64; c++) {
    auto a = upper(c);
    int parity = a[0] * ((c >> 2) & 1) + a[1] * ((c >> 1) & 1) + a[2] * (c & 1);
    if (parity % 2)
      continue;
    auto direct_theta = theta(c, r), base_theta = theta(c & 56, r);
    auto direct_power = unit(), base_power = unit();
    for (int exponent = 1; exponent <= 16; ++exponent) {
      direct_power =
          multiply(direct_power, direct_theta, r, "validation", false);
      base_power = multiply(base_power, base_theta, r, "validation", false);
      if (flatten(direct_power) != flatten(signs(base_power, c, exponent, r)))
        throw std::runtime_error("sign_validation_failed");
    }
  }
  std::cerr
      << "{\"validation\":\"all36_even_theta_powers1through16_at_residual4\","
         "\"passed\":true}\n";
}
struct Piece {
  std::vector<int> factors;
  P p;
};
std::vector<int> cache_key(Bound r, std::vector<int> f) {
  std::vector<int> k(r.begin(), r.end());
  k.insert(k.end(), f.begin(), f.end());
  return k;
}
P monomial(const std::vector<std::array<int, 2>> &f, Bound r) {
  std::vector<Piece> pool;
  for (auto cp : f)
    pool.push_back({{cp[0] * 64 + cp[1]}, theta_power(cp[0], cp[1], r)});
  while (pool.size() > 1) {
    size_t bi = 0, bj = 1;
    uint64_t best = UINT64_MAX;
    for (size_t i = 0; i < pool.size(); i++)
      for (size_t j = i + 1; j < pool.size(); j++) {
        auto fs = pool[i].factors;
        fs.insert(fs.end(), pool[j].factors.begin(), pool[j].factors.end());
        std::sort(fs.begin(), fs.end());
        auto k = cache_key(r, fs);
        uint64_t n = product_cache.count(k) ? 0 : cost(pool[i].p, pool[j].p, r);
        if (n < best) {
          best = n;
          bi = i;
          bj = j;
        }
      }
    auto fs = pool[bi].factors;
    fs.insert(fs.end(), pool[bj].factors.begin(), pool[bj].factors.end());
    std::sort(fs.begin(), fs.end());
    auto k = cache_key(r, fs);
    P p;
    if (product_cache.count(k))
      p = product_cache.at(k);
    else {
      std::string label = "product";
      for (int c : fs)
        label += "_" + std::to_string(c);
      p = multiply(pool[bi].p, pool[bj].p, r, label);
      product_cache[k] = p;
    }
    pool[bi] = {fs, p};
    pool.erase(pool.begin() + bj);
  }
  return pool.at(0).p;
}
// Every source monomial is period two in each symmetric tau coordinate.
// Its 64-translation trace multiplier is the product of six factors
// 1+(-1)^m, with m=Sii/4 on the diagonal and m=Sij/2 off the diagonal.
// We evaluate this multiplier on every key and explicitly require zero on
// fractional indices; this is an exact trace, not an unchecked projection.
int trace_factor(const std::array<int, 6> &s) {
  int factor = 1;
  for (int i = 0; i < 6; i++) {
    int scale = i < 3 ? 4 : 2;
    if (s[i] % scale)
      throw std::runtime_error("trace_periodicity_failed");
    factor *= 1 + ((s[i] / scale) % 2 ? -1 : 1);
  }
  return factor;
}
U permuted(std::array<int, 6> s, const Bound &p) {
  int a[3][3] = {{s[0], s[3], s[4]}, {s[3], s[1], s[5]}, {s[4], s[5], s[2]}};
  return pack({a[p[0]][p[0]], a[p[1]][p[1]], a[p[2]][p[2]], a[p[0]][p[1]],
               a[p[0]][p[2]], a[p[1]][p[2]]});
}

struct Generator {
  std::string name;
  int weight;
  uint64_t fractional = 0, integral = 0;
  std::vector<Entry> rows;
};
void write_generator(std::ostream &out, const Generator &g) {
  out << "{\"weight\":" << g.weight
      << ",\"fractional_keys_canceled_by_exact_translation_trace\":"
      << g.fractional << ",\"integral_keys_before_permutation\":" << g.integral
      << ",\"rows\":[";
  bool first = true;
  for (auto &e : g.rows) {
    auto s = unpack(e.key);
    if (!first)
      out << ",";
    first = false;
    out << "[";
    for (int i = 0; i < 6; i++)
      out << s[i] / (i < 3 ? 8 : 4) << ",";
    out << number(e.value) << "]";
  }
  out << "]}";
}
int main(int argc, char **argv) {
  int cutoff = argc > 1 ? std::stoi(argv[1]) : 3;
  if (cutoff < 0 || cutoff > 3)
    throw std::runtime_error("cutoff_out_of_scope");
  if (argc > 2)
    wall_limit = std::stod(argv[2]);
  std::string output = argc > 3 ? argv[3] : "/tmp/duality_genus3_raw_box3.json";
  std::string input =
      argc > 4
          ? argv[4]
          : "research/lin-pei-divisibility/work/genus_three_theta_orbit.txt";
  std::string selection = argc > 5 ? argv[5] : "all";
  try {
    validate_signs();
    std::ifstream in(input);
    if (!in)
      throw std::runtime_error("missing_input");
    int ngen;
    in >> ngen;
    std::vector<Generator> generators;
    for (int n = 0; n < ngen; n++) {
      Generator g;
      int count;
      in >> g.name >> g.weight >> count;
      bool selected =
          selection == "all" ||
          ("," + selection + ",").find("," + g.name + ",") != std::string::npos;
      auto gentick = elapsed();
      std::unordered_map<U, I> total;
      for (int record = 0; record < count; record++) {
        int sign, h, nf;
        in >> sign >> h >> nf;
        std::vector<std::array<int, 2>> f(nf);
        for (auto &cp : f)
          in >> cp[0] >> cp[1];
        if (!selected)
          continue;
        Bound minimum = {0, 0, 0};
        for (auto cp : f) {
          auto a = upper(cp[0]);
          for (int i = 0; i < 3; i++)
            minimum[i] += cp[1] * a[i];
        }
        Bound r;
        bool feasible = true;
        for (int i = 0; i < 3; i++) {
          r[i] = 8 * cutoff - minimum[i];
          if (r[i] < 0)
            feasible = false;
        }
        if (!feasible)
          continue;
        auto product = monomial(f, r);
        for (auto &bucket : product->buckets)
          for (auto &e : bucket.rows) {
            auto s = unpack(e.key);
            for (int i = 0; i < 3; i++)
              s[i] += minimum[i];
            int tf = trace_factor(s);
            bool allowed = true;
            for (int i = 0; i < 6; i++)
              if (s[i] % (i < 3 ? 8 : 4))
                allowed = false;
            if (!allowed) {
              if (tf != 0)
                throw std::runtime_error("fractional_trace_failed");
              ++g.fractional;
              continue;
            }
            if (tf != 64)
              throw std::runtime_error("integral_trace_failed");
            ++g.integral;
            Bound perm = {0, 1, 2};
            do {
              total[permuted(s, perm)] += e.value * h * sign;
            } while (std::next_permutation(perm.begin(), perm.end()));
          }
        std::cerr << "{\"generator\":\"" << g.name << "\",\"record\":" << record
                  << ",\"records\":" << count
                  << ",\"total_stored\":" << total.size()
                  << ",\"elapsed\":" << elapsed() << "}\n";
        size_t cached = 0;
        for (auto &[key, p] : product_cache)
          cached += p->size;
        if (cached > 5000000)
          product_cache.clear();
      }
      if (!selected)
        continue;
      for (auto &[k, v] : total)
        if (v) {
          if (v % 6)
            throw std::runtime_error("orbit_normalization_nonintegral");
          g.rows.push_back({k, v / 6});
        }
      std::sort(g.rows.begin(), g.rows.end(),
                [](auto &a, auto &b) { return a.key < b.key; });
      std::string path = "/tmp/duality_genus3_raw_" + g.name + "_box" +
                         std::to_string(cutoff) + ".json";
      std::ofstream one(path);
      if (!one)
        throw std::runtime_error("cannot_open_generator_output");
      write_generator(one, g);
      one << "\n";
      std::cerr << "{\"generator\":\"" << g.name
                << "\",\"completed\":true,\"cutoff\":" << cutoff
                << ",\"support\":" << g.rows.size()
                << ",\"seconds\":" << elapsed() - gentick
                << ",\"elapsed\":" << elapsed()
                << ",\"fractional_trace_cancellations\":" << g.fractional
                << ",\"output\":\"" << path << "\"}\n";
      generators.push_back(std::move(g));
      product_cache.clear();
    }
    std::ofstream out(output);
    if (!out)
      throw std::runtime_error("cannot_open_output");
    out << "{\"normalization\":\"raw LR bold, "
           "unscaled\",\"source_sha256\":"
           "\"e612997a4572ff8f27bc2f35e983fd390e659f22ab8be2b312996f6ada690b81"
           "\",\"diagonal_cutoff\":"
        << cutoff
        << ",\"complete\":" << (generators.size() == 19 ? "true" : "false")
        << ",\"generator_count\":" << generators.size()
        << ",\"index_convention\":[\"T11\",\"T22\",\"T33\",\"2T12\",\"2T13\","
           "\"2T23\"],\"fractional_cancellation\":\"exact "
           "translation trace evaluated on every representative Fourier "
           "key\",\"generator\":{";
    bool first = true;
    for (auto &g : generators) {
      if (!first)
        out << ",";
      first = false;
      out << "\"" << g.name << "\":";
      write_generator(out, g);
    }
    out << "}}\n";
    std::cerr << "{\"completed\":true,\"generators\":" << generators.size()
              << ",\"seconds\":" << elapsed() << ",\"output\":\"" << output
              << "\"}\n";
    return 0;
  } catch (const std::exception &e) {
    std::cerr << "{\"completed\":false,\"reason\":\"" << e.what()
              << "\",\"seconds\":" << elapsed() << "}\n";
    return 2;
  }
}
