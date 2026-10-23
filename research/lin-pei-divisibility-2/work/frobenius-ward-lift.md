# Frobenius Ward lift

Research date: 2026-10-23. The canonical third divided Tate operator on the actual Frobenius quotient is the full Tate connection of its reindexed central-charge-\(8n\) vertex algebra. A global Cartier comparison also identifies its actual outgoing-current operators, with residue coefficient one. The dual successor connection supplies a nonzero obstruction to making the prescribed quotient-vacuum lift horizontal, even with the full original-row correction module. Ordinary global Ward invariance is a weaker requirement and remains unresolved.

The [entry](../ENTRY.md) was reread in full, starting from clean `cb73685`. The accepted inputs are the [Frobenius conformal quotient](saturated-virasoro-invariant.md), [original-row sequence](original-row-invariant.md), [Tate connection](tate-global-euler-lift.md), [restricted curvature](tate-restricted-curvature.md), and [actual divided-current chain lift](ward-linking-comparison.md). This is an author derivation, not an independent audit.

Work over the coefficient DVR \(S\) above three, with \(3\nmid n\) and \(V_2=F\omega\), and retain the actual full coordinate-stable lattices \(A\subseteq L\subseteq U\), \(I=A\cap3U\), and \(N=A/I\). Put \(R=S/3S\). The established reindexed algebra \(\widetilde N_r=N_{3r}\) has conformal state \(\bar w\), \(w=L_{-2}^3\mathbf1/6\), and central parameter \(8n\). Its invariant form has \(B(\bar w,\bar w)=n\) in \(R\).

Use the accepted Tate lift and connection

\[
D=Q\partial_Q,\qquad
v=D-F(u,Q)\partial_u,\qquad
\nabla=D+\operatorname{Res}F(u,Q)Y(\omega,u)\,du.
\]

Let \(H\delta\), \(\delta=(1+u)\partial_u\), lift \(v^3-v\) modulo three, with the same outgoing current \(J_H\). The actual integral operators are

\[
\mathcal R_3=\frac{\nabla^3-\nabla+\rho(J_H)}3,
\qquad
C_3=\frac{\mathcal R_3-\nabla^2+\nabla}{2}
=\frac{\nabla^3-3\nabla^2+2\nabla+\rho(J_H)}6.
\tag{1}
\]

## Actual descent to the radical quotient

The existing proof of integrality of \(\mathcal R_3\) uses the full restricted coordinate action on a torsion-free coordinate-stable lattice. It applies to both \(A\) and \(U\), with the same central charge and the same vector-field lift. Thus \(C_3\) preserves both lattices and hence preserves their intersection \(I=A\cap3U\). It therefore induces an actual operator on \(N[[Q]]\). No division is performed inside \(N\).

Replacing \(H\) by \(H+3K\) changes \(C_3\) by \(\rho(J_K)/2\). Its label is the ordinary stress state, whose modes are zero on \(N\). Thus the induced operator is independent of this lift.

The existing relation

\[
[\nabla,\mathcal R_3]=\rho(KJ_H/3)
\]

is an actual integral global current identity. The stress-labelled part acts by zero on \(N\). Any vacuum-labelled part has zero residue at the sole retained mark by the global residue theorem, and also acts by zero. Since \(\nabla=D\) on \(N\),

\[
\boxed{[D,C_3]=0\quad\text{on }N[[Q]].}
\tag{2}
\]

There is an exact scalar commutator before reduction. Vandermonde's identity gives

\[
\boxed{
[C_3,Q^{3r}]
=Q^{3r}\left(
3r\binom{\nabla}{2}
+\binom{3r}{2}\nabla
+\binom{3r}{3}
\right).
}
\tag{3}
\]

Here \(\binom{\nabla}{2}\) is integral above three. Reduction gives

\[
\boxed{[C_3,Q^{3r}]=rQ^{3r}\quad\text{on }N.}
\tag{4}
\]

Equation (2) says that a constant state has \(C_3\)-image supported only in sewing powers divisible by three. Equation (4) then shows that, on the Frobenius sector \(N[[Q^3]]\), \(C_3\) is a first-order connection for \(q'=Q^3\).

## An integral third Hasse coordinate family

One may choose \(H\) with pole order at most four at the retained mark. The lift \(v\) has only a simple local pole. The potential order-five term of \(v^3-v\) has coefficient divisible by three, so its reduction has pole order at most four. The integral Tate basis \(1,x,y,x^2\) lifts that bounded pole space coefficientwise. This choice is only used for the weight bound below; the induced operator on \(N\) is independent of it.

On functions, define modulo \(\epsilon^4\)

\[
\Theta_\epsilon
=1+\epsilon v
+\epsilon^2\frac{v^2-v}{2}
+\epsilon^3\frac{v^3-3v^2+2v-H\delta}{6}.
\tag{5}
\]

All coefficients are integral: the only three-primary denominator in the last coefficient is removed by the defining restricted-curvature congruence. Over the fraction field, the uncorrected operators \(\binom vk\) are the Hasse coefficients of \((1+\epsilon)^v\). Subtracting the derivation \(H\delta/6\) at order three preserves their product rule. Thus (5) is an actual integral ring homomorphism, with an inverse because it is the identity modulo \(\epsilon\). It patches on the punctured Tate curve and preserves the nodal ideals. Moreover

\[
\Theta_\epsilon(Q)=(1+\epsilon)Q.
\tag{6}
\]

The corresponding state transport has coefficients \(1,\nabla,\binom\nabla2,C_3\), up to the scalar ambiguity of its central lift. For conjugation of vertex fields that scalar cancels. This can be justified first over the fraction field by actual coordinate covariance, using the exponential lift of \(v\) and the third-order correction by \(-H\delta/6\). Both sides of the resulting coefficient identities are integral operators, so the identities restrict to the actual lattices and then descend to \(N\).

Reduce (5) modulo three and cube a function. Its first nonconstant Frobenius term is

\[
\Theta_\epsilon(f)^3=f^3+\epsilon^3(vf)^3\pmod{\epsilon^4}.
\tag{7}
\]

Set \(z'=z^3\), \(q'=Q^3\), and \(\epsilon'=\epsilon^3\). The integral Laurent coefficients of the Tate function \(Z\) give

\[
Z(z,Q)^3=Z(z',q')\quad\text{in characteristic three}.
\]

Hence the descended first-order geometric lift is exactly

\[
v'=q'\partial_{q'}-Z(z',q')z'\partial_{z'}.
\tag{8}
\]

The previously established all-mode coordinate covariance of \(\widetilde N\) therefore identifies the field-covariance rule of \(C_3\) with that of its standard Tate connection

\[
\nabla'=q'\partial_{q'}+
\operatorname{Res}_{t=0}F(t,q')\widetilde Y(\bar w,t)\,dt.
\tag{9}
\]

The difference \(E=C_3-\nabla'\) is \(R[[q']]\)-linear and commutes with every reindexed vertex field.

## Why the remaining difference is scalar

The old connection raises state weight by at most two; its cube raises it by at most six. With the bounded-pole lift chosen above, \(\rho(J_H)\) raises it by at most five. Consequently \(C_3\) raises reindexed weight by at most two. The same holds for \(\nabla'\).

It follows that \(E\mathbf1\) is supported in reindexed weights zero, one, and two. Because \(E\) commutes with the field of \(\bar w\), it commutes with the new grading operator \(D_0\). Thus \(D_0E\mathbf1=0\). The integers one and two are units over \(R\), including when \(R\) is nonreduced. Therefore

\[
E\mathbf1=b(q')\mathbf1
\]

for a scalar series. Commutation with every creation field then gives \(E=b(q')\operatorname{id}\). This argument uses the weight bound and vacuum creation; it requires neither simplicity nor a Schur lemma for \(\widetilde N\).

## The scalar vanishes

Write \(K=\nabla-D\), and let \(f_m(Q)\) be the coefficient of \(u^{m+1}\) in \(F(u,Q)\). Since \(K\mathbf1=\omega\), direct Virasoro commutation gives

\[
\operatorname{pr}_0(C_3\mathbf1)
=\frac{\kappa}{6}
\left(D f_2+6f_4+8f_3+(2f_0-3)f_2\right),
\qquad \kappa=12n.
\tag{10}
\]

The outgoing correction \(\rho(J_H)\mathbf1\) has zero vacuum component. Put \(S_j=\sum_{m\ge1}m^jQ^m/(1-Q^m)\). The explicit coefficients are

\[
f_0=1-2S_1,\quad
f_2=-\frac{S_3-S_1}{3},\quad
f_3=\frac{S_3-S_1}{6},\quad
f_4=-\frac{S_5+5S_3-6S_1}{60}.
\]

Each is an integral binomial-coefficient series despite these rational displays. The bracket in (10) equals

\[
B(Q)=\frac{4S_3-S_5}{3}-S_1+4S_1S_3-2S_1^2.
\tag{11}
\]

The integral Lambert-series convolution identities

\[
12S_1^2=5S_3+S_1-6DS_1,
\qquad
240S_1S_3=21S_5+10S_3-30DS_3-S_1
\]

give, for \(r\ge1\),

\[
[Q^r]B=
\frac{\sigma_5(r)+(40-30r)\sigma_3(r)+(60r-71)\sigma_1(r)}{60}.
\tag{12}
\]

Its numerator is divisible by nine. For a unit divisor \(d\) modulo three,

\[
d^5+4d^3+4d=d(d^2+2)^2\equiv0\pmod9.
\]

If \(3\nmid r\), subtracting this termwise identity reduces the numerator to \(3(r-1)\sigma_1(r)\) modulo nine. This vanishes when \(r\equiv1\pmod3\); when \(r\equiv2\), divisor pairing \(d\leftrightarrow r/d\) gives \(\sigma_1(r)\equiv0\pmod3\). If \(r=3^a m\), \(a\ge1\), then \(\sigma_1(r)\equiv4\sigma_1(m)\pmod9\), while \(\sigma_3(r),\sigma_5(r)\) reduce to the corresponding sums for \(m\), and the same termwise identity applies. Since sixty has three-adic valuation one,

\[
B(Q)\in3\mathbb Z_{(3)}[[Q]].
\tag{13}
\]

Now \(\kappa/6=2n\) is integral. Equations (10)–(13) show that the vacuum scalar of \(C_3\) is zero on \(N\). The standard connection (9) has zero vacuum scalar as well. Thus \(b(q')=0\), and

\[
\boxed{C_3\big|_{N[[Q^3]]}=\nabla'\quad(q'=Q^3).}
\tag{14}
\]

At the node this recovers \(C_3\mathbf1|_{Q=0}=\bar w\), but (14) identifies the full operator at every sewing order and on every state.

This is a state-connection statement. The invariant-lift problem uses the contragredient action and the transpose connection; equality of the state connections does not itself produce an invariant vacuum lift in \(H_I\), or make its selected nonvacuum pairing zero.

## Global Cartier transport of the actual current action

There is a compatible global comparison of the current operators themselves. Let \(B=R[[Q]]\), put \(q'=Q^3\), and write

\[
F:E_Q\longrightarrow E_{q'}
\]

for relative Frobenius of the Tate curve, with the target viewed over \(B\). On the annulus it is \(z'=z^3\); at the node it is \((z,w)\mapsto(z^3,w^3)\), with target equation \(z'w'=Q^3\). The full coordinate action on \(N\) is already a Frobenius pullback of the action on \(\widetilde N\).

The ordinary translation and grading operators on \(N\) vanish. Its smooth current connection is therefore the coefficient derivative, while the node connection is \(\delta=z\partial_z-w\partial_w\). The local Cartier maps are explicitly

\[
\mathsf C\left(\sum_j a_j u^j\,du\right)
=\sum_r a_{3r+2}t^r\,dt,
\qquad t=u^3,
\tag{15}
\]

and, in the node logarithmic frame,

\[
\mathsf C\left(z^{3r}\frac{dz}{z}\right)
=(z')^r\frac{dz'}{z'},
\qquad
\mathsf C\left(z^j\frac{dz}{z}\right)=0
\quad(3\nmid j).
\tag{16}
\]

These are maps on forms modulo the ordinary connection image. The same formulas apply with coefficients in the actual state bundle of \(N\). They do not require its grades to be flat over \(R\): locally the Laurent monomials split into three congruence classes, the derivative is invertible on the two nonzero classes, and it is zero on the third.

At the node the horizontal coefficient ring is exactly

\[
\ker\delta
=R[[Q,z^3,w^3]]/(z^3w^3-Q^3).
\tag{17}
\]

To see this without a smooth-base assumption, write each monomial as a power of \(Q\) times a power of \(z\) or of \(w\). Its \(\delta\)-eigenvalue is that remaining exponent with its sign. The classes divisible by three are precisely (17), while the other eigenvalues are units. Thus the logarithmic Cartier calculation remains valid at the node and over nonreduced \(R\).

The coordinate covariance proved for the Frobenius quotient makes (15)–(16) global. The invariant logarithmic forms \(dz/z\) and \(dz'/z'\) give a concrete right inverse on global current densities: express a target density as \(a\,dz'/z'\), pull the state-valued coefficient \(a\) back by \(F\), and multiply by \(dz/z\). Its poles remain at the retained identity and its node expression remains regular. This is the ordinary Tate Cartier normalization \(\mathsf C(dz/z)=dz'/z'\).

Most importantly, the actual residue action has coefficient one. Since \(Y_N(a,u)\) contains only powers of \(u^3\), its residue against a current density selects exactly the exponents in (15). Hence

\[
\boxed{\rho_N(J)=\rho_{\widetilde N}(\mathsf C J).}
\tag{18}
\]

The right side uses the actual reindexed fields, not an assigned scalar trace. Conversely the preceding right inverse lifts every target density. Thus the images of the global current actions, and therefore their actual operator Lie algebras, agree under (18). Their Ward relation spans agree as well. One may regard the target as the Tate family over \(R[[q']]\) followed by the free base change \(R[[q']]\to R[[Q]]\), \(q'\mapsto Q^3\).

There is one presentation-level distinction. Ordinary Cartier transport sends the original first connection quotient to raw reindexed current densities. The next connection \(\widetilde T+\partial_t\) comes from the third coefficient of the supplied translation stratification: on a horizontal coefficient, its third Hasse operator is \(T^{(3)}+\partial_u^{[3]}\), which becomes \(\widetilde T+\partial_t\). Relation (18) consequently factors through the correct reindexed connection quotient. It does not identify an unsaturated ordinary current presentation with that successor quotient. The statement needed here concerns the actual residue operators, for which the further connection relations already act by zero.

This comparison concerns all currents of the quotient vertex algebra \(N\). The original \(I\)-labelled currents act trivially on \(N\); they are the ideal whose lifting obstruction is being studied. Their vanishing must not be confused with the nontrivial successor current action in (18), which includes the field of \(\bar w\).

## A local splitting is impossible

The Frobenius quotient does not admit a coordinate-equivariant vacuum lift in the original-row extension. This is an exact obstruction, including when the full correction module is allowed.

Use

\[
0\longrightarrow H_I\longrightarrow E
\xrightarrow{r}N\longrightarrow0,
\qquad
E=(\nu A+L)/A,
\quad H_I=(\nu I+L)/A,
\quad \nu=n/12.
\tag{19}
\]

Every lift of the prescribed quotient vacuum has the form \(s=v_\nu-h\), with \(v_\nu=\nu\mathbf1+A\) and \(h\in\widehat H_I\). Its correction has no conformal weight-zero component. Therefore

\[
\boxed{\operatorname{pr}_2(L_{-2}s)=\nu\omega+A_2\ne0.}
\tag{20}
\]

The reason is purely graded: \(L_{-2}\) raises weight by two, so no positive-weight component of \(h\) contributes to weight two. Conformal-line saturation gives \(A_2=S\omega\), and the class in (20) has exact annihilator \(3S\).

Equivalently, the connecting class for the full local Virasoro Lie algebra has exact order three. The evaluation on \(L_{-2}\), followed by projection to weight two, kills every correction coboundary and detects the class. All its values are killed by three because the chosen vacuum lift is killed by three.

Thus full coordinate/Frobenius descent cannot provide a local equivariant section carrying this vacuum. The desired proper-global Ward algebra is smaller: its currents couple the marked point to the rest of the Tate curve, and it does not contain this isolated local creation operation. Restriction of the nonzero local class to that global algebra can still vanish. Formula (20) is not a proof that the original global class \(\beta_I\) is nonzero.

## The canonical successor forbids a horizontal vacuum lift

The new connection gives a more specific obstruction within the Tate construction itself. The inverse transpose of the actual Hasse transport defines the connection appropriate to invariant functionals. On the Frobenius quotient, (14) identifies this dual successor with

\[
\nabla'^\vee=D'-K'^\dagger,
\qquad
D'=q'\partial_{q'},
\qquad
K'=\operatorname{Res}F(t,q')\widetilde Y(\bar w,t)\,dt.
\tag{21}
\]

This is the dual connection, not the operator obtained by simply applying the covariant \(C_3\) to an invariant vector. The linking duality defining (19) is preserved by the Hasse transport, since the same integral construction preserves \(A,L,U\) and their intersections. Hence the quotient map in (19), interpreted through its canonical linking-dual identification, intertwines the dual successor with (21).

The coefficient of \(t^3\) in \(F(t,q')\) is

\[
f_2(q')=-\frac{S_3(q')-S_1(q')}{3}
=-2q'^2+O(q'^3).
\tag{22}
\]

Coordinate adjoint duality descends to \(D_j^\dagger=D_{-j}\). Thus the weight-two component of \(-K'^\dagger\mathbf1\) is \(-f_2(q')\bar w\), and

\[
\boxed{
[q'^2]\operatorname{pr}_{\widetilde N_2}
\bigl(\nabla'^\vee\mathbf1\bigr)
=2\bar w.
}
\tag{23}
\]

Its pairing with \(\bar w\) is \(2n\in R^\times\). In original coordinates this is sewing degree six and state weight six. Under the original linking normalization \(a\mapsto\nu a\bmod S\), the same detection is

\[
2\nu B(w,w)\equiv\frac{n^2}{6}\pmod S,
\tag{24}
\]

of exact order three. This is a successor-horizontal obstruction, not the selected Lin–Pei value \(\nu d_n\).

If a lift \(s=v_\nu-h\), with arbitrary \(h\in\widehat H_I[[Q]]\), were horizontal for this canonical dual successor, its quotient would force \(\nabla'^\vee\mathbf1=0\), contradicting (23). The same contradiction applies to horizontality modulo original \(I\)-current images, since those images have zero quotient. Allowing nonzero positive-weight sewing-constant terms in \(h\) does not change its prescribed quotient and cannot remove (23).

The result rules out a specific proposed mechanism: obtaining the desired lift by choosing the constant quotient vacuum as a horizontal section for the canonical Cartier successor. It does not rule out an ordinary global Ward-invariant lift whose successor derivative is nonzero.

## Remaining global problem

The quotient now has its actual global current algebra, the complete successor Tate connection, and a detected failure of successor horizontality for the prescribed constant vacuum. A local coordinate-equivariant section is also excluded by (20). These facts retain the Frobenius layer rather than replacing it by a trivial module.

The original task still asks whether the ordinary global connecting class \(\beta_I\) admits a correction in \(H_I\), and whether its full selected nonvacuum pairing cancels. Neither condition includes the stronger horizontal or local-equivariance requirements excluded above. The next construction must use the global outgoing-current relations while allowing a controlled, nonzero successor derivative. No vanishing of \(\beta_I\), no scalar cancellation, and no universal divisibility conclusion is obtained here.

The subsequent [global translation normalization](global-translation-normalization.md) proves that ordinary global Ward invariance alone forces at least one of \(h_0,h_1,h_2\) to have unbounded conformal support. This permits the full \(H_I\) and imposes no successor horizontality; completed corrections remain unresolved.
