# Canonical colored return homotopy

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The actual canonical creation and annihilation paths give a Hochschild homotopy transporting the logarithmic color class between the critical grade and the grade-two reference. At the relevant even dyadic weight, the quotient reference is zero, so this is an explicit physical operator-bar filler of the critical logarithmic class. The full scalar connecting cycle and its first cyclic layer can be carried through the same homotopy. This does not preserve a nonzero absolute selected trace: its normalization defect is exactly the original phase. In a native collision interpretation, the actual fused state and the free dual-color lift remain, so the operator-bar filler is not yet a native collision filler.

## An actual canonical path boundary

Retain the conformal-line branch

\[
V_2=K\omega,\qquad n\ge3,\qquad
H=A_2=R\omega,\qquad P=A_n,
\qquad \nu=n/12=\kappa/m.
\tag{1}
\]

Here \(\kappa\) is a local unit and \(m\in\{2,3,4\}\) is the selected denominator. Let \(p_i\in P,w_i\in U_n=P^*\) be dual bases. The [canonical colored paths](canonical-mode-coevaluation.md#the-dual-color-gives-the-canonical-return) are

\[
a_i=B_{p_i}:H\longrightarrow P,
\qquad
b_i=\widehat B_{w_i}^{\dagger}:P\longrightarrow\epsilon U_2.
\tag{2}
\]

Their compositions are literal mode compositions. When the first factor acts on the dual module, write it as \(a_i^U\). With the original allowed scalar \(\lambda\), put

\[
s=\lambda\sum_i a_i^U b_i
=\lambda\nu\epsilon\iota_P,
\]
\[
r_H=\lambda\sum_i b_i a_i,
\qquad r_H(\omega)=\lambda\nu d_n\epsilon\omega.
\tag{3}
\]

The two operators live on different grade objects, and both retain one dual color. Their equality of generic traces is \(\lambda\nu d_n\), without a rank square or Gram factor.

In the actual one-color categorical Hochschild bar, the finite chain

\[
\boxed{q=\lambda\sum_i a_i[b_i]}
\tag{4}
\]

has the exact boundary

\[
\boxed{bq=s-r_H.}
\tag{5}
\]

The endpoint face at \(P\) is \(a_i^Ub_i\); the endpoint at \(H\) is \(-b_i a_i\). This is a genuine two-grade relation. No intermediate object is contracted, no matrix row is saturated, and the old source has not been identified with \(H\).

The same relation holds after passage to the actual quotient color \(M=U/C\), because \(C\) is stable under the ordinary mode actions. It also holds on a fixed free lift with its coefficient relation retained. These two presentations must not be confused when using their pairings.

## The first Connes class has an explicit transport

Let \(S\) be the nodal scalar algebra and \(g=1+(t-1)e\) its prescribed unit. Denote its leading logarithmic Hochschild cycle by

\[
\ell_g=g^{-1}[g]\in C_1(S/R).
\tag{6}
\]

Use the integral Hochschild shuffle product with the central scalar algebra. Since \(b\ell_g=0\), the actual two-chain

\[
Q_g=q\mathbin{\operatorname{sh}}\ell_g
\]

satisfies

\[
bQ_g=(s-r_H)\mathbin{\operatorname{sh}}\ell_g.
\tag{7}
\]

Applying the actual Connes operator gives the explicit three-chain

\[
\boxed{F_g=-B Q_g,\qquad
bF_g=B\bigl((s-r_H)\mathbin{\operatorname{sh}}\ell_g\bigr).}
\tag{8}
\]

This follows from \(bB=-Bb\). It is a chain identity with coefficient one, not an argument from matching scalar residues. It transports precisely the first logarithmic color obstruction between the two actual grade corners.

One may replace \(\ell_g\) in (7)–(8) by the prescribed leading one-bar

\[
x_{m,1}=g^{-1}[g]-(e^m/t)[t].
\tag{9}
\]

Its Hochschild boundary is zero integrally. The same formulas then retain the interpolation term instead of replacing the prescribed node by a different logarithmic class.

If the reference image is nonzero, (8) transports the obstruction rather than eliminating it. In particular, for local-unit \(n\), the quotient reference coefficient has exact order \(m\), and the vertical residue of its Connes class is the nonzero selected coefficient whenever \(\mu\ne0\). The return homotopy does not remove that residue.

## The even dyadic quotient supplies an actual operator-bar filler

The [actual reference quotient](old-mode-transgression.md#the-actual-grade-two-reference-quotient) has

\[
C_2=L_2\cap n^{-2}R\omega.
\tag{10}
\]

At the relevant even dyadic weight, \(v_2(n)=1\), it contains \(\nu\omega\). Thus every summand \(b_i a_i\) in (3) has zero image in the quotient reference color, and

\[
\boxed{\bar r_H=0,\qquad b\bar q=\bar s.}
\tag{11}
\]

Consequently (8) is a genuine integral operator-bar filler:

\[
\boxed{
b\bigl(-B(\bar q\mathbin{\operatorname{sh}}x_{m,1})\bigr)
=B(\bar s\mathbin{\operatorname{sh}}x_{m,1}).
}
\tag{12}
\]

This answers a narrower part of the attachment problem positively. The image of the critical logarithmic color class can be removed in this actual quotient mode bar. The mechanism is the canonical return path and the known state quotient, not a new scalar carrier.

Its domain is substantive. The original collision construction keeps a free \(U\)-color in integrated and auxiliary positions, while the main color is \(M\). Formula (11) uses the quotient-color version in the reference corner. In the free dual-color model, \(r_H\) is still the nonzero map in (3). Thus (12) does not silently identify those two native state domains.

One can retain that difference with the actual coefficient relation. In a resolution of the faithful reference operator quotient, let \(h_H\) represent the returning map \(r_H\) with output in \(C_2\), so its internal boundary is \(\partial h_H=r_H\). Then, with total Hochschild/internal differential \(d\),

\[
\boxed{k=q+h_H,\qquad |k|=1,\qquad dk=s.}
\tag{13}
\]

This is a resolution of the actual zero action on the quotient coefficient. It does not assert that every operator with output in \(C_2\) is a word with a literal \(C\)-label. That distinction is essential for the native lift and for trace descent; it is calculated in [the word-trace note](lattice-word-trace.md).

## The complete scalar connecting relation can be retained

Let \(\widetilde X,U_m,Y_m^{\rm full}\) be the actual integral scalar cover-deck chains with

\[
D\widetilde X=mU_m,
\qquad DU_m=0,
\qquad U_m=uY_m^{\rm full},
\qquad DY_m^{\rm full}=0.
\tag{14}
\]

The equality includes the deck component. On the operator/scalar tensor product use the integral shuffle/cyclic-shuffle map \(\star\); its differential is the total Leibniz differential. From (5),

\[
\boxed{
D(q\star\widetilde X)
=(s-r_H)\star\widetilde X
+uBq\star\widetilde X-mq\star U_m.
}
\tag{15}
\]

Every term has been retained. In particular \(q\star\widetilde X\) is not claimed to be a relation homotopy after simply suppressing its color or coefficient Bockstein term.

At the first cyclic truncation, the same actual path gives

\[
\boxed{
D(q\star U_m)=(s-r_H)\star U_m\pmod{u^2}.
}
\tag{16}
\]

Its omitted term is exactly \(uBq\star U_m=u^2Bq\star Y_m^{\rm full}\), which is zero at the stated truncation. Thus the degree-two selected source map, written using \(U_m[2]\), can be transported from the reference corner to the critical corner by the explicit degree-three homotopy \((q\star U_m)[2]\).

For precision, if the reference free source map has images \(z_H\) and \(v_H\) with \(Dv_H=m^2z_H\), then the critical images are

\[
\boxed{
z_P=z_H+D(q\star U_m),
\qquad
v_P=v_H+m^2(q\star U_m).
}
\tag{17}
\]

These are homotopic maps from the original resolution \(s_3\mapsto m^2s_2\), shifted as in [the physical source construction](physical-colored-source-resolution.md). The original \(\Gamma\) stays in degree two. Formula (15) records why this first-jet homotopy is not already an identification of the prescribed full Tor connecting cycle.

In the even dyadic quotient, or in its resolution (13), equations (14) give the stronger first-jet identity

\[
\boxed{D(k\star U_m)=s\star U_m\pmod{u^2}.}
\tag{18}
\]

The critical selected image is therefore a boundary in that physical bar. The full lift still has the exact formula

\[
\boxed{
D(k\star\widetilde X)
=s\star\widetilde X+uBk\star\widetilde X-mk\star U_m.
}
\tag{19}
\]

This is an exact negative cyclic chain with the indicated leading logarithmic term. It supplies actual higher corrections in the enlarged operator resolution, rather than declaring the former color obstruction zero. Those corrections use the coefficient relation \(h_H\) and the selected return path, so their pairing is the next issue.

## The normalization cost is the full selected phase

On the free canonical reference path, the prescribed fractional coefficient trace is

\[
\tau(r_H)=\lambda\nu d_n=\mu\pmod R.
\tag{20}
\]

In (13), however, \(r_H\) is the boundary of \(h_H\). A closed trace on the enlarged reference resolution with these values would have to give

\[
0=\tau(\partial h_H)=\mu.
\tag{21}
\]

Equivalently, a closed secondary cochain on the first-jet critical target assigning the original normalization to \(s\star U_m[2]\) must vanish on (18), and hence requires \(\mu=0\). This is an exact extension obstruction, not a proof that the required cochain exists.

The two possibilities must therefore be kept separate. Formula (12) genuinely fills the operator image in the quotient-color bar. Formula (20) is the original free-source normalization. A nonzero selected phase cannot satisfy both as values of one closed absolute trace without additional relative data. Keeping a source-relative period can retain the number, but does not establish its arithmetic cancellation or remove the original Tor source.

For local-unit \(n\), the same return mechanism admits a reference relation \(h_H\) precisely when \(\lambda\nu d_n\omega\in C_2=R\omega\), namely when \(\mu=0\). Thus this particular sufficient bar filler does not avoid the arithmetic question in that branch. Additional mode channels could furnish other relations, but their compatibility with the trace must be established rather than inferred from the existence of more operators.

The [full mode-trace calculation](lattice-word-trace.md) makes this restriction concrete. If a chosen larger one-color operator quotient admits a cyclic coefficient trace with the prescribed value, an explicit Hochschild two-cocycle still evaluates the logarithmic color class to \(\mu\). Conversely, trace descent through the actual \(C\)-label or faithful-operator kernel is not automatic. The latter kernel can contain an actual colored rank-one word with zero quotient action and nonintegral generic trace. Thus a filler obtained by that quotient can remove exactly the normalization one wanted to preserve.

## A native collision keeps the fused state

The path relation (5) uses actual operators, but interpreting its bar boundary as a native collision requires all OPE faces. Each finite word commutator can be expanded integrally using the actual mode identity

\[
[a_r,b_s]
=\sum_{j\ge0}\binom rj(a_jb)_{r+s-j}
\tag{22}
\]

and the ordinary word Leibniz rule. On a fixed finite horizon the acting sums are finite. With one dual input, every fused state still has exactly one dual color. If that input lies in \(C\), the fused states remain in \(C\), by the actual module ideal property.

Applied to (4), this gives a specified finite fused operator, call it \(\rho_{\rm can}\), with action

\[
\boxed{\rho_{\rm can}=s-r_H}
\tag{23}
\]

on the retained two-grade channel. It is not set to zero. A native two-current relation contains its marked action faces together with the face labelled by this fused commutator. The Hochschild relation (5) fills the difference of the compositions in the associative model; it does not independently contract that native fused face.

In particular, after the even dyadic reference quotient, the fused operator acts as \(s\). It carries the same selected free trace as (20). Thus (12) identifies a genuine operator-bar filler and at the same time locates the native face which a normalization-preserving collision comparison must handle. The ordinary mode identities and the finite-mode higher compression homotopies do not discard this state-product term.

The new [old-collision transgression](old-collision-lift-transgression.md) supplies actual scalar-path and old-dual-current relations, including their lift periods. Those relations are additional genuine source data. To complete the attachment, their images must fill the fused face in (23), or give a compatible homotopy for it, while retaining the free \(C\to U\) relation used in (13). No such identification is asserted by the return calculation alone.

## The original root kernel is not quotiented away

The scalar-current denominator is still the original \(d\), distinct from the cyclic parameter and from a reference output quotient. Its complete coefficient resolution is \(Q_M=(C\to U)\). For \(\bar v\in M[d]\), with \(dv=c\in C\), the actual root Tor cycle remains

\[
(c,-v)\in\operatorname{Cone}(d:Q_M\to Q_M)_1.
\tag{24}
\]

All canonical path maps are defined on the free state inputs and commute with multiplication by \(d\). Their induced maps therefore retain this full cone and its displayed relation. Passing to a faithful reference operator quotient can kill its image, but does not prove that the original cycle was zero or prescribe root rotation on it.

The same caution applies to (18): the first-jet critical image becoming a bar boundary is not a contraction of the original native cofiber. Its free Tor relation still has to match (15), the native fused face (23), and the old lift periods. Those are precisely the data lost if the zero reference action is treated as a complete native comparison.

The new actual relation is therefore (5), with its explicit logarithmic filler (8), even dyadic quotient filler (12), and full connecting formulas (15)–(19). It removes the operator obstruction in a specified quotient while exposing its exact normalization and native fused-face cost. A relation removing those remaining faces while preserving the selected secondary trace has not been constructed, so the Lin–Pei conclusion is not inferred.
