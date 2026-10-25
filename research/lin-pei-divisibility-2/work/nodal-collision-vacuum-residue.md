# Nodal collision vacuum residue

Research date: 2026-10-25. The [entry](../ENTRY.md) and [next step](status.md#next-step) were read for batch 34 from \(\mathtt{f44c147}\). For an actual old two-field collision with two positive ordinary \(I\)-labels and root coefficient \(\epsilon\bar{\mathbf1}\), the fused scalar current has zero node residue before reduction modulo \(d\). This holds for arbitrary admissible diagonal kernels, not just products of one-variable functions or the previously used Cauchy kernels.

The proof keeps the two-node diagonal, both branch frames, and the accepted full forward sewing. It concerns the specified old two-field residue diagram. It does not identify that diagram with every derived chiral pushforward or prove that a full-Tate class is \(Q\)-torsion-free. The complementary marked-face argument and its consequence for the whole old detector are recorded in [the old collision period](nodal-old-collision-period.md).

## The sector and its scalar face

Retain

\[
I\subseteq C\subseteq U,\qquad
I_0=C_0=dR\mathbf1,\qquad
M=U/C,\qquad
\bar{\mathbf1}\in M_0=R/dR.
\tag{1}
\]

Let the two integrated labels be homogeneous states

\[
a\in I_k,\qquad b\in I_l,\qquad k,l>0.
\tag{2}
\]

The rooted coefficient is \(\epsilon\bar{\mathbf1}\), with the genuine auxiliary vacuum when included in the two-mark diagram. Integrated labels remain ordinary \(I\)-labels throughout.

Write \(z_1,z_2\) for the two moving variables. In the logarithmic state frames, the local two-field section has scalar coefficient \(F(z_1,z_2)\) and ordinary factors

\[
a\,z_1^{k-1}dz_1,\qquad
b\,z_2^{l-1}dz_2.
\tag{3}
\]

The coefficient \(F\) is an actual section on the configuration complement, with its allowed old marked poles and arbitrary finite moving-diagonal pole order. Sums of such homogeneous state components are allowed.

Only the product

\[
a_{k+l-1}b=\sigma_{a,b}\mathbf1
\tag{4}
\]

can contribute a scalar fused state. The product lies in \(I\), so \(\sigma_{a,b}\in dR\). For example, on the allowed conformal labels \(a=b=\lambda\omega\), it is \(\sigma_{a,b}=\lambda^2(12n)\). No division by this scalar or by a state label will be used.

Set \(z_2=z,\ z_1=z(1+u)\). The actual OPE residue gives the scalar fused one-form, up to the fixed orientation sign, as

\[
\boxed{
\sigma_{a,b}\,C_{k,l}(z)\,\frac{dz}{z},
\qquad
C_{k,l}(z)
=[u^{k+l-1}](1+u)^{k-1}F(z(1+u),z).
}
\tag{5}
\]

The notation extracts that coefficient from the Laurent expansion, allowing negative powers of \(u\) from the collision pole. Formula (5) includes the full scalar product (4), not merely a current commutator. It follows directly by multiplying the factor \((z_1-z_2)^{-k-l}\) of that product by (3), then using \(dz_1=z\,du\).

The old scalar detector is the actual node residue normalized by the free scalar basis \(E_d=d\mathbf1\,dz/z\):

\[
\chi(J)=\frac1d\operatorname{Res}_{z=0}
\operatorname{pr}_{\mathbf1}(J).
\tag{6}
\]

Thus the relevant value on the fused face is
\((\sigma_{a,b}/d)[z^0]C_{k,l}(z)\).

## A local lemma for an arbitrary diagonal kernel

On the same-branch nodal chart, write

\[
F(z_1,z_2)
=\frac{A(z_1,z_2)}{(z_1-z_2)^N},
\qquad
A\in S_0[[z_1,z_2]],\quad N\ge0.
\tag{7}
\]

Here \(S_0\) is the standing marked coefficient base at \(Q=0\). Any additional old marked denominators are units on this node chart and are included in \(A\). An actual section has a presentation of the form (7) at each fixed pole order. The argument is coefficientwise, so it also covers the specified sewing completion.

Expand

\[
A(z_1,z_2)=\sum_{r,s\ge0}A_{r,s}z_1^rz_2^s.
\]

A monomial in (7), after the substitution in (5), is

\[
A_{r,s}\,z^{r+s-N}
\frac{(1+u)^r}{u^N}.
\tag{8}
\]

The node residue in (5) selects only \(r+s=N\). For those terms the required coefficient is

\[
\begin{aligned}
[u^{k+l-1}](1+u)^{k-1}
\frac{(1+u)^r}{u^N}
&=[u^{N+k+l-1}](1+u)^{r+k-1}\\
&=\binom{r+k-1}{N+k+l-1}.
\end{aligned}
\tag{9}
\]

Because \(0\le r\le N\) and \(l>0\), the lower index in (9) is strictly larger than the nonnegative upper index. Hence the coefficient is zero as an integer. Therefore

\[
\boxed{[z^0]C_{k,l}(z)=0.}
\tag{10}
\]

Only the finitely many terms \(r+s=N\) enter this calculation. No convergence, factorial division, residue-characteristic cancellation, or coefficient-flatness premise is involved.

In particular the lemma does not require nonnegative total homogeneity of the whole kernel. A term with \(r+s<N\) can give a higher node pole after fusion, but its power of \(z\) is not zero and it cannot contribute the scalar residue in (10). Such terms are not deleted from the chain.

The statement is also not an assertion that every expression (7) globalizes. Global admissibility and the second node chart still constrain a kernel. The point is that every kernel which is admissible satisfies the local calculation, without an additional factorization assumption.

## The double-node diagonal is retained

The actual two-node smoothing chart is

\[
\mathscr B=
S[[Q,z_1,w_1,z_2,w_2]]
/(z_1w_1-Q,\ z_2w_2-Q).
\tag{11}
\]

The diagonal ideal is

\[
(z_1-z_2,\ w_1-w_2).
\tag{12}
\]

Its configuration complement is covered by the two opens where one of the displayed differences is invertible. An actual global kernel is regular on that whole complement, with its allowed marked poles. Restricting to the first same-branch component at \(Q=0\) gives (7); restricting to the other gives the analogous expression in \(w_1,w_2\).

The zero common-degree part of (7) can also be viewed on the collision bubble. In the chart \(z_1=\xi z,\ z_2=z\), its scalar OPE contribution is

\[
\boxed{
\frac{dz}{z}\;
\sum_{r+s=N}A_{r,s}
\frac{\xi^{r+k-1}}{(\xi-1)^{N+k+l}}\,d\xi.
}
\tag{13}
\]

Each displayed \(\xi\)-differential is regular at \(\xi=0\), because \(r+k-1\ge0\), and at \(\xi=\infty\), because its coefficient has degree at most \(-l-1\le-2\). Its only possible pole is at \(\xi=1\), and its residue there is exactly (9), hence zero.

This is the same residue calculation on the double-node collision chart. It does not set the bubble differential to zero or choose a primitive for it. In particular a higher-order pole or an integral unary class of that differential remains part of the actual chain data; its scalar node residue is what vanishes.

A subtle distinction is worth making explicit. On the bare nodal fiber, a function on the same-branch component can have negative common degree and still match the other components; for example \(z_1z_2/(z_1-z_2)^3\) can be zero on the other components. A full smoothing extension is a stronger requirement. Neither the argument (8)–(10) nor the bubble calculation relies on confusing those requirements: the residue sees only common degree zero.

The node-current faces of an admissible global chain are still paired by the full forward sewing before specialization, as in the accepted old collision construction. The present calculation concerns the scalar value on their fused current and is valid on both branch charts. It does not justify deleting the nonconstant node jets, taking a critical-grade projection before sewing, or omitting a new stratum in a different compactified model.

## Positive state labels remain positive on the other branch

The node state transition is the supplied integral operator

\[
\gamma=e^{L_1}(-1)^{L_0}.
\tag{14}
\]

It preserves the positive-weight state subspace. Indeed, for \(a\) of weight \(k>0\), its only possible vacuum component under \(\gamma\) comes from \(L_1^{(k)}a\). In characteristic zero,

\[
B(L_1^k a,\mathbf1)
=B(a,T^k\mathbf1)=0.
\tag{15}
\]

Since the weight-zero space is the vacuum line and the lattice is torsion-free, that component is zero integrally. Every other nonzero component of \(\gamma a\) has strictly positive weight. The same applies to \(b\).

Thus the other branch is a finite sum of pairs with positive weights. Apply (8)–(10) separately to those actual components. Its scalar residue is also zero. The scalar fused state has trivial coordinate transition, so no new scalar term arises from the branch gluing.

This covers nonprimary \(a,b\). There is no assumption that a general state section is represented by one scalar function with equal branch values; the proof uses its actual logarithmic-frame components and the full transition (14).

## The marked face and detector value

Every marked action on the root coefficient already vanishes in the actual main quotient:

\[
a_j\,\epsilon\bar{\mathbf1}=0,\qquad
b_j\,\epsilon\bar{\mathbf1}=0
\qquad(j\in\mathbb Z).
\tag{16}
\]

For \(j\ge0\), this is the vacuum creation identity. For \(j<0\), the output is a divided translate of an \(I\)-state and lies in \(I\subseteq C\). This holds for every coefficient extracted from the actual kernel, including higher marked poles. Old kernels are regular at the auxiliary mark, whose vacuum faces therefore also vanish.

All non-scalar fused states are ignored by the scalar-state projection in (6). Equations (4), (5), and (10) show that the scalar fused face has value

\[
\boxed{
\chi(\text{scalar fused current})
=\frac{\sigma_{a,b}}d\,[z^0]C_{k,l}(z)
=0
}
\tag{17}
\]

already in \(S_0\), before passing to \(S_0/dS_0\).

Consequently the detector \(\mathcal D\) from [the ordinary old source](nodal-old-scalar-period.md#an-explicit-bar-detector) satisfies

\[
\boxed{
\mathcal D\bigl(d_{\rm coll}
\mathcal T_F(a,b;\epsilon\bar{\mathbf1})\bigr)=0
\qquad(k,l>0)
}
\tag{18}
\]

for every admissible old two-field kernel in this sector. The result is independent of the ordered orientation sign, since each relevant scalar value is zero. Applying the same calculation after exchanging the fields proves compatibility with the actual field-permutation relation; no averaging by two is used.

Raw unary terms remain connection-image currents. Their scalar components are exact differentials and have zero residue, exactly as in the accepted ordinary unary compatibility. They are not identified with zero as labelled chains.

The conclusion is the missing positive-positive/root-vacuum collision test. No conformal kernel can furnish a counterexample within this admissible sector: even when \(\sigma_{\lambda\omega,\lambda\omega}/d\) is a unit, its geometric residue multiplier is exactly zero. Extending the detector to other coefficient or label placements uses the separate marked-face argument. Nothing here erases the original \(C\to U\) resolution, the integrated or auxiliary free color, the root Tor class, or the required native cyclic kernel component.
