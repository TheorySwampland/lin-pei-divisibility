# D16 pair critical cusp gate

Author: Lacia, geometry. Date: 2026-10-06. The full [entry](../ENTRY.md) and [D16 prospect](root-d16-pair-cusp-prospect-2026-10-06.md) govern this bounded investigation. The Markdown style skill is applied. The frozen ordinary residue, rank-eight cusp theorem, and exceptional-factor theorem are read-only inputs.

Every proposed \(D_{16}^{+}\) full coset formula, both finite Fourier transforms, and the paired contraction are correct. The root-family critical parity is zero for every allowed \(m\). The remaining singular-family parity is equivalent to a particular cusp coefficient being divisible by \(128\); the present argument proves its divisibility by \(64\). The combined cusp identity does not cancel that remaining bit. The rank-sixteen neighbor \(E_8^2\) supplies exact pair identities, but their transfer to this critical constant term remains unproved. No actual counterexample is established, and the original branch remains open.

## Actual setup

Retain all hypotheses of the [ordinary even residue](../work/order-eight-even-fourth-residue.md), and additionally assume the global isometry

\[
(P_F,\sigma)\cong(U\perp U,\mathrm{swap}),
\qquad U=D_{16}^{+}.
\tag{1}
\]

Here \(r=16\), \(n=m+4\), and \(m\) is odd with \(m\ge3\). The actual even unimodular lattice \(J\) has rank \(24m\), its fourvolution satisfies \(\iota^2=-1\), and the prescribed finite quadratic coupling is

\[
J/2J=H\perp E_1\perp E_2,\qquad E_i\cong U/2U,
\]

with \(\bar\iota\) exchanging the two factors. The exact dual graph remains

\[
Q^*=\{(x/2,y/2):x\in U\perp U,\ y\in J,\ \bar y=f(\bar x)\}.
\tag{2}
\]

The target is

\[
\mathcal D=\operatorname{CT}\!
\left[\eta^{-24m}(\Theta_{Q^*}-\Theta_J)\right]\equiv0\pmod{16}.
\tag{3}
\]

All finite labels below specify their full class in \(J/2J\), with every complementary component zero. At the opposite cusp, finite Fourier weights instead depend on the indicated projection, and the theta sum runs over all of \(J\). These are different sums.

## Complete local input

Use the frozen integral forms

\[
B=\vartheta_2(2\tau)^4/16,\qquad
C=\vartheta_3(2\tau)^4-8B,\qquad \mathcal A=CB.
\]

For \(\theta_a=\sum_{x\in a+2U}q^{x^2/2}\) and the norm-\(2k\) count \(j_k(a)\), the [complete coset proof](2026-10-06-triangle-d16-full-coset-proof.md) establishes

\[
\begin{aligned}
\theta_0&=E_4(4\tau)^2,\\
q(a)=1:\quad\theta_a&=j_1(a)C^3B+(32-64j_1(a))CB^3,\\
q(a)=0,\ a\ne0:\quad\theta_a&=j_2(a)C^2B^2+(256-64j_2(a))B^4.
\end{aligned}
\tag{4}
\]

These are identities of complete theta series. Scalar modularity on \(\Gamma_0(4)\), the weight-eight triangular basis, norm parity, and the common opposite-cusp constant \(2^{-16}\) prove them.

The analytic coordinate classification is exhaustive. There are \(240\) root classes \(R\), each with \(j_1=2\). For \(v=[2e_1]\), one has \(j_2(v)=32\). There are \(3640\) integer four-support classes \(T\), each with \(j_2=8\), and \(16384\) half-integral singular classes

\[
S=\{a:q(a)=0,\ b(v,a)=1\},
\tag{5}
\]

each with \(j_2=2\). All remaining nonzero singular classes have \(j_2=0\). Since \(C^2\equiv1\pmod{16}\), the only nonzero single-label reductions are

\[
\theta_a\equiv
\begin{cases}
2\mathcal A,&a\in R,\\
8B^2,&a\in T,\\
2B^2,&a\in S
\end{cases}
\pmod{16}.
\tag{6}
\]

The zero label is one modulo sixteen.

Let \(F_X=\sum_{a\in X}\vartheta_{J,a}\) for \(X=R,S\), and put \(\beta_X=F_X/2\). Antipodal pairing proves integrality. Every nonzero \(U\)-coset theta series is even. Thus the double-nonzero terms of (2), after division by their factor four, have an exchange-invariant integral theta weight on a zero-free union of \(J\)-cosets. Every nonzero \(J\)-vector has a free four-element \(\iota\)-orbit, so those terms vanish modulo sixteen. The two single-label factors are exchanged, while the \(T\)-terms already carry \(2\cdot8\). The zero-label product is \(E_4(\tau)^4\Theta_J\equiv\Theta_J\pmod{16}\). Consequently

\[
\boxed{\Theta_{Q^*}-\Theta_J
\equiv4\mathcal A(\tau/4)F_R(\tau/4)
+4B(\tau/4)^2F_S(\tau/4)\pmod{16}.}
\tag{7}
\]

The weight-preserving orbit argument applies to the full product of two coset theta series; it does not assume these series are uniform across nonzero labels. The complete contraction and the cusp conversion below were independently derived in the [paired contraction proof](nodal-d16-pair-contraction-cusp-2026-10-06.md).

## Critical coefficient

The integral weight-\(12m\) expansions have respectively odd and positive even support:

\[
\beta_R=\sum_{\substack{1\le j\le6m-1\\j\ {\rm odd}}}b_{R,j}C^{6m-j}B^j,
\qquad
\beta_S=\sum_{\substack{2\le j\le6m\\j\ {\rm even}}}
b_{S,j}C^{6m-j}B^j.
\]

Set \(\Psi=CB\beta_R+B^2\beta_S\), of weight \(12m+4\). Constant-coefficient extraction in (7), followed by \(\tau\mapsto4\tau\), gives

\[
\mathcal D\equiv
8\operatorname{CT}\!\left[\Delta(4\tau)^{-m}\Psi(\tau)\right]
\pmod{16}.
\tag{8}
\]

The frozen congruences \(C\equiv1\pmod2\), \(B\equiv\Delta\pmod2\), and \(\Delta(4\tau)\equiv\Delta(\tau)^4\pmod2\) reduce this to powers of \(\Delta\). For every positive \(t\),

\[
\operatorname{CT}\Delta^{-t}
=[q^t]\prod_{\ell\ge1}(1-q^\ell)^{-24t}\in24\mathbb Z.
\]

This follows by logarithmic differentiation and comparison at degree \(t\). Positive powers have zero constant, so only exponent zero survives:

\[
\boxed{\mathcal D/8\equiv b_{R,4m-1}+b_{S,4m-2}\pmod2.}
\tag{9}
\]

Equation (8) first proves that \(\mathcal D\) is an integer multiple of eight, making the division in (9) legitimate.

## Exact finite transform

The [independent finite Fourier proof](duality-d16-finite-fourier-cusp-2026-10-06.md) gives, for the unnormalized transform on \(E=U/2U\),

\[
\widehat{\mathbf1_R}(y)=
\begin{cases}
\left(\sum_{i=1}^{16}(-1)^{y_i}\right)^2-16,&y\text{ integral},\\
0,&y\text{ half integral},
\end{cases}
\tag{10}
\]

and

\[
\widehat{\mathbf1_S}(y)
=16384(\delta_{y,0}-\delta_{y,v})
+128(-1)^{q(y)}\mathbf1_{\{b(v,y)=1\}}.
\tag{11}
\]

The root expression is half the character sum over all \(480\) roots. Its representative changes either fix every coordinate sign or reverse every sign, preserving the square. For integer \(y\), the number of odd coordinates is even, so (10) is divisible by sixteen. Equation (11) follows by expanding (5) and using the finite Gauss sum \(+256\).

Put

\[
f_R=\widehat{\mathbf1_R}/16,\qquad
f_S=\widehat{\mathbf1_S}/128,
\]

and define \(\mathcal R_X=\sum_{y\in J}f_X(\operatorname{pr}_{E_1}\bar y)\,q'^{\,y^2/2}\), where \(q'=e^{2\pi i\tau/4}\). Poisson summation, including the half in \(\beta_X\), gives

\[
\mathcal R_R=2^{24m-3}(\beta_R|_{12m}S),
\qquad
\mathcal R_S=2^{24m-6}(\beta_S|_{12m}S).
\tag{12}
\]

The signature phase is positive. Integer Fourier weights and antipodal pairing prove

\[
\mathcal R_R\in15+2q'\mathbb Z[[q']],
\qquad
\mathcal R_S\in128+2q'\mathbb Z[[q']].
\tag{13}
\]

These estimates use actual theta series, not arbitrary scalar modular forms.

## Root closure and the singular gate

Write \(K_0=C^2-64B^2\), and change integral bases:

\[
\begin{aligned}
\beta_R&=\sum_{a=0}^{3m-1}c_{R,a}\,
CB^{2a+1}K_0^{3m-1-a},\\
\beta_S&=\sum_{a=1}^{3m}c_{S,a}\,
B^{2a}K_0^{3m-a}.
\end{aligned}
\tag{14}
\]

The transitions are unit triangular with off-diagonal coefficients divisible by \(64\), so \(c_{R,a}\equiv b_{R,2a+1}\) and \(c_{S,a}\equiv b_{S,2a}\pmod2\).

Use \(C'=C(\tau/4)\), \(B'=B(\tau/4)\), and set

\[
W=C'-8B',\quad V=C'+24B',\quad
z=\frac{B'(C'+8B')}{W^2},\quad
U_R=VW^{6m-1},\quad U_S=W^{6m}.
\]

The exact cusp transformations are

\[
C|_2S=-V/8,\qquad B|_2S=-W/64,\qquad
K_0|_4S=B'(C'+8B').
\]

Consequently

\[
\begin{aligned}
G_R:=\mathcal R_R/U_R
&=\sum_{k=0}^{3m-1}d_{R,k}z^k,
&d_{R,k}&=2^{12(k-m)}c_{R,3m-1-k},\\
G_S:=\mathcal R_S/U_S
&=\sum_{k=0}^{3m-1}d_{S,k}z^k,
&d_{S,k}&=2^{12(k-m)-6}c_{S,3m-k}.
\end{aligned}
\tag{15}
\]

The coefficients in (15) are initially rational. Both \(U_X\) are integral units congruent to one modulo eight, and \(z=q'+O(q'^2)\) has integral compositional inverse. Applying (13) and successive coefficient comparison therefore proves \(d_{R,0}=15\), \(d_{S,0}=128\), and that all positive-index \(d_{X,k}\) are even integers.

At the root critical index \(k=m\), (15) gives \(d_{R,m}=c_{R,2m-1}\), so

\[
\boxed{b_{R,4m-1}\equiv0\pmod2.}
\tag{16}
\]

This conclusion holds for every positive \(m\) admitting the finite embedding and needs only antipodal pairing. In particular it applies for every allowed odd \(m\ge3\).

For the singular target, the shifted index is \(k=m+1\):

\[
\boxed{d_{S,m+1}=64c_{S,2m-1},\qquad
16\mid\mathcal D\quad\Longleftrightarrow\quad
128\mid[z^{m+1}]G_S.}
\tag{17}
\]

The equivalence combines (9), (14), and (16). All indices lie in the displayed ranges. The present proof gives the factor \(64\) in (17) exactly, but not the additional factor two.

## Combined cusp and the precise limitation

The two supports must be combined at their actual weights. Directly from (12),

\[
\boxed{
\frac{2^{24m+6}(\Psi|_{12m+4}S)}{W^{6m+2}}
=G_S+(1+64z)G_R.
}
\tag{18}
\]

Indeed \(V^2-W^2=64B'(C'+8B')\). The coefficient of \(z^{m+1}\) on the right is

\[
64(c_{S,2m-1}+c_{R,2m-1})+4096c_{R,2m-2}.
\tag{19}
\]

It is congruent to \(64b_{S,4m-2}\pmod{128}\), by (16). Thus taking the combined series does not remove the same singular parity.

Even orbitwise divisibility by four fails for the normalized singular weight. Choose any actual vector whose finite label is \((0,a,0)\) in \(H\perp E_1\perp E_2\), with \(a\in S\); such lifts exist. The \(E_1\)-projections on its fourvolution orbit alternate between \(a\) and zero, so the four weights \(f_S\) are \(1,128,1,128\). This orbit contributes \(258\), which is \(2\pmod{128}\). Other orbits and the change to \(z\) may still cancel its contribution, so this is an obstruction to an orbitwise argument, not a counterexample to (17).

The derived scalar cusp conditions alone also leave the bit free. For every allowed \(m\), consider the formal modular form

\[
\beta_S^*
=2^{12m+13}B^{6m}
+B^{4m-2}K_0^{m+1}.
\tag{20}
\]

It has weight \(12m\), integral coefficients, positive even exponents, and zero constant. Its normalized cusp polynomial is exactly

\[
G_S^*=128+64z^{m+1}.
\tag{21}
\]

Hence it satisfies the cusp constant and antipodal congruence in (13), but its original coefficient \(b^*_{S,4m-2}=1\) is odd. Here “positive even exponents” does not assert nonnegative coefficients. This is solely a witness that the established scalar conditions do not imply (17). No realization as a theta series or actual coupled lattice is asserted, so it supplies no VOA counterexample.

The [neighbor investigation](2026-10-06-d16-neighbor-bridge-obstruction.md) supplies an exact finite distinction. The \(D_{16}^{+}\)–\(E_8^2\) common-neighbor identity equates pair sums on \(w^\perp/\langle w\rangle\). Every marking \(w\) that gives an \(E_8^2\) neighbor obeys \(b(v,w)=0\). Therefore the nonzero function \(\mathbf1_S\) is in the kernel of every corresponding pair-average map over \(\mathbb F_2\). This does not show that the contraction cannot be recovered from pair averages applied to the \(J\)-theta vector: a three-marking matching of \(S\) places the same indicator in their row span. Nor does it exclude higher \(2\)-adic use of the integer identities. The marking \(v=[2e_1]\) itself gives the opposite-spinor \(D_{16}^{-}\), not \(E_8^2\). Actual compatible two- and four-neighbors of \(J\) exist, but no critical constant-term transfer for the new graphs has been proved.

More precisely, the matching gives the full-theta identity \(\beta_S=\sum_e(\mathscr N_e-\mathscr C_e)\). Each \(\mathscr N_e\) is a sum of two plane rows on an actual fourvolution-stable four-neighbor of \(J\), divided by four. Each \(\mathscr C_e\) is the corresponding sum of four explicit cross-label \(J\)-cosets, divided by four. Both are integral even-index forms. The correction is not covered by the discarded double-label terms in (7): it now carries the single-\(S\) theta factor, without the additional nonzero-factor theta weight that supplied the earlier divisibility. Their critical parities remain to be compared; the construction itself does not cancel them.

The remaining mathematical question is the actual-lattice coefficient statement (17), for all allowed odd \(m\). A proof must use additional relations among the signed theta coefficients or retain more information in a neighbor transfer. None of the results here excludes such a proof. No canonical result or frozen proof has been modified.

## Review

The full coset, finite Fourier, contraction, and expanded neighbor records passed their complete saved-file reviews. This synthesis passed its separate [author read](geometry-d16-pair-cusp-author-review-2026-10-06.md) and [final independent whole-file read](nodal-d16-cusp-synthesis-final-review-2026-10-06.md), including all twenty-one numbered formulas and the actual-neighbor correction. The [research lead's review](root-d16-cusp-gate-review-2026-10-06.md) passed the established mathematics and requested the complete matching derivation; that derivation is now retained in the neighbor note and its [independent review](2026-10-06-d16-neighbor-bridge-review.md). Only this review-status paragraph changed after the final independent gate. Final saved-file review: **PASS**; the actual singular parity remains open.
