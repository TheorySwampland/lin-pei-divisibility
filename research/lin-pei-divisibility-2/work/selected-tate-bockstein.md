# Selected Tate Bockstein and relative attachment

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full, continuing from `463b0d9`. The actual scalar Tate cycles of all prime-power orders do not form an automatic coefficient-compatible tower. The prescribed nodal interpolation has an explicit nonzero coefficient Bockstein. This note computes its exact dependence on the selected phase, constructs the finite source-cofiber carrier that asks for the next arithmetic layer, and identifies the additional component a relative comparison would have to retain. The original degree-two cofiber period is kept distinct from the Connes transgression of a degree-one current chain.

## The prescribed scalar class

Let \(R\) be the standing DVR above the rational prime \(p\), put

\[
m=p^a,\qquad a\ge1,
\]

and use the nodal algebra

\[
\mathcal A_B
=B[t,t^{-1},(t-1)^{-1},e,
 (1+(t-1)e)^{-1}]
\tag{1}
\]

for a coefficient ring \(B\) obtained from \(R\). Write

\[
g=1+(t-1)e,\qquad
\alpha_m=d\log g-e^m d\log t.
\tag{2}
\]

This is the same two-coordinate normalization algebra as \(B[t,t^{-1},(t-1)^{-1},g,g^{-1}]\). The branches are \(e=1,0\), equivalently \(g=t,1\). Modulo \(m\), the form (2) is closed, has zero pullback to both branches, and has vertical logarithmic residue one at \(g=0\).

The [torsion node construction](torsion-cyclic-node-lift.md) supplies an actual normalized negative cyclic lift \(\Xi_m\) with leading chain

\[
g^{-1}|g-(e^m/t)|t.
\tag{3}
\]

For \(m=2,3\), the prime-order Tate cycle has exactly this node. For \(m=4\), the corrected cycle \(\widetilde X_4\) in [the prime-power construction](tate-prime-power-cyclic-lift.md#an-elliptic-square-repairs-the-quarter-order-node) is homotopic to the chosen \(\Xi_4\) in the strict branch kernel. Those are the specific scalar classes used below. Existence of other unit-residue cycles is not substituted for equality with these classes.

All scalar differentials fix \(Q\). The argument is already visible at \(Q=0\), so any compatible full Tate lift must satisfy it.

## An exact coefficient-lifting test

Fix integers

\[
a<b\le2a,
\qquad r\in R/p^aR.
\tag{4}
\]

Consider a closed one-form over \(\mathcal A_{R/p^bR}\) whose reduction modulo \(p^a\) is \(r\alpha_m\). The coefficient \(r\) is lifted to \(R/p^bR\) in this assertion. A change of its lift only changes the correction below.

**Proposition.** Such a closed lift exists if and only if

\[
\boxed{r\in p^{b-a}R/p^aR.}
\tag{5}
\]

The same criterion holds for a negative cyclic nodal lift whose reduction is homotopic to \(r\Xi_m\), with both branches kept zero.

For necessity, smoothness of the two-coordinate algebra makes its differential modules free before the indicated localizations. Any candidate form can therefore be written

\[
\widetilde\alpha=r\alpha_m+p^a\beta,
\qquad
\beta\in\Omega^1_{\mathcal A_{R/p^{b-a}R}/(R/p^{b-a}R)}.
\tag{6}
\]

Since

\[
d\alpha_m=-p^a e^{m-1}de\wedge d\log t,
\]

closedness of (6) requires

\[
\boxed{d\beta=r e^{m-1}de\wedge d\log t
\quad\text{over }R/p^{b-a}R.}
\tag{7}
\]

Expand at \(t=0\). There is an algebra map

\[
\mathcal A_{R/p^{b-a}R}
\longrightarrow
\bigl((R/p^{b-a}R)[e,(1-e)^{-1}]\bigr)((t)),
\tag{8}
\]

because \(g=(1-e)+te\) is invertible in the target. Taking the coefficient of \(dt/t\) in (7) gives

\[
d_eF=r e^{m-1}de
\quad\text{for some }
F\in(R/p^{b-a}R)[e,(1-e)^{-1}].
\tag{9}
\]

Every function in this last ring has a unique decomposition into a polynomial in \(e\) and a finite proper fraction with powers of \(1-e\) in the denominator. This is monic polynomial division and remains valid over a coefficient ring with nilpotents. Differentiation of a proper fraction has no polynomial part. The coefficient of \(e^{m-1}\) in the derivative of a polynomial is \(m\) times its coefficient of \(e^m\). But

\[
m=p^a=0\quad\text{in }R/p^{b-a}R,
\]

by the inequality \(b\le2a\). Thus (9) forces \(r=0\) modulo \(p^{b-a}\), proving (5). This is a residue and coefficient calculation in the actual nodal algebra; it does not use independent free theta generators.

For sufficiency, choose a lift of \(r\) divisible by \(p^{b-a}\). Then \(p^ar=0\) modulo \(p^b\), so \(r\alpha_m\) itself is closed over \(R/p^bR\) and has the required strict branch values. The same one-variable power construction used for the original node lifts \(re^m\) to a normalized degree-zero cyclic cycle. Its first obstruction is \(d(re^m)=0\). The one-coordinate higher Hochschild groups vanish, so all later equations can be filled. The resulting degree-one node cycle lies in the strict branch kernel. Its reduction and \(r\Xi_m\) have the same leading chain; the established vanishing \(H_j(K,b)=0\) for \(j\ge3\) fills their difference by a compatible negative cyclic homotopy inside that kernel.

A negative cyclic lift necessarily has a closed leading Hochschild form. A homotopy after reduction gives the same leading differential form, because a Hochschild boundary has zero class in \(HH_1\cong\Omega^1\). Hence allowing a homotopy, rather than strict equality after reduction, does not weaken the necessity just proved.

## The selected phase and its exact lost digit

Identify a selected scalar phase of denominator dividing \(p^a\) with

\[
\mu=\frac r{p^a}\pmod R\in(F/R)[p^a].
\tag{10}
\]

Then condition (5) is equivalently

\[
\boxed{p^{2a-b}\mu=0\quad\text{in }F/R.}
\tag{11}
\]

This equivalence remains valid when \(R\) is ramified: the conditions are statements about the ideals \(p^jR\), not about a choice of uniformizer or an assumption that the residue field is the prime field.

In particular:

| Prescribed scalar coefficient | Required larger coefficient ring | Exact condition for the prescribed class |
| --- | --- | --- |
| \(\mu\in(F/R)[3]\) | \(R/9R\) | \(\mu=0\) |
| \(\mu\in(F/R)[4]\) | \(R/8R\) | \(2\mu=0\) |
| \(\mu\in(F/R)[4]\) | \(R/16R\) | \(\mu=0\) |
| \(\mu\in(F/R)[2]\) | \(R/4R\) | \(\mu=0\) |

Thus the first larger coefficient ring detects the top remaining prime-power digit. Reaching \(R/m^2R\) while retaining the prescribed nodal class detects the entire selected phase. This is an obstruction to a specified comparison, not a derivation that the phase vanishes for the VOA.

There is no contradiction with the existence of a unit-residue Tate cycle over every \(R/p^bR\). The higher-order cycle uses \(Z(z^{p^b},Q^{p^b})\); after reduction, its horizontal nodal term need not be \(-e^{p^a}d\log t\). Its residue still equals one, but equality of residues is weaker than equality of the prescribed negative cyclic class. The corrected quarter-order node makes precisely this distinction consequential.

## The actual cyclic Bockstein has a finite detector

Take the full step \(b=2a\). The degreewise flat normalized scalar bar gives the coefficient sequence

\[
0\longrightarrow CC^-(\mathcal A_{R/mR})
\xrightarrow{\ m\ }
CC^-(\mathcal A_{R/m^2R})
\longrightarrow CC^-(\mathcal A_{R/mR})
\longrightarrow0.
\tag{12}
\]

The same sequence holds for the strict two-branch kernel, whose degreewise splitting was established in the nodal construction. All completions and coefficient operations are taken componentwise.

Choose an arbitrary lift \(\widetilde\Xi_m\) of the normalized nodal cycle. Its coefficient Bockstein is represented by

\[
\mathfrak b_m(\Xi_m)
=\frac1mD\widetilde\Xi_m
\quad\text{over }R/mR,
\qquad D=b+uB.
\tag{13}
\]

The division in (13) means the inverse of the left map in (12) on its image. It introduces no arithmetic denominator on the chain module.

The degree-zero leading component of (13) is zero. Its first possible term is \(u\) times a degree-two Hochschild cycle. Under the integral two-coordinate Koszul comparison its class, modulo an exact two-form, is

\[
\boxed{-u\,e^{m-1}de\wedge d\log t.}
\tag{14}
\]

Changes of lift add a negative cyclic boundary. At the first displayed component they add an exact two-form, together with a Hochschild boundary. Define a detector on this component by taking the Laurent \(t\)-residue, then the coefficient of \(e^{m-1}\) in the polynomial part of the resulting one-form in \(e\). The proof of (9) shows that this detector vanishes on every exact two-form over \(R/mR\). It therefore gives

\[
\boxed{\mathcal D_m\bigl(\mathfrak b_m(r\Xi_m)\bigr)=-r.}
\tag{15}
\]

The construction uses the integral Koszul identification of \(HH_2\), not the raw antisymmetrization-to-forms map with an extra factor of two. It is consequently valid for the quarter-order class.

Equation (15) makes the coefficient Bockstein injective on the specified cyclic line \((R/mR)[\Xi_m]\). The obstruction is already detected in the first cyclic jet, by one two-form coefficient; it does not require analysis of an unspecified infinite tower. A nonzero obstruction may be retained as a further component of a larger relative target. Requiring that component to be a boundary is an additional, arithmetic-sensitive assertion.

## Sufficiency on the actual Tate diagram

For the actual Tate classes at \(m=2,3,4\), the sufficient direction of (5) also extends beyond the node and preserves the exact quarter correction.

Suppose \(mr=0\) over \(R/p^bR\), as supplied by (5). On any normalized bar module of the standing integral scalar chart, choose a lift of a component defined modulo \(m\) and multiply it by \(r\). This is independent of the lift: their differences belong to \(m\) times that module, which \(r\) annihilates. It gives the coefficient-linear map

\[
\boxed{
C_\bullet(\mathcal O/R)\otimes_R R/mR
\longrightarrow
C_\bullet(\mathcal O/R)\otimes_R R/p^bR,
\qquad x\longmapsto r\widetilde x.
}
\tag{16}
\]

The scalar coordinate charts and their normalized bar modules have the coefficient-flat presentations used in the nodal and Tate constructions. Formula (16) therefore applies to those actual components. The polynomial expressions for the power-substituted rational functions provide lifts in the original marked chart; a characteristic-zero function with additional torsion poles is not required.

All the bar, cyclic, branch, and deck-diagram operations are defined integrally. Their errors on arbitrary lifts of an identity modulo \(m\) lie in \(m\) times the corresponding module, and are killed by multiplication by \(r\). Apply (16) componentwise to the already chosen cycle, deck homotopy, and nodal comparison. This gives an actual higher-coefficient Tate pair, reducing exactly to \(r\) times the specified pair. No interchange with an arbitrary infinite tensor product is used: the construction is performed on each \(u\)-component and each finite sewing coefficient.

In particular the correction \(C_Y=2Y^2+2u(1|Y|Y)\), and its strict-kernel nodal comparison, are transported together for \(m=4\). The coefficient map is not a ring homomorphism and is not described as extension of the coefficient ring. Its validity is the integral linearity of the displayed chain operations and the condition \(mr=0\).

For these selected orders, (11) is consequently the exact coefficient-lifting criterion for the prescribed actual Tate comparison. At larger prime powers the same necessity holds for the prescribed node; an exact Tate comparison with that node was not supplied by the earlier construction and is not inferred here.

## A finite actual source diagram explains the next coefficient layer

Normalize the allowed scalar label generator to \(m\), which is a unit rescaling in the relevant prime component. Let \(\bar v\in M\) have exact order \(m\), with an actual integral lift \(v\). The [native unit-path calculation](native-cyclic-lift-period.md) supplies the following actual relative chains:

\[
\sigma=T_1(\bar v),\qquad
P=\widehat P(v),\qquad
Z=T_2(\bar v),\qquad
R_3=\widehat R_m(v),
\]
\[
\boxed{bP=\sigma,\qquad bZ=0,
\qquad bR_3=mP-Z,
\qquad m\sigma=mZ=0.}
\tag{18}
\]

The hats retain the actual old current and old collision chain. Neither has been set to zero. The term \(mP=\widehat P(mv)\) is the actual integral lift-period.

Resolve the selected source by \(L_2=R\xrightarrow{m}L_1=R\), with the endpoint map \(L_1\to Y_1\), \(1\mapsto\sigma\). In its ordinary cone, let \(a_2\) be the shifted \(L_1\)-generator and \(b_3\) the shifted \(L_2\)-generator. Then

\[
ba_2=\sigma,\qquad bb_3=-ma_2,
\qquad \Gamma=a_2-P\in Z_2.
\tag{19}
\]

The finite presentation on these actual chains is

\[
\begin{array}{c|c}
\text{degree}&\mathcal K_m\\ \hline
3&RR_3\oplus Rb_3\\
2&RP\oplus(R/mR)Z\oplus Ra_2\\
1&(R/mR)\sigma.
\end{array}
\tag{20}
\]

Equations (18)–(19) define its differential and give a chain map to the actual source cofiber. No assertion that this map is a quasi-isomorphism, or that its homology survives every additional native relation, is needed below. In particular, further native boundaries may change the image of its computed homology.

A direct calculation gives

\[
\boxed{H_2(\mathcal K_m)\cong R/m^2R,
\qquad [\Gamma]\longleftrightarrow1,
\qquad [Z]=-m[\Gamma],}
\tag{21}
\]

with all other homology zero. Indeed, \(bR_3\) identifies \(mP\) with \(Z\), while \(bb_3\) kills \(ma_2\). Hence \(m\Gamma=-Z\) and \(m^2\Gamma=0\); eliminating \(P\) and the degree-one generator gives no further relation.

The extension

\[
0\longrightarrow(R/mR)[Z]
\longrightarrow H_2(\mathcal K_m)
\longrightarrow(R/mR)[\bar\Gamma]
\longrightarrow0
\tag{22}
\]

is the standard nontrivial Bockstein extension. Its kernel is the same algebraic type as the scalar-label Tor term in [the root calculation](root-transport-resolution.md#torsion-does-not-make-the-comparison-flat). Formula (21) retains that kernel; it does not assign the still-unconstructed root rotation on it.

Any comparison from (20) to a complex with coefficients killed by \(m\) must kill \([Z]\), since \([Z]=-m[\Gamma]\). Thus the original coefficient ring cannot simultaneously retain the full source class and a nonzero normalization on the unit-path lift-period. The next arithmetic layer in (21) is required by the actual displayed relation, not introduced solely to make a scalar analogy.

## A concrete scalar comparison, with its compatibility condition

Let \(X'\) be any chosen scalar Tate negative cyclic deck cycle of degree one over \(R/m^2R\), and let \(\Sigma X'\) denote it in homological degree two after shifting the scalar complex by one. There is a strict ordinary chain map from (20) to that shifted scalar complex:

\[
\boxed{
P\longmapsto-\Sigma X',\qquad
Z\longmapsto-m\Sigma X',\qquad
a_2,\sigma,R_3,b_3\longmapsto0.}
\tag{23}
\]

Every boundary relation is respected. The only coefficient relation requiring the larger ring is \(mZ=0\), whose image is \(-m^2\Sigma X'=0\). The selected cycle satisfies

\[
\Gamma\longmapsto\Sigma X'.
\tag{24}
\]

Thus (23), together with the actual-chain map from (20) to the native source cofiber, is an explicit comparison span on a finite diagram retaining the old chain and lift-period. It is not a map on the complete native complex, and no cyclic structure on (20) has been inferred from it.

The linking phase is also retained with the correct source normalization. Suppose \(m\mu=0\), and compose the residue of (23) with \(r\mapsto r\mu\). The resulting degree-two functional has values \(-\mu\) on \(P\), zero on \(a_2\), and zero on \(Z\). The canonical selected cofiber functional instead has values zero on \(P\) and \(\mu\) on \(a_2\). Their difference is the coboundary of the degree-one functional taking \(\sigma\) to \(-\mu\). Hence they represent the same selected cofiber normalization and both evaluate \(\Gamma\) to \(\mu\). This is homotopy-compatible normalization; it is not pointwise preservation of all old cochain values.

There is, however, a substantive missing condition in using (23) for the prescribed scalar cycle. The inclusion of the kernel in (22) identifies \(m(R/m^2R)\) with \(R/mR\). Under that divided identification, the image of \(Z\) is the reduction of \(-X'\). To recover the prescribed \(-r\Xi_m\), or its exact Tate enhancement, one must require

\[
\boxed{X'\bmod m\simeq rX_m
\quad\text{with the prescribed node and deck normalization}.}
\tag{25}
\]

For the full step to \(R/m^2R\), equations (5), (11), and (15) show that (25) forces \(r=0\) modulo \(m\), equivalently the corresponding selected phase is zero. An arbitrary higher-order unit-residue cycle does not establish (25). Thus the finite ordinary comparison (23) does not already supply the desired normalized native attachment. Its coefficient compatibility is exactly arithmetic-sensitive.

The [coupled evaluator calculation](native-linking-attachment.md) independently provides a finite cyclic jet with the same \(R/\delta^2R\) pattern under its stated linking-order map. Equality of this module pattern with (21) does not identify its first Connes component with (14), nor remove the need for the precise coefficient comparison (25).

## What a relative cyclic target may retain

The Bockstein need not be declared zero in every target. Given a lift of the prescribed scalar cycle through the coefficient sequence (12), one has the actual equation

\[
D\widetilde\Xi_m
=m\,\mathfrak b_m(\Xi_m).
\tag{26}
\]

Its right side begins in the first positive \(u\)-component and is detected by (14)–(15). A relative or finite-jet target may keep that component as part of its differential. Replacing (26) by a closed higher-coefficient scalar cycle suppresses precisely the detected term. A normalized comparison into such a relative target must identify the extra component with an actual old-source, evaluator, or collision term, and carry its detector value. Merely allowing one more component is not its cancellation.

There is a separate cyclic-parameter boundary. The [current transgression](current-cyclic-transgression.md) proves that the free-mixed current source cone has homology killed by \(u\). The full scalar Tate cycle has persistent residue in \(M_0[[u]]\), so that cone cannot map to it by an \(R[[u]]\)-linear comparison retaining a nonzero residue. Moreover the literal original \(\Gamma\) has a first Connes obstruction under that free source enhancement; its Connes transgression lies in degree three. The ordinary degree-two span (23) does not override either fact.

For precision, an available scalar target relative to \(u\) is the complex

\[
\mathcal K_u(\mathcal S)
=\mathcal S\oplus\kappa\mathcal S,
\qquad |\kappa|=1,
\]
\[
D_{\mathcal K}(x+\kappa y)
=D_{\mathcal S}x+\kappa(ux-D_{\mathcal S}y).
\tag{27}
\]

For a scalar Tate cycle \(X\), its shifted transgression is an actual cycle \(\kappa X\), and

\[
D_{\mathcal K}X=u\kappa X.
\tag{28}
\]

Its residue at \(u=0\) retains the same scalar value. A selected Moore resolution \(P_2\xrightarrow{m}P_1\) maps to \(\mathcal S\) by its degree-one generator \(\mapsto X_m\) and degree-two generator \(\mapsto0\). The induced exact map

\[
\mathbb F(P)^-\longrightarrow\mathcal K_u(\mathcal S),
\qquad p+\eta q\longmapsto\phi(p)+\kappa\phi(q)
\tag{29}
\]

compares the free-source transgression with this scalar \(u\)-relative carrier. Together with the actual mixed map \(\mathbb F(P)^-\to C^-\), it gives another explicit span. It concerns \(\eta p\) and its actual image \(BJ\xi\), both one degree above the endpoint. It does not identify them with the original source-cofiber \(\Gamma\). The required source shift, the retained Tor kernel, and the labelled root operation remain additional comparison data.

The prescribed horizontal coefficient \(fv_0\otimes f^{-1}h_0=v_0\otimes h_0\) from [the native mark calculation](native-mark-connection.md#retaining-the-prescribed-dual-coefficient) can be used externally in these scalar constructions whenever its original linking-existence condition holds. It retains the phase in (10). It does not alter the coefficient Bockstein, the \(u\)-torsion distinction, or the missing action of root rotation on the Tor term.

The new outcome is therefore a concrete obstruction and two explicit finite comparison spans. A successful native attachment must account for the two-form Bockstein (14), the degree of the source-relative class, and the root/lift-period data simultaneously. None of the constructed spans proves the selected phase zero.
