# The horizontal smoothing comparison

Thirteenth-batch author derivation, 2026-10-28; awaiting independent review. There is an explicit equivariant comparison span between the actual horizontal vacuum carrier and the invariant cycle made from the original divided stress. The original coefficient/current cone is essential: an actual ordinary bounded-dual comparison kills the positive Ward columns, while their coefficient-Tor preimages retain the original selected trace. The finite carrier span therefore does not, by itself, produce a scalar Hodge evaluator.

The [entry](../ENTRY.md) was reread in full. Inputs are the [genuine separating current source](separating-current-jet.md), its full boundary kernel, the [invariant original-dual cycle](scalar-separating-evaluator.md#an-invariant-cycle-from-the-original-divided-stress), and the actual coefficient/current comparison. No boundary evaluator-kernel column is declared a Ward boundary. All nonvacuum module channels and the original form normalization remain.

## The two actual sources

Work first in characteristic three on
\[
\mathcal A=k[\alpha,z]/(\alpha^3,z^3),\qquad
\mathcal B=\mathcal A/(z),\qquad
g\alpha=\alpha+z^2,\quad gz=z.
\tag{1}
\]
Let \(\mathsf C_{\rm gen}\) be the actual four-mark genus-two current source over \(\mathcal A\). It has the invariant vacuum \(v_{\rm gen}\), the constructed Ward lift \(\delta\), and the actual horizontal classes
\[
h_i=\Pi\delta^iv_{\rm gen},\qquad
\Pi=1-\alpha\delta+\frac{\alpha^2}{2}\delta^2,\qquad i=0,1,2.
\tag{2}
\]
The preceding construction proves, on its actual \(H_0\),
\[
\begin{gathered}
\delta h_i=0,\qquad
v_{\rm gen}=h_0+\alpha h_1+\frac{\alpha^2}{2}h_2,\\
(g-1)h_0=-z^2h_1,\qquad
(g-1)h_1=-z^2h_2,\qquad
(g-1)h_2=0.
\end{gathered}
\tag{3}
\]
Its original nodal evaluator gives
\[
\epsilon_{\mathcal B}(h_0)=a^2,\qquad
\epsilon_{\mathcal B}(h_1)=0,\qquad
\epsilon_{\mathcal B}(h_2)=2na^2,\qquad a=a_n.
\tag{4}
\]
This does not assign a smoothing evaluator to \(\mathsf C_{\rm gen}\).

The second source is the transported external product of the two original elliptic complexes, with the original bounded module \(L_e\) on the left. Its action is
\[
G=G_0(1+z^2D),
\tag{5}
\]
where \(D\) is the right elliptic Ward connection and \(G_0\) is the fixed left supersingular action. It has
\[
(G_0-1)e=n\mathbf1,\qquad e=\omega/12.
\tag{6}
\]
For the right actual vacuum \(v_R\), put
\[
b_i=\Pi_R D^iv_R,\qquad
\Pi_R=1-\alpha D+\frac{\alpha^2}{2}D^2.
\tag{7}
\]
The right cofinite vacuum source supplies \(D^3=0\) in its retained model. Thus the \(b_i\) are horizontal and fixed by the transport \(1+z^2D\). The left vacuum is denoted \(v_L\).

The original-dual cycle is
\[
w=v_L\otimes v_R-\frac{z^2}{n}e_L\otimes Dv_R.
\tag{8}
\]
The division in (8) assumes \(n\in k^\times\), precisely the active ternary branch. Its exact invariance is an actual coefficient calculation using (6), not a scalar correction.

## An explicit finite horizontal comparison

The horizontal coefficients of (8) are
\[
\boxed{
\begin{aligned}
k_0&=v_L\otimes b_0-\frac{z^2}{n}e_L\otimes b_1,\\
k_1&=v_L\otimes b_1-\frac{z^2}{n}e_L\otimes b_2,\\
k_2&=v_L\otimes b_2.
\end{aligned}}
\tag{9}
\]
They satisfy
\[
Dk_i=0,\qquad
w=k_0+\alpha k_1+\frac{\alpha^2}{2}k_2,
\tag{10}
\]
and the exact same triangular group law as (3):
\[
\boxed{
(G-1)k_0=-z^2k_1,\qquad
(G-1)k_1=-z^2k_2,\qquad
(G-1)k_2=0.
}
\tag{11}
\]
The \(z^4\) terms are zero in the actual coefficient ring. The source state \(e_L\), its affine coordinate contact, and its original module actions remain in every formula.

Let \(\mathsf F_{\rm hor}\) be the free three-generator horizontal carrier over \(k[z]/(z^3)\), extended to \(\mathcal A\), with the displayed action and its ordinary coefficient derivative. Equations (2) and (9) define the concrete span
\[
\boxed{
H_0(\mathsf C_{\rm gen})
\ \longleftarrow\ \mathsf F_{\rm hor}\
\longrightarrow\
H_0(\mathsf C_{\partial}^{\,L_e}).
}
\tag{12}
\]
Its vacuum polynomial maps to the actual \(v_{\rm gen}\) and the actual \(w\), respectively. This is more than identifying scalar values: each of its six images is a named original current class.

It is nevertheless a span. A relation among the actual \(h_i\) need not follow from the free carrier's displayed relations. Factoring the right arrow through the full left-hand current quotient requires checking those additional relations, including the original coefficient and current-derived kernels. Equation (12) is not such a quotient map.

At the closed boundary point, the normal correction in \(k_1\) is
\[
-\frac{z^2}{n}e_L\otimes A_R,\qquad
A_R=L_{-2}^2\mathbf1.
\tag{13}
\]
It is the right Ward derivative of the mixed stress term in (8), with the sign fixed by \(Dv_R|_0=-\omega\). It is not a replacement by an integral primal transition. The complete grade-two coevaluation must still be retained before any complete prescribed trace removes its perpendicular channel.

## The actual derived comparison object

The [selected smoothing construction](selected-smoothing-transgression.md) supplies a common derived object. Let \(\mathsf E_{\rm dual}\) denote the transported original-dual source, and let \(\mathsf E_{\partial,\rm dual}\) be its actual boundary reduction. The genuine geometric source maps to this boundary via its actual nodal channel, followed by the original coefficient inclusion. The dual source has its actual boundary map. Form
\[
\boxed{
\mathsf P=
\operatorname{Fib}\left(
\mathsf C_{\rm gen}\oplus\mathsf E_{\rm dual}
\longrightarrow\mathsf E_{\partial,\rm dual}
\right).
}
\tag{14}
\]
The map is the difference of the two boundary maps. Derived base change, coefficient kernels, and the current-envelope correction are part of these maps.

The pair \((v_{\rm gen},w)\) has the same boundary image, so it gives the specified comparison cycle \((v_{\rm gen},w,0)\), with the actual boundary convention fixed in the cited construction. This is a selected lift through a common refinement. Neither projection of (14) is claimed to be an equivalence.

The finite horizontal comparison (9) is compatible with this object on its named boundary columns. Higher current homotopies, rather than an assumed equality of source representatives, provide the derived compatibility. The scalar boundary evaluator need not factor through \(\mathsf E_{\partial,\rm dual}\), so (14) does not turn the pair into an integral scalar section.

## The actual current overlap and its higher contact

The geometric lift used in (2) has a known outgoing overlap
\[
j=\frac{d(\alpha)}{r(\alpha')}\,j_V,
\qquad
V=\frac{s^2x-r}{y}D_F.
\tag{15}
\]
The global current \(j_V\), including the three-mark orbit sum and the second-mark smoothing term, is the one constructed in [separating-current-jet.md](separating-current-jet.md#a-new-global-stress-row). Its action is not removed by dividing by \(s^2\).

The [Cartan homotopy construction](smoothing-cartan-homotopy.md) works on a genuine absolute free current bar resolution. If \(D'=gDg^{-1}\), insertion of the actual current \(j\) gives
\[
dI_j+I_jd=D'-D.
\tag{16}
\]
For the actual invariant vacuum, set
\[
a_1=I_jv,\qquad
a_2=(D'I_j+I_jD)v.
\]
Then
\[
(g-1)Dv=da_1,\qquad
(g-1)D^2v=da_2.
\tag{17}
\]
These are current-chain homotopies, not assertions that the two operators agree on the original coefficient module.

The cyclic overlap retains
\[
j+gj+g^2j=0.
\]
For \(N=1+g+g^2\), the exact higher compatibility is
\[
\boxed{Na_1=0,\qquad Na_2=d(I_jI_{gj}v),\qquad
g(I_jI_{gj}v)=I_jI_{gj}v.}
\tag{18}
\]
Thus the three-jet comparison has a genuine degree-two current filler. Transforming these columns by the horizontal basis change supplies the corresponding homotopies for (3); it does not discard them after passage to \(H_0\).

The simultaneous restricted-Ward comparison has a further named degree-one cycle, represented up to an explicit bar boundary by
\[
[j^3-j^{[3]}]v.
\tag{19}
\]
The vector field has \(V^3=s^4V\), and \(s^4=0\) on the current finite base. The zero action of the restricted operator is not a statement that its current-cube bar class vanishes. The cited construction retains precisely this next compatibility term. It is not canceled by (30) of the preceding note or by ordinary scalar curvature.

## The orbit-sum bounded dual hull

There is a full coefficient construction for the actual normal columns. Return to the original DVR at three and keep all four original insertion lattices:
\[
M_R=S^{\otimes4},\qquad
I_{\rm Vir}
=\sum_{i=1}^4
S^{\otimes(i-1)}\otimes I_\omega\otimes
S^{\otimes(4-i)}.
\tag{20}
\]
Here \(I_\omega\) is the original mode- and Hasse-stable conformal ideal. Define
\[
\boxed{
L_{\rm orb}=M_R+\frac13I_{\rm Vir},\qquad
E_{\rm orb}=L_{\rm orb}/M_R.
}
\tag{21}
\]
This is the sum of the original bounded-dual choices with one distinguished dual leg, not a tensor product in which all four legs are silently replaced by duals.

Every grade of \(L_{\rm orb}\) is finite free, and
\[
M_R\subset L_{\rm orb}
\subset M_R^\#\cap\frac13M_R,\qquad 3E_{\rm orb}=0.
\tag{22}
\]
The original mode actions, Hasse translations, all four coordinate changes, and mark permutations preserve this hull. The conformal vacuum correction is integral: \(12n\mathbf1\in I_\omega\), so its third-divided value is already primal. The vacuum line has not been enlarged by \(\mathbf1/3\).

Reduction gives the exact coefficient boundary
\[
\boxed{
\partial_{\rm coef}:E_{\rm orb}
=\operatorname{Tor}_1^R(E_{\rm orb},R/3R)
\longrightarrow M_R/3M_R,\qquad
[b]\longmapsto3b,
}
\tag{23}
\]
whose image is
\[
\ker(M_R/3M_R\to L_{\rm orb}/3L_{\rm orb})
=(I_{\rm Vir}+3M_R)/3M_R.
\tag{24}
\]
Thus the third-divided preimage of a kernel state is an actual coefficient-Tor class, independent of an integral representative. Equations (23)–(24) are statements over the full ring \(R/3R\). Passage to the residue field uses the actual coefficient base-change maps and retains any further derived kernel; in a ramified DVR these equations are not silently rewritten as an identical kernel theorem modulo the uniformizer.

The specified raw positive Ward columns \(\delta v\) and \(\delta^2v\), and hence the specified raw representatives of \(h_1,h_2\), are obtained from the image in (24). They are made from nonvacuum conformal insertions; the remaining scalar returns are multiples of three before reduction. Use their displayed third-divided coefficient classes before residue-field specialization, denoted by
\[
\eta_{h_1},\eta_{h_2}\in E_{\rm orb}.
\tag{25}
\]
The coefficient boundary sends them to the specified original current columns. At the normalization closed fiber, the right component of \(\eta_{h_2}\) is the original
\[
\eta_A=[A/3],\qquad A=L_{-2}^2\mathbf1.
\tag{26}
\]
Possible further components and current transports remain part of (25).

This already gives a genuine ordinary current comparison with a sharp limitation. The central ideal defining \(B_1\) is contained in \(I_\omega\). Consequently, after the specified residue-field base change, the coefficient map \(M_R\otimes_Rk\to L_{\rm orb}\otimes_Rk\) factors through \(B_1^{\otimes4}\) as a module map for the original current algebra. Applying the original current functor, and using only the established \(H_0\) comparison to the quotient's own currents, gives
\[
H_0(\mathsf C_{\rm gen})
\longrightarrow
H_0\mathsf C_{\rm original}(L_{\rm orb}\otimes_Rk).
\tag{27}
\]
It sends \(h_1,h_2\) to zero and preserves the vacuum image. This is an actual map, not a selected scalar assignment.

The original boundary evaluator does not automatically descend through (27): its value on the retained \(h_2\) is \(2na^2\). The full derived coefficient cone retains (25) rather than treating this ordinary reduction as a trace-preserving comparison. On the hypothetical active branch \(a\ne0\), deleting that kernel would delete the precise required trace condition.

There is also an explicit ordinary filler for the current-cube contact (19). The states \(jv\) and \(j^2v\) are conformal insertions in \(I_{\rm Vir}\), so both images vanish in the ordinary coefficient target of (27). In the absolute bar convention of the cited Cartan construction,
\[
\boxed{d(-[j|j^2]\bar v)=[j^3]\bar v.}
\tag{27a}
\]
This is a genuine filler in that ordinary image. Lifting it through the original relative coefficient domain retains the chain \([j]\eta_{j^2v}\), with
\[
d([j]\eta_{j^2v})=-\eta_{j^3v}.
\tag{27b}
\]
Thus (27a) locates the transfer of the current-cube contact into coefficient Tor; it does not fill the original cycle (19). The original-to-own-current fiber remains whenever this comparison is passed through the cofinite current algebra.

## The divided global current row in the cone

The original global vacuum current row has coefficients
\[
a_j=r+(rt-1)s^2j\quad(j=0,1,-1),\qquad
a_+=-\frac{s^2d^2}{q}.
\]
Its actual degree-one current chain is denoted \(E_{\rm sep}\), so
\[
dE_{\rm sep}=\sum_i a_i\omega_i.
\tag{28}
\]
Every \(\omega_i\) lies in the coefficient kernel (24). The corresponding divided coefficient row is therefore literal:
\[
\boxed{
\mathcal R_V^\eta
=\sum_i a_i\,\eta_{\omega_i},
\qquad
\eta_{\omega_i}=[\omega_i/3]\in E_{\rm orb},
\qquad
\partial_{\rm coef}\mathcal R_V^\eta=dE_{\rm sep}.
}
\tag{29}
\]
For the homological cone convention \(d(y,x)=(dy+\partial_{\rm coef}x,-dx)\), the pair \((-E_{\rm sep},\mathcal R_V^\eta)\) is a named degree-one cycle in the cone of the actual coefficient-boundary current map. It retains the entire orbit sum and the marked smoothing term. It is not obtained by dividing a zero current class by three.

Applying the original current functor to (23) and then the actual original-to-own-current comparison gives its image in the geometric source, with the conormal and higher derived corrections retained. The [full-current Tor construction](aggregate-interlayer-evaluator.md) supplies the original relative trace normalization; the thirteenth current-cone refinement is used only through its actual maps, not through an assumed injection into the quotient-current homology.

The numerator map on the original relative scalar is
\[
\operatorname{num}_3:(3^{-1}R)/R\longrightarrow R/3R,
\qquad [u/3]\longmapsto u\bmod3R.
\tag{30}
\]
At the boundary, applying this map to the original relative evaluator of the right component (26), together with the other original vacuum, gives \(2na^2\). Multiplication by three inside \(K/R\), which would give zero, is not substituted for (30).

Equations (25) and (29) are the coefficient/current data that an extension of (12) must carry. Killing their ordinary images in the bounded dual does not make their original relative-current classes boundaries.

## The original full-current edge is retained

The [explicit current-cone theorem](current-image-tor.md#the-explicit-left-inverse) applies to (21). Use an \(R\)-flat integral parameter lift and a free right resolution over the original full current envelope. For \(X=M_R,L_{\rm orb},E_{\rm orb}\), write \(C_X\) for the resulting actual current complex, and put
\[
\mathsf D=\operatorname{Cone}(C_{M_R}\to C_{L_{\rm orb}}).
\tag{31}
\]
The insertion lattices make this an \(R\)-flat model of \(C_{E_{\rm orb}}\); the current envelope itself need not be \(R\)-flat.

The original Tor bridge is the chain map
\[
j_E:C_{E_{\rm orb}}[1]\longrightarrow\mathsf D/3\mathsf D,
\qquad
[b]\longmapsto(0,3b).
\tag{32}
\]
With the cited cone convention its integral lift satisfies
\[
d(0,3b)=3(b,0).
\]
Hence the universal-coefficient Bockstein gives the exact left inverse
\[
\boxed{\beta j_E=\operatorname{id}
\quad\text{on }H_0(C_{E_{\rm orb}}).}
\tag{33}
\]
This is a proved split injection after taking the original full relative-current class, not an assumption that every nonzero coefficient survives current homology. A coefficient may already be a current boundary. The later comparison with the quotient's own currents retains its higher cone and is not asserted to preserve every class by an equivalence.

In particular, ordinary reduction killing \(h_2\) in (27) cannot be used to erase the original edge of its specified relative preimage. An actual full relative-current boundary, or an equally precise trace-annihilating comparison, is required. On the active boundary branch, the original relative evaluator and numerator (30) detect \(\eta_A\) by \(2na^2\).

## The actual divided horizontal domain cycle

The relative domain of the horizontal homotopy is also fixed. Set
\[
F_{\rm rel}=(\tfrac13M_R)/M_R,\qquad
Q_{\rm dom}=M_R/(3M_R+I_{\rm Vir}).
\]
There is an exact sequence of original current modules
\[
\boxed{
0\longrightarrow E_{\rm orb}\longrightarrow F_{\rm rel}
\longrightarrow Q_{\rm dom}\longrightarrow0.
}
\tag{34}
\]
The notation \(Q_{\rm dom}\) is separate from the cofinite vacuum insertion \(B_1\). Multiplication by three identifies \(F_{\rm rel}\) with \(M_R/3M_R\), while the first map is the actual coefficient boundary (23).

Retain a representative of the actual current-chain homotopy
\[
(g-1)h_1+z^2h_2=dk.
\tag{35}
\]
Its coefficient-third \(k/3\) is a genuine current chain with values in \(F_{\rm rel}\). Its image in \(C_1(Q_{\rm dom})\) is a cycle. The connecting map for (34) gives
\[
\boxed{
\partial_{\rm dom}[\overline{k/3}]
=[(g-1)\eta_{h_1}+z^2\eta_{h_2}]
\quad\text{in }H_0(C(E_{\rm orb})).
}
\tag{36}
\]
This is the actual relative form of the horizontal comparison, as constructed in [current-image-tor.md](current-image-tor.md#the-actual-horizontal-domain-cycle). No integral lift of the wild automorphism is selected merely to divide (35).

The stress labels of \(k\) disappear in the quotient's own conformal-zero current algebra. Their original-current conormal and higher-Tor fiber does not disappear with them. It carries the actual domain cycle on the left of (36). Thus neither the ordinary map (27) nor a constant Frobenius description of the quotient supplies a vanishing of the connecting image.

Equations (33) and (36) place the normal extension of \(h_1\) in the original current cone. They identify the additional relation that must be checked in any factorization of (12) or scalar comparison on (14), rather than replacing that relation by a boundary-kernel assertion.

## A completed boundary current relation for the selected preimage

The [completed divided-center current](normal-divided-current-relation.md#the-literal-other-mark-creation-terms) gives an additional physical relation on the normalization component. Its coordinate convention is fixed as follows. The elliptic difference map supplies a translation trivialization, and the constant state \(d_3=C_3/3\) is pushed into the original local increment frame by forward \(U(f_z)\). Since \(\eta/dz=(D_Ez)^{-1}\), the current is
\[
z^5(\eta/dz)U(f_z)d_3\,dz.
\tag{36a}
\]
This is the inverse of the usual pullback current map \(\ell U(f_z)^{-1}\). Its only additional poles are the two branch marks \(P_\pm\).

Let \(\mathcal B_\pm\in L_e\) be its complete creation residues, defined with the actual elliptic difference germ and density in the cited note. Their state support is bounded by weight ten. If \(W_i\) is the original invariant-vector current action at that mark, the full singular mixed integrality gives \(W_i\mathcal B_i\in S\). The completed current normalizer has an actual original outgoing commutator with the invariant-vector current.

Its complete marked row retains the node return \(\mathcal R_D\), the integral vacuum coefficient
\(\chi_B=32n(756n+253)\), and both branch creations:
\[
d\mathfrak H
=\iota_O(\mathcal R_D+\chi_B\mathbf1)
-2\sum_{i=\pm}\iota_i(W_i\mathcal B_i;Te).
\tag{36b}
\]
Here \(\iota_O\) inserts at the node and \(\iota_i\) retains the branch insertion and the original divided \(Te\) at the node. Only the commutator current is declared primal; the intermediate divided current is not.

After subtracting the genuine primitive for \(B/3\) and then passing to the relative node insertion, the exact result is
\[
\boxed{
40(3n+2)[\iota_O(\eta_A)]
=2\sum_{i=\pm}
[\iota_i(W_i\mathcal B_i;[Te])].
}
\tag{36c}
\]
The coefficient on the left is a unit at three. This identifies the selected preimage with concrete marked returns. Their other \(Te\) leg remains even though \(W_i\mathcal B_i\) is primal. A one-point trace of that primal factor does not evaluate the displayed relative multipoint row.

The construction is on the fixed elliptic normalization component. Extending its translated section through the two-variable family requires its actual normal and coordinate correction. Equations (36b)–(36c) therefore provide an additional physical relation for the class in (36), not a scalar smoothing evaluator or a vanishing of \(z^2\eta_A\).


## Quaternion current and physical compatibility

The complementary [q8-current-hasse-comparison.md](q8-current-hasse-comparison.md) constructs actual current maps for the binary family, with both active arithmetic branches retained. Its residual base is
\[
A_{\rm bin}=k[a,b,s]/(a^2,as,b^8,s^7).
\tag{37}
\]
If the geometric node isomorphism is
\(u_{\rm old}=u\chi(u,v)\), \(v_{\rm old}=v/(T\chi)\), its relative multiplicative germ is
\[
F_\gamma(X)
=(1+X)\frac{\chi(u(1+X),v/(1+X))}{\chi(u,v)}-1.
\tag{38}
\]
This is a genuine integral positive coordinate over the raw node ring. The opposite germ is conjugate by \(X\mapsto-X/(1+X)\). In the specified pullback convention the current transition is
\[
\ell_\gamma U(F_\gamma)^{-1},\qquad
\ell_\gamma=F_\gamma'(0).
\tag{39}
\]
It preserves the complete Hasse current presentation. A resolution over the skew envelope \(U\rtimes Q_8\), which is free over \(U\), then gives an actual equivariant ordinary reduced derived primal source and its invariant vacuum. This does not rely on a meromorphic base Hasse exponential, a flat current envelope, or stabilizer averaging.

At the first separated physical mark, the original bounded states have
\[
G_r e-e=nr\,\mathbf1,\qquad
G_rq_0-q_0=r^2(Te+n\mathbf1),\qquad
q_0=\frac{81}{4}L_{-2}^2\mathbf1.
\tag{40}
\]
The original global invariant-vector current \(\gamma\) has
\(d(\gamma\otimes e)=Te\). These contacts have actual coefficient/current-cone homotopies
\[
h_r(e)=nr\,\mathbf1_S,\qquad
h_r(q_0)=r^2\gamma\otimes e+nr^2\mathbf1_S.
\tag{41}
\]
The complete finite complex in the child also retains the primal kernel columns and the action on the current chains. Its pairwise coherence has the explicit degree-two filler
\[
H_{r,t}(q_0)=nrt^2\,\gamma\otimes\mathbf1_S.
\tag{42}
\]
The regular \(Te\) term and the vacuum endpoint both remain. These fillings contract a relative coefficient-cone vacuum, not the normalized genus-two scalar vacuum. Under the original two-input chain map, the endpoint gives \(nr\,Y(\mathbf1,z)e=nr\,e\); it cannot be discarded merely because it has no fourth pole.

There is a literal first-normal physical compensation. On the moved CM branch \(a_r=2cr^2\), with \(c^3=3\), the original node and Hodge factors satisfy
\[
\boxed{
u^2M^{-12n}a_r^2f_{a_r}e=-r f_0\,\omega.
}
\tag{43}
\]
This is an equality of original state columns before evaluating the second leg. The full moving order
\[
\mathcal O_{\rm CM}=R[a]/(a^4-24a)
\tag{44}
\]
must remain: the equality on each normalized branch does not remove its conductor.

The original cap class, in the fixed discriminant units, has
\[
\chi=\left[\frac{na_n^2}{12}+384a_na_{n-1}\right]\in(1/4)R/R.
\]
Its specified numerator pushouts give
\[
12\chi\bmod2R=na_n^2,\qquad
6\chi\bmod2R=(n/2)a_n^2\quad(n\equiv2\pmod4).
\tag{45}
\]
These are actual physical comparisons with the odd stress detector and the even family-Hasse detector; they do not identify a node-grade-four cap with a second base Hasse coefficient.

For the varying second mark the bounded source is still
\[
\mathcal C_4=\Delta^2(\nabla_b^2\mathbf1/2)+b^2\nabla_b\mathbf1.
\]
The full calculation has \(\mathcal C_4\in2L_e\), so its ordinary image in \(L_e/2L_e\) loses the selected mark. Retain instead
\[
q_b=\mathcal C_4/2,\qquad4q_b=2\mathcal C_4\in S
\tag{46}
\]
in the original modulo-four coefficient cone. Its next half-Hasse return through normal degree six remains part of the physical comparison.

That parameter face has an explicit coefficient/current comparison. Put \(\widehat H_3=\nabla_b^3\mathbf1/12\in L_e\). The actual bounded parameter transport gives
\[
(\mathcal T_r-1)(s^4q_b)
=r s^6\Delta^3\widehat H_3
\pmod{(s^7,2L_e)}.
\tag{46a}
\]
In the original two-input coefficient cone its tensor with the other vacuum is filled by
\[
\boxed{
H_r^{(6)}
=r s^6\mathbf1_{S,L}\otimes\Delta^3\widehat H_{3,R},
\qquad
dH_r^{(6)}
=r s^6\mathbf1_L\otimes\Delta^3\widehat H_{3,R}.
}
\tag{46b}
\]
No division by \(n\) occurs. At the stated residual parameter precision, changes of the remaining family coefficient contribute only beyond normal degree six, and additivity of \(r\in Q_8/\{\pm1\}\) gives the parameter-face coherence.

The original physical two-input map sends this filler to the regular target-degree-one endpoint
\[
\boxed{\widetilde\mu_1(H_r^{(6)})
=r s^6\Delta^3\widehat H_3.}
\tag{46c}
\]
Thus the parameter-face homotopy moves the contact into a retained physical target degree. It does not annihilate the half-\(H_3\) observation, whose selected even-branch value still contains \(n/2\). The remaining geometric node germ, Hodge/plumbing frame and opposite-mark faces are not filled by (46b). Nor does this residual filling prove a modulo-four group action on the unchanged base (37).

The residual ideal (37) is not stable under the lifted maps modulo four: the moving first CM coordinate contributes a nonzero \(2cr^2u\,s\) term to \(g(as)\). The mixed-characteristic comparison must use the actual stable deformation-ring quotient and (44), not \((R/4)\otimes A_{\rm bin}\). No division by \(n\) is made in the \(n\equiv2\pmod4\) branch.

The child also constructs the primal first-normal column
\[
\mathcal N_1
=-\frac{ab}{9}(a\nabla_a+b\nabla_b)(\mathbf1\otimes\mathbf1)
+\frac{8nab}{3}\mathbf1\otimes\mathbf1,
\tag{47}
\]
with both Ward and scalar endpoints. It evaluates to the actual integral first normal coefficient of the lifted center. This does not set that coefficient to zero on the moving CM order.

The achieved binary comparison therefore includes a genuine \(Q_8\) primal current source, coherent first-mark coefficient fillings, the actual moved-CM state compensation, and the original cap precision. It still lacks the normalized map from the full smoothed current source to the varying second-mark physical carrier through normal degree six. Neither the raw node action nor (41) is that full sewing map.


## The remaining scalar comparison

The actual horizontal carrier now has a specified invariant dual partner, a derived comparison object, current-chain overlap homotopies with a degree-two norm filler, and a concrete orbit-sum coefficient cone. The ordinary map (27) proves exactly where the selected positive Ward columns disappear under underived dual reduction; their original full-current Tor edge is retained by (33), and their divided horizontal-domain image is (36). The binary companion gives genuine quaternion current maps and coherent first-mark physical comparisons at the required coefficient precision.

What is still missing is a comparison that both factors through the complete current source and extends the original scalar Hodge functional. The actual physical relative evaluator is available. Its numerator on \(\eta_A\), equivalently the normal return of \(h_1\), has not been proved zero. No original holomorphic clearing scalar is canceled, no current-cube Tor class is declared a boundary from its zero operator action, and no full smoothing equivalence is inferred from the selected pair in (14).

The original one-copy class \(nf^2\nu\) remains unresolved. The construction above gives a concrete full-current/cone comparison problem for that class; it does not provide the missing scalar extension.
