# Marked trace saturation and variation of a holomorphic primitive

Varying a literal holomorphic Zhu primitive has two different effects. Its complete linear coevaluation observation is fixed by its clearing scalar. At the next cyclic-cube level, changing the primitive by a cycle changes the secondary class by the Tate cube of that cycle. This gives an explicit period subgroup on which a genuine saturation argument could operate.

Neither operation currently proves the required annihilation \(nt_n=0\). In particular, the ideal of Zhu clearings is not known to annihilate \(nt_n\), and making a secondary comparison vanish by multiplying the clearing scalar loses information. The formulas below retain the literal state relation, original coevaluations, complete Ward correction, and normalization. They are author derivations awaiting independent review.

## All literal primitives in one seed

Use the arithmetic representative and the conformal DVR seed \(S\) from [conformal-dvr-seed.md](conformal-dvr-seed.md). Let \(R\) be its coefficient DVR, with fraction field \(K\), and fix the normalized invariant form. Define the explicit ordinary-circle presentation
\[
C_1(S)=\bigoplus_{h,k\ge0}S_h\otimes_R S_k,
\qquad
d(u\otimes v)=u\circ v\in S.
\tag{1}
\]
Every chain has finite support. This is the literal circle presentation, without an implicit replacement by a saturated or enlarged native integral Zhu algebra.

Put
\[
\mathcal P_S=d^{-1}(R\omega),\qquad
J_S=\{a\in R:a\omega\in dC_1(S)\}.
\tag{2}
\]
Holomorphicity over \(K\) implies \(J_S\ne0\), by clearing a finite field-level primitive of \(\omega\). There is an exact sequence
\[
\boxed{
0\longrightarrow\ker d
\longrightarrow\mathcal P_S
\xrightarrow{\ d(c)=a\omega\mapsto a\ }J_S
\longrightarrow0.
}
\tag{3}
\]

Because \(R\) is a DVR, write \(J_S=\alpha_*R\) and choose one actual finite chain \(h_*\) with \(dh_*=\alpha_*\omega\). Every integral literal primitive is uniquely of the form
\[
h=rh_*+z,\qquad r\in R,\quad z\in\ker d.
\tag{4}
\]
The cycle is unique once \(h_*\) and \(h\) are fixed. Thus a finite primitive realizing the minimal local clearing generates all scalar improvements available inside the same state presentation. Over the global ring of integers, finitely many actual primitives generate the clearing ideal.

The notation \(J_S\) does **not** mean \(\operatorname{Ann}_R(nt_n)\). Its definition concerns the ordinary state relation. The lower-grade and Ward terms in the trace recursion need not vanish.

## The complete linear source annihilates primitive cycles

For the actual grade-\(n\) coevaluation \(\mathsf c_n\), define
\[
\operatorname{coev}_n(X)=\sum_i Xe_i\otimes e^i
\in S_n\otimes_R S_n^\#,
\qquad X\in\operatorname{End}_R(S_n).
\]
The [full circle recursion](holomorphic-trace-source.md) defines an \(R\)-linear map on arbitrary circle chains:
\[
\mathcal R_n(u\otimes v)
=\sum_{s=1}^n s\,\mathsf T_{u,v;s}^{(n)}(\mathsf c_{n-s}).
\tag{5}
\]
Here both original dual legs and all adjoint descendants are those of the cited source. The balanced-mode identity gives the exact equality
\[
\boxed{\mathcal R_n(c)=\operatorname{coev}_n(o(dc)|_{S_n}).}
\tag{6}
\]
Consequently
\[
\mathcal R_n(\ker d)=0
\tag{7}
\]
as an equality of complete mixed tensors, before any discriminant quotient.

Let \(\Phi_n\) be the complete trace-descendant state map and let
\[
t_n=[\tau_n]\in S_2^\#/S_2,\qquad
\tau_n=\frac{\dim V_n}{12}\omega,\qquad
x_n=nt_n.
\]
For an actual primitive \(dh=a\omega\), equations (5)–(6) give
\[
\Phi_n\mathcal R_n(h)=a n\tau_n,\qquad
[\Phi_n\mathcal R_n(h)]=a x_n.
\tag{8}
\]
If the left side is rewritten using lower-grade traces, the Ward map in [holomorphic-trace-source.md, equations (17)–(20)](holomorphic-trace-source.md#transport-to-the-weight-two-state-retains-a-ward-defect) is part of this equality. Removing that map would destroy (6).

Thus the image of **all** literal primitives under the complete marked observation is exactly
\[
\boxed{\operatorname{im}(\mathcal P_S\to S_2^\#/S_2)=J_Sx_n.}
\tag{9}
\]
If \(J_S=\pi^aR\) and \(Rx_n\simeq R/\pi^bR\), the image has length
\[
\boxed{\operatorname{length}_R(J_Sx_n)=\max\{b-a,0\}.}
\tag{10}
\]
In particular, when the clearing depth is at least the marked depth, every integral primitive observation is zero although (9) has not determined whether \(x_n\) itself vanishes. This is the exact information lost by projecting the primitive to its bounded marked image before retaining its division data.

Equations (7)–(10) do not say that varying primitives is useless at every derived level. They say that such variation cannot change the complete **linear** source. A possible additional effect lies in secondary cycle data, described below.

## A common seed does not change the marked cyclic module

Let \(S,T\) be two conformal mode-closed seeds for the same \(K\)-VOA, with the normalized pairing and divided Möbius stability. Their intersection
\[
U=S\cap T
\]
is again a full graded seed with these properties. It contains \(\mathbf1,\omega\), has finite free grades locally, and is closed under the actual modes and divided coordinate operators. No assertion that the sum \(S+T\) is mode-closed is needed.

The literal clearing ideals satisfy
\[
J_U\subseteq J_S\cap J_T.
\tag{11}
\]
On the other hand, the conformal saturation property
\[
S_2\cap K\omega=T_2\cap K\omega=U_2\cap K\omega=R\omega
\]
gives canonical isomorphisms of the marked cyclic submodules:
\[
\boxed{
R[\tau_n]_U\xrightarrow{\sim}R[\tau_n]_S,\qquad
R[\tau_n]_U\xrightarrow{\sim}R[\tau_n]_T.
}
\tag{12}
\]
The maps send the same fractional state \(r\tau_n\) to its class. Their kernels are zero because membership of \(r\tau_n\) in any of the three seeds is exactly \(r\dim V_n/12\in R\). No map of the entire discriminant modules is asserted.

Therefore shrinking to a common seed can worsen a primitive's clearing but cannot remove or change the bounded marked obstruction. Enlarging a seed, when an admissible enlargement exists, also preserves that marked cyclic module. A better presentation can expose a cancellation; changing the seed alone cannot establish that cancellation.

Allowing a primitive field in \(S^\#\) is a different source problem. Skew symmetry gives \(v_mS\subset S^\#\) for \(v\in S^\#\), since \(S^\#\) is an \(S\)-module and is translation-stable. It does not give \(v_mS^\#\subset S^\#\). The coevaluation transfer already contains a dual leg, so treating such a field as integral on that leg would require an additional two-dual comparison. The dual module is not being assumed to be a vertex algebra.

## A secondary period map for actual primitive variation

There is a new, exact source-level relation beyond (7). Work at three in any homological complex \(C\) of \(R\)-modules containing the actual state and primitive labels
\[
|x|=0,\qquad |h|=1,\qquad dx=0,\qquad dh=\alpha x.
\tag{13}
\]
For the circle presentation, \(x=\omega\), and \(h\) is the full labelled circle chain. Actual higher Jacobi or chiral relations may be retained in \(C_2,C_3,\ldots\). The argument does not replace those labels by their finite vacuum operators.

Products of letters below are tensor products. On \(C^{\otimes3}\), use the signed right cyclic permutation
\[
\sigma(a\otimes b\otimes c)
=(-1)^{|c|(|a|+|b|)}c\otimes a\otimes b,\qquad
N=1+\sigma+\sigma^2.
\]
Let \(p\) be periodic group-cochain degree and \(q\) internal homological degree, with total degree \(q-p\). Use
\[
\delta^p=
\begin{cases}\sigma-1,&p\text{ even},\\N,&p\text{ odd},\end{cases}
\qquad
D=d+(-1)^q\delta.
\tag{14}
\]

The complete coherent cube primitive is
\[
P_h=
\alpha^2hxx\ \text{in }(0,1)
+\alpha hhx\ \text{in }(1,2)
-hhh\ \text{in }(2,3),
\qquad
DP_h=\alpha^3xxx.
\tag{15}
\]
This is the actual source of [ternary-cyclic-cube-homotopy.md](ternary-cyclic-cube-homotopy.md), with every cyclic correction retained.

Let \(z\in C_1\) be an actual cycle, so \(h+z\) has the same literal boundary as \(h\). Define the total-degree-two chain
\[
\begin{aligned}
Q_{h,z}={}&-\alpha^2zxx\quad\text{in }(-1,1)\\
&-\alpha(hzx+hxz+zzx)\quad\text{in }(0,2)\\
&+(hhz+hzz)\quad\text{in }(1,3).
\end{aligned}
\tag{16}
\]
Direct tensor-differential expansion gives
\[
\boxed{DQ_{h,z}=P_{h+z}-P_h+zzz\quad\text{with }zzz\text{ in }(2,3).}
\tag{17}
\]
The mixed terms in (16) are the full polarization, not terms discarded modulo norms.

There is consequently a canonical operation
\[
\boxed{
\gamma_C:H_1(C)/3H_1(C)
\longrightarrow
H_1\!\left(\widehat{\operatorname{Tot}}_{C_3}(C^{\otimes3})\right),
\qquad [z]\longmapsto[zzz]_{(2,3)}.
}
\tag{18}
\]
Its values are killed by three, it is additive, and
\[
\gamma_C(a[z])=a^3\gamma_C([z]).
\tag{19}
\]
Thus it is Frobenius-semilinear over \(R/3R\), including ramified coefficient rings.

Here are explicit finite witnesses for these assertions. For cycles \(z,w\) of degree one,
\[
(z+w)^3-z^3-w^3=N(zzw+zww),
\]
and the norm on the right is the negative differential of the displayed mixed tensor placed in \((1,3)\). The same norm calculation gives \(3[z^3]=0\). If \(z=db\) with \(|b|=2\), then
\[
\boxed{
D\left(
bzz\text{ in }(2,4)
+bbz\text{ in }(3,5)
+bbb\text{ in }(4,6)
\right)
=zzz\text{ in }(2,3).
}
\tag{20}
\]
For example, \(\sigma(bzz)=-zbz\), while \(N(bbz)=bbz+zbb+bzb\); their differentials cancel exactly in (20). This proves independence of the homology representative. Scalar semilinearity follows by cubing the scalar. Every displayed chain has finite support, so the identities require no convergence or completion assertion.

The operation is natural under source chain maps. In particular, primitive changes coming from actual degree-two boundaries do not change the secondary class. Only the genuine \(H_1(C)/3\) cycle periods can do so.

## The fixed-clearing secondary coset

Choose an integer clearing \(\alpha\in3\mathbb Z\); this is possible after enlarging a literal global clearing. Let
\[
b=xxx\text{ in }(-1,0),\qquad Db=3xxx,
\]
and retain the closed comparison
\[
Z_\alpha(h)=\frac{\alpha^3}{3}b-P_h.
\tag{21}
\]
For fixed \(\alpha\), equation (17) proves
\[
\boxed{
[Z_\alpha(h+z)]-[Z_\alpha(h)]=\gamma_C([z]).
}
\tag{22}
\]
Therefore the possible secondary classes obtained by varying the actual primitive at this fixed clearing form exactly the coset
\[
\boxed{[Z_\alpha(h)]+\operatorname{im}\gamma_C.}
\tag{23}
\]

This is a concrete new source criterion: a primitive at the same clearing makes this secondary comparison nullhomologous precisely when the negative of its original class belongs to the actual cycle-period subgroup. It is not asserted to be equivalent to Lin–Pei or to annihilation of the primary marked class. A further comparison with the complete selected evaluator is still required.

The operation cannot be manufactured after projecting to the physical complexes \(F_m=[S_m\otimes S_m\to\operatorname{End}S_m]\): those complexes have \(H_1(F_m)=0\). A chain-map projection to that carrier annihilates the period map (18). The full primitive labels and their higher chiral relations must remain if this variation is to have arithmetic content.

## Deeper clearing can erase the secondary comparison

The source normalization in (21) matters. The explicit homotopy in [ternary-cyclic-cube-homotopy.md, equations (41)–(42)](ternary-cyclic-cube-homotopy.md#the-divided-cube-scalar-comparison) gives
\[
3[Z_\alpha(h)]=0.
\tag{24}
\]
Replacing \(h,\alpha\) by \(ch,c\alpha\) in the **same** source complex gives the exact equality
\[
\boxed{
P_{ch}^{(c\alpha)}=c^3P_h^{(\alpha)},\qquad
Z_{c\alpha}(ch)=c^3Z_\alpha(h).
}
\tag{25}
\]
Thus clearing once more by three always makes the comparison class in (21) zero. That operation need not kill the primary class \([x^{\otimes3}]\).

The smallest free primitive carrier \([Rh\xrightarrow{\alpha}Rx]\) makes the distinction explicit. For \(3\mid\alpha\), the cited calculation gives both \([x^{\otimes3}]\) and the original \(Z_\alpha(h)\) exact order three. The replacement \(h\mapsto3h\) kills the comparison by (25), while the primary class in that same complex is unchanged and remains nonzero. This tests an inference from a cleared source; it is not asserted to be a VOA counterexample.

Likewise, the scalar Fermat quotient
\[
\delta_3(\alpha)=\frac{\alpha-\alpha^3}{3}
\]
does not remove a clearing factor. Comparing the two norm primitives gives
\[
\frac{\alpha}{3}b-P_h-\delta_3(\alpha)b
=\frac{\alpha^3}{3}b-P_h
=Z_\alpha(h).
\tag{26}
\]
The lower-valuation scalar has canceled from the closed chain. Moreover, a Zhu clearing \(\alpha\in J_S\) was never known to annihilate \(x_n\); its complete recursion has nonzero lower-grade and Ward terms. A proposed Frobenius-stability argument must prove an additional source identity before applying an annihilator operation.

By contrast, the canonical marked Bockstein of [marked-derived-saturation.md](marked-derived-saturation.md#an-actual-bockstein-cycle-for-the-cleared-marked-source) is preserved when its clearing is deepened. The secondary nullity in (25) must not be substituted for that normalized marked obstruction.

## The state row that saturation must preserve

The companion [finite-window theorem](marked-derived-saturation.md#a-circle-sum-matching-every-fixed-finite-vacuum-window) proves that every rational VOA has, for every finite cutoff \(N\), a genuine circle sum \(a_N\in O(V_K)\) whose zero mode agrees with \(L_0\) on \(V_0,\ldots,V_N\). Hence it reproduces the complete physical coevaluation recursion and its Ward correction through that cutoff, even without holomorphicity.

The missed state is \(\omega-a_N\). It is zero under the retained vacuum observations but can act nontrivially on another simple top. The existing strongly rational affine countermodel \(L_{63}(E_8)\) supplies such a case with a nonzero selected cubic. Thus a finite saturation or Fitting computation that replaces the literal state row
\[
d(h)-\alpha\omega=0
\]
by its vanished action on finitely many vacuum grades has lost the relevant holomorphic restriction.

The new possible source-level gain is therefore specific: compute the cycle-period subgroup (18), and its complete marked evaluation, in an actual state or chiral presentation that retains this row and its normalization. Equations (3)–(12) prove why linear primitive variation or seed shrink alone cannot supply that gain. Equations (17)–(25) specify the secondary variation and prevent a false conclusion from deeper clearing. No universal saturation or selected integral nullhomotopy is proved here.
