# Shifted lattice involution

Let \(L\) be a positive-definite even unimodular lattice of rank \(24n\), \(n\geq1\), let \(\nu\) be a lattice involution, and let \(\hat\nu\) be a standard lift. Suppose

\[
g=\hat\nu\exp(2\pi i h_0),\qquad \nu h=h,
\]

has order two and type zero. The standard lift \(\hat\nu\) is allowed to have order four. Then the ordinary cyclic orbifold \(W=V_L^{\operatorname{orb}(g)}\) is an actual strongly rational holomorphic VOA of central charge \(24n\), and

\[
\boxed{12\mid\dim W_n.}
\tag{1}
\]

This proves the full Lin–Pei target for every positive \(n\) in this family. It includes arbitrary fixed-direction shifts satisfying the displayed order and type conditions. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill was applied. The proof below does not assume a classification of all automorphisms of a rooted lattice VOA.

## Source and normal form

[Gemünden–Keller, Corollary 3.4, Corollary 3.6, and Theorem 3.7](https://arxiv.org/html/1802.10581v1#S3.SS2) give the possible lift orders, the lift-times-Heisenberg-shift form, and its twining theta series. The shifted twisted module for any positive-definite even unimodular lattice is recorded in [Möller–Scheithauer, Section 2.2, printed page 7](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/scheithauer/publications/Geometric_classification.pdf): its fixed momentum coset is \(-h+\pi L\), and its moving oscillators depend only on \(\nu\). These assertions apply to general \(L\), although other parts of that paper specialize to the Leech lattice.

For an automorphism already of the displayed lift-and-shift form, the assumption that \(h\) is fixed loses no generality. Write \(h=h_++h_-\) for its fixed and moving parts. Conjugating by \(\exp(2\pi i(h_-/2)_0)\) replaces the shift by \(h+(\nu-1)h_-/2=h_+\). This statement concerns this form of automorphism; a separate automorphism normal-form theorem is needed to cover arbitrary automorphisms of rooted lattice VOAs.

Since \(\hat\nu\) has order at most four and commutes with the fixed shift, \(g^4=1\) implies \(\exp(2\pi i(4h)_0)=1\). Unimodularity then gives

\[
4h\in L\cap (L\otimes\mathbb C)^\nu=K:=L^\nu.
\tag{2}
\]

In particular \(h\) is rational and real. The proof below uses a stronger restriction on its character on \(K\), rather than only the denominator bound (2).

## Fixed lattice and surviving sublattice

Put

\[
r=\operatorname{rank}K,\qquad
M=L\cap K_{\mathbb Q}^{\perp},\qquad
m=\operatorname{rank}M=24n-r,\qquad
\pi=(1+\nu)/2.
\]

Both orthogonal lattices are primitive. Unimodularity gives \(\pi L=K^*\), \(2K^*\subset K\), and matching elementary two-group discriminants:

\[
\det K=\det M=2^a,
\qquad 0\leq a\leq\min(r,m).
\tag{3}
\]

These assertions and their primitive-lattice proof are recorded in [the lattice defect note](lattice-defect.md#actual-extension-and-fixed-lattice). Use determinant one for a zero-rank lattice.

The standard lift fixes \(V_K\) pointwise. On its lattice vectors, \(g\) acts as

\[
g(e^u)=\exp(2\pi i B(h,u))e^u\qquad(u\in K).
\]

Because \(g^2=1\), this character has image contained in \(\{1,-1\}\). Therefore

\[
K_0=\{u\in K:B(h,u)\in\mathbb Z\},\qquad
[K:K_0]=2^k,\quad k\in\{0,1\}.
\tag{4}
\]

The index is at most two, even when the standard lift itself has order four. The weaker estimate obtained from (2) is unnecessary.

The whole lattice VOA \(V_{K_0}\) is fixed by \(g\). Its graded inclusion in the orbifold makes \(W\) an admissible \(V_{K_0}\)-module. Rationality of the positive-definite lattice VOA decomposes this module into its ordinary lattice modules. Hence all currents in \(K_0\) have commuting semisimple zero modes with integral charges throughout \(W\), including its twisted summand.

Assume for now that \(r>0\). Let \(b\) be the positive gcd of the integral pairings on \(K_0\). The [integral-current trace criterion](trace-review.md#integral-current-extension) gives

\[
24\mid b\dim W_n.
\tag{5}
\]

Moreover \(\det K_0=2^{a+2k}\), so \(b\) is a power of two. Thus (5) always proves \(3\mid\dim W_n\). If \(b\leq2\), it already proves (1).

In the remaining case \(b\geq4\), every Gram entry of \(K_0\) is divisible by four. Taking determinants and using (3)–(4) gives

\[
2r\leq a+2k\leq r+2,
\qquad\boxed{r\leq2.}
\tag{6}
\]

This reduces the missing factor of four to a case with at least \(24n-2\) moving dimensions.

## Shifted character and actual extension

Define the theta series with insertion

\[
\theta_{K,h}(\tau)
=\sum_{u\in K}\exp(2\pi iB(h,u))q^{B(u,u)/2}.
\]

The oscillator eigenvalues are \(+1\) with multiplicity \(r\), and \(-1\) with multiplicity \(m\). Thus the twining character is

\[
G(\tau)=\operatorname{Tr}_{V_L}gq^{L_0-n}
=\frac{\theta_{K,h}(\tau)}
{\eta(\tau)^{r-m}\eta(2\tau)^m}.
\tag{7}
\]

The exact modular transformation to the twisted character has coefficient \(+1\), by [EMS, Propositions 5.4–5.5](https://arxiv.org/html/1507.08142v3#S5). Poisson summation for the theta series with insertion and the eta transformation therefore give

\[
H(\tau)=\operatorname{ch}V_L(g)(\tau)
=G(-1/\tau)
=D\frac{\theta_{K^*-h}(\tau)}
{\eta(\tau)^{r-m}\eta(\tau/2)^m},
\qquad D=2^{(m-a)/2}.
\tag{8}
\]

The sign of \(h\) does not affect the scalar theta series, by negating every momentum. Poisson summation supplies \(2^{-a/2}\), while the transformed eta factor supplies \(2^{m/2}\). Consequently the scalar \(D\) is unchanged by the shift or by order doubling of the chosen standard lift. Equation (8) is derived for the actual order-two automorphism \(g\).

The theta series in (8) has integral multiplicities, and every integer power of an Euler factor has integral coefficients, including when \(r-m\) is negative. Thus \(H/D\) has integral coefficients in rational powers of \(q\), with a finite lower bound and finite homogeneous pieces. Its leading coefficient is the positive integer counting shortest vectors in the coset. It need not be one. Since \(H\) is an actual module character, \(m-a\) must be even: otherwise that leading coefficient multiplied by \(D\) would be irrational. Together with \(a\leq m\), this shows that \(D\) is a nonnegative integral power of two. In a shifted coset, \(D\) is a common coefficient factor, not necessarily the entire lowest-weight multiplicity.

The lowest conformal weight is

\[
\rho_g=\frac{m}{16}
+\min_{\alpha\in K^*-h}\frac{B(\alpha,\alpha)}2>0,
\tag{9}
\]

because a nontrivial lattice involution has \(m>0\). The nonvacuum untwisted eigenspace also has positive weight. Hence all nonvacuum fixed-point modules satisfy the positivity condition. Type zero and [EMS, Theorem 5.16](https://arxiv.org/html/1507.08142v3#S5) produce the standard extension, with simplicity, rationality, \(C_2\)-cofiniteness, self-contragredience, CFT type, holomorphicity, and central charge \(24n\). This proves the existence assertion used above.

In the residual case (6), equations (3) and (8) give the strong bound

\[
D=2^{(m-a)/2}\geq2^{12n-r}\geq2^{12n-2}\geq1024.
\tag{10}
\]

## Moving projection at two

Since \(m\geq24n-2>a\), the pairings on \(M\) cannot all be even: that would make its determinant divisible by \(2^m\), contradicting \(\det M=2^a\). Choose \(u,v\in M\) with \(B(u,v)\) odd. Write

\[
Q=\begin{pmatrix}2\alpha&\beta\\\beta&2\gamma\end{pmatrix},
\qquad\beta\text{ odd}.
\]

Its determinant is odd and therefore nonzero. Positive definiteness makes \(S=\operatorname{span}_{\mathbb Q}\{u,v\}\) a rank-two positive subspace. The isometry \(\nu\) acts as \(-1\) on \(S\), so \(S\) is invariant. The associated partial Heisenberg conformal vector \(e_S\) is \(g\)-invariant, has central charge two, and has a commuting complement in \(W\). The inner shift acts trivially on these Heisenberg states.

For an untwisted momentum \(\lambda\in L\), put \(q_1=B(u,\lambda)\), \(q_2=B(v,\lambda)\). Its partial momentum energy is

\[
\frac12\mathbf q^TQ^{-1}\mathbf q
=\frac{\gamma q_1^2-\beta q_1q_2+\alpha q_2^2}{\det Q}.
\tag{11}
\]

The factor two has cancelled because \(Q\) is even. Oscillator energies in the untwisted module are integers, so all these eigenvalues have odd denominator. Since \(L_S(0)\) commutes with \(g\), its trace on the untwisted invariant grade belongs to \(\mathbb Z_{(2)}\), the rationals with odd denominator. No averaging by two is used for this assertion.

In this residual branch the twisted part contributes nothing at the distinguished grade. Indeed (6) and (9) give

\[
\rho_g\geq\frac{24n-2}{16}>n
\qquad(n\geq1).
\]

Consequently \(W_n=((V_L)_n)^g\), and the preceding odd-denominator statement applies to all of \(W_n\). The [conformal-factor residue identity](framed-trace-review.md#conformal-factor-generalization) gives

\[
\frac{\dim W_n}{12}
=\operatorname{Tr}_{W_n}L_S(0)\in\mathbb Z_{(2)}.
\]

Thus \(4\mid\dim W_n\). The fixed-current argument already gives \(3\mid\dim W_n\), proving (1) in the residual case. In particular, the large defect bound (10) is not needed for this conclusion; the rank bound makes the twisted grade vanish before any projection.

## Twisted trace byproduct

For completeness, the exact insertion is also available and verifies that shifts do not alter the partial moving oscillator normalization. These formulas are not needed for the proof above. For the two moving oscillators, logarithmic differentiation of \((\eta(\tau)/\eta(2\tau))^2\) gives

\[
\operatorname{Tr}_{V_L}\bigl(L_S(0)-1/12\bigr)gq^{L_0-n}
=G(\tau)\frac{E_2(\tau)-2E_2(2\tau)}{12}.
\tag{12}
\]

Only momenta in \(K\) contribute to this twining trace, and they are perpendicular to \(S\). The state \(e_S-\mathbf1/12\) has square-bracket weight two. Its one-point modular transformation has the same exact \(+1\) coefficient as the vacuum insertion. The \(E_2\) anomaly cancels, giving

\[
\begin{aligned}
\operatorname{Tr}_{V_L(g)}L_S(0)q^{L_0-n}
&=H(\tau)\left(\frac1{12}
+\frac{E_2(\tau)-\tfrac12E_2(\tau/2)}{12}\right)\\
&=H(\tau)\left(\frac18
-2\sum_{j\geq1}\sigma_1(j)q^j
+\sum_{j\geq1}\sigma_1(j)q^{j/2}\right).
\end{aligned}
\tag{13}
\]

The constant \(1/8\) is the vacuum energy of two half-integrally moded bosons. In the residual case (6), equations (8), (10), and (13) show that every coefficient of this twisted insertion lies in \((D/8)\mathbb Z\subseteq\mathbb Z\).

For order two and type zero, the canonical fixed-point modules have conformal weights \(ij/2\pmod1\), by EMS Theorem 5.13(ii). The entire integer-weight part of the twisted module lies in the orbifold summand labelled \((1,0)\); there is no further division by two. This projection statement is valid generally. In the residual branch of the theorem its weight-\(n\) instance is zero by the stronger bound already used.

## Boundary case

If \(K=0\), then \(\nu=-1\), and its fixed shift is zero. Its standard lift has order two on an even lattice. The existing [fixed-point-free involution theorem](lattice-prime-orbifold.md) gives \(12\mid\dim W_n\), completing all branches of (1).

For completeness, a pure inner involution is covered by an easier version of the fixed-current argument. If \(g=\exp(2\pi ih_0)\) has order two, then \(2h\in L\), and the kernel lattice \(K_0=\{u\in L:B(h,u)\in\mathbb Z\}\) has index two and determinant four. Its pairing content is one: a content divisible by any prime would make the determinant divisible by that prime to the power \(24n>2\). Hence integral currents give \(24\mid\dim W_n\). Its twisted momentum coset \(L-h\) does not contain zero, so its lowest weight is positive; type zero again supplies the actual extension.

The theorem concerns actual order-two automorphisms. The independently audited [normal-form theorem](lattice-normal-form.md) puts every order-two automorphism of a lattice VOA into either this shifted-involution form or the pure inner form. Thus the result covers every type-zero involution of the stated lattice VOAs, including lattices with roots. Together with [the odd-prime theorem](lattice-shift.md), it proves the target for every type-zero prime-order lattice-VOA automorphism.

A shifted automorphism of order four with underlying involution has additional twisted summands and a different integer-weight projection problem. The subsequent [order-four theorem](lattice-order-four.md) handles it by identifying the intermediate pure-inner involution orbifold with a lattice neighbor, and proves divisibility by twelve for all such shifts. It also proves divisibility by six for every type-zero order-four lattice-VOA automorphism. These results subsume the earlier [standard-lift order-doubling corollary](lattice-defect.md); no general composite-order or arbitrary-iteration assertion is intended.

## Independent review

The `shifted_involution_review` agent independently checked the index-two improvement in (4), the shifted-coset scalar in (8), odd denominators in (11), the constant \(1/8\) in (13), the canonical integer-weight projection, and every actual-extension hypothesis against the cited primary sources. Its audit passed. It additionally identified the strict bound \(\rho_g>n\) in the only residual branch, which shortens the proof by removing any dependence on twisted-trace integrality. The exact character and insertion formulas remain as verified byproducts, with the scalar defect distinguished from the shifted top multiplicity.
