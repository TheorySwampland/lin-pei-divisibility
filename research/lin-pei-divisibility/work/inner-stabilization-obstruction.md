# Inner stabilization obstruction

Status: proved structural criterion; complete author readback and root's sole independent whole-proof review **PASS**; the proof is frozen. This note tests the complementary fixed-stabilization proposals in the [coverage boundary](two-primary-coverage-boundary.md). It excludes the proposed presentations for actual VOAs, and more generally excludes every universal fixed tensor stabilizer for these presentations. The [fixed problem](../input/problem.md) remains open universally.

## Criterion

Let \(n_0\ge1\) and \(m\ge2\) be integers, and let \(A,R\) be actual strongly rational holomorphic complex VOAs with
\[
c_A=24n_0,\qquad A_1=0,\qquad A_2=\mathbb C\omega_A,
\qquad c_R=24m,\qquad n_0\ge1,\quad m\ge2.
\tag{1}
\]
Put \(t=n_0+m\) and \(B_t=V_{D_{24t}^{+}}\). If \(W=A\otimes R\) is an actual conformal extension of \(B_t^H\), where \(H\leq\operatorname{Aut}(B_t)\) is a finite \(p\)-group for \(p=2\) or \(3\), then
\[
\boxed{[48n_0,48(n_0+m)]\cap\mathcal D_p\ne\varnothing,}
\qquad
\mathcal D_2=\{2^b:b\in\mathbb Z_{\ge0}\},\quad
\mathcal D_3=\{1\}\cup\{2\cdot3^b:b\in\mathbb Z_{\ge0}\}.
\tag{2}
\]
The full complex automorphism group is allowed. No unitarity of \(A,R,W\), vanishing of the full \(H\)-anomaly, or choice of its trivialization is assumed.

For \(p=2\), the same conclusion holds if \(W\) is an actual holomorphic conformal extension of \(F^K\), where \(F\) is strongly rational, holomorphic and framed, and \(K\) is a finite two-group preserving its frame as a set. Indeed, the frozen [frame-normalizer common-base theorem](frame-normalizer-lift.md#common-base-corollary) supplies an actual inclusion \(B_t^{H'}\subset W\) for a finite inner two-group \(H'\). Thus (2) covers the entire class \(\mathcal C_2\) of the coverage note. It also covers its class \(\mathcal C_3\), and their extension to finite subgroups of the full complex automorphism group.

## Real block

The frozen [full-automorphism theorem](semispin-full-automorphism.md) identifies \(\operatorname{Aut}(B_t)\) with the connected complex Semispin group and conjugates every finite subgroup into its compact form. Transporting the given fixed-base embedding by this conjugation keeps the endpoint \(W\) and its conformal grading unchanged. We may therefore assume \(H\) compact.

For \(p=2\), use its full preimage \(\widetilde H\) under
\(\operatorname{Spin}(48t)\to\operatorname{Semispin}(48t)\). It is a two-group, since the kernel has order two. For \(p=3\), that full preimage is a central extension of \(H\) by \(C_2\). Averaging gives \(H^j(H,C_2)=0\) for \(j>0\); hence the extension splits, and \(H^1(H,C_2)=0\) makes its splitting unique. Use the resulting odd-order lift \(\widetilde H\cong H\). In either case decompose the real vector representation orthogonally into real irreducible summands:
\[
\mathbb R^{48t}=\bigoplus_i E_i,\qquad s_i=\dim_{\mathbb R}E_i.
\tag{3}
\]
These are irreducible summands, not isotypic blocks.

For completeness, a complex irreducible character \(\chi\) of a finite group \(G\), of degree \(d\), has \(d\mid |G|\). For each conjugacy class \(C\), the scalar \(|C|\chi(g_C)/d\) is an algebraic integer because its class sum acts in the regular representation by an integral matrix. Character orthogonality then expresses \(|G|/d\) as the sum of these scalars multiplied by \(\chi(g_C^{-1})\). It is a rational algebraic integer, hence an integer. Thus complex irreducible dimensions of a \(p\)-group are powers of \(p\).

Real irreducible dimensions are either a complex irreducible dimension or twice one, according to real, complex or quaternionic type. This proves \(s_i\in\mathcal D_2\). For an odd-order group, the square map is a bijection, so the Frobenius–Schur indicator of every nontrivial irreducible character is
\[
\nu(\chi)=\frac1{|H|}\sum_{h\in H}\chi(h^2)
=\frac1{|H|}\sum_{h\in H}\chi(h)=0.
\tag{4}
\]
Consequently, for our three-group, every nontrivial real irreducible has complex type and dimension \(2\cdot3^b\); the trivial real irreducible has dimension one. This proves \(s_i\in\mathcal D_3\). The indicator and real-type classification are also stated in [Borcherds, §21, Exercise 274 and Lemmas 276–277](https://math.berkeley.edu/~reb/courses/261/34.pdf).

Choose an orthonormal basis of each \(E_i\) and write \(\psi_a\) for the corresponding real fermion fields. The block stress vectors are
\[
e_i=\frac12\sum_{a\in\operatorname{ONB}(E_i)}
\psi_a(-\tfrac32)\psi_a(-\tfrac12)\mathbf1,
\qquad c(e_i)=\frac{s_i}{2},\qquad
\sum_i e_i=\omega_{B_t}.
\tag{5}
\]
Each vector belongs to the even Neveu–Schwarz algebra \(V_{D_{24t}}\subset B_t\). The quadratic expression depends only on the orthogonal projection to \(E_i\), so it is invariant under \(\widetilde H\), and therefore under \(H\). Different blocks have commuting Virasoro fields. The standard compact real structure makes each \(e_i\) fixed by the PCT involution \(\theta\); each is quasiprimary for the total conformal vector. These assertions hold also for odd-dimensional blocks.

## Partial energy

Put \(U=B_t^H\). The frozen [ordinary-module unitarity theorem and its scope corollary](../msg/geometry-inner-orbifold-module-energy-2026-10-07.md#conjugation-and-exhaustion) apply to every finite solvable compact inner subgroup. In particular, \(U\) is strongly rational and every irreducible ordinary \(U\)-module has a positive invariant Hermitian form. The theorem concerns ordinary \(U\)-fields; that is exactly the input needed here.

Let \(M\) be such a module and let \(e=e_i\). Write \(L_r^e=e_{r+1}\). Since \(e\) is \(\theta\)-fixed and ambient quasiprimary, invariance gives
\[
(L_r^e)^\dagger=L_{-r}^e.
\tag{6}
\]
The operator \(L_0^e\) is self-adjoint on each finite-dimensional total weight space. Suppose that a simultaneous total-weight and \(L_0^e\)-eigenvector has \(e\)-weight \(h<0\). Repeatedly apply \(L_1^e\) until the last nonzero vector \(v\). This terminates because total weight decreases by one and is bounded below. Then \(L_1^ev=0\), while the \(e\)-weight \(h_v=h-r\) is still negative. The Virasoro relation gives the contradiction
\[
\|L_{-1}^ev\|^2
=\langle v,L_1^eL_{-1}^ev\rangle
=2h_v\|v\|^2<0.
\tag{7}
\]
Thus each \(L_0^{e_i}\) has nonnegative spectrum. They commute and sum to the actual total \(L_0\), hence are simultaneously diagonalizable on every total weight space and satisfy
\[
0\le (e_i)_1\le L_0.
\tag{8}
\]

The given \(W\) is completely reducible as an ordinary \(U\)-module. Transport the positive forms to its simple summands and take their orthogonal direct sum. Equation (8) therefore holds on \(W\). This produces a positive form invariant under the \(U\)-fields used in the argument; it does not assert unitarity of all fields of the extension.

## Weight-two bound

Suppressing vacuum factors, (1) gives
\[
W_2=\mathbb C\omega_A\oplus R_2,\qquad
e_i=a_i\omega_A+q_i,\quad q_i\in R_2.
\tag{9}
\]
Comparing the \(\omega_A\)-component of \((e_i)_1e_i=2e_i\) gives \(a_i^2=a_i\), and (5) gives \(\sum_i a_i=1\). Exactly one index \(i_*\) has \(a_{i_*}=1\). Put \(q=q_{i_*}\) and \(s=s_{i_*}\). The commuting factor products show that \(q\) and \(\omega_R-q\) are commuting Virasoro vectors in \(R\), with
\[
c_q=\frac{s}{2}-24n_0,\qquad
0\le q_1\le L_0^R.
\tag{10}
\]
The spectral inequality is the restriction of (8) to \(\mathbf1_A\otimes R\).

The frozen [conformal trace identity](framed-trace-review.md#conformal-factor-generalization) yields
\[
\operatorname{Tr}_{R_m}q_1=\frac{c_q}{24}\dim R_m.
\tag{11}
\]
Indeed, \(q-(c_q/(24m))\omega_R\) is primary of weight two. Its scalar weakly holomorphic one-point modular form has zero constant coefficient, by the modular-curve residue theorem. This is the frozen argument using [Dong–Mason, Proposition 3.1 and equation (3.4)](https://arxiv.org/html/math/0201318#S3). No rationality of the Virasoro algebra generated by \(q\) is needed.

The critical space is nonzero because \(m\ge2\) and
\[
L_mL_{-m}\mathbf1=\frac{c_R}{12}(m^3-m)\mathbf1\ne0.
\tag{12}
\]
On \(R_m\), (10) bounds the trace between zero and \(m\dim R_m\). Equation (11) therefore gives \(0\le c_q\le24m\). Substitution in (10) proves \(48n_0\le s\le48(n_0+m)\). Since \(s\in\mathcal D_p\), this proves (2).

## Actual failure of the complementary seed

The frozen [one-dimensional weight-two construction](one-dimensional-weight-two-voa.md#result) supplies an actual \(A_0\) as in (1) with \(n_0=2^{10414}\). Let \(S\) be the actual charge-\(72\) [Gemünden–Keller seed](metacyclic-character-transfer.md#known-charge-72-example), and let \(Q\) be the fixed actual charge-\(96\) [odd-constant seed](iterated-super-permutation-odd-seed.md#result). Set
\[
W=A_0\otimes S\otimes Q,\qquad
V_2=A_0\otimes S,\qquad V_3=A_0\otimes Q.
\tag{13}
\]
These are actual strongly rational holomorphic VOAs. The original parameter of \(V_2\) is \(n_0+3\), which is odd, so its two-primary Lin–Pei target is divisor four. The original parameter of \(V_3\) is \(n_0+4\equiv2\pmod3\), so its three-primary target is divisor three. The proposed compatible stabilizations give the same endpoint:
\[
V_2\otimes Q=W=V_3\otimes S,\qquad
c(S\otimes Q)=168=24\cdot7.
\tag{14}
\]

Equation (2) would require an allowed block dimension in
\(I=[48n_0,48n_0+336]\). This interval lies strictly between the consecutive powers \(32n_0\) and \(64n_0\) of two. It also lies strictly between the consecutive elements \(2\cdot3^{6573}\) and \(2\cdot3^{6574}\) of the nontrivial three-primary list. Explicit exact-integer bounds are
\[
\begin{gathered}
32n_0<48n_0\le48n_0+336<64n_0,\\
31n_0<2\cdot3^{6573}<32n_0,\qquad
93n_0<2\cdot3^{6574}<94n_0,\\
2\cdot3^{6573}<48n_0\le48n_0+336<2\cdot3^{6574}.
\end{gathered}
\tag{15}
\]
These finite bounds were verified directly by integer exponentiation and comparison, independently of floating-point logarithms. Also \(1\notin I\). Hence \(W\) has neither of the fixed-base presentations in (2). In particular,
\[
V_2\otimes Q\notin\mathcal C_2,\qquad
V_3\otimes S\notin\mathcal C_3.
\tag{16}
\]
The obstruction uses only the actual VOA hypotheses and the charges of \(S,Q\). It does not require computing the critical character of \(W\), and it is not a counterexample to Lin–Pei.

## Any fixed tensor factor

The obstruction persists for every fixed actual strongly rational holomorphic tensor factor \(T\) of charge \(24m\), \(m\in\mathbb Z_{\ge0}\). Namely, there is a target \(V\) with odd original parameter for which \(V\otimes T\) has no two-group presentation in (2), and a target with original parameter \(2\bmod3\) for which it has no three-group presentation there.

First obtain arbitrarily large conformal-line examples from the same frozen \(A_0\). Inductively define \(A_{k+1}\) as the type-zero cyclic orbifold of \(A_k^{\otimes2}\) by its factor swap. Put \(a_k=2^{10414+k}\). The permutation-twisted formula of [Barron–Dong–Mason, Theorem 3.9](https://arxiv.org/html/math/9803118v2#S3) gives
\[
c(A_k)=24a_k,\qquad
\rho_{\mathrm{swap}}=\frac{c(A_k)}{16}>2,\qquad
4\rho_{\mathrm{swap}}=6a_k\equiv0\pmod2.
\tag{17}
\]
Thus the swap has type zero. The untwisted nonvacuum fixed-algebra module has positive lowest weight, and both twisted eigenspaces start above two. The actual cyclic reconstruction of [van Ekeren–Möller–Scheithauer, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3#S5) applies. The magnetic extension has no twisted states in weights one or two. Its untwisted weight-two invariants are exactly the diagonal sum of the two conformal lines. Therefore induction proves
\[
(A_k)_1=0,\qquad (A_k)_2=\mathbb C\omega_{A_k},
\qquad c(A_k)=24\cdot2^{10414+k}
\quad(k\ge0).
\tag{18}
\]

For the two-primary assertion, take \(V=A_k\otimes S\), whose original parameter is odd. The tail in \(V\otimes T=A_k\otimes(S\otimes T)\) has parameter \(m+3\). Choose \(k\) large enough that \(a_k>3(m+3)\). The interval demanded by (2) lies strictly between \(32a_k\) and \(64a_k\), so contains no power of two.

For the three-primary assertion, restrict to even \(k\) and put \(a=a_k\), \(x=48a\), and \(C=48(m+4)\). Choose \(a>3(m+4)\). Both \(A_k\otimes Q\) and \(A_{k+2}\otimes Q\) have original parameter \(2\bmod3\). After tensoring by \(T\), the intervals required by (2) are
\[
I_k=[x,x+C],\qquad I_{k+2}=[4x,4x+C].
\tag{19}
\]
Neither contains one. If both contained elements of the form \(2\cdot3^b\), the ratio of the second to the first would be a power of three strictly between three and nine, since
\[
3<\frac{4x}{x+C}
\le\frac{2\cdot3^{b'}}{2\cdot3^b}
\le\frac{4x+C}{x}<9.
\tag{20}
\]
This is impossible. At least one of the two actual target VOAs therefore gives the required failure. This establishes the claim for every fixed \(T\), without a parameter search.

## Scope

The result rules out universal fixed tensor stabilization into the full finite-two-group or finite-three-group \(D^+\) fixed-base extension classes, including the stated framed-input class. It does not rule out a different common base, a group with mixed prime divisors, a stabilizer depending on the input, or a multistep orbifold construction. It makes no claim that these endpoints lack individual Ising vectors or every useful conformal subalgebra.

## Review

Complete author readback passed the entire final proof and all twenty numbered displays, including the actual fixed-base scope, real block construction, ordinary-module adjoints, spectral and trace bounds, both complementary stabilizations, and the arbitrary-fixed-factor corollary. Root's sole independent whole-proof review passed all twenty displays and these implications after reading the entire saved proof, directly checking the Barron–Dong–Mason zero-mode formula, and checking the scopes of the frozen module-energy, conformal-trace, seed and cyclic-reconstruction inputs. One focused reviewer checked the block stress vectors and the partial-energy argument for two-groups, then the unique odd-order lift, real block dimensions, and solvable-module scope for three-groups. The displayed large-integer bounds received an independent author calculation. The cited real-representation classification, permutation zero-mode formula and cyclic reconstruction were checked directly in their primary sources. The proof is frozen. Canonical files and previously frozen proofs are unchanged.
