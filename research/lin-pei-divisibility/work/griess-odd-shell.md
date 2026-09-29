# Griess odd shell

## Result

Let \(U\), \(M\) and \(N\) be positive definite even unimodular lattices of rank 24 in an actual polarization

\[
\Upsilon=U/\sqrt2,\qquad M+N=\Upsilon,\qquad
M\cap N=I=2\Upsilon.
\tag{1}
\]

For an integer \(k\ge3\), put \(L_k=L(M,N,k)\) in Griess's construction, and let \(a_m(L_k)\) be its number of vectors of squared norm \(2m\). Then

\[
\boxed{16\mid a_m(L_k)\quad\text{for every positive odd }m.}
\tag{2}
\]

For every odd \(k\ge3\), this implies

\[
\boxed{48\mid P_{L_k}(0),}
\tag{3}
\]

where \(\Theta_{L_k}=\Delta^kP_{L_k}(j)\). Consequently every type-zero order-four automorphism \(g\) of \(V_{L_k}\) satisfies

\[
\boxed{12\mid\dim\bigl(V_{L_k}^{\operatorname{orb}(g)}\bigr)_k.}
\tag{4}
\]

The input lattices may have roots. The theorem is conditional only on the actual polarization (1), and makes no existence assertion for a prescribed triple of Niemeier types. It extends the [rank-72 shell theorem](griess-shell-parity.md), whose proof and file remain separate.

For even \(k\), the established universal order-four divisibility by six supplies the Lin–Pei target. Thus every type-zero order-four orbifold of these seeds satisfies the Lin–Pei divisibility for every \(k\ge3\); the stronger factor twelve in (4) is asserted for odd \(k\).

## Niemeier shell identity

For a rank-24 even unimodular lattice \(Q\), write

\[
n_m(Q)=|Q_{2m}|,\qquad Q_{2m}=\{v\in Q:v^2=2m\}.
\]

Every positive shell satisfies

\[
24\mid n_m(Q),\qquad
\sum_{\alpha\in Q_{2m}}(\alpha,y)^2
=\frac{2m\,n_m(Q)}{24}y^2\quad(y\in Q).
\tag{5}
\]

The second identity is [Borcherds, *The Leech lattice and other lattices*, Lemma 2.2.2, printed page 17](https://math.berkeley.edu/~reb/papers/thesis/thesis.pdf). It is stated for every fixed-norm shell. Its proof uses vanishing of the degree-two harmonic theta series, a cusp form of weight 14, so it applies coefficient by coefficient rather than only to roots.

For the first assertion, the root count is \(24h_Q\) by Lemma 2.2.4 of the same source, and the weight-12 theta identity gives

\[
\Theta_Q=E_4^3+(24h_Q-720)\Delta\equiv1\pmod{24}.
\tag{6}
\]

Here \(E_4\equiv1\pmod{24}\) and \(\Delta\) has integral coefficients. These statements include the rootless case \(h_Q=0\).

## Even-norm coset lemma

**Lemma.** Suppose \(Q\) is positive definite even unimodular of rank 24, \(w\in\frac12Q\), and \(w^2\in2\mathbb Z\). Then, for every positive integer \(m\),

\[
\boxed{8\mid |(w+Q)_{2m}|.}
\tag{7}
\]

**Proof.** If \(w\in Q\), use (5). Otherwise write \(w^2=2\ell\), where \(\ell>0\), and define

\[
Q_w=\{u\in Q:(u,w)\in\mathbb Z\},\qquad
Q'=Q_w+\mathbb Zw.
\]

Since \(Q=Q^*\), \(2w\in Q\) and \(w\notin Q\), the first lattice has index two in \(Q\). The second is an even integral extension of index two over \(Q_w\), because \(w^2\) is even and \(2w\in Q_w\). Hence \(Q'\) is even unimodular.

Every vector \(w+u\) of norm \(2m\) in \(w+Q\) has \((w,u)=m-\ell-u^2/2\in\mathbb Z\). Thus all such vectors lie in \(w+Q_w\). If \(d_m\) is the number of \(\alpha\in Q_{2m}\) with half-integral, nonintegral \((\alpha,w)\), then

\[
|(w+Q)_{2m}|=n_m(Q')-n_m(Q)+d_m.
\tag{8}
\]

Choose one vector from each opposite pair in \(Q_{2m}\). Apply (5) to \(y=2w\in Q\), and divide its sum by two:

\[
\sum_{\{\pm\alpha\}\subset Q_{2m}}(\alpha,2w)^2
=\frac{m\ell}{3}n_m(Q)
=8m\ell\frac{n_m(Q)}{24}.
\tag{9}
\]

The summands are squares of integers, and exactly \(d_m/2\) of them are odd. Reduction modulo four gives \(4\mid d_m/2\), hence \(8\mid d_m\). Both other terms in (8) are divisible by 24, proving (7). \(\square\)

The condition \(m>0\) is essential: the trivial coset has constant coefficient one.

For any coset \(c\) of \(I\) in \(M\) or \(N\), the lemma gives

\[
8\mid |c_{4m}|\qquad(m>0).
\tag{10}
\]

When this shell is nonempty, choose \(y\in c_{4m}\), set \(w=y/\sqrt2\), and use \(2w\in U\), \(w^2=2m\), and \((y+I)/\sqrt2=w+U\). The same argument treats the trivial coset. Also, for any \(z\in N\) and any positive even integer \(p\),

\[
8\mid |(z+M)_p|,
\tag{11}
\]

because \(z^2\) is even and \(2z\in I\subset M\).

## Support count

The tuple characterization, in the ordinary orthogonal sum metric, is

\[
L_k=\left\{(r_1,\ldots,r_k)\in\Upsilon^k:
r_i-r_j\in M\text{ for all }i,j,\quad
\sum_i r_i\in N\right\}.
\tag{12}
\]

This is equivalent to the original construction in [Griess, Notation 2.6](https://arxiv.org/html/0910.2055), by writing \(r_i=x_i+w\) with \(x_i\in M\), \(w\in N\), and \(\sum_i x_i\in I\). Griess's Proposition 2.8 gives even unimodularity and rank \(24k\). The equality \(2\Upsilon\subset M\cap N\) shows that all independent coordinate signs and permutations preserve (12).

Fix a positive odd \(m\), and partition the norm-\(2m\) shell by its support, the set of nonzero coordinates. If its size \(h\) is at least four, the independent signs on those coordinates act freely with order \(2^h\). This part of the shell therefore has cardinality divisible by sixteen.

When at least one coordinate vanishes, every coordinate belongs to \(M\), and the sum of the nonzero coordinates belongs to \(I\). Support size one is impossible: all norms in \(I=\sqrt2U\) are divisible by four, whereas \(2m\equiv2\pmod4\).

For support size two, write the nonzero squared norms as \(2a\) and \(2b\), with \(a+b=m\). Exactly one of \(a,b\) is even. Use this to distinguish the two occupied positions, and write their vectors as \(x,y\), with \(x^2=2a\) and \(a\) even. The condition is \(x+y\in I\), so both lie in the same coset \(c\in M/I\). The number of choices is

\[
|c_{2a}|\,|c_{2b}|.
\]

The first factor is divisible by eight by (10), and the second is even by opposite-vector pairing. This pairing stays in \(c\) because \(2M\subset I\). Summing over the coset, the two norms and the occupied positions proves sixteen-divisibility for support size two.

Suppose the support has size three and at least one coordinate vanishes. If two occupied coordinates agree up to sign, change their signs to write them as \(x,x\). The third coordinate \(z\) then lies in \(I\), because \(2x+z\in I\) and \(2x\in I\). As \(x\in M\), the total norm \(2x^2+z^2\) is divisible by four, a contradiction. Thus the three nonzero coordinates have distinct sign classes. For each fixed support the signed permutation group \(B_3\) acts freely with order 48. This proves sixteen-divisibility for this case as well.

These arguments prove (2) for every \(k\ge4\). Only full support for \(k=3\) remains.

## Three-coordinate count

Continue with odd \(m\), and now take \(k=3\). A full-support tuple with a nontrivial signed-permutation stabilizer has repeated coordinate sign classes. It can be written as \((x,x,z)\), where membership in (12) is equivalent to

\[
z\in N,\qquad x-z\in M.
\]

For \(1\le p<m\), define

\[
b_p=\#\{(x,z):x\in\Upsilon_p,\ z\in N_{2(m-p)},\ x-z\in M\}.
\tag{13}
\]

Every \(b_p\) is divisible by eight. If \(p\) is even, fix \(z\) and apply (11) to count \(x\). If \(p\) is odd, fix \(x\). The condition \(x-z\in M\) selects one coset in \(N/I\), since \(N/I\cong\Upsilon/M\). Its required norm \(2(m-p)\) is divisible by four, and (10) supplies a multiple of eight choices of \(z\).

Put

\[
t_m=\begin{cases}|N_{2m/3}|,&3\mid m,\\0,&3\nmid m.\end{cases}
\]

This is even by opposite-vector pairing. If \(f_m\) counts free \(B_3\)-orbits among full-support tuples, their exact total number is

\[
\boxed{48f_m+6\sum_{p=1}^{m-1}b_p-8t_m.}
\tag{14}
\]

For distinct repeated and single sign classes, each orbit has size 24 and corresponds to four oriented pairs in (13). The pairs with \(x=\pm z\) contribute \(2t_m\) to the sum in (14), hence \(12t_m\) before correction. Their actual tuples number \(4t_m\): each sign class gives eight sign choices. This accounts for the correction \(-8t_m\). All other full-support tuples have a free orbit of size 48.

Every term in (14) is divisible by sixteen, since \(8\mid b_p\) and \(2\mid t_m\). The earlier support count handles the tuples with a zero coordinate. This proves (2) also for \(k=3\).

## Polynomial constant

Assume now that \(k\ge3\) is odd. The [finite shell theorem](lattice-shell-parity.md#lagrange-coefficient), obtained by formal Lagrange inversion, gives

\[
P_{L_k}(0)\equiv k^{-1}
\sum_{m=1}^{k}m\,a_m(L_k)c_{k-m}\pmod{16},
\qquad
c_j=[q^j]\prod_{r\ge1}(1-q^r)^{-24k}.
\tag{15}
\]

For odd \(j\), \(8\mid c_j\). Thus the terms with even \(m\) vanish modulo sixteen by opposite-vector pairing, while the terms with odd \(m\) vanish by (2). Equation (15) proves \(16\mid P_{L_k}(0)\). The established lattice constant theorem supplies \(24\mid P_{L_k}(0)\), and their least common multiple is 48. This proves (3).

Finally the [general order-four sufficient condition](lattice-even-kernel.md#general-sufficient-condition) applies to every actual type-zero order-four automorphism of the seed, and gives (4). No preservation of the coordinate presentation by that automorphism is needed.

When \(k\) is even, the same cited reduction recalls the established universal order-four factor six. Since \(12/\gcd(12,k)\) divides six, that proves the Lin–Pei target for every even \(k\) as well; no claim about \(P_{L_k}(0)\) for even \(k\) is needed here.

## Independent review

The supervising arithmetic agent, a separate literature agent and the `griess_general_coset_review` agent independently checked the generalized coset argument and all support cases, including the exact three-coordinate correction in (14). The derivation agent's two helpers also passed the coset and neighbor proof. The fresh `griess_odd_whole_review` agent passed the assembled note, reopened the Borcherds and Griess sources, and checked the exact moment, coset scaling, support count, Lagrange reduction and odd/even parameter scope. Its separate support reviewer and orbit-count reviewer independently passed (14). Final review status: **PASS**.
