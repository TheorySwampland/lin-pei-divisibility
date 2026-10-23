# Induced vacuum kernel

Status: the first relative current homology has an unconditional quotient described by actual auxiliary state-product relations. The construction retains a separate Shapiro comparison defect, so it does not require an unproved integral PBW theorem for the current presentation. The natural scalar augmentation of every kernel relation is killed by the selected linking. Higher state-dependent information and a cyclic structure remain uncomputed. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was read in full. Work over the separated-mark ring

\[
\mathsf S=R[Q]/Q^{n+1}[t,t^{-1},(t-1)^{-1}].
\]

Use the compatible current Lie algebras \(\mathfrak g_1\to\mathfrak g_2\) of [collision expansion](collision-expansion-map.md), retaining separate main and auxiliary actions. Write

\[
M=Q_\nu\otimes_R\mathsf S,
\qquad A^\circ=A_I^\circ\otimes_R\mathsf S,
\qquad A_I^\circ=R\mathbf1\oplus I_{>0}.
\tag{1}
\]

The argument also applies to any main module with the same compatible current action. Old currents act trivially on the auxiliary vacuum. No identification of the displayed current Chevalley complex with the complete derived chiral sewing object is assumed.

For \(a\in I_{>0}\), the actual Cauchy current \(\mathcal D_a\) satisfies

\[
\rho_{\rm aux}(\mathcal D_a)\mathbf1=a.
\tag{2}
\]

It is linear in \(a\), extending weightwise. Denote its main action by \(X_a\). The preceding construction supplies maps \(P\) and \(h_0\) with

\[
d h_0=\operatorname{id}-\iota P,
\qquad
h_0(m\otimes a)=[\mathcal D_a;m\otimes\mathbf1],
\qquad h_0(m\otimes\mathbf1)=0.
\tag{3}
\]

## Universal auxiliary vacuum

Let \(U_i=U_{\mathsf S}(\mathfrak g_i)\), and form the ordinary induced module

\[
N=U_2\otimes_{U_1}\mathsf S,
\qquad v=1\otimes1,
\tag{4}
\]

where \(\mathsf S\) is the trivial \(\mathfrak g_1\)-module. There is a surjective \(\mathfrak g_2\)-module map

\[
p:N\longrightarrow A^\circ,
\qquad p(xv)=\rho_{\rm aux}(x)\mathbf1.
\tag{5}
\]

Surjectivity follows from (2). More strongly, (5) has the explicit \(\mathsf S\)-linear section

\[
s(\mathbf1)=v,
\qquad s(a)=\mathcal D_av\quad(a\in I_{>0}).
\tag{6}
\]

Set \(K=\ker p\). Thus

\[
0\longrightarrow K\longrightarrow N\xrightarrow{p}A^\circ\longrightarrow0
\tag{7}
\]

is split as a sequence of \(\mathsf S\)-modules. The section is not asserted to be a current-module map.

Consequently (7) remains exact after tensoring with the torsion module \(M\), and then with every exterior power of \(\mathfrak g_2\). This conclusion does not require \(N\), \(K\), \(M\), or the current Lie algebra to be flat.

## Exact relation between the two cone constructions

Use homological Chevalley complexes and abbreviate

\[
C_1=C_\bullet(\mathfrak g_1,M),
\quad C_N=C_\bullet(\mathfrak g_2,M\otimes N),
\quad C_A=C_\bullet(\mathfrak g_2,M\otimes A^\circ),
\quad C_K=C_\bullet(\mathfrak g_2,M\otimes K).
\tag{8}
\]

All tensor coefficients carry the diagonal current action. Vacuum insertion factors as

\[
C_1\xrightarrow{j} C_N\xrightarrow{p_*} C_A,
\qquad \iota=p_*j,
\tag{9}
\]

where \(j[J_1,\ldots,J_r;m]=[J_1,\ldots,J_r;m\otimes v]\). The termwise split exact sequence (7) gives

\[
0\longrightarrow C_K\longrightarrow C_N\longrightarrow C_A\longrightarrow0.
\tag{10}
\]

With \(\operatorname{Cone}(f)_r=Y_r\oplus X_{r-1}\) and differential \(d(y,x)=(d y+f x,-d x)\), the mapping-cone triangle for the composite (9) yields

\[
\boxed{
\operatorname{Cone}(j)
\longrightarrow\operatorname{Cone}(\iota)
\longrightarrow C_K[1]
\longrightarrow\operatorname{Cone}(j)[1].
}
\tag{11}
\]

This is an unconditional statement about the chosen current presentation. In particular, replacing \(\operatorname{Cone}(\iota)\) by \(C_K[1]\) requires control of the separately displayed complex \(\operatorname{Cone}(j)\).

Degree-zero Shapiro is already valid without PBW. The integral Hopf tensor identity is

\[
U_2\otimes_{U_1}M\xrightarrow{\sim}M\otimes N,
\qquad
x\otimes m\longmapsto\sum x_{(1)}m\otimes x_{(2)}v.
\tag{12}
\]

Its inverse is \(m\otimes xv\mapsto\sum x_{(2)}\otimes S(x_{(1)})m\), using the enveloping-algebra antipode \(S(J)=-J\). These are balanced inverse maps by the Hopf identities; they do not use linear independence of PBW monomials. Taking ordinary coinvariants in (12) gives

\[
H_0(C_N)\cong\mathsf S\otimes_{U_1}M=H_0(C_1),
\tag{13}
\]

with \(H_0(j)\) the displayed isomorphism. Hence (11) gives the exact sequence

\[
\boxed{
H_1\operatorname{Cone}(j)
\longrightarrow H_1\operatorname{Cone}(\iota)
\longrightarrow (M\otimes K)_{\mathfrak g_2}
\longrightarrow0.
}
\tag{14}
\]

Thus the universal vacuum relation kernel is a computable quotient of the first relative current homology even before a higher Shapiro comparison is proved. The previously established injectivity of \(H_r(\iota)\) identifies the middle group with \(\operatorname{coker}(H_1(C_1)\to H_1(C_A))\), but does not remove the left term of (14).

## Actual state-product relation

The kernel \(K\) is generated as a \(U_2\)-module by

\[
\boxed{
r(J,a)=J s(a)-s\bigl(\rho_{\rm aux}(J)a\bigr),
\qquad J\in\mathfrak g_2,\ a\in A^\circ.
}
\tag{15}
\]

Indeed, these expressions lie in \(K\). After imposing them, the image of \(s(A^\circ)\) is current-stable and contains the cyclic generator \(v\), so it spans the quotient of \(N\). The maps induced by \(s\) and \(p\) are then inverse current-module maps. This proves the generation statement directly.

For positive \(a,b\in I\), put

\[
c=\rho_{\rm aux}(\mathcal D_b)a=c_0\mathbf1+c_+.
\]

The first quadratic state-product relation is

\[
\boxed{
r(\mathcal D_b,a)
=\bigl(\mathcal D_b\mathcal D_a-\mathcal D_{c_+}-c_0\bigr)v.
}
\tag{16}
\]

Here \(c\) is the actual finite auxiliary action, including its \(b_{-1}a\) term and all singular products selected by the Cauchy coefficient. Formula (16) imposes that actual state product; it is not merely the enveloping-algebra commutator relation. For a general current \(J\), the relation \(r(J,\mathbf1)\) can already have word length one. Such relations retain extra vacuum stabilizers and translation defects; they are not silently discarded by beginning with the quadratic list.

The connecting map in (14) is explicit. For any \(c\in(C_A)_1\), define the genuine cone cycle

\[
\kappa(c)=\bigl(c-h_0dc,-Pdc\bigr).
\tag{17}
\]

Equation (3) proves that its cone differential is zero. Lift its first component to \(C_N\) using (6) on its coefficient states. The degree-zero boundary of that lift, together with its old coefficient, belongs to \(M\otimes K\). For an elementary chain this gives

\[
\boxed{
[\kappa([J;m\otimes a])]
\longmapsto[m\otimes r(J,a)]
\quad\text{in }(M\otimes K)_{\mathfrak g_2}.
}
\tag{18}
\]

For example, with \(J=\mathcal D_b\) and \(c=c_0\mathbf1+c_+\) as above, the lifted boundary contains \(m\otimes(\mathcal D_b\mathcal D_a-\mathcal D_{c_+})v\). The main-action terms cancel against the old component \(-Pdc\), leaving precisely the additional scalar term \(-c_0m\otimes v\) in (16). This verifies (18) without dividing an integer or assuming that a zero-vacuum current is a boundary.

## What a higher Shapiro theorem would require

A sufficient route to \(\operatorname{Cone}(j)\simeq0\) is to establish both of the following statements for the actual integral presentation.

* The two Chevalley complexes calculate the corresponding enveloping-algebra derived coinvariants.
* \(U_2\) is flat as a right \(U_1\)-module, so that ordinary induction agrees with derived induction on \(M\).

For example, these statements follow if \(\mathfrak g_1\) and an \(\mathsf S\)-linear complement in \(\mathfrak g_2\) have ordered free bases. Integral PBW then gives the ordered complementary monomials as a right \(U_1\)-basis of \(U_2\). The PBW filtration identifies the associated graded Chevalley resolution with the ordinary polynomial Koszul resolution. The latter is exact over any commutative coefficient ring, including residue characteristics two and three. The ungraded free-module form of PBW requires no inversion of these primes; see [May, Theorem 2.3](https://www.math.uchicago.edu/~may/TQFT/HopfAll.pdf).

Under those verified hypotheses, (11) becomes

\[
\operatorname{Cone}(\iota)\simeq C_K[1],
\qquad
H_1\operatorname{Cone}(\iota)\cong(M\otimes K)_{\mathfrak g_2}.
\tag{19}
\]

No such freeness or flatness has been proved here for the actual current quotient. In particular, a quotient by ordinary translation relations can retain residue-characteristic torsion; the existing [Hasse-translation comparison](integral-derived-sewing.md) records precisely why a characteristic-zero replacement is inadequate. Formula (14), not the unconditional use of (19), is the conclusion available without further presentation control.

There is also an always-defined associative derived formulation. Put

\[
\mathcal K_M=\operatorname{fib}\!\left(
U_2\otimes_{U_1}^{\mathbf L}M
\longrightarrow M\otimes A^\circ
\right),
\tag{20}
\]

where the map is the derived induction map followed by (12) and \(\operatorname{id}\otimes p\). Associativity of derived tensor gives

\[
\operatorname{Cone}\!\left(
\mathsf S\otimes_{U_1}^{\mathbf L}M
\longrightarrow
\mathsf S\otimes_{U_2}^{\mathbf L}(M\otimes A^\circ)
\right)
\simeq
\bigl(\mathsf S\otimes_{U_2}^{\mathbf L}\mathcal K_M\bigr)[1].
\tag{21}
\]

When right flatness is absent, \(\mathcal K_M\) retains the higher induction groups \(\operatorname{Tor}^{U_1}_j(U_2,M)\). Equation (21) is therefore not a reason to erase the defect in (11), or to identify associative derived coinvariants with the native integral chiral object.

## Scalar augmentation and selected linking

The enveloping-algebra augmentation defines a current-invariant map

\[
\alpha:N\longrightarrow\mathsf S,
\qquad\alpha(xv)=\epsilon_{U_2}(x).
\tag{22}
\]

Every nonempty word of \(I\)-labelled currents sends the auxiliary vacuum into \(I\otimes_R\mathsf S\). Therefore

\[
p(xv)-\alpha(xv)\mathbf1\in I\otimes_R\mathsf S,
\]

and \(p(k)=0\) implies

\[
\boxed{\alpha(K)\subseteq I_0\otimes_R\mathsf S.}
\tag{23}
\]

On the actual quadratic relation,

\[
\alpha\bigl(r(\mathcal D_b,a)\bigr)
=-\operatorname{pr}_0\bigl(\rho_{\rm aux}(\mathcal D_b)a\bigr)
=-c_0.
\tag{24}
\]

This keeps the actual scalar state product. Since \(U_0=R\mathbf1\), the selected data satisfy

\[
I_0=R\cap\nu^{-1}R,
\qquad\varepsilon(m)=\nu m_0\bmod R.
\tag{25}
\]

Combining (23) and (25) gives, coefficientwise over the sewing ring,

\[
\boxed{
\varepsilon\bigl(\alpha(k)m\bigr)=0
\quad(k\in K,\ m\in Q_\nu).
}
\tag{26}
\]

Thus the augmentation of every universal state-product relation is invisible to the selected scalar linking even before taking relative homology. This does not say that the relation itself is zero in \((M\otimes K)_{\mathfrak g_2}\), that the full linking functional is current-invariant, or that the Shapiro defect vanishes.

The construction supplies an actual first relative state-product class and an exact comparison sequence. It also rules out obtaining a new selected correction solely by applying the ordinary augmentation to that class. A useful higher correction must retain non-scalar state data, control the comparison defect, and supply a cyclic operator compatible with the native sewing object. The induced module and its Chevalley cone alone provide no such cyclic operator or holomorphic cancellation.

The subsequent [symmetric cyclic sewing calculation](symmetric-cyclic-sewing.md) constructs a canonical coalgebra detector on \(K\) and computes its state-dependent conformal contraction. The [cotangent cyclic tensor](cotangent-cyclic-tensor.md) supplies an actual integral cyclic three-input pairing retaining \(nd_n\), together with a local chiral residue homotopy from an ordered product to its collision state. These local constructions retain the Shapiro defect in (14); their global Ward and native sewing comparison remains open. The normalized pairing also has an explicit row-integrality obstruction and requires additional normalization control when \(n\) is not locally invertible. No global cyclic enhancement or selected vanishing is inferred.
