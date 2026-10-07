# Ternary signed-theta filtration gate

The full [entry](../ENTRY.md) governs this bounded test of the new [paired D16 mechanism](../work/order-eight-even-d16-pair.md). Lacia applies the Markdown style skill. The D16 proof uses simultaneous signed coefficients, exact division, and a degree bound before taking a finite moment. Here the corresponding ternary transform has an exact filtration, but the available bound reaches its sharp failure threshold at the balanced residue's normalization. The linear moment itself becomes automatic by antipodal symmetry. No additional actual lattice constraint is obtained.

This note uses the frozen [integral norm comparison](2026-10-07-dyadic-order-nine-integral-neighbor-comparison.md), without reopening the Hecke or Witt arguments or sampling lattices.

## Actual transform

Let \(A=A_F\), \(d=\dim_{\mathbb F_3}A=3r\), and let \(b\) be its nondegenerate bilinear form with values in \(\mathbb F_3\). Write \(f\) for the fixed theta vector and \(c^{\mathrm d}=c-c_{\mathrm a}\) for the actual moving difference. The established integral norm lift is

\[
c^{\mathrm d}=3N_\tau z,\qquad N_\tau=1+\tau+\tau^2,
\qquad
H=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9}=\langle f,z\rangle.
\tag{1}
\]

The lift \(z\) may be chosen antipodally symmetric. On fixed labels divide by nine. Each nonzero three-element label orbit is disjoint from its negative, so choose opposite representatives on the paired orbits in the norm-lift construction. At zero there is no restriction to arrange. Thus \(f_x=f_{-x}\) and \(z_x=z_{-x}\) coefficientwise.

Put \(\zeta=e^{2\pi i/3}\) and define the simultaneous transform

\[
\widehat v(a)=\sum_{x\in A}\zeta^{b(a,x)}v_x,
\qquad
\ell(G)=\operatorname{CT}_q(G/\Delta^n),
\qquad
T(a)=\ell\bigl(\widehat f(a)\widehat z(a)\bigr).
\tag{2}
\]

The series have exponents in \(\tfrac13\mathbb Z_{\ge0}\); constant extraction after division by \(\Delta^n\) is a finite integer linear combination. Antipodal pairing replaces \(\zeta^u+\zeta^{-u}\) by either two or minus one, so every \(T(a)\) is an integer and \(T(-a)=T(a)\). In fact

\[
T(a)=\sum_{y\in A}w_y\zeta^{b(a,y)},\qquad
w_y=\ell\!\left(\sum_{x\in A}f_xz_{y-x}\right)\in\mathbb Z,
\qquad w_y=w_{-y}.
\tag{3}
\]

Character orthogonality and (1) give the exact actual identity

\[
\boxed{\ell(H)=w_0=3^{-d}\sum_{a\in A}T(a).}
\tag{4}
\]

The target coefficient \(h_n=(P_L(0)-P_{L_{\mathrm a}}(0))/9\) satisfies \(h_n\equiv\ell(H)\pmod3\). Indeed, modulo three, \(j=q^{-1}G(q^3)\), and Frobenius shows recursively that every positive power of \(j\) has zero constant term.

No factor from the original norm operator is missing in (4). On the dual label space, write \(N_\tau^\vee\) for its induced permutation norm. Since \(\widehat f\) is invariant, the analogous coefficient function before the norm division is \(3N_\tau^\vee T\); its sum is \(9\sum T\). Those are exactly the nine already divided out in (1).

The chosen norm lift \(z\) is not asserted to be a vector-valued modular form. Its choice can change \(T\), while the average (4) is fixed. The intrinsic coefficient function formed directly from the actual \(f,c^{\mathrm d}\) is \(3N_\tau^\vee T\). A pointwise cusp-divisibility claim for \(T\) therefore needs an additional argument; it does not follow from modularity of the actual theta vectors.

## Exact ternary filtration

Choose coordinates \(a_i\in\{0,1,2\}\), and use the integral Newton basis \(\prod_i\binom{a_i}{\alpha_i}\), with \(\alpha_i\in\{0,1,2\}\). For any function (3), its unique expansion has coefficients

\[
T(a)=\sum_\alpha K_\alpha\prod_i\binom{a_i}{\alpha_i},\qquad
K_\alpha=\sum_y w_y\prod_i\bigl(\zeta^{b(e_i,y)}-1\bigr)^{\alpha_i}.
\tag{5}
\]

Let \(\pi=1-\zeta\), so \(\pi^2=-3\zeta\). The displayed finite differences give \(v_\pi(K_\alpha)\ge|\alpha|\). Every \(K_\alpha\) is an integer, by finite differences of the integer values \(T(a)\); its finite valuation is therefore even. Hence

\[
\boxed{v_3(K_\alpha)\ge\left\lceil\frac{|\alpha|}{2}\right\rceil.}
\tag{6}
\]

There is no extra factor three from antipodal pairing. In one coordinate a single paired character has values \((2,-1,-1)\) and Newton coefficients \((2,-3,3)\). Uniform integral unit division, an integral change of Fourier coordinate, and coefficient extraction preserve (6), since each takes integer linear combinations of the coefficient functions. These operations do not, by themselves, give a stronger uniform bound; a special cancellation would require further input.

Suppose an additional identity proves \(3^s\mid T(a)\) at every label, for an integer \(s\ge0\). Finite differences then justify dividing the entire Newton polynomial by \(3^s\). Equation (6) makes the reduced function \(g=T/3^s\pmod3\) have degree at most \(2s\). A polynomial of total degree below \(2d\) sums to zero over \(\mathbb F_3^d\): a nonzero summed monomial must have a positive even exponent in every variable. Consequently the scalar cancellation threshold is

\[
\boxed{s<d\quad\Longrightarrow\quad\sum_{a\in A}g(a)=0.}
\tag{7}
\]

More generally a polynomial weight of degree \(e\) gives the sufficient threshold \(2s+e<2d\). Every linear moment vanishes independently of any threshold, because \(g(-a)=g(a)\) and the characteristic is odd. Therefore the direct ternary version of the D16 vector moment supplies no new equation for the scalar in (4).

The strict scalar threshold is sharp. Take \(w_y=1\) for every label. Then \(T=3^d\mathbf1_{a=0}\); after division by \(3^d\), its reduction is
\(\prod_{i=1}^d(1-a_i^2)\), of degree \(2d\), and its sum is one. This is a finite-character example, not an assertion of balanced theta realization. At the averaging denominator \(3^d\) in (4), even pointwise divisibility by that denominator would therefore be insufficient. Such pointwise divisibility is not supplied by (1) in the first place.

## Norm-image witness and boundary

The stronger simultaneous-character requirement does not eliminate the frozen finite norm-image witness. In the regular-triple model, take the singular label \(u\) having a single one in each of three distinct triples, and let \(S\) be the union of its three-element orbit and its negative. All six labels lie outside \(R^\perp\). Set

\[
f^{\mathrm{test}}=\mathbf1_S,\qquad
z^{\mathrm{test}}=\mathbf1_{\{u,-u\}},\qquad
c^{\mathrm{test}}=3N_\tau z^{\mathrm{test}}=3\mathbf1_S.
\tag{8}
\]

The \(f,c\) data retain label invariance; all three vectors have antipodal symmetry and singular support. They satisfy the full norm-image condition, including the stronger divisibility at fixed labels. Their simultaneous transforms satisfy (5)–(6) exactly, not merely a selected moment. Nevertheless \(\langle f^{\mathrm{test}},z^{\mathrm{test}}\rangle=2\). They may be placed at positive integer exponents whose sum is \(n\), giving precisely the same nonzero normalized constant. The usual zero-label constant term may be added to \(f\) without changing this pairing. This remains formal coefficient data; no modular transformation law or lattice realization is claimed for it.

The new D16 proof crosses its finite-degree threshold using an additional exact cusp identity and a quadratic correction. The ternary finite transform alone does not provide an analogous identity placing the actual critical residue below (7), and its linear moment is already forced by sign symmetry. Thus this bounded probe produces no new relation on the actual balanced residue. A genuinely new cusp or geometric relation remains possible, but (1) and all simultaneous finite-character constraints established here do not supply it. The actual modulo-27 condition remains open, and this probe stops without another scalar, Hecke, Witt, or sample-lattice branch.

## Review

The author read the complete paired D16 assembly and derived the actual transform, denominator, norm cancellation, finite-difference estimate, and strict threshold above. One existing algebra reader independently checked the exact ternary Newton formula, ramified valuation, sharp scalar threshold, and automatic odd moment, then read the entire eight-equation note and returned **PASS**, including the actual denominator and witness scope. This used no extra file or descendant. The author read back the saved note and added only the explicit scope clarification that the norm lift has no asserted modular law. No frozen proof, canonical file, index, or commit was changed.
