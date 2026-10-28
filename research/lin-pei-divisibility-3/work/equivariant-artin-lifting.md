# Equivariant Artin lifting of an actual trace

An actual degree-zero trace functional has a precise obstruction to extension through a square-zero coefficient step. It is represented by the pair
\[
(w,c)=
\bigl(\widetilde\epsilon\,d,\;
g\widetilde\epsilon-\widetilde\epsilon\bigr):
\]
the first component is failure to kill the actual Ward differential, and the second is failure of the actual cyclic equivariance. Their common class is a degree-one group-cochain hypercohomology class. Its vanishing is necessary and sufficient for extension of the functional on the already supplied current source.

For the supplied separating family, evaluation on the invariant vacuum sends the second normal-step obstruction to \(2na_n^2\alpha z^2\). This detects the functional obstruction; it does not construct its vanishing. The formulation retains the boundary-current comparison and its envelope Tor, and requires neither a strong identity nor a lift of an identity module.

These twelfth-batch author derivations await independent review. The standard nonequivariant morphism-lifting statement is [Stacks, Lemma 91.16.6](https://stacks.math.columbia.edu/tag/0DIY). Group cohomology means derived invariants, as in [Stacks, Section 59.57](https://stacks.math.columbia.edu/tag/0A2H). The cochain formulas and their current application are derived below.

## The actual deformation datum

Let
\[
0\longrightarrow I\longrightarrow A'\longrightarrow A
\longrightarrow0,\qquad I^2=0,
\tag{1}
\]
be an equivariant square-zero extension of commutative rings, normally a step between finite local Artin rings. Let \(G=C_3=\langle g\rangle\) act on (1). This is the constant cyclic group with the supplied curve action, not the node group scheme \(\mu_3\).

Assume supplied:

* The actual connective homological current complex \(\mathsf C'\), with its strict semilinear \(G\)-action over \(A'\).
* The actual \(G\)-equivariant target line \(\mathcal L'\), concentrated in degree zero. Put \(\mathcal L=A\otimes_{A'}\mathcal L'\).
* The actual residual or boundary current complex \(\mathsf C_A\), its evaluator \(\epsilon_A:\mathsf C_A\to\mathcal L[0]\), and the specified comparison
    \[
    \gamma:D:=A\otimes_{A'}^{\mathbf L}\mathsf C'
    \longrightarrow\mathsf C_A.
    \tag{2}
    \]

The extension problem is to find an equivariant degree-zero functional
\[
\epsilon':\mathsf C'\longrightarrow\mathcal L'[0]
\quad\text{whose reduction is}\quad
\epsilon=\epsilon_A\gamma:D\longrightarrow\mathcal L[0].
\tag{3}
\]
The comparison (2) is kept as a map. No identification of its two sources, full boundary factorization, or base-change equivalence is presumed. When \(\gamma\) is an isomorphism on zeroth homology, (3) is exactly extension of the prescribed ordinary residual trace. More generally, it is extension with the specified actual boundary-channel comparison.

The action on a Hom module is the actual semilinear action
\[
(h\cdot f)(x)
=h_{\mathcal L}\bigl(f(h_{\mathsf C}^{-1}x)\bigr).
\tag{4}
\]
It includes both the base-ring automorphism and the target Hodge linearization. A scalar Hodge frame does not delete that linearization.

## A resolution without envelope flatness

Choose a connective, degreewise \(A'\)-projective resolution
\[
P'_\bullet\xrightarrow{\simeq}\mathsf C',
\tag{5}
\]
with strict semilinear \(G\)-action compatible with the supplied action. A functorial free resolution on underlying module elements supplies such a model without averaging over \(G\). Specified actual maps, such as the vacuum, may be retained in a relative resolution. The terms need not be projective over a group algebra; group cochains will be taken separately.

For an actual current source
\[
\mathsf C'=A'\otimes_{U'}^{\mathbf L}M',
\]
first choose a free right \(U'\)-resolution of the augmentation module \(A'\), then tensor with the actual insertion \(M'\). This computes the current source without assuming that \(U'\) is \(A'\)-flat. If \(M'\) is \(A'\)-projective, the resulting terms are already \(A'\)-projective. Otherwise resolve the resulting complex over \(A'\) as in (5). A relative bar complex over \(A'\) is not used as a resolution without the hypotheses that make it valid.

Set \(P_\bullet=A\otimes_{A'}P'_\bullet\). It models \(D\), not an automatically identified ordinary residual current complex. The prescribed map (3) is represented by
\[
\epsilon:P_0\longrightarrow\mathcal L,\qquad
\epsilon d_1=0,\qquad h\epsilon=\epsilon.
\tag{6}
\]
Because \(P'_0\) is projective, choose an \(A'\)-linear lift
\[
\widetilde\epsilon:P'_0\longrightarrow\mathcal L'.
\tag{7}
\]
No Ward or equivariance condition is imposed on this preliminary lift.

The target line gives an exact sequence
\[
0\longrightarrow T:=I\mathcal L'
\longrightarrow\mathcal L'\longrightarrow\mathcal L
\longrightarrow0,\qquad
T\cong I\otimes_A\mathcal L.
\tag{8}
\]
This identification uses flatness of the target line, not flatness of a current envelope.

## The obstruction complex

In nonnegative cohomological degree \(q\), put
\[
\begin{aligned}
\mathcal F'^q&=\operatorname{Hom}_{A'}(P'_q,\mathcal L'),\\
\mathcal F^q&=\operatorname{Hom}_A(P_q,\mathcal L),\\
\mathcal M^q&=\operatorname{Hom}_{A'}(P'_q,T)
=\operatorname{Hom}_A(P_q,T).
\end{aligned}
\tag{9}
\]
Use the internal differential
\[
d_{\rm H}(f)=f\,d_{q+1}.
\tag{10}
\]
Projectivity of the terms of \(P'\) gives a degreewise exact sequence of equivariant complexes
\[
0\longrightarrow\mathcal M
\longrightarrow\mathcal F'
\longrightarrow\mathcal F
\longrightarrow0.
\tag{11}
\]
Here
\[
\mathcal M\simeq R\operatorname{Hom}_A(D,T).
\tag{12}
\]
There is no substitution of \(I\otimes_A R\operatorname{Hom}_A(D,\mathcal L)\) for (12); such a tensor-Hom identification would need additional hypotheses.

Use the inhomogeneous group-cochain double complex
\[
\mathcal O^{p,q}=C^p(G,\mathcal M^q),
\qquad p,q\geq0,\qquad
D_{\rm tot}=\delta_G+(-1)^p d_{\rm H}.
\tag{13}
\]
The group action can be semilinear over \(A\); \(\delta_G\) is the group-cochain differential on the underlying additive modules. The resulting cohomology carries the invariant-scalar action. Define
\[
\mathbb H^r(G,\mathcal M)
=H^r\operatorname{Tot}\mathcal O^{\bullet,\bullet}.
\tag{14}
\]
Every total degree has finitely many bidegrees, so this first-quadrant totalization requires no completion.

## The explicit Ward and equivariance pair

The preliminary lift has two defects:
\[
\boxed{
\begin{aligned}
w&=\widetilde\epsilon\,d_1
\in\mathcal M^1,\\
c_h&=h\cdot\widetilde\epsilon-\widetilde\epsilon
\in\mathcal M^0,\qquad h\in G.
\end{aligned}
}
\tag{15}
\]
They take values in \(T\) because the reduced map satisfies (6). Since \(I^2=0\), they factor through the terms of \(P\).

On a literal degree-one current row,
\[
w(\xi\mid m)=
\widetilde\epsilon\bigl(\rho'(\xi)m\bigr),
\tag{16}
\]
with every actual endpoint and current coefficient included in \(\rho'(\xi)m\). If the free model has extra generators for coefficient, Hasse or envelope relations, (15) applies to them as well.

The exact compatibility equations are
\[
\boxed{
d_{\rm H}w=0,\qquad
\delta_Gw=d_{\rm H}c,\qquad
\delta_Gc=0.
}
\tag{17}
\]
The first follows from \(d_1d_2=0\). The second is
\[
h\cdot(\widetilde\epsilon d_1)-\widetilde\epsilon d_1
=(h\cdot\widetilde\epsilon-\widetilde\epsilon)d_1,
\]
using the actual equivariance of the differential. The third is
\[
h\cdot c_k-c_{hk}+c_h=0.
\]
Thus \(w\), in bidegree \((0,1)\), and \(c\), in bidegree \((1,0)\), form one total degree-one cocycle.

Changing the preliminary lift by any \(b\in\mathcal M^0\) gives
\[
\boxed{
\widetilde\epsilon\longmapsto\widetilde\epsilon+b,
\qquad
(w,c)\longmapsto
(w+d_{\rm H}b,\;c+\delta_Gb).
}
\tag{18}
\]
Consequently
\[
\boxed{
\operatorname{ob}_G(\epsilon)
=[w,c]\in
\mathbb H^1\!\left(G,R\operatorname{Hom}_A(D,T)\right)
}
\tag{19}
\]
is independent of the preliminary lift and valid resolution model.

Intrinsically, it is the composite
\[
\mathsf C'\longrightarrow D
\xrightarrow{\epsilon}\mathcal L
\longrightarrow T[1]
\tag{19a}
\]
in the equivariant derived category, where the last arrow is the boundary of (8). Derived restriction-extension adjunction identifies its group with (19). Thus the cocycle is the actual connecting morphism for the target coefficient extension.

The class vanishes if and only if the required functional (3) exists. Vanishing is equivalent to a correction \(b\in\mathcal M^0\) satisfying
\[
d_{\rm H}b=-w,\qquad \delta_Gb=-c.
\tag{20}
\]
Then \(\widetilde\epsilon+b\) kills every actual current boundary and is equivariant. Conversely, any extension differs from (7) by such a \(b\). Since the source is connective and the target is a degree-zero line, the mapping complex has no negative degree; a total degree-zero correction has exactly this one component.

If a nonconnective geometric total complex is added later, use the same connecting class in its full mapping complex. Total degree-zero corrections can then have further components; the pair (15) is not asserted to exhaust that enlarged cochain datum.

## The cyclic formula without division by three

For \(G=C_3\), use the integral periodic resolution. Put
\[
\Delta=g-1,\qquad \mathsf N=1+g+g^2.
\]
Its cochain differentials are
\[
\mathcal M\xrightarrow{\Delta}\mathcal M
\xrightarrow{\mathsf N}\mathcal M
\xrightarrow{\Delta}\mathcal M\xrightarrow{\mathsf N}\cdots.
\tag{21}
\]
The pair is
\[
\boxed{
w=\widetilde\epsilon d_1,\qquad
c=\Delta\widetilde\epsilon,\qquad
d_{\rm H}w=0,\quad
\Delta w=d_{\rm H}c,\quad
\mathsf Nc=0.
}
\tag{22}
\]
Gauge correction means
\[
(w,c)\longmapsto(w+d_{\rm H}b,\;c+\Delta b).
\tag{23}
\]
The norm equation is the telescoping identity
\((g^3-1)\widetilde\epsilon=0\), without \(1/3\).

The obstruction can be resolved in two actual stages. First solve \(d_{\rm H}b_0=-w\), which is possible precisely when the ordinary Ward obstruction \([w]\in H^1(\mathcal M)\) vanishes. Then
\[
c_0=c+\Delta b_0\in Z^0(\mathcal M),
\qquad \mathsf Nc_0=0.
\]
The remaining obstruction is
\[
\boxed{
[c_0]\in H^1\!\left(C_3,Z^0(\mathcal M)\right)
=\frac{\ker(\mathsf N:Z^0(\mathcal M)\to Z^0(\mathcal M))}
{\Delta Z^0(\mathcal M)}.
}
\tag{24}
\]
Changing the Ward correction changes \(c_0\) by a group coboundary. This does not presume that a nonequivariant trace can be averaged.

Equivalently, the first-quadrant spectral sequence has
\[
E_2^{p,q}=H^p(G,H^q(\mathcal M))
\Longrightarrow\mathbb H^{p+q}(G,\mathcal M),
\tag{25}
\]
and its low-degree exact sequence begins
\[
0\longrightarrow H^1(G,H^0\mathcal M)
\longrightarrow\mathbb H^1(G,\mathcal M)
\longrightarrow H^0(G,H^1\mathcal M)
\longrightarrow H^2(G,H^0\mathcal M).
\tag{26}
\]
The relation \(\Delta w=d_{\rm H}c\) explicitly joins the two obstruction layers.

## The small-extension sequence and its gauge space

Applying group cochains to (11) remains degreewise exact. Put
\[
\begin{aligned}
\operatorname{Ev}_G(\mathsf C',\mathcal L')
&=H^0\operatorname{Tot}C^\bullet(G,\mathcal F'),\\
\operatorname{Ev}_G(D,\mathcal L)
&=H^0\operatorname{Tot}C^\bullet(G,\mathcal F).
\end{aligned}
\]
These are the actual equivariant degree-zero functionals. The long exact sequence gives
\[
\boxed{
0\longrightarrow\mathbb H^0(G,\mathcal M)
\longrightarrow\operatorname{Ev}_G(\mathsf C',\mathcal L')
\longrightarrow\operatorname{Ev}_G(D,\mathcal L)
\xrightarrow{\operatorname{ob}_G}
\mathbb H^1(G,\mathcal M).
}
\tag{27}
\]
For \(\epsilon_A\), use its specified pullback \(\epsilon_A\gamma\) in the third term. If its fiber is nonempty, that fiber is a torsor under
\[
\mathbb H^0(G,\mathcal M)
=\operatorname{Hom}_A(H_0D,T)^G.
\tag{28}
\]
The allowed gauge changes are therefore themselves equivariant Ward functionals.

If (1) is a small extension of local Artin rings, meaning that the maximal ideal of \(A'\) annihilates \(I\), then \(I\) is a vector space over the residue field \(k\). Retaining the actual residue action,
\[
\mathcal M\simeq
R\operatorname{Hom}_k
\left(k\otimes_A^{\mathbf L}D,\;
I\otimes_k\mathcal L_k\right).
\tag{29}
\]
In the chosen model this is the literal complex
\(\operatorname{Hom}_k(k\otimes_A P_\bullet,I\otimes_k\mathcal L_k)\).
The derived residue source is not replaced by its zeroth homology.

For a tower of Artin thickenings, apply (27) at each square-zero step with the actual source and the preceding functional. Each obstruction is attached to the functional already obtained at that step. This neither assumes an earlier lift exists nor selects one by division by the group order.

For prescribed additional boundary values, corrections must vanish under the actual restriction map. If that restriction is degreewise surjective on the Hom complexes, replace \(\mathcal M\) by its kernel. In general retain the homotopy fiber of the restriction of derived Hom complexes, including its higher relation terms.

## The current kernel and its retained Tor

Let
\[
U'\twoheadrightarrow U,\qquad J=\ker(U'\to U),
\]
be the actual equivariant envelope map, and let
\[
0\longrightarrow N\longrightarrow M'\longrightarrow Q
\longrightarrow0
\tag{30}
\]
be the actual insertion sequence, with \(Q\) a \(U\)-module. The kernel \(J\) includes the coefficient and state-current relations imposed by the map. The base relation \(I^2=0\) does not imply \(J^2=0\).

Use the augmentation right modules \(A'\) and \(A\), and put
\[
\begin{aligned}
\mathsf C'&=A'\otimes_{U'}^{\mathbf L}M',\\
D&=A\otimes_{U'}^{\mathbf L}M',\\
\mathsf C_A&=A\otimes_U^{\mathbf L}Q,\\
\mathcal E&=\operatorname{Fib}
\left(U\otimes_{U'}^{\mathbf L}U\to U\right),\\
T_Q&=A\otimes_U^{\mathbf L}\mathcal E
\otimes_U^{\mathbf L}Q.
\end{aligned}
\tag{31}
\]
The natural map \(D\to\mathsf C_A\) first reduces coefficients and then changes the current envelope. Its fiber \(F\) belongs to the exact equivariant triangle
\[
\boxed{
A\otimes_{U'}^{\mathbf L}N
\longrightarrow F
\longrightarrow T_Q
\xrightarrow{\Phi}
\left(A\otimes_{U'}^{\mathbf L}N\right)[1].
}
\tag{32}
\]
This follows by composing the coefficient and current-change triangles. The connecting map is the actual [conormal insertion transgression](conormal-insertion-transgression.md), not a freely chosen homotopy.

The full envelope correction has
\[
\boxed{
\begin{aligned}
H^{-1}(\mathcal E)&=J/J^2,\\
H^{-2}(\mathcal E)&=\ker(J\otimes_{U'}J\to J),\\
H^{-r}(\mathcal E)&=\operatorname{Tor}_{r-2}^{U'}(J,J),
\qquad r\geq3.
\end{aligned}
}
\tag{33}
\]
Both outer \(U\)-actions remain. On a coefficient lift \(m\in M'\) of \(q\in Q\), the first two parts of \(\Phi\) are
\[
[j]\otimes q\longmapsto[jm]\in N/JN,
\tag{34}
\]
and
\[
\left(\sum_i a_i\otimes b_i\right)\otimes q
\longmapsto\sum_i a_i\otimes b_im
\in\ker(J\otimes_{U'}N\to N),
\quad\sum_i a_ib_i=0.
\tag{35}
\]
These are balanced over the actual envelope and give actual degree-two compatibility for a first-order correction.

Applying \(R\operatorname{Hom}_A(-,T)\) to
\(F\to D\to\mathsf C_A\to F[1]\) gives
\[
R\operatorname{Hom}_A(\mathsf C_A,T)
\longrightarrow R\operatorname{Hom}_A(D,T)
\longrightarrow R\operatorname{Hom}_A(F,T)
\longrightarrow[1].
\tag{36}
\]
Taking group-cochain hypercohomology preserves this triangle. Replacing the obstruction complex by \(R\operatorname{Hom}_A(\mathsf C_A,T)\) therefore requires the actual comparison (36); equality of ordinary current coinvariants does not suffice. Equations (32)–(35) retain its conormal, coefficient-kernel and higher-Tor data.

For the separating boundary, retain the supplied map
\[
\mathsf C_{\mathcal A}\otimes_{\mathcal A}^{\mathbf L}B
\longrightarrow\mathsf C_{\rm boundary}.
\tag{37}
\]
First keep current base change and its correction. Then compose with the actual node-vacuum-channel map and the original boundary trace. The latter is not promoted to an equivalence of full sources.

## Evaluation on the invariant vacuum

Suppose the actual source has the supplied equivariant vacuum map
\[
v:A'[0]\longrightarrow\mathsf C'.
\tag{38}
\]
Precomposition gives a natural map
\[
\boxed{
\operatorname{ev}_v:
\mathbb H^1\!\left(G,R\operatorname{Hom}_A(D,T)\right)
\longrightarrow H^1(G,T).
}
\tag{39}
\]
In a model retaining the fixed vacuum as a degree-zero cycle, it sends the pair to
\[
[c_h(v)]_{h\in G}.
\tag{40}
\]
The Ward component has no contribution to this scalar group cocycle. Gauge change adds the coboundary of \(b(v)\). The derived description gives the same map when a chosen resolution represents the vacuum through a comparison rather than a literal basis vector.

If the target frame is invariant and
\(\widetilde F=\widetilde\epsilon(v)\), then
\[
c_g(v)=g(\widetilde F)-\widetilde F.
\tag{41}
\]
A homotopy of evaluator maps cannot change the value on the vacuum cycle in a target concentrated in degree zero.

For trivial \(C_3\)-action on \(T\),
\[
H^1(C_3,T)=T[3].
\tag{42}
\]
In characteristic three this is all of \(T\), and every scalar coboundary is zero. A nonzero value in (41) therefore proves that the full obstruction (19) is nonzero, independently of its other Ward and higher-current components.

## The supplied finite separating deformation

Use the actual characteristic-three base
\[
\mathcal A=k[\alpha,z]/(\alpha^3,z^3),\qquad
g(\alpha)=\alpha+z^2,\qquad g(z)=z,\qquad
B=\mathcal A/(z).
\tag{43}
\]
The supplied geometric source has four vacuum marks, three permuted and one fixed, with affine complement. Its current complex has the strict semilinear action and invariant vacuum above. At \(z=0\), the actual node-vacuum-channel comparison supplies a trace with vacuum value
\[
F_0=a_n^2(1+n\alpha^2).
\tag{44}
\]
Only this specified boundary channel is used; full factorization of the current source is not assumed.

There is a relative two-step square-zero tower
\[
B
\longleftarrow
\mathcal A_1:=\mathcal A/(z^2)
\longleftarrow
\mathcal A.
\tag{45}
\]
The second kernel is
\[
I_2=z^2k[\alpha]/(\alpha^3),\qquad I_2^2=0,\qquad g|_{I_2}=1.
\tag{46}
\]
If an equivariant functional has been obtained at the middle stage, its vacuum value is \(F_0+zH_1(\alpha)\). Every scalar lift has the form
\[
\widetilde F=F_0+zH_1(\alpha)+z^2H_2(\alpha).
\]
Exact substitution in (43) gives
\[
g(zH_1)-zH_1=0,\qquad
g(z^2H_2)-z^2H_2=0,
\]
and hence
\[
\boxed{
\operatorname{ev}_v\operatorname{ob}_G(\epsilon_1)
=
2na_n^2\alpha z^2
\quad\text{in }H^1(C_3,I_2)=I_2.
}
\tag{47}
\]
Normal scalar corrections, Ward corrections and changes of preliminary lift cannot alter this image. The possible obstruction at the first step remains separate; no first-step extension is asserted.

The coefficient can also be isolated by a one-dimensional small extension:
\[
A'=k[\alpha,z]/(\alpha^3,z^3,\alpha^2z^2),\qquad
A=A'/(\alpha z^2),\qquad
I=k\alpha z^2.
\tag{48}
\]
Both rings are stable under (43), the maximal ideal of \(A'\) annihilates \(I\), and \(G\) acts trivially on \(I\). Formula (47) maps to the identical coefficient in \(H^1(C_3,I)=I\). This is a quotient step of the supplied nine-dimensional base, not an additional deformation geometry.

The supplied mixed-characteristic refinement is
\[
\mathcal A_R=R[\xi,z]/(\xi^3,z^3,\xi^2z^2),\qquad
g(\xi)=\xi+2\zeta z^2,\qquad g(z)=\zeta z,
\tag{49}
\]
with \(\zeta\) a primitive cube root and the given \(\beta^2=-3\). Retain the supplied Hodge frame and boundary normalization
\[
F_0=a_n^2
\left(1-4n\beta\xi+n(1-24n)\xi^2\right).
\tag{50}
\]
The square-zero step \(\mathcal A_R\to\mathcal A_R/(z^2)\) has kernel
\[
I_R=z^2R[\xi]/(\xi^2),
\]
on which \(g\) acts by \(\zeta^2\). For an invariant target frame the scalar obstruction group is
\[
H^1(C_3,I_R)
=\frac{\ker(1+\zeta^2+\zeta^4)}{(\zeta^2-1)I_R}
=\frac{I_R}{(\zeta^2-1)I_R}.
\tag{51}
\]
Map (39) sends the functional obstruction to the supplied geometric class represented by \(g\widetilde F-\widetilde F\) in (51). Its full Ward and current-kernel components remain in (19). The cyclotomic action is retained before passing to the specified quotient. The square-zero theorem applies over \(R\) and over its finite Artin coefficient quotients.

## The companion finite trace criterion

The companion separating evaluator construction supplies a direct module-level criterion on (43). With \(M=H_0\mathsf C_{\mathcal A}\), its invariant Frobenius functionals
\[
\ell_{\mathcal A}=[\alpha^2z^2],
\qquad \ell_B=[\alpha^2]
\]
identify equivariant trace extension with extension of a scalar functional across
\[
\iota_G:(M/zM)_G\longrightarrow M_G,\qquad
[m]\longmapsto[z^2m].
\tag{52}
\]
The criterion is that the pulled-back actual boundary functional
\(\ell_B\epsilon_B\) annihilate \(\ker\iota_G\). Its proof belongs to that companion; it is not repeated here.

The criterion and (19) test the same specified trace-lifting problem at their respective stages. They are not asserted to identify their ambient obstruction groups. The companion retains
\[
\ker\!\left(M/zM\xrightarrow{z^2}M\right)
=\operatorname{Tor}_2^{\mathcal A}(B,M),
\tag{53}
\]
and the additional group-coinvariant kernel. The current source's derived base-change correction still belongs to (32)–(37). Thus using (52) does not replace the actual source by a flat module or discard its higher comparison.

## What is being lifted

The unknown in (20) is one actual linear functional. It must kill the supplied current boundaries, obey the supplied cyclic action, and retain its prescribed boundary value. No identity transition bimodule is being lifted, no assertion that every source class lifts is needed, and no integral identification of a full physical dual with the primal module is demanded.

Conversely, existence of the deformed current complex and the boundary trace does not prove that (19) vanishes. A holomorphic state or OPE witness must supply an actual correction satisfying both equations in (20), with (32)–(35) retained. On the separating source, such a witness necessarily makes the detected class (47), or its mixed-characteristic image under (39), zero.

The result is the exact functional-extension criterion, its gauge space, and its current-kernel compatibility. No extension across the obstructed step is constructed here.
