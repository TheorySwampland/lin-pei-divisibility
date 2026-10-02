// clang-format off
/* Independent direct audit of raw LR Alpha12 at diagonal cutoff two.
 * Uses all 336 source monomials, array keys and literal theta phases.
 * It does not use translation/permutation orbits, packed keys or the
 * coefficient sign shortcut used by genus_three_theta_expand.cpp.
 * Output stores S=8T in six coordinates, then the integer coefficient.
 *
 * Build from the repository root:
 *   clang++ -O3 -std=c++17 research/lin-pei-divisibility/work/genus_three_alpha12_direct_audit.cpp -o /tmp/genus_three_alpha12_direct_audit
 * Run:
 *   /tmp/genus_three_alpha12_direct_audit 2 research/lin-pei-divisibility/work/genus_three_alpha12_direct_terms.txt /tmp/genus_three_alpha12_direct_box2.txt
 */
// clang-format on

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
using V = std::array<int, 6>;
using B = std::array<int, 3>;
using I = __int128_t;
struct Hash {
  size_t operator()(V const &v) const {
    size_t z = 0;
    for (int a : v)
      z = z * 131 + size_t(a + 1024);
    return z;
  }
};
using P = std::unordered_map<V, I, Hash>;
std::map<std::array<int, 4>, P> cache;
P mul(P const &a, P const &b, B const &r) {
  P c;
  for (auto const &[x, v] : a)
    for (auto const &[y, w] : b) {
      V z;
      bool ok = true;
      for (int j = 0; j < 3; j++) {
        z[j] = x[j] + y[j];
        if (z[j] > r[j]) {
          ok = false;
          break;
        }
      }
      if (!ok)
        continue;
      for (int j = 3; j < 6; j++)
        z[j] = x[j] + y[j];
      c[z] += v * w;
    }
  for (auto p = c.begin(); p != c.end();)
    if (!p->second)
      p = c.erase(p);
    else
      ++p;
  return c;
}
P theta4(int c, B const &r) {
  std::array<int, 4> key = {c, r[0], r[1], r[2]};
  if (cache.count(key))
    return cache.at(key);
  B a = {(c >> 5) & 1, (c >> 4) & 1, (c >> 3) & 1};
  B b = {(c >> 2) & 1, (c >> 1) & 1, c & 1};
  std::array<std::vector<int>, 3> xs;
  for (int j = 0; j < 3; j++)
    for (int x = -20; x <= 20; x++)
      if ((x - a[j]) % 2 == 0 && x * x - a[j] <= r[j])
        xs[j].push_back(x);
  P t;
  for (int x : xs[0])
    for (int y : xs[1])
      for (int z : xs[2]) {
        int phase = x * b[0] + y * b[1] + z * b[2];
        if (phase % 2)
          throw std::runtime_error("odd characteristic");
        V v = {x * x - a[0], y * y - a[1], z * z - a[2], x * y, x * z, y * z};
        t[v] += (phase % 4 == 0 ? 1 : -1);
      }
  P p = {{{0, 0, 0, 0, 0, 0}, 1}};
  for (int i = 0; i < 4; i++)
    p = mul(p, t, r);
  cache[key] = p;
  return p;
}
std::string str(I n) {
  if (n == 0)
    return "0";
  std::string s;
  bool neg = n < 0;
  if (neg)
    n = -n;
  while (n) {
    s.push_back('0' + n % 10);
    n /= 10;
  }
  if (neg)
    s.push_back('-');
  std::reverse(s.begin(), s.end());
  return s;
}
int main(int argc, char **argv) {
  int box = argc > 1 ? std::stoi(argv[1]) : 2;
  if (box < 1 || box > 2)
    throw std::runtime_error("audit requires cutoff one or two");
  auto start = std::chrono::steady_clock::now();
  std::ifstream in(argc > 2 ? argv[2]
                            : "research/lin-pei-divisibility/work/"
                              "genus_three_alpha12_direct_terms.txt");
  if (!in)
    throw std::runtime_error("missing source terms");
  int count;
  in >> count;
  P total;
  for (int term = 0; term < count; term++) {
    std::array<int, 6> f;
    B minimum = {0, 0, 0}, r;
    for (auto &c : f) {
      in >> c;
      for (int j = 0; j < 3; j++)
        minimum[j] += 4 * ((c >> (5 - j)) & 1);
    }
    bool ok = true;
    for (int j = 0; j < 3; j++) {
      r[j] = 8 * box - minimum[j];
      if (r[j] < 0)
        ok = false;
    }
    if (!ok)
      continue;
    std::vector<P> pool;
    for (int c : f)
      pool.push_back(theta4(c, r));
    while (pool.size() > 1) {
      std::sort(pool.begin(), pool.end(),
                [](P const &a, P const &b) { return a.size() < b.size(); });
      P p = mul(pool[0], pool[1], r);
      pool.erase(pool.begin(), pool.begin() + 2);
      pool.push_back(std::move(p));
    }
    for (auto const &[x, v] : pool[0]) {
      V y = x;
      for (int j = 0; j < 3; j++)
        y[j] += minimum[j];
      total[y] += v;
    }
    if ((term + 1) % 40 == 0)
      std::cerr << "terms " << term + 1 << " support " << total.size() << "\n";
  }
  std::vector<std::pair<V, I>> rows;
  int fractional = 0;
  for (auto const &[x, v] : total)
    if (v) {
      for (int j = 0; j < 6; j++)
        if (x[j] % (j < 3 ? 8 : 4)) {
          fractional++;
          break;
        }
      rows.push_back({x, v});
    }
  std::sort(rows.begin(), rows.end());
  std::ofstream out(argc > 3 ? argv[3]
                             : "/tmp/genus_three_alpha12_direct_box" +
                                   std::to_string(box) + ".txt");
  if (!out)
    throw std::runtime_error("cannot open output");
  for (auto const &[x, v] : rows) {
    for (int j = 0; j < 6; j++)
      out << x[j] << " ";
    out << str(v) << "\n";
  }
  std::cerr << "complete support " << rows.size() << " fractional "
            << fractional << " seconds "
            << std::chrono::duration<double>(std::chrono::steady_clock::now() -
                                             start)
                   .count()
            << "\n";
  return fractional ? 2 : 0;
}
