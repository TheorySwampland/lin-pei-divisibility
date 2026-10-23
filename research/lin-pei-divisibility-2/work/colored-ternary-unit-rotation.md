# Colored ternary unit rotation

The colored primitive has a genuine global degree-three continuation. Its extra auxiliary face is essential: a unit in the middle position produces the exact cancellation \(-\mathcal G+F-H\otimes H=0\). All three unit placements therefore cancel their faces that remove the inserted unit. This does not construct a Connes operator. The primitive's scalar-state slot carries a logarithmic differential with two nonzero residues, so it is not a constant geometric vacuum degeneracy. A state-only normalized bar model discards that information. Written 2026-10-23.

## Scope

The [entry](../ENTRY.md) was reread in full. Keep the actual one-color enlargement of [the colored primitive](colored-unit-current-primitive.md):

\[
J=I\oplus\epsilon U,\qquad
W_{\rm main}=A\oplus\epsilon M,\qquad
W_{\rm aux}=A_I^\circ\oplus\epsilon U,
\]
\[
M=U/C,\qquad A_I^\circ=R\mathbf1+I,
\qquad I_0=dR\mathbf1.
\tag{1}
\]

Exactly one dual color may occur among the moving fields and coefficient states. All coordinate changes, node-branch faces, and forward sewing are retained as in the existing global collision calculation.

Use the abbreviated kernels

\[
H(x)=Z(x/t)-Z(x),\qquad
K(x,y)=Z(x/y)-Z(x)+Z(y)-Z(t),
\]
\[
F(x,y)=K(x,y)H(y),\qquad
S(x,y)=H(x)H(y),
\]
\[
\mathcal G(x,y)=F(x,y)-S(x,y).
\tag{2}
\]

Thus \(K\) in this note is the normalized \(K_t\), not the unnormalized triangle kernel of [the Tate calculation](tate-cyclic-kernel.md). The two-field chain \(\mathcal P(v)\) has labels \((d\mathbf1,\epsilon v)\), vacuum coefficient states, and kernel \(\mathcal G\). For \(v\in U_k\), its already established boundary is

\[
d\mathcal P(v)=\sigma_{\rm main}(\bar v)+i\Omega(v),
\qquad
\Omega(v)=-[E_d;\epsilon(T+k)\bar v].
\tag{3}
\]

## The degree-three continuation

The actual global coefficient extending (2) is

\[
\boxed{
\Gamma(x,y,z)=K(x,y)\mathcal G(y,z)
=K(x,y)\bigl(K(y,z)-H(y)\bigr)H(z).
}
\tag{4}
\]

It is the difference of the rooted three-field kernel and \(F(x,y)H(z)\). Hence it is integral and elliptic in every moving variable and has the controlled node charts of those products. Its moving collision poles are \(x=y\) and \(y=z\); the nonadjacent \(x=z\) OPE still has its regular-coefficient faces.

Let \(\mathcal R_{c,b,a}(u)\) be the three-field chain with (4), field weights \((h,k,\ell)\), main coefficient \(u\), and auxiliary vacuum. Write \(\mathcal T_{b,a}(f;u\otimes v)\) for a two-field chain with displayed coefficient \(f\), including the usual state-weight frames and coordinate transport. The following coefficient families give every face:

\[
U^1_r(y,z)=L_{h,r}(y)\mathcal G(y,z),
\]
\[
U^2_r(x,z)=H(z)[s^r](1+s)^{k-1}
K(x,1+s)\bigl(K(1+s,z)-H(1+s)\bigr),
\]
\[
U^3_r(x,y)=K(x,y)[s^r](1+s)^{\ell-1}
\mathcal G(y,1+s),
\tag{5}
\]

where \(L_{h,r}\) and \(C_{h,j}\) are the existing binary coefficient families. The diagonal families are

\[
V^{12}_j(y,z)=C_{h,j}(y)\mathcal G(y,z),
\]
\[
V^{23}_j(x,z)=H(z)[s^j](1+s)^{k-1}
K(x,z(1+s))
\bigl(K(z(1+s),z)-H(z(1+s))\bigr),
\]
\[
V^{13}_j(y,z)=\mathcal G(y,z)[s^j](1+s)^{h-1}
K(z(1+s),y).
\tag{6}
\]

In the same orientation as [the ternary calculation](ternary-collision-kernel.md), the complete boundary is

\[
\boxed{
\begin{aligned}
d\mathcal R_{c,b,a}(u)
={}&-\mathcal T_{c,a}(S;u\otimes b)\\
&-\sum_r\mathcal T_{b,a}(U^1_r;c_ru\otimes\mathbf1)\\
&+\sum_r\mathcal T_{c,a}(U^2_r;b_ru\otimes\mathbf1)\\
&-\sum_r\mathcal T_{c,b}(U^3_r;a_ru\otimes\mathbf1)\\
&-\sum_j\mathcal T_{c_jb,a}(V^{12}_j;u\otimes\mathbf1)\\
&+\sum_j\mathcal T_{c,b_ja}(V^{23}_j;u\otimes\mathbf1)\\
&-\sum_j\mathcal T_{b,c_ja}(V^{13}_j;u\otimes\mathbf1).
\end{aligned}
}
\tag{7}
\]

The main coefficient families start at \(-1,0,-2\), respectively; the diagonal families start at \(-1,-1,0\). Their upper bounds are the usual finite conformal-weight bounds. The absence of a negative-power middle-main coefficient follows from

\[
K(1+s,z)-H(1+s)=O(s),
\qquad K(x,1+s)=s^{-1}+O(1).
\tag{8}
\]

It does not discard the nonnegative middle-main modes on a general coefficient state. On the vacuum those modes vanish by creation. The lowest last-main coefficients are

\[
\boxed{
U^3_{-2}=-K(x,y),\qquad
U^3_{-1}=F(x,y)-\ell K(x,y).
}
\tag{9}
\]

There is exactly one auxiliary-vacuum face. At \(y=t\), the term \(-H(y)\) has residue \(-1\), while \(K(x,t)=H(x)\); the resulting coefficient is \(-S(x,z)\), giving the first line of (7). At \(z=t\), the zero \(K(y,t)-H(y)=0\) cancels the pole of \(H(z)\). The first variable is regular at its auxiliary mark. These facts explain why the auxiliary face differs from the root-last face of the older ternary kernel.

Formula (7) follows directly by the same nested residues as the earlier global formula. The Jacobi identity and the paired node faces give \(d^2=0\). No scalar grade projection or omission of a regular OPE face is used.

## Every unit placement

Take \(q\mathbf1\in I_0\). The following table lists all faces of (7) that remove that unit field; all other faces retain it as a moving label.

| Unit position | Faces that remove it | Sum |
|---|---|---|
| First, \(c=q\mathbf1\) | Main first: \(+q\mathcal T_{b,a}(\mathcal G)\); diagonal \(12\): \(-q\mathcal T_{b,a}(\mathcal G)\) | \(0\) |
| Middle, \(b=q\mathbf1\) | Diagonal \(12\): \(-q\mathcal T_{c,a}(\mathcal G)\); diagonal \(23\): \(+q\mathcal T_{c,a}(F)\); auxiliary middle: \(-q\mathcal T_{c,a}(S)\) | \(q(-\mathcal G+F-S)=0\) |
| Last, \(a=q\mathbf1\) | Main last: \(-q\mathcal T_{c,b}(F)\); diagonal \(23\): \(+q\mathcal T_{c,b}(F)\) | \(0\) |

The middle-main unit face is zero by (8); the last-main unit face uses \(\ell=0\) in (9). The nonadjacent unit products are zero because its coefficient family starts at mode zero. The last auxiliary face is zero for the reason following (9).

Consequently the canonical extra Cauchy field does not create an uncancelled copy of \(\mathcal P(v)\). In particular, treating the auxiliary-middle face as zero would produce a false unit homotopy. The cancellation is valid for every allowed \(q\), including \(q=d\), without introducing an allowed current labelled by \(\mathbf1\).

There is a useful specialization with vacuum coefficients and labels \((q\mathbf1,d\mathbf1,\epsilon v)\). Write \(\mathcal P_q(v)\) for the two-field chain with labels \((q\mathbf1,\epsilon v)\) and coefficient \(\mathcal G\). Formula (7) becomes

\[
\boxed{
\begin{aligned}
d\mathcal R_{q\mathbf1,d\mathbf1,\epsilon v}(\mathbf1)
={}&d\,\mathcal P_q(v)\\
&-\mathcal T_{q\mathbf1,d\mathbf1}
(F;\epsilon\bar v\otimes\mathbf1)\\
&+\mathcal T_{q\mathbf1,d\mathbf1}
(K;\epsilon(T+k)\bar v\otimes\mathbf1).
\end{aligned}
}
\tag{10}
\]

Here the chain differential is on the left, and the scalar \(d\) on the right is the generator of \(I_0\). The first-main and first-diagonal faces have already cancelled; the auxiliary-middle and second-diagonal faces combine into \(d\mathcal P_q(v)\). The remaining two terms are genuine two-unit-field chains. An allowed label \(d\mathbf1\) cannot be factored as \(d\) times an allowed \(\mathbf1\)-label to erase those terms. Formula (10) gives an additional actual relation, not a claimed formula for \(B\mathcal P(v)\).

## The selected degree-two period

Suppose \(d\bar v=0\), as for the selected endpoint. Define the actual chains

\[
\mathcal Z_{q,d}(v)
=\mathcal T_{q\mathbf1,d\mathbf1}
(F;\epsilon\bar v\otimes\mathbf1),
\qquad
\mathcal O_{q,d}(v)
=\mathcal T_{q\mathbf1,d\mathbf1}
(K;\epsilon(T+k)\bar v\otimes\mathbf1).
\tag{10a}
\]

The second chain is an old collision chain: its scalar coefficient has no auxiliary pole and both moving labels lie in \(I\). It has a diagonal pole, so it is not automatically a degree-two chain of the original Chevalley source. The relative statement below explicitly adjoins this old collision generator to that source. Applying the full binary formula gives

\[
d_{\rm coll}\mathcal Z_{q,d}(v)
=d\,\sigma_q(\bar v)=0,
\]
\[
d_{\rm coll}\mathcal O_{q,d}(v)
=[E_{qd};\epsilon(T+k)\bar v]=0.
\tag{10b}
\]

For the second equality, the first-main, last-main, and diagonal contributions are respectively \(qE_d\), \(dE_q\), and \(-E_{qd}\), leaving \(E_{qd}\). Since \(q\in dR\), its coefficient on the basis current \(E_d\) kills \((T+k)\bar v\). Thus no unit-labelled field has been discarded to obtain either cycle.

Moreover \(dv\in C\), so \(\mathcal P_q(dv)=d\mathcal P_q(v)\) is precisely one of the lift-change cycles of the colored primitive. In the cone with this specified old collision generator, using the convention \(\partial(y,x)=(dy+ix,-dx)\), equation (10) gives

\[
\boxed{
\partial\bigl(\mathcal R_{q\mathbf1,d\mathbf1,\epsilon v},
-\mathcal O_{q,d}(v)\bigr)
=\bigl(\mathcal P_q(dv)-\mathcal Z_{q,d}(v),0\bigr).
}
\tag{10c}
\]

Hence the relative two-unit-field class \([\mathcal Z_{q,d}(v)]\) is exactly the displayed lift period \([\mathcal P_q(dv)]\) in that enlarged cone. In the specified quotient with \(\epsilon M\) in all dual positions, the latter chain is zero, and (10c) supplies an explicit relative primitive for \(\mathcal Z_{q,d}(\bar v)\). In the integral-lift construction it retains the actual cycle \(\mathcal P_q(dv)\). This is additional concrete higher data for a prospective cyclic comparison; identifying \(\mathcal Z_{q,d}\) with a Connes image still requires that comparison.

## The root rotation

The three scalar coefficients obtained by moving the distinguished auxiliary root are

\[
\Gamma_0=K(x,y)\mathcal G(y,z),\quad
\Gamma_1=K(y,z)\mathcal G(z,x),\quad
\Gamma_2=K(z,x)\mathcal G(x,y).
\tag{11}
\]

For the sum of these coefficients, the residues in the three auxiliary variables are, before the alternating action signs,

\[
\boxed{
\operatorname{Res}_{x=t}(\Gamma_0+\Gamma_1+\Gamma_2)\frac{dx}{x}
=-H(y)H(z),
}
\tag{12}
\]

and its two cyclic relabelings. In each variable only one of the three terms contributes. Thus root rotation leaves three specified product-kernel auxiliary faces, as well as all the rotated main and collision families from (5)–(7). A sum of the three scalar coefficients does not eliminate those faces.

Moving-variable permutation is available on the global configuration diagram, but it is not the Hochschild cyclic operation that rotates a coefficient-module input into the moving-field list. The latter requires a compatible operation on that coefficient module and its root. In particular, the two modules in (1) use different dual quotients. The actual maps in (11) therefore provide root comparison data; they do not, on their own, give cyclic face identities or a Connes operator.

## What unit normalization retains

At fixed \(y\), the first variable of \(\mathcal P(v)\) carries the differential

\[
\beta_{y,t}(x)=
\bigl(Z(x/y)-Z(x/t)+Z(y)-Z(t)\bigr)\frac{dx}{x}.
\tag{13}
\]

Its residues are

\[
\operatorname{Res}_{x=y}\beta_{y,t}=1,
\qquad
\operatorname{Res}_{x=t}\beta_{y,t}=-1,
\qquad
\operatorname{Res}_{x=1}\beta_{y,t}=0.
\tag{14}
\]

The actual unit-labelled factor is \(d\mathbf1\) times this differential, and the remaining coefficient is \(H(y)\). At the nodal value \(Q=0\), the calculation is especially transparent:

\[
\boxed{
\beta_{y,t}(x)
=d_x\log\frac{x-y}{x-t}
+\bigl(Z(y,0)-Z(t,0)\bigr)\frac{dx}{x}.
}
\tag{15}
\]

Equation (15) is an equality of rational differentials; it does not introduce an integral logarithm. Its first summand is the logarithmic form of the displayed invertible rational function.

A constant vacuum insertion has no such fiber residues. Therefore state equality to a scalar multiple of the vacuum is not sufficient to identify (13) with a geometric degeneracy. A proposed normalized comparison that kills all moving scalar-state labels would also kill these logarithmic classes. In that quotient, (3) would force the corresponding image of \(\sigma_{\rm main}+i\Omega\) to vanish; preservation of the selected normalized pairing would then be an additional assertion, not a consequence of normalization.

There is a separate, exact statement for an ordinary normalized Hochschild complex. If one forgets (13) and represents the relevant input merely by a state word with \(d\mathbf1\) in a barred slot, that word is zero because \(d\mathbf1\in R\mathbf1\). Moreover a word whose unbarred slot is the unit has zero normalized \(B\)-image: every cyclic summand of \(B\) then has that unit in a barred slot. These statements apply to that state-only model. They do not calculate \(B\mathcal P(v)\) in a global geometric cyclic model, because (13) and the faces (7) have not been represented by such a model.

The arithmetic lattice requires care as well. Formal unitization \(J^+=R e\oplus J\) preserves the internal state \(d\mathbf1\) as distinct from \(de\). Its map to an actual unital ambient state algebra imposes the relation \(d\mathbf1-de=0\). Thus a formal unitization can preserve a barred generator that the actual vacuum normalization kills. In the torsion-colored domain, tensoring the latter comparison can introduce a kernel; one cannot assume it is an integral equivalence. Conversely, adjoining all actual unit-labelled meromorphic currents enlarges the original lattice \(I_0\), which the preceding formulas have deliberately retained.

## Minimal comparison still needed

The new calculation identifies concrete requirements for a genuine cyclic lift.

* The coefficient carrier must support rotation of a marked coefficient into a moving field, including its actual coordinate transport. One direct algebraic way to remove the dual-module mismatch is to use \(\epsilon M\) at both marked modules and in moving fields. This is the already specified quotient construction, and it does not automatically inherit the original fractional pairing or its lift periods.
* The unit operation must distinguish constant vacuum degeneracies from logarithmic geometric classes such as (13). A function-bar or another genuine geometric cyclic construction may supply this distinction; a state-only bar construction does not.
* The cyclic face comparison must include the auxiliary product faces (12), the Hasse coefficient families (5)–(6), and the paired node contributions. The ordinary Cauchy-root insertion has the cancellations in the table, so it cannot simply be declared to be the extra degeneracy used in Connes's formula.
* A relative mixed-complex comparison must also specify the cyclic closure of the old source. The current old source keeps the dual color in its coefficient module; rotation of \(\Omega(v)\) generally moves that color into an old moving field. Closing the source under that operation is additional data, just as closing the target was additional data for (3).

These requirements are minimal at the level of the displayed carrier and faces; they are not a construction or uniqueness claim for a full native cyclic model. In particular, the genuine formulas now available neither prove that normalized \(B\mathcal P(v)\) vanishes nor prove that it survives. They show exactly why those conclusions cannot be read off from the vacuum state label alone, and provide the complete degree-three residue relation that any proposed lift must respect.
