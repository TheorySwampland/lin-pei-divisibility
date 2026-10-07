# Paired D16 residue for an arbitrary fourvolution lattice

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result. Lacia applies the Markdown style skill. The proof supplies the missing singular parity in the [D16 cusp reduction](../msg/geometry-d16-pair-cusp-gate-2026-10-06.md), using simultaneous signed theta series and an integral polynomial on the finite label space. It assumes no orthogonal decomposition of the fourvolution lattice.

## Actual theorem

Let \(L\) be positive definite even unimodular of rank \(24n\), with \(n\) a positive odd integer. Let \(\nu\in O(L)\) have order eight, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in(L^\nu)\otimes\mathbb Q,
\]

have actual order eight and type zero, with \(\widehat\nu\) a standard lift. Put \(K=L^\nu\ne0\), \(N=L\cap\ker(\nu+1)\), \(r=\operatorname{rank}K\), \(F=L^{\nu^2}\), and \(Q=L^{\nu^4}\). Assume that \(K\) and \(N\) both have full bilinear pairing content eight, that \(e=\log_2|Q^*/Q|-4r=0\), that the scalar fourth-twisted defect is \(D_4=1\), and that \(K/\sqrt8\) is even. These are the complete hypotheses of the [ordinary even residue theorem](order-eight-even-fourth-residue.md).

They give \(F=2P_F\), with \(P_F\) even unimodular and induced involution \(\sigma\). Assume the actual global isometry

\[
(P_F,\sigma)\cong(D_{16}^{+}\perp D_{16}^{+},\mathrm{swap}).
\tag{1}
\]

Then

\[
\boxed{12\mid\dim\bigl(V_L^{\operatorname{orb}(g)}\bigr)_n.}
\tag{2}
\]

Here \(r=16\), \(m=n-4\) is odd and at least three, and \(J=A+2A^*\), for \(A=L\cap\ker(\nu^2+1)\), is the actual positive definite even unimodular lattice of rank \(24m\) carrying a fourvolution. The conclusion holds for every such \(J\) and every actual equivariant finite coupling. In particular no rank bound on its components is required.

## Finite theta moment

The new input is the following lemma, proved in full in the [Boolean cusp-moment derivation](../msg/duality-d16-boolean-cusp-moment-2026-10-07.md). Let \(X\) be any positive definite even unimodular lattice of rank \(24m\), with \(m\ge3\), and let \(E\subset X/2X\) be nondegenerate, plus type, and sixteen-dimensional. Write \(q_E(a)=a^2/2\pmod2\), and for nonzero singular \(a\in E\) define

\[
\lambda(a)=
[C^{2m+2}B^{4m-2}]
\left(\frac12\sum_{x\in a+2X}q_\tau^{x^2/2}\right)\pmod2.
\]

The bracket is extraction in the integral homogeneous \(C,B\) basis of the [coset polynomial lemma](order-eight-even-component-degree.md#integral-coset-polynomial), with \(B=\vartheta_2(2\tau)^4/16\) and \(C=\vartheta_3(2\tau)^4-8B\). Then

\[
\boxed{\sum_{\substack{a\in E\setminus\{0\}\\q_E(a)=0}}
\lambda(a)a=0\quad\text{in }E.}
\tag{3}
\]

The lemma does not require a fourvolution. Every label denotes its full class in \(X/2X\), not a sum over a fixed projection.

## Signed coefficient and integral degree

Here is the proof, retaining the divisions needed for (3). Put

\[
\begin{gathered}
K_0=C^2-64B^2,\quad C'=C(\tau/4),\quad B'=B(\tau/4),\\
W=C'-8B',\quad V=C'+24B',\quad
z=B'(C'+8B')/W^2.
\end{gathered}
\tag{4}
\]

For every \(a\in E\), including zero, let

\[
\mathcal R_a=\sum_{y\in X}(-1)^{(a,y)}q'^{\,y^2/2},\qquad
\frac{\mathcal R_a}{W^{6m}}=\sum_{t\ge0}K_t(a)z^t,
\qquad q'=e^{2\pi i\tau/4}.
\tag{5}
\]

The series \(W\) is an integral unit congruent to one modulo eight, and \(z\) has an integral compositional inverse. Thus all \(K_t(a)\) are integers. Choose hyperbolic coordinates \(x_1,\ldots,x_{16}\in\{0,1\}\) on \(E\), and express each integer-valued function by its unique multilinear integer polynomial. Each antipodal pair in (5) contributes twice a character \(\prod_i(1-2x_i)\), with the product over its supported coordinates. At positive index, the zero-vector contribution is even as well. Integer unit division and coordinate substitution preserve the resulting bound

\[
v_2([x_A]K_t)\ge |A|+1\qquad(t>0),
\tag{6}
\]

including the empty subset. The coefficient functions simultaneously retain the actual finite characters of all vectors of \(X\).

Poisson summation and the exact cusp transformations of the frozen lemma give, for singular \(a\),

\[
\beta_a=\sum_{j=0}^{3m}c_j(a)B^{2j}K_0^{3m-j},\qquad
K_t(a)=2^{12(t-m)+1}c_{3m-t}(a).
\tag{7}
\]

For nonzero \(a\), all \(c_j\) are integral and \(c_0=0\). At zero define \(\beta_0=\theta_0/2\); its only possibly half-integral coefficient in this basis is \(c_0(0)=1/2\). Indeed \(\theta_0\equiv C^{6m}\pmod2\), and \(C^{6m}=(K_0+64B^2)^{3m}\) makes all positive-index coefficients integral after division by two. The exceptional half coefficient occurs only at cusp index \(3m\), beyond \(m+1\). In particular \(K_m=2c_{2m}\) and \(K_{m+1}=2^{13}c_{2m-1}\) for every singular label, including zero. For nonzero singular labels, \(c_{2m-1}\equiv\lambda(a)\pmod2\).

For anisotropic \(a\), the odd basis instead gives

\[
\begin{gathered}
\frac{\mathcal R_a}{VW^{6m-1}}=\sum_t d_t(a)z^t,
\qquad d_t(a)=2^{12(t-m)+4}c^{\mathrm o}_{3m-1-t}(a),\\
\sum_tK_t(a)z^t=(1+64z)^{1/2}\sum_td_t(a)z^t.
\end{gathered}
\tag{8}
\]

All \(d_t\) are integral by integral unit division and coordinate inversion, even where the displayed scaling has a negative exponent. The square root lies in \(1+32z\mathbb Z[[z]]\), and \(d_m\) is divisible by sixteen. Hence \(16\mid K_m(a)\) on the anisotropic set.

Antipodal pairing makes \(\mathcal R_a\pmod4\), and therefore \(K_m(a)\pmod4\), independent of \(a\). Thus \(K_m\) is everywhere divisible by four. Equation (6) then makes \(K_m/4\pmod2\) affine, and it vanishes on every anisotropic label. That set affinely spans \(E\): \(e_1+f_1\) and its translates by \(e_i,f_i\), \(i\ge2\), are anisotropic, and using \(e_2+f_2\) gives the remaining two directions. The affine function is zero. Finite differences now give

\[
8\mid K_m(a)\quad\text{for every }a,\qquad
v_2([x_A]K_m)\ge\max(3,|A|+1).
\tag{9}
\]

## Corrected function

Use the actual zero-or-one integer function representing \(q_E\):

\[
Q_E(x)=\frac{1-\prod_{i=1}^{8}(1-2x_{2i-1}x_{2i})}{2},
\qquad
v_2([x_A]Q_E)\ge\lceil |A|/2\rceil-1\quad(A\ne\varnothing).
\tag{10}
\]

Its integer polynomial has degree sixteen. The coefficient estimate follows by expanding the product; this step does not replace the integer function by a degree-two polynomial before division.

Define

\[
F=K_{m+1}-Q_E(32K_m-1536K_{m-1}).
\tag{11}
\]

For singular labels, (7) gives \(F=2^{13}c_{2m-1}\). For anisotropic labels use \((1+64z)^{-1/2}=1-32z+1536z^2+\sum_{j\ge3}u_jz^j\), where \(u_j=(-1)^j\binom{2j}{j}16^j\) is divisible by \(2^{14}\) for every \(j\ge3\). Taking coefficient \(m+1\) in (8) proves \(2^{14}\mid F(a)\), since \(d_{m+1}=2^{16}c^{\mathrm o}_{2m-2}\). Thus \(F\) is everywhere divisible by \(2^{13}\), including at zero, and \(f=F/2^{13}\pmod2\) equals \(\lambda\) on nonzero singular labels and zero on anisotropic labels. Finite differences justify division of its entire multilinear polynomial by \(2^{13}\).

For a coefficient of degree at least fifteen in either product in (11), contributing monomial degrees \(a\ge1\) from \(Q_E\) and \(b\ge0\) from \(K_t\) obey \(a+b\ge15\), also when variables overlap. Equations (6), (9), and (10) give

\[
\begin{aligned}
v_2(32[\text{a product term in }Q_EK_m])
&\ge4+\lceil a/2\rceil+\max(3,b+1)\ge14,\\
v_2(1536[\text{a product term in }Q_EK_{m-1}])
&\ge9+\lceil a/2\rceil+b\ge17.
\end{aligned}
\tag{12}
\]

The first minimum is fourteen for \(b=1,2,3\); the other cases only increase it. The second bound uses \(\lceil a/2\rceil+b\ge8\). The direct \(K_{m+1}\) coefficient in that degree is divisible by \(2^{16}\). Therefore every coefficient of \(F\) in degree at least fifteen is divisible by \(2^{14}\), and \(f\) has Boolean degree at most fourteen.

For a linear functional \(\ell\), the polynomial \(\ell f\) has degree at most fifteen. Every such polynomial sums to zero over the sixteen-dimensional cube, since each monomial omits a variable. The anisotropic values of \(f\) are zero, and \(\ell(0)=0\). Consequently

\[
0=\sum_{a\in E}\ell(a)f(a)
=\sum_{\substack{a\in E\setminus\{0\}\\q_E(a)=0}}
\ell(a)\lambda(a),
\tag{13}
\]

which proves the vector identity (3).

## Return to the actual orbifold

In the actual D16 coupling, take \(E=E_1\) and \(\ell(a)=b(v,a)\), where \(v\) is the image of \([2e_1]\). Its singular set \(S\) is exactly \(q_E(a)=0\), \(b(v,a)=1\). Equation (13) proves \(b_{S,4m-2}\equiv0\pmod2\). The frozen root cusp proof already gives \(b_{R,4m-1}\equiv0\pmod2\). The exact critical identity therefore yields

\[
\mathcal D=\operatorname{CT}\!
\left[\eta^{-24m}(\Theta_{Q^*}-\Theta_J)\right]\in8\mathbb Z,
\qquad
\mathcal D/8\equiv b_{R,4m-1}+b_{S,4m-2}\equiv0\pmod2.
\tag{14}
\]

Let \(L_c\) be the [completed companion](order-eight-even-companion.md), retaining \(Q,A,J\), the fixed shift, and all ordinary hypotheses. The [dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md) gives

\[
C_{L_c}+C_J\equiv-\mathcal D\pmod{16},\qquad
24\mid C_{L_c},\quad24\mid C_J.
\tag{15}
\]

Thus their sum is divisible by forty-eight. The ordinary residue theorem gives twelve-divisibility of the actual companion's critical dimension, and the completed-companion comparison identifies it modulo twelve with the original critical dimension. This proves (2), including the allowed fixed shifts.

## Scope and review

The theorem closes the paired \(D_{16}^{+}\) branch with arbitrary \(J\); the simultaneous character relations supply precisely the information absent from the earlier scalar cusp witness. The exact neighbor correction need not vanish by incidence. The new moment identity proves the required critical parity directly. No conclusion is made here for an arbitrary larger paired factor or for a fixed-form involution lacking the isometry (1).

The complete [author and independent-source read](../msg/geometry-d16-boolean-author-review-2026-10-07.md) and [independent whole-proof review](../msg/review-d16-boolean-cusp-moment-2026-10-07.md) pass all twenty-four source formulas, all fifteen assembly formulas, and the complete actual return. The separate [Boolean degree audit](../msg/d16-boolean-degree-independent-audit-2026-10-07.md) also passes. The only requested correction was a missing TeX command backslash in (14), which was fixed and read back; no mathematical correction was needed. The author read all saved reviews in full. The research lead independently read all fifteen assembly formulas and the actual return, passed the proof, and accepted its stated scope. Final saved-file review: **PASS**.
