# Actual row detected by the nodal three-point period

Research date: 2026-10-25. The [entry](../ENTRY.md) and current [next step](status.md#next-step) were read in full for batch 35 from `0cfd4ca`. The full-current nodal three-point detector has a nonzero value on an actual positive-weight coevaluation row. Consequently that row has no ordinary-current primitive for the first residual equation. On the full normalized-unimodular channel, the selected quadratic lift and the retained lift of \(s_T\) cannot both have such primitives: their exact source combination is the detected coevaluation row.

The detector uses the actual raw top OPE coefficient. Its relation to the invariant pairing involves a finite Möbius operator, computed below; replacing it by \(c_2(X)\) would be incorrect. The integral denominator of the detected one-form is also exact. These statements concern the prescribed ordinary-current row family, and do not exclude a different target retaining actual fused collision faces.

## The actual nodal detector and row

Retain the odd-\(n\) conformal-line branch, \(n\ge3\), with

\[
P=A_n,\qquad \nu=n/12,\qquad
S=\nu B|_P,
\qquad S(w_i,p_j)=\mu\delta_{ij}.
\tag{1}
\]

Here \(p_i\) is a basis of the original critical lattice, \(u^i\in U_n\) is its actual \(B\)-dual basis, and \(w_i\in P\) satisfies
\(\mu u^i=\nu w_i\).
The nonzero conductor \(\mu\) is retained. No inverse of \(\mu\) is used.

For a literal row \(c=\sum_j a_j\otimes b_j\in P\otimes P\subseteq P\otimes C_n\), use the actual row cycle and its Cauchy residual from the preceding construction. In the nodal action-cone coefficient module,

\[
s(c)=\sum_j O_{b_j}\otimes m_1(a_j),
\qquad
\beta p_C(c)=r(c)-s(c).
\tag{2}
\]

The entire fused bracket and the actual auxiliary action are part of \(r(c)\). All three assignments in (2) are linear on the actual row tensor.

The companion [three-point period](nodal-three-point-residual-period.md) constructs an actual map

\[
\Phi:\mathsf V=\mathfrak k\otimes\mathsf M_0
\longrightarrow
\mathscr D_{\rm nod}
=\Omega^1_{\rm nod}/d_z\mathscr F_{=}
\tag{3}
\]

at \(Q=0\). The scalar functions in \(\mathscr F_{=}\) are regular at both node branches, have the allowed smooth marked poles, and have equal values at the two node branches. Its construction uses the actual cotangent three-point vacuum correlator. The full ordinary Ward identity kills the diagonal \(\mathfrak h=\ker\chi\)-action. The ordinary Spencer relation maps to an exact derivative with the required equal-node primitive. In particular

\[
\boxed{\Phi(\mathfrak h\mathsf V)=0.}
\tag{4}
\]

The target in (3) retains the node condition on primitives. It is not the quotient by every rational exact form. The free dual label is used in forming the correlator, and its main \(C\)-image is not silently set to zero there.

For the row (2), define the actual raw scalar

\[
\boxed{
F_{\rm top}(c)\mathbf1
=\sum_j (b_j)_{2n-1}a_j.
}
\tag{5}
\]

Weight-zero skew symmetry gives the same scalar after exchanging \(a_j,b_j\). The old current kernel is
\(O_b=-z^n(z-1)^{-2}\epsilon b\,dz\) at the node. Translation covariance of the two-point vacuum matrix element then gives

\[
\boxed{
\Phi(r(c))=\Phi(s(c))
=\left[-F_{\rm top}(c)
\frac{z^n}{(z-1)^{2n+2}}\,dz\right].
}
\tag{6}
\]

This is the value of a detector proved to respect the whole current action and all ordinary unary relations. It is not obtained by deleting nonvacuum fused faces in the chain itself.

## The integral denominator is exact

Set

\[
\alpha_n(a)=-a\frac{z^n}{(z-1)^{2n+2}}\,dz,
\qquad
\mathsf B_n=(2n+1)\binom{2n}{n}
=\frac{(2n+1)!}{n!^2}.
\tag{7}
\]

Writing \(s=z-1\), a rational primitive is

\[
\boxed{
G_a(z)=a\sum_{j=0}^n
\frac{\binom nj}{2n+1-j}
(z-1)^{j-2n-1},
\qquad d_zG_a=\alpha_n(a).
}
\tag{8}
\]

It is regular at the node branches and vanishes at infinity. Its endpoint difference, with the orientation fixed here, is

\[
\boxed{
G_a(\infty)-G_a(0)
=\frac{(-1)^n a}{\mathsf B_n}.
}
\tag{9}
\]

For example, (9) follows from the finite sum in (8), or from the polynomial beta integral after an algebraic change of variable. It is an identity of rational coefficients; no analytic path across the marked pole is required.

There is an exact integral primitive criterion if the equal-node condition is temporarily forgotten:

\[
\boxed{
\alpha_n(a)=d_zG\text{ for an integral allowed rational }G
\quad\Longleftrightarrow\quad
a\in\mathsf B_nR.
}
\tag{10}
\]

For sufficiency, every coefficient of \(G_{\mathsf B_n}\) is an integer, because

\[
\boxed{
\mathsf B_n\frac{\binom nj}{2n+1-j}
=\binom{2n+1}{j}\binom{2n-j}{n}.
}
\tag{11}
\]

For necessity, any rational primitive differs from (8) by a constant. An integral primitive regular at both node branches has integral endpoint difference. Equation (9) forces \(a/\mathsf B_n\in R\). Allowing the other smooth marked pole does not change this: the derivative has no pole there, so a rational primitive cannot have a nonconstant principal part there.

Equivalently, the ordinary integral de Rham class after forgetting the node condition has the exact annihilator

\[
\boxed{
\operatorname{Ann}_R[\alpha_n(a)]
=\{u\in R:ua\in\mathsf B_nR\}.
}
\tag{12}
\]

At two,

\[
\boxed{v_2(\mathsf B_n)=s_2(n),}
\tag{13}
\]

where \(s_2(n)\) is the number of ones in the binary expansion of \(n\). This follows from
\(v_2(n!)=n-s_2(n)\), applied to (7). Thus over an unramified dyadic DVR the residual exponent in (12) is
\(\max(0,s_2(n)-v_2(a))\). Over a ramified DVR, the ideal \((\mathsf B_n)=(2^{s_2(n)})\) is the invariant statement.

The node-preserving target is stronger. Let \(J(z)=(z-1)^{-1}\), so \(J(\infty)-J(0)=1\). Formula (11) and the endpoint equality show the actual integral relation

\[
\boxed{
\mathsf B_n[\alpha_n(1)]
=(-1)^n[d_zJ]
\quad\text{in }\mathscr D_{\rm nod}.
}
\tag{14}
\]

Indeed \(G_{\mathsf B_n}-(-1)^nJ\) is an integral allowed primitive with equal node values. The class \([d_zJ]\) is a free nodal class, detected by its primitive endpoint difference. Hence, for every nonzero \(a\),

\[
\boxed{[\alpha_n(a)]\ne0
\quad\text{already after extension to the fraction field in }
\mathscr D_{\rm nod}.}
\tag{15}
\]

Integral Laurent torsion can disappear in (12) while the nodal period remains nonzero. Relation (14) is a consequence of explicit actual rational functions and the retained node condition, not an assigned abstract extension.

## The raw OPE pairing retains a Möbius operator

Let \(T=L_{-1}\) denote translation in this section. Define the actual finite operator on \(P\)

\[
\boxed{
G_n=(-1)^n\sum_{r\ge0}T^{(r)}L_1^{(r)},
\qquad
T^{(r)}=T^r/r!,\quad L_1^{(r)}=L_1^r/r!.
}
\tag{16}
\]

The sum is finite on weight \(n\). Both divided coordinate operators are supplied integral operations. Consequently (16) is an actual integral endomorphism, not a rational identification of the two pairings.

Invariant-pairing covariance gives, for \(u,v\in P\),

\[
\boxed{
u_{2n-1}v=B(u,G_nv)\mathbf1.
}
\tag{17}
\]

To check the formula, apply invariance to \(B(Y(u,z)v,\mathbf1)\). The opposite field is

\[
Y^o(u,z)=Y(e^{zL_1}(-z^{-2})^{L_0}u,z^{-1}).
\]

Creation on the vacuum expands it as
\((-1)^nz^{-2n}\sum_{r,s}z^{r-s}T^{(s)}L_1^{(r)}u\).
Pairing with a weight-\(n\) state forces \(r=s\). Adjointness of the supplied divided operators yields (17). Every term of the full opposite-coordinate correction is therefore retained in \(G_n\).

For the ordered quadratic row, write

\[
Q(X)=\sum_i v_i(X)\otimes u^i\in\operatorname{End}_R(P),
\qquad \operatorname{Tr}Q(X)=c_2(X),
\]
\[
c_X^\mu=\frac13\sum_i v_i(X)\otimes w_i=4\mu t_X.
\tag{18}
\]

Using \(\mu u^i=\nu w_i\) and (17), the actual scalar detected in (6) is

\[
\boxed{
F_{\rm top}(c_X^\mu)
=\frac{\mu}{3\nu}\operatorname{Tr}(G_nQ(X))
=\frac{4\mu}{n}\operatorname{Tr}(G_nQ(X)).
}
\tag{19}
\]

This is generally different from \((4\mu/n)c_2(X)\). Formula (19) gives an explicit actual test for any specified ordered quadratic row. It neither asserts that the selected \(X=\mathcal K_n^\circ\) has nonzero value nor identifies this nodal detector with its selected energy evaluator.

## The Möbius trace is nonzero

Over the fraction field, the positive-energy Möbius representation has the finite weight decomposition

\[
\boxed{
V_n=\bigoplus_{h=2}^n T^{(n-h)}\mathcal Q_h,
\qquad \mathcal Q_h=\ker(L_1:V_h\to V_{h-1}).
}
\tag{20}
\]

The conformal-line branch has \(V_1=0\), and the vacuum contributes no positive translated states. For completeness, (20) follows inductively from

\[
L_1T^{(r)}q=(2h+r-1)T^{(r-1)}q,
\qquad q\in\mathcal Q_h.
\tag{21}
\]

All displayed positive integers are nonzero in characteristic zero. They make \(L_1T\) invertible on every positive-weight translated summand, so each successive weight splits into its \(L_1\)-kernel and the image of translation. This is a finite vector-space decomposition for the computation; it is not claimed to be an integral direct-sum decomposition of \(P\).

On the summand with \(r=n-h\),

\[
T^{(j)}L_1^{(j)}T^{(r)}q
=\binom rj\binom{2h+r-1}{j}T^{(r)}q.
\]

The finite Vandermonde identity therefore gives

\[
\boxed{
G_n\big|_{T^{(n-h)}\mathcal Q_h}
=(-1)^n\binom{2n-1}{n-h}I.
}
\tag{22}
\]

In particular

\[
\boxed{
\operatorname{Tr}G_n
=(-1)^n\sum_{h=2}^n
\binom{2n-1}{n-h}\dim\mathcal Q_h\ne0.
}
\tag{23}
\]

Every summand inside the signed sum is a nonnegative integer, and the actual quasiprimary \(\omega\in\mathcal Q_2\) gives a positive term. No positivity or unitarity assumption on the full VOA is used. The operator in (16) is integral even though the decomposition used to calculate its trace is over the fraction field.

## A genuine coevaluation row has no primitive

The original critical coevaluation source is

\[
t_0=\sum_i p_i\otimes u^i.
\]

Consider its literal positive-weight \(C\)-row

\[
\boxed{
c_{\rm coev}=\frac13\sum_i p_i\otimes w_i
=\frac{4\mu}{n}t_0\in P\otimes P\subseteq P\otimes C_n.
}
\tag{24}
\]

Only the odd units three and \(n\) occur in (24). Its raw scalar and nodal period are

\[
\boxed{
F_{\rm top}(c_{\rm coev})
=\frac{4\mu}{n}\operatorname{Tr}G_n\ne0,
\qquad
\Pi(c_{\rm coev})
=\frac{(-1)^n4\mu}{n\mathsf B_n}\operatorname{Tr}G_n\ne0.
}
\tag{25}
\]

Here \(\Pi\) is the primitive endpoint difference on the zero-residue form (6). Equations (4), (15), and (25) prove

\[
\boxed{
[r(c_{\rm coev})]\ne0
\text{ in }\mathsf V/\mathfrak h\mathsf V,
\qquad
\nexists p:\ \beta p=-r(c_{\rm coev}).
}
\tag{26}
\]

The nonvanishing persists over the fraction field. Thus no finite integral ordinary primitive exists either. By the [nodal factor theorem](nodal-cauchy-residual-factor.md), the corresponding first equation \(\beta y=-r(c_{\rm coev})[e]\) also has no ordinary-current solution. The second action equation need not be reached for this actual row.

This is not the already filled free-\(C\) coefficient return. That return is the image of \(r\) under the free action map and has its actual ordinary-current correction. The detector (3) instead retains the integrated field variable and its equal-node primitive condition. It detects a different class even though the quotient dual action of \(r\) is zero.

## Consequence for the exact selected source family

On the full normalized-unimodular channel set \(\mu=1\), and retain the original source identities

\[
s_T=t_0-2n t_T,\qquad c_T=4t_T,
\qquad c_s=4s_T.
\tag{27}
\]

The actual row relation is

\[
\boxed{n c_{\rm coev}=4t_0=2n c_T+c_s.}
\tag{28}
\]

All row, residual and detector maps used here are linear on these actual tensors. Consequently

\[
\boxed{
2n\,\Pi(c_T)+\Pi(c_s)
=\Pi(4t_0)
=\frac{(-1)^n4}{\mathsf B_n}\operatorname{Tr}G_n\ne0.
}
\tag{29}
\]

It follows that \(r(c_T)\) and \(r(c_s)\) cannot both admit the first ordinary primitive. In particular there is no linear ordinary-current filling of this entire prescribed selected row family. This conclusion does not decide which of the two individual rows is detected. The zero selected energy period of \(s_T\) is not permission to erase it: its actual row and its nonzero root Tor class remain present in (28).

For a general conductor, the same coevaluation calculation retains \(4\mu t_0\). It does not turn the original source relation into multiplication by four, or assert the unimodular order-four description of \(s_T\) without its hypothesis. The original \(\kappa^2\) tensor-vacuum return is not used or inverted.

The obstruction is to the prescribed ordinary-current family. The [root comparison obstruction](root-collision-bar-obstruction.md) independently shows why the full native target must retain additional fused state multiplication. A target of that kind can have extra collision faces not killed by (3); compatibility with them must be established before transporting this detector. No statement that the native fused residual or Lin–Pei divisibility is obstructed follows from (26) or (29).

The new concrete result is the nonzero actual coevaluation class (26), together with the selected-family consequence (29), the exact raw pairing operator (16)–(19), and the integral denominator (10)–(14). The free source, conductor, remainder, root Tor and original evaluator have all been retained.
