# Sixteen-dimensional anisotropic critical character

Author: Lacia, geometry. Date: 2026-10-06. This is the complete weight-six derivation for the [character task](root-extraspecial-sixteen-character-gate-2026-10-06.md), governed by the full [entry](../ENTRY.md). The Markdown style skill is applied. The complete saved-file arithmetic, actual Fock, and physical-extension gates pass. No distinguished numerical trivialization of the anomaly is assumed.

## Actual input and conclusion

Use the canonical actual Pauli action of \(A=G/\langle t\rangle\cong\mathbb F_2^8\), where \(G=2_+^{1+8}\), on \(V=V_{D_{144}^+}\). The real representation is eighteen copies of the sixteen-dimensional Pauli representation, of total dimension \(288\). Thus the central charge is \(144=24n\) with \(n=6\). Write \(q:A\to\mathbb F_2\) for the plus-type quadratic form and \(B\) for its nondegenerate polarization.

The [actual Spin and cyclic proof](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md), read in full, gives the canonical anisotropic twisted minimum \(9/2\), singular minimum \(9\), and positive quarter-angle branch. The [actual anomaly and extension proof](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md#actual-magnetic-extension), also read in full, supplies the vanishing of the full anomaly and the actual positive holomorphic extension for each coherent magnetic graph. Fix any coherent trivialization, with its ordinary linear centralizer representation \(T_v:A\to\operatorname{GL}(M_v)\) on the actual \(v\)-twisted module, normalized by

\[
T_v(v)=e^{2\pi iL_0}.
\tag{1}
\]

Changing the coherent trivialization changes the magnetic selection by an alternating bicharacter. Consequently every selected character \(\chi\) in flux \(v\) satisfies \(\chi(v)=1\). The argument below in fact treats every character with that property, without assuming that independently prescribed choices at different fluxes are coherent.

For every anisotropic \(v\), the proposed exact critical multiplicity is one of

\[
\boxed{175213008\pm7464
=175205544\ \text{or}\ 175220472.}
\tag{2}
\]

Both integers are divisible by twenty-four. Together with the exact untwisted contribution

\[
d_6^{\mathrm{untw}}=2142418583452017984
=48\cdot44633720488583708,
\tag{3}
\]

and the absence of singular fluxes below weight nine, this proves the stronger critical divisor forty-eight for every actual coherent magnetic extension in the stated family. Indeed, each integer in (2) is twenty-four times an odd number, and there are 120 anisotropic fluxes. It gives neither a numerical reference vacuum character nor the number of plus signs among those fluxes for any specific extension.

## Two actual ground lines

Fix \(q(v)=1\), and choose the positive quarter-angle chart of the actual action. Put \(N=144\), \(a=(1/4)^N\), \(s=(1/2)^N\). The actual shifted-lattice module has physical charges

\[
(D_N+a)\ \cup\ (s+D_N+a).
\tag{4}
\]

Its two ground charges are \(a\) and \(-a\), with old labels \(0\) and \(-s\), respectively. Every coordinate has absolute value at least one quarter, and equality forces exactly these two vectors, one in each indicated lattice coset. Their norm energies are \(N/32=9/2\). There is no oscillator at the minimum. Thus the ground space is exactly two one-dimensional lines, denoted \(\mathbb C\Omega_+\) and \(\mathbb C\Omega_-\).

The real Pauli matrix over \(v\) defines an orthogonal complex structure on \(\mathbb R^{288}\). Let \(J_0\) be its associated invariant current, normalized so that the two ground charges have total \(J_0(0)\)-charges \(\pm N/4=\pm36\). Put

\[
H=v^\perp\subset A,\qquad |H|=128.
\tag{5}
\]

For \(w\in H\), its lifts commute with this complex structure, so the actual insertion preserves \(J_0\) and both ground lines. For \(w\notin H\), the lifts anticommute with it, so the insertion takes \(J_0\) to \(-J_0\) and interchanges the two ground lines. These statements use the actual current action; they do not require a monomial lattice chart for every insertion.

Because \(T_v\) is an ordinary linear representation after the chosen coherent trivialization, its restrictions to the two ground lines give characters \(\lambda_+,\lambda_-\) of \(H\). Choose any \(w_0\notin H\). Commutativity of the linear \(A\)-operators and the exchange of the ground lines imply

\[
\lambda_+=\lambda_-=:\lambda_v\in\widehat H,
\qquad \lambda_v(v)=e^{2\pi i(9/2)}=-1.
\tag{6}
\]

This is the only vacuum-phase information needed. In particular \(\lambda_v\) may depend on the coherent reference and on \(v\); it is not set equal to a bare Spin phase.

## Exact low-energy representation

In either branch of (4), bosonization identifies the space with the even part of a quarter-twisted complex-fermion Fock module. Let \(S\) denote the \(N\)-dimensional representation carried by the lowest creation modes in the positive branch. The creation energies through the required excess \(3/2\) are

\[
\begin{array}{c|ccc}
\text{energy}&1/4&3/4&5/4\\
\text{representation}&S&S^*&S.
\end{array}
\tag{7}
\]

The choice of inverse-twist convention can interchange \(S,S^*\), without affecting any calculation below. The other ground branch has the dual Fock representation. The GSO condition in each branch is even creation number; no fermionic zero mode occurs.

For completeness, this identifies the actual insertion action, not just a generating function. For a commuting lift, exterior second quantization of its action on the creation modes implements its action on all even bilinear fermion currents. Those currents generate the affine VOA \(V_{D_N}\). The branch in (4) is an irreducible shifted lattice module for that VOA. Therefore its actual insertion and this second-quantized insertion differ by a scalar, determined by the one-dimensional ground line. Equation (6) is exactly that scalar. Central parity acts by minus one on every creation mode and hence trivially on the even Fock space, so the excitation representation descends from \(C_G(v)\) to \(H\).

Partitions of six quarter-units by the available odd mode energies give exactly

\[
\mathcal F=
\Lambda^6S\ \oplus\ (\Lambda^3S\otimes S^*)
\ \oplus\ \Lambda^2S^*\ \oplus\ (S\otimes S).
\tag{8}
\]

The partitions are \(1+1+1+1+1+1\), \(3+1+1+1\), \(3+3\), and \(5+1\). In the last tensor factor the two creation energies are different, so it is an ordinary tensor product. Every term has even creation number. Its dimension is

\[
D=\binom{144}{6}+144\binom{144}{3}+\binom{144}{2}+144^2
=11213572800.
\tag{9}
\]

The negative branch has \(\mathcal F^*\), with the same ground character \(\lambda_v\). Thus the full weight-six space has dimension \(2D\).

An insertion outside \(H\) has zero trace at this weight. Indeed, each excitation changes total \(J_0(0)\)-charge by one in absolute value, and at most six creation operators occur at excess \(3/2\). All charges in the two branches therefore lie respectively in \([30,42]\) and \([-42,-30]\). An operator reversing \(J_0(0)\) has no fixed charge block. Its trace vanishes for every scalar normalization. This proves the needed zero without assuming a numerical phase or extending a commuting-lift formula to noncommuting lifts.

## Every commuting insertion trace

For \(w\in H\setminus\{0,v\}\), the trace on \(S\) is zero. One way to see this independently of a chart is to recover the complex trace from the two real traces of its Pauli lift and its product with the lift of \(v\). Neither is central in \(G\), and every noncentral Pauli matrix has real trace zero. The square on \(S\) is \((-1)^{q(w)}\). Consequently its spectrum is \(\pm1\), equally often, for \(q(w)=0\), and \(\pm i\), equally often, for \(q(w)=1\). Each multiplicity is 72.

Writing \(\sigma=(-1)^{q(w)}\), this gives

\[
\det(1+u\,w|_S)=(1-\sigma u^2)^{72}.
\tag{10}
\]

The same even exterior coefficients hold for \(S^*\). In (8), both terms containing \(\operatorname{Tr}_S(w)\) vanish. The remaining two terms give

\[
\operatorname{Tr}_{\mathcal F}(w)
=-\sigma\binom{72}{3}-\sigma72
=-(-1)^{q(w)}M,
\qquad M=59712.
\tag{11}
\]

The dual branch has the same real trace. Combining (1), (6), and the zero trace outside \(H\), the complete inserted critical trace is

\[
\operatorname{Tr}_{(M_v)_6}T_v(w)=
\begin{cases}
2D,&w=0\text{ or }v,\\
-2M(-1)^{q(w)}\lambda_v(w),&w\in H\setminus\{0,v\},\\
0,&w\notin H.
\end{cases}
\tag{12}
\]

At \(w=v\), the value \(2D\) follows directly from integral conformal weight six and the self-insertion normalization. Equivalently, \(v\) acts by minus one on each summand of (8), and its vacuum scalar is minus one. Neither central representative of a label changes these even-excitation traces.

## Actual projection and quadratic sum

Let \(\chi\in\widehat A\) be the character selected by an actual magnetic graph at flux \(v\). Since \(\chi(v)=1\), its multiplicity at weight six is the ordinary character projection

\[
d_v(\chi)=\frac1{256}
\sum_{w\in A}\chi(w)^{-1}
\operatorname{Tr}_{(M_v)_6}T_v(w).
\tag{13}
\]

Write \((-1)^{\ell(w)}=\lambda_v(w)\chi(w)^{-1}\) on \(H\). This is a linear character and \(\ell(v)=1\). The function \(q\) itself does not descend to \(H/\langle v\rangle\), since \(q(v)=1\). The corrected quadratic function

\[
Q=q|_H+\ell
\tag{14}
\]

does descend: its polarization has radical \(\langle v\rangle\), and \(Q(v)=0\). It induces a nonsingular quadratic form on the six-dimensional symplectic quotient. Its quadratic sum is \(\pm8\); indeed the square of that sum is 64, by translating one variable and using nondegeneracy of the polarization. Therefore

\[
\sum_{w\in H}(-1)^{q(w)}\lambda_v(w)\chi(w)^{-1}
=\pm16.
\tag{15}
\]

The terms at \(0,v\) in (15) are both one. Inserting (12) into (13) gives exactly

\[
\begin{aligned}
d_v(\chi)
&=\frac{4D-2M(\pm16-2)}{256}\\
&=\frac{D+M}{64}\mp\frac M8
=175213008\mp7464.
\end{aligned}
\tag{16}
\]

This proves the two alternatives in (2). They are \(24\cdot7300231\) and \(24\cdot7300853\), respectively. The conclusion holds for every possible vacuum character satisfying (6) and every \(\chi(v)=1\); it therefore retains all coherent choices without declaring all independently assigned signs realizable.

## Untwisted and total critical coefficient

Through weight six, the positive GSO seed has only its even Neveu–Schwarz summand: the spinor summand begins at weight eighteen. Averaging the full Neveu–Schwarz Fock space over \(G\) already enforces its even parity. The root's formula is therefore

\[
d_6^{\mathrm{untw}}=
\frac1{512}[q^6](F_++F_-+240H_++270H_-).
\tag{17}
\]

Here \(F_\pm=\prod_{j\ge0}(1\pm q^{j+1/2})^{288}\) and \(H_\pm=\prod_{j\ge0}(1\pm q^{2j+1})^{144}\). There are 120 anisotropic and 135 nonzero singular labels, with two lifts each. At \(n=6\), the exact coefficients are

\[
[q^6]F_+=[q^6]F_-=548459154504255539904,
\quad
[q^6]H_+=[q^6]H_-=11213572800.
\tag{18}
\]

The coefficient equality for each sign pair follows from the integral grade. In the \(H\) product every mode exponent is odd, so its sign is \((-1)^6=1\); in the \(F\) product integral weight likewise requires even total fermion number. Equation (17) gives (3), with zero remainder on division by 512 and by twelve. The [independent untwisted calculation](duality-extraspecial-sixteen-untwisted-character-2026-10-06.md) gives a saved exact product computation and logarithmic-derivative recurrence reproducing these numbers.

For any actual coherent magnetic extension, its weight-six dimension is (3) plus 120 contributions of the form (2), while all nonzero singular fluxes have minimum nine. If \(N_+(c)\) counts the larger contributions for the coherent choice \(c\), the exact total is

\[
\dim(W_c)_6
=2142418604476683264+14928N_+(c),
\qquad 0\le N_+(c)\le120.
\tag{19}
\]

Both the base and the increment are divisible by forty-eight; the increment is \(48\cdot311\). Equivalently, each flux contribution is twenty-four times an odd number, so their even number makes their sum a multiple of forty-eight, as is (3). Thus every such extension has \(48\mid\dim(W_c)_6\), which is stronger than the Lin–Pei target \(24/\gcd(24,12)=2\) at this parameter. This does not compute a particular extension's distribution of the two signs, assert realizability of every count in (19), or address other values of \(n\).

## Review status

The [complete author read](geometry-extraspecial-sixteen-character-author-review-2026-10-06.md), [independent actual Fock review](nodal-extraspecial-sixteen-twisted-fock-2026-10-06.md), [independent arithmetic review](2026-10-06-arithmetic-extraspecial-sixteen-critical-review.md), and [research-lead whole-file review](root-extraspecial-sixteen-character-review-2026-10-06.md) pass all nineteen formulas and the actual scope without a mathematical correction. The author read those saved reviews and the separate bounded Fock audit in full. The physical extension source and its explicit coherent centralizer normalization are also completely reviewed. The unknown reference ground character is retained throughout. Only status prose changed after these gates; this bounded result is frozen alongside the [all-even theorem](../work/extraspecial-sixteen-character-divisibility.md).
