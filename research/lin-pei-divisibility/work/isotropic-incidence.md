# Incidence among all framed extensions

The full entry, current status, [framed sign family](framed-sign.md), and Markdown skill were read on 2026-09-29. This note extends the geometry from graphs with one fixed support code to every maximal isotropic extension of the actual code VOA. It gives a conditional transfer theorem and an exact limitation of the resulting incidence argument. It does not settle the universal framed 2-primary question.

## Actual extension space

Fix the given holomorphic framed VOA \(V\) at central charge \(24n\), with frame length \(N=48n\), structure codes \(C=D^\perp\), and \(s=\dim D\). Write \(t=\mathbf1\in D\). Relative to the actual sectors \(V^I\), every irreducible code-VOA module is

\[
W_{I,\lambda}=J_\lambda\boxtimes_{V_C}V^I,
\qquad (I,\lambda)\in\mathcal A=D\oplus D^*.
\]

These are distinct simple currents, with additive fusion and conformal-weight form

\[
Q(I,\lambda):=2q_\Delta(I,\lambda)=\lambda(t+I)\in\mathbb F_2.
\tag{1}
\]

Its polar form is

\[
b((I,\lambda),(J,\mu))=\lambda(J)+\mu(I).
\]

The form is nondegenerate and split: \(D\oplus0\) is a totally singular subspace of dimension \(s\). The support-zero subgroup \(0\oplus D^*\) is **not** totally singular; its odd code cosets have \(Q(0,\lambda)=\lambda(t)=1\). Treating this subgroup as an isotropic complement would discard the half-integral grading condition.

The module classification and (1) follow from Lam–Yamauchi, [arXiv:math/0605176v3, Theorem 5.6 and Lemma 4.12](https://arxiv.org/abs/math/0605176v3), as detailed in [framed-sign.md](framed-sign.md). All nonvacuum modules have positive conformal weight: a nonzero support contributes at least \(|I|/16\), and a nontrivial support-zero coset has positive minimum word weight. The directly inspected [van Ekeren–Möller–Scheithauer extension theorem, arXiv:1507.08142v3, Theorem 4.2](https://arxiv.org/abs/1507.08142v3), therefore applies to every maximal totally singular \(L\subset\mathcal A\):

\[
U_L=\bigoplus_{x\in L}W_x
\tag{2}
\]

is an actual strongly rational holomorphic framed VOA with the original Ising frame. Thus none of the extensions used in the incidence identities below is merely a formal character.

## Support classification

Let \(S\subset D\) be the image of \(L\) under the support projection, and let \(K=L\cap(0\oplus D^*)\). Orthogonality implies \(K\subset\operatorname{Ann}(S)\). Since \(\dim L=s\), dimensions give

\[
K=\operatorname{Ann}(S),\qquad\dim K=s-\dim S.
\tag{3}
\]

The isotropy of \(K\) says \(\lambda(t)=0\) for every \(\lambda\in\operatorname{Ann}(S)\), so

\[
\boxed{t\in S.}
\tag{4}
\]

The support-zero summands of (2) enlarge the code subalgebra to \(V_{S^\perp}\). Its support code is exactly \(S\). Therefore the structure codes of \(U_L\) are

\[
\boxed{(S^\perp,S).}
\tag{5}
\]

Conversely, every subspace \(S\subset D\) containing \(t\) occurs: \(S\oplus\operatorname{Ann}(S)\) is a maximal totally singular subgroup. Every other \(L\) over that \(S\) is a graph after quotienting by \(\operatorname{Ann}(S)\), with the same bilinear integrality condition as the fixed-code family. Thus the new extensions comprise the smaller support codes and their compatible twists; arbitrary maximal isotropic subspaces do not introduce support codes outside \(D\).

Put

\[
a_x=\dim(W_x)_n,\qquad d_L=\dim(U_L)_n=\sum_{x\in L}a_x.
\]

The affine fiber

\[
T=\{(t,\lambda):\lambda\in D^*\}
\tag{6}
\]

consists entirely of singular vectors. Every corresponding module has ground weight \(N/16=3n>n\), so \(a_x=0\) on \(T\). For an extension with support image \(S\),

\[
|L\cap T|=2^{s-\dim S}.
\tag{7}
\]

For \(S=\langle t\rangle\) there are two maximal isotropic choices. Their grade-\(n\) constants agree because the only difference is in \(T\); both are the \(D_{24n}^+\) lattice endpoint of the earlier reduction.

## Six-extension identity

Let \(L_\delta\) be one of the full-support graphs, so its support image is \(D\). A relative twist is described by the symmetric bilinear form

\[
B_\delta(I,J)=\delta(I)(J),\qquad
B_\delta(I,I)=B_\delta(I,t).
\]

An ineffective coordinate twist \(\eta(\gamma)(I)=\gamma\cdot I+C\) has

\[
B_{\eta(\gamma)}(t,I)=\langle\gamma,I\rangle.
\]

Every functional on \(D\) has such a representative \(\gamma\). Consequently, after an ineffective twist, any relative twist satisfies \(B(t,-)=0\), hence is alternating and descends to \(D/\langle t\rangle\). This replacement preserves the actual character: fusing by a word supported inside the \(1/16\)-support leaves every Ising constituent unchanged. It is the ineffective-twist operation already established in [framed-sign.md](framed-sign.md).

Take a rank-two alternating form

\[
B=p\wedge q,
\qquad p(t)=q(t)=0,
\qquad p,q\text{ independent}.
\]

Its kernel \(K_0\subset D\) has codimension two and contains \(t\). The graphs \(L_\delta\) and \(L_{\delta+B}\) intersect in an \((s-2)\)-dimensional totally singular subspace \(K\), whose support image is \(K_0\).

The quotient \(K^\perp/K\) is a four-dimensional split quadratic space over \(\mathbb F_2\). It has six maximal totally singular planes, in two families of three. Each nonzero singular vector belongs to one plane of each family. The zero vector belongs to all three planes of each family. Hence the sums of their indicator functions are equal over the integers.

Two planes in one family are the images of \(L_\delta,L_{\delta+B}\). The third has support image \(K_0\). The other family's three planes have support images equal to the three hyperplanes \(H_1,H_2,H_3\) between \(K_0\) and \(D\). This can be checked in hyperbolic coordinates: the first two planes are the zero graph and the graph of the nonzero alternating form on \(\mathbb F_2^2\); their family's third plane is vertical. The remaining three project to the three lines in \(\mathbb F_2^2\).

Pull back the six planes and apply (2). For actual holomorphic framed extensions with the indicated proper support codes, one obtains the exact character identity

\[
\boxed{
\operatorname{ch}U_{L_\delta}
+\operatorname{ch}U_{L_{\delta+B}}
+\operatorname{ch}U_{K_0}
=\sum_{j=1}^3\operatorname{ch}U_{H_j}.
}
\tag{8}
\]

The notation \(U_{K_0},U_{H_j}\) specifies the actual extensions arising in this configuration, not an arbitrary choice with the same code. Their extension phases can depend on \(\delta\).

## Conditional arithmetic transfer

Suppose an integer \(m\ge1\) divides \(d_L\) for **every** maximal isotropic extension whose support image is a proper subspace of \(D\). Equation (8) gives

\[
d_{\delta+B}\equiv-d_\delta\pmod m
\tag{9}
\]

for every rank-two alternating move. Such forms generate all alternating forms on \(D/\langle t\rangle\). Along with the ineffective twists, they therefore connect the characters of all full-support extensions. For even \(m\), all those extensions have the same parity.

When \(s\ge4\), choose independent \(p,q,r\) on \(D/\langle t\rangle\). The three nonzero forms

\[
p\wedge q,\qquad p\wedge r,\qquad p\wedge(q+r)
\]

have rank two and sum to zero. They give a triangle of moves. Applying (9) around it proves

\[
\boxed{2d_\delta\equiv0\pmod m.}
\tag{10}
\]

After (10), negation is trivial modulo \(m\), so every full-support extension has the same residue modulo \(m\). In particular:

* If all proper-support extensions have constants divisible by four, every full-support extension is even and they all have the same residue, zero or two, modulo four.
* If all proper-support extensions have constants divisible by 24, every full-support extension has constant divisible by 12.
* Under the same proper-support hypothesis, one full-support extension with constant divisible by \(m\) transfers that divisibility to all others, without a code-dimension bound.

This can be applied to a hypothetical counterexample of minimal support-code dimension. For odd \(n\), minimality and the already proved low-dimensional cases imply that its constant must be two modulo four, and every extension with the same code has the same failing residue. For \(n\equiv2\pmod4\), minimality implies that all extensions with its code have the same odd parity. These are conditional reductions of the remaining problem, not a proof that such counterexamples exist.

## Incidence barrier

Full-support vanishing and proper-support divisibility alone cannot remove the remaining bit. A simple parity witness is the function on the singular vectors of \(\mathcal A\) which equals one outside \(T\) and zero on \(T\). Its sum on \(L\) is

\[
2^s-2^{s-\dim S},
\]

which is even whenever \(S\ne D\), and odd whenever \(S=D\). Thus, modulo two, an indicator of a full-support generator is not in the span of the proper-support generator indicators together with functions supported on \(T\).

There is a stronger exact obstruction for the modulus-four question which also passes all coordinate Ising-trace congruences. Assume \(s\ge3\) and choose a three-dimensional subspace \(R\subset D\) containing \(t\). On singular \((I,\lambda)\), prescribe the following nonnegative integer coefficient data:

\[
a_{I,\lambda}=3g(I),\qquad
g(0)=6,\qquad
g(I)=2\quad(I\in R\setminus\{0,t\}),\qquad
g(I)=0\quad\text{otherwise}.
\tag{11}
\]

These data vanish on \(T\), are constant along every singular support fiber, and hence respect all ineffective coordinate-fusion equalities. They are arithmetic test data, not asserted module dimensions of a VOA.

For any maximal isotropic \(L\), let \(u=\dim S\), \(v=\dim(S\cap R)\), and \(k=s-u\). Since \(t\in S\cap R\), one has \(1\le v\le3\). Equations (3) and (11) give

\[
d_L=3\cdot2^k(2^{v+1}+2).
\tag{12}
\]

Every proper-support extension has \(k\ge1\), so its sum is divisible by 12. The lattice endpoint, \(u=v=1\), has sum \(9\cdot2^s\), divisible by 24. Every full-support graph, however, has

\[
d_L=54\equiv2\pmod4.
\tag{13}
\]

For a frame coordinate, write \(\ell\in D^*\) for evaluation at that coordinate. It always satisfies \(\ell(t)=1\). The putative negative Miyamoto eigenspace sum is

\[
b_{L,\ell}
=3\cdot2^k(2^v-2).
\]

Therefore

\[
d_L-3b_{L,\ell}
=3\cdot2^k(8-2^v)\in24\mathbb Z,
\tag{14}
\]

because \(k+v\ge3\), by the subspace intersection inequality. In fact (14) holds for every functional \(\ell\) satisfying \(\ell(t)=1\), a stronger collection than the actual frame coordinates. Thus the full coordinate trace congruences, nonnegativity, full-support vanishing, every incidence identity, ineffective-twist equality, proper-support divisibility by 12, and lattice-endpoint divisibility by 24 still permit residue two modulo four at the level of coefficient constraints.

The missing realization conditions are concrete. For any \(I\in R\setminus\{0,t\}\), (11) assigns positive coefficients to both \(I\) and \(t+I\). Actual grade-\(n\) modules cannot do this: their support sizes add to \(48n\), while a nonzero coefficient at that grade requires each support size to be at most \(16n\). Thus (11) is excluded by the stronger support-weight cutoff, quite apart from the exact Ising multiplicities. It is not a formal VOA counterexample. It proves that a successful global argument must use more than the full-support fiber and the listed incidence and trace constraints.

The separately reviewed [cutoff follow-up](isotropic-cutoff.md) imposes complementary-support vanishing as well. It gives new all-dimensional parity and modulus-four witnesses, still excluded by actual Ising multiplicities. Thus adding that cutoff alone does not close the remaining gap.

## Exact computation

The accompanying [incidence check](isotropic_incidence_check.py) enumerates maximal totally singular subspaces and solves coefficient congruences over \(\mathbb Z/8\mathbb Z\) by unit pivots and successive division of even residual equations. For \(s=3,4\), it found residues two modulo four consistent with every proper-support sum divisible by four, lattice-endpoint sums divisible by eight, and every coordinate trace congruence modulo eight. Requiring coefficients to be constant on whole singular support fibers also produced such witnesses; the resulting pattern led to the all-\(s\) proof (11)–(14).

The uniform-fiber helper tests support subspaces of codimension at most two; for larger \(s\) it does not enumerate every smaller support. The direct proof of (11)–(14) covers every support subspace, including those omitted by that discovery helper.

These calculations are discovery checks. Equations (3)–(14), including the obstruction, have direct finite-dimensional proofs independent of an exhaustive search. Actual sector weights, multiplicities, and full branching characters were deliberately not imposed in the congruence search.

## Review status

The extension classification, six-extension identity, conditional transfer, and exact obstruction passed an independent derivation by the focused reviewer on 2026-09-29. The reviewer also checked the complementary-support failure and identified the discovery helper's codimension restriction, now stated above. No universal framed divisibility or actual counterexample is asserted.
