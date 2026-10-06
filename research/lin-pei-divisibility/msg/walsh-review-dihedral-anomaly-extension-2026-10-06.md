# Dihedral anomaly and extension review

**Verdict: PASS for every \(n\geq1\), with either value of \(\ell(s)\).** For the specified Spin lift changed by \(\ell(r)=n\bmod2\), the actual quotient \(A=D_8/\langle r^2\rangle\cong C_2^2\) has zero full anomaly on \(V_{D_{24n}^{+}}\). Both reflection sectors have exact lowest conformal weight \(3n/2\), independently of the quantum sign. All nonvacuum simple modules of the fixed-point VOA have positive conformal weight. After choosing a coherent anomaly trivialization, the positive simple-current extension theorem therefore constructs an actual strongly rational holomorphic extension.

This is the bounded gate requested in [the dihedral assignment](root-dihedral-fermion-next-2026-10-06.md). It reuses the [frozen quartic rotation result](../work/quartic-fermion-sigma-comparison.md) and checks the applicability of the [frozen quaternion extension route](modular-quaternion-actual-extension-source-gate-2026-10-06.md).

## Actual reflection action

Put \(N=24n\), \(R=12n\), and

\[
L=D_N\cup(h+D_N),\qquad
D_N=\{z\in\mathbb Z^N:\textstyle\sum_i z_i\in2\mathbb Z\},
\qquad h=(1/2)^N.
\]

The complex representation consists of \(R\) copies of the complexified real defining plane. Its determinant is the \(R\)-th power of the reflection character, hence is trivial. Its underlying real representation is the required \(24n\) copies of the real plane. Thus it gives the stated homomorphism into \(SU(N)\) and its Spin lift.

In a reflection eigenbasis, each complex block has eigenvalues \(1,-1\). The Cartan angle vector is

\[
b=(0,1/2)^R.
\]

There is no hidden quantum sign in the canonical \(SU\) lift: the coordinate path has determinant winding \(R/2=6n\), so its Spin correction is \((-1)^{6n}=1\). The analogous correction at parity, whose coordinate angle vector is \((1/2)^N\), is \((-1)^{N/2}=(-1)^{12n}=1\); parity therefore has the stipulated positive-volume normalization. Multiplying by a Spin character preserves this normalization because \(\ell(r^2)=0\).

On \(V_L\), the other Spin sign is the quantum involution

\[
\tau=\exp(2\pi i e_j(0)).
\]

It is \(+1\) on \(V_{D_N}\) and \(-1\) on \(V_{h+D_N}\); it is independent of \(j\), since \(e_i-e_j\in L\). Consequently either actual reflection action is represented in its diagonal chart by

\[
g_\delta=\exp(2\pi i(b+\delta e_j)(0)),\qquad \delta\in\{0,1\}.
\tag{1}
\]

Both reflection classes \(\bar s,\overline{rs}\) have this form. Their signs can differ after changing the global Spin character, and the calculation below covers both. Since \(2b=(0,1)^R\in D_N\), (1) has square one. It is nonidentity: \(b+\delta e_j\notin L=L^*\), having a mixture of integral and half-integral coordinates. The quotient relations follow from the actual \(D_8\) lift and the trivial action of parity on \(V_L\).

## Exact reflection minimum

Li's shift construction gives the unique twisted module with momenta

\[
L+b+\delta e_j,
\]

and conformal energy \(N_{\mathrm{osc}}+\|p\|^2/2\), where \(N_{\mathrm{osc}}\) is a nonnegative integer. This follows from [Lam–Shimakura, Proposition 3.1 and equation (3.2)](https://arxiv.org/html/1501.05094#S3.SS1). The inverse-twist convention gives the same momentum coset because \(2(b+\delta e_j)\in L\).

Let \(E\) be the set of even coordinate positions and \(O\) the set of odd positions, both of size \(R\). In the integral lattice coset, the \(E\)-coordinates are half-integral and the \(O\)-coordinates integral, so \(\|p\|^2\geq R/4=3n\). This bound is attained: take

\[
z=-\delta e_j-\sum_{i\in S}e_i,\qquad S\subseteq E,\qquad |S|\equiv\delta\pmod2.
\]

Then \(z\in D_N\), every \(O\)-coordinate of \(p=b+\delta e_j+z\) is zero, and every \(E\)-coordinate is \(1/2\) or \(-1/2\).

In the half-integer lattice coset, the \(O\)-coordinates are half-integral and the \(E\)-coordinates integral. The same bound is attained by taking

\[
z=-\sum_{i\in E}e_i-\delta e_j-\sum_{i\in T}e_i,
\qquad T\subseteq O,\qquad |T|\equiv\delta\pmod2.
\]

Its sum is \(-R-\delta-|T|\), which is even because \(R\) is even. Now \(p=b+\delta e_j+h+z\) is zero on \(E\) and has entries \(\pm1/2\) on \(O\). Subsets of either parity exist since \(R\geq12\).

Thus both lattice cosets, for either quantum sign, have minimum squared norm \(3n\), and

\[
\boxed{\rho(\bar s)=\rho(\overline{rs})=\frac{3n}{2}>0.}
\tag{2}
\]

Their cyclic order-two type is \(4\rho=6n\equiv0\pmod2\). The integral shift changes the allowed parity of the minimizing signs; it does not raise the minimum.

## Full quotient anomaly

For the rotation, the frozen quartic result with \(m=3n\) and \(\delta_r=n\bmod2\) gives

\[
\rho(\bar r)=\frac{3n+\delta_r}{4}>0,\qquad
4\rho(\bar r)\equiv3n+\delta_r\equiv0\pmod2.
\tag{3}
\]

Hence all three nonidentity cyclic restrictions of the quotient anomaly vanish.

For completeness, this detects the full anomaly on this particular quotient. Integral Künneth and the universal coefficient theorem give

\[
H^3(C_2^2,U(1))\cong H^4(BC_2^2,\mathbb Z)\cong(\mathbb Z/2)^3.
\]

Writing \(u_i\in H^2(BC_2^2,\mathbb Z)\) for the two degree-two generators, a basis is \(u_1^2,u_1u_2,u_2^2\). On the line generated by \((v_1,v_2)\), their restriction coefficients are \(v_1,v_1v_2,v_2\). Restrictions to \((1,0),(0,1),(1,1)\) are therefore injective. This is also the rank-two instance of the checked [elementary-two detection argument](walsh-review-elementary-two-anomaly-detection-2026-10-06.md). Thus

\[
[\omega]=0\in H^3(A,U(1)).
\tag{4}
\]

No inference from inflation to \(D_8\) is used.

## Fixed point and positivity

Set \(U=V_L^A\). The seed is a positive-definite even unimodular lattice VOA, and \(A\) is finite solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) therefore gives regularity, simplicity, nonnegative grading, and self-contragredience of \(U\). Its weight-zero space is the inherited vacuum line, so it is strongly rational and of CFT type.

Choose one coherent trivialization of (4). [Gannon–Riesen, Theorem 3.1 and its restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify the braided module category with \(\mathcal Z(\operatorname{Vec}_A)\). Its sixteen simple modules \(M_{(g,\chi)}\), indexed by \(A\times\widehat A\), are all simple currents, and each occurs in the restriction of the unique \(g\)-twisted seed module.

For \(g\neq1\), (2)–(3) give strictly positive lower bounds for every such summand. For \(g=1\), each \(\chi\neq1\) summand lies in \(V_L\) and excludes its unique vacuum, so its lowest weight is at least one. Therefore every irreducible \(U\)-module other than \(U\) has strictly positive conformal weight. This proves the positivity hypothesis for all \(n\geq1\).

## Actual holomorphic extension

Positivity makes the self-braiding scalar of a simple current equal to its VOA conformal twist, by the proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4). In the untwisted double the scalar for \((g,\chi)\) is \(\chi(g)\). Thus the subgroup

\[
H=\{(g,1):g\in A\}
\]

is isotropic for the actual conformal-weight quadratic form. Its monodromy pairing with \((h,\chi)\) is \(\chi(g)\), so \(H^\perp=H\). This obtains the conformal grading from positivity and braiding, without assuming that a braided equivalence has already preserved an independently chosen ribbon structure.

All hypotheses of [their Theorem 4.2](https://arxiv.org/html/1507.08142#S4) are now satisfied: \(U\) is simple, rational, \(C_2\)-cofinite, self-contragredient, and of CFT type; its fusion is group-like; its nonvacuum irreducible modules have positive weights; and \(H\) is isotropic with \(H^\perp=H\). Consequently

\[
W=\bigoplus_{g\in A}M_{(g,1)}
\]

has an actual strongly rational holomorphic VOA structure extending \(U\), with the same conformal vector and central charge \(24n\). The labels refer to the chosen coherent anomaly trivialization. This establishes existence and integral grading, without choosing unrelated sector normalizations.

## Verification boundary

A focused parity dynamic program independently returned minimum squared norm \(3n\) in both reflection cosets for both quantum signs at \(n=1,2,3,4\); the all-\(n\) proof is the explicit construction above. The cited fixed-point, twisted-module, and extension statements were reopened and checked against their primary sources. No descendant was used. This gate makes no spectral or String matching claim and does not calculate the independent-pair trace or extension character.
