# Finite sphere periods and torsion vacuum extensions

The finite sphere-period carrier has a concrete integral interpretation: its linear dual with coefficients in any \(R\)-module \(N\) classifies graded extensions of the vacuum seed by \(S\otimes_RN\). The classification uses the complete diagonal-pole residue relation and a unique creation-normalized cocycle. Torsion coefficients are therefore an actual additional module channel, outside the earlier torsion-free vacuum projectivity lemma.

There is also an explicit new residue boundary. At a prime above \(p\), it eliminates every strong-generator mode whose index plus one is a unit. Only the translation defect and indices \(j\) with \(p\mid j+1\) remain. Consequently the full sphere \(H_1\) vanishes when \(S_1=0\) and the actual integral seed is strongly generated in weights strictly below \(p\). This structural vanishing does not identify or annihilate the selected elliptic mark.

These are author derivations awaiting independent review. The unit entry was reread in full for this batch. The original clearing \(\alpha\), canonical Bockstein, literal dual and geometric normalization are retained.

## Fixed source and an actual finite relation presentation

Let \(R\) be the original DVR, with fraction field \(K\), residue characteristic \(p\), and conformal integral seed \(S\). Use exactly the total-degree-zero sphere source of [holomorphic-cycle-period.md](holomorphic-cycle-period.md). In particular,
\[
C_0=S^\vee\otimes S,\qquad
d_1[u;m;\varphi;v]
=\varphi\otimes u_mv-(\varphi\circ u_m)\otimes v,
\tag{1}
\]
where \(S^\vee=\bigoplus_r\operatorname{Hom}_R(S_r,R)\) is the literal restricted dual. The one-current quotient retains every Hasse relation. The raw two-current source contains every rational kernel in
\[
R[z_1^{\pm1},z_2^{\pm1},(z_1-z_2)^{-1}],
\]
with its collision and all four endpoint residues. No ordinary CE replacement is used.

Write \(H=H_1(C_\bullet^{(0)})\). The earlier endpoint and strong-word reductions give a surjection
\[
\iota:\mathcal E_S=
\bigoplus_i\ \bigoplus_{j=0}^{h_i-1}S_{h_i-j-1}^{\vee}
\twoheadrightarrow H,
\qquad
\varphi\longmapsto
Q(g_i,j;\varphi)=[g_i;j;\varphi;\mathbf1],
\tag{2}
\]
for a fixed finite integral strong generating set \(g_i\), of weights \(h_i\).

This can be made into an explicit residue-relation presentation. Let \(F_1\) denote the raw one-current source in total degree zero and \(J\subset F_1\) its full Hasse relation module. Choose integral strong-word expansions of a basis of each \(S_r\). Apply the actual reductions in the earlier note, in a fixed order, to obtain an \(R\)-linear reduction
\[
q:F_1\longrightarrow\mathcal E_S.
\]
Choose it to be the identity on the generator representatives in (2). Its construction retains an actual two-current witness and a Hasse witness for
\[
x-H_0d_1x-\iota q(x)
\in d_2\widetilde C_2+J,
\qquad
H_0(\varphi\otimes v)=[v;-1;\varphi;\mathbf1].
\tag{3}
\]
For a cycle, the middle term vanishes. Thus
\[
\boxed{
H\cong
\mathcal E_S/
\bigl(q(J)+q(d_2\widetilde C_2)\bigr).
}
\tag{4}
\]
Both inclusions follow directly from (3), and every row of the relation module has an actual finite residue or Hasse witness.

The relation module in (4) is finitely generated because \(\mathcal E_S\) is finite over the Noetherian ring \(R\). Hence finitely many actual rows furnish a presentation
\[
R^b\xrightarrow{A}\mathcal E_S\longrightarrow H\longrightarrow0.
\tag{5}
\]
This is not a claimed uniform bound on \(b\), state heights or pole orders. One can enumerate the actual rows and maintain their span, but the argument alone supplies no effective stopping bound. Under the established characteristic-zero rationality comparison, \(A\otimes K\) has full row rank and \(H\) is finite torsion.

## An integral low-degree extension comparison

For any \(R\)-module \(N\), put \(S_N=S\otimes_RN\). Consider graded admissible \(S\)-modules and degree-preserving extensions
\[
0\longrightarrow S_N\longrightarrow E\longrightarrow S\longrightarrow0.
\tag{6}
\]
The grading is compatible with all modes. At this point it does not require the operator \(L_0\) on \(E_r\) to equal \(rI\). The coefficient module \(N\) may have torsion.

**Integral extension theorem.** For this exact source there is a natural isomorphism
\[
\boxed{
\operatorname{Ext}_{S,\mathrm{gr}}^1(S,S_N)
\cong\operatorname{Hom}_R(H,N).
}
\tag{7}
\]
Here the extension group consists of (6), with the literal full module identities. No identification with ordinary current-Lie-algebra extensions is asserted.

The proof is an integral version of the explicit cocycle construction in [Cardoso–van Ekeren–Guzman–Heluani, §5](https://arxiv.org/html/2408.06444v1#S5). The following details explain why no field duality or exactness of dualization is required.

Every grade of the quotient \(S\) is free. Choose a graded \(R\)-linear section \(s:S\to E\), and set
\[
\xi(a,z)v=Y_E(a,z)s(v)-s(Y_S(a,z)v)\in S_N((z)).
\tag{8}
\]
Pairing its coefficients with the original finite free grade dual gives
\[
f_\xi([a;m;\varphi;v])
=\langle\varphi,\xi(a)_m v\rangle\in N.
\tag{9}
\]
The complete module Borcherds identity is precisely \(f_\xi d_2=0\). The divided state-translation identities give every Hasse relation; these follow from the module vacuum iterate identity without division by a factorial. Changing the section changes \(f_\xi\) by a functional composed with \(d_1\). Thus (9) defines a homomorphism \(H\to N\).

Conversely, the actual creation homotopy satisfies
\[
d_1H_0c=c-\operatorname{ev}(c)c_0,\qquad
c_0=\varphi_0\otimes\mathbf1.
\tag{10}
\]
Consequently \(d_1C_1=\ker(\operatorname{ev})\) and this image is split by \(H_0\). For \(\chi:H\to N\), define on \(C_1\)
\[
f_\chi(x)=
\chi\bigl([x-H_0d_1x]\bigr).
\tag{11}
\]
The bracket in (11) is a cycle class. This functional kills \(d_2\). It also satisfies
\[
f_\chi H_0=0,
\tag{12}
\]
because the possible leftover is a multiple of the unit-current cycle \(H_0c_0\), which has the explicit diagonal-pole boundary in the earlier note.

Finite freeness of each \(S_r\) identifies
\[
\operatorname{Hom}_R(S_r^\vee,N)=S_r\otimes_RN.
\]
Equation (9) therefore reconstructs unique degree-compatible coefficients \(\xi(a)_m v\). Truncation follows from the grading. On \(E=S_N\oplus S\), set
\[
Y_E(a,z)=
\begin{pmatrix}
Y_{S_N}(a,z)&\xi(a,z)\\
0&Y_S(a,z)
\end{pmatrix}.
\tag{13}
\]
All five residues in \(d_2\) give the off-diagonal Borcherds identity for (13). The unit-current boundary gives \(\xi(\mathbf1,z)=0\), hence the module unit identity. The Hasse quotient gives the full state-translation identities. Thus (13) is an actual integral vertex-module extension.

Finally, a functional zero on cycles is a coboundary because (10) splits \(d_1C_1\). This proves both inverseness and the equivalence relation in (7). It does not use injectivity of \(N\), perfectness of \(B\), or an integral geometric Ext theorem in higher degree.

## The normalized vacuum defect is the finite generator datum

Let \(e\in E_0\) lift the vacuum. There is a canonical normalized section
\[
s_e(a)=a_{-1}e.
\tag{14}
\]
It is a graded \(R\)-linear section, whether or not \(e\) is vacuum-like. Its cocycle satisfies
\[
\xi(a)_{-r-1}\mathbf1=0\qquad(r\ge0),
\tag{15}
\]
by the full state Hasse identity and (14). Replacing \(e\) by another lift changes \(s_e\) by a scalar \(S\)-module homomorphism, so the normalized cocycle itself is unchanged.

The values of (7) on the finite carrier are therefore exactly
\[
\boxed{
\chi\bigl(Q(g_i,j;\varphi)\bigr)
=\langle\varphi,(g_i)_j e\rangle,
\qquad 0\le j<h_i.
}
\tag{16}
\]
The entire extension is reconstructed from these finitely many actual vacuum defects by (3) and (11). In the finite presentation (5), its coefficient vectors are precisely
\[
\operatorname{Hom}_R(H,N)
=
\ker\!\left(A^{\mathsf t}:
\operatorname{Hom}_R(\mathcal E_S,N)\to N^b\right).
\tag{17}
\]

For torsion-free \(N\), finite torsion of \(H\) makes (17) zero. This recovers the corresponding vacuum splitting. For \(N=K/R\), equation (17) is the faithful torsion dual of \(H\); for \(N=R/\pi^aR\), it records bounded torsion-coefficient extensions. The middle module in (6) has torsion in these cases and lies outside the torsion-free projectivity category. Projectivity in that earlier category cannot be applied to (6).

## The finite Bockstein lies one degree higher

The actual relation matrix gives a concrete higher obstruction without asserting a higher geometric comparison. Since \(A\otimes K\) has full row rank, its dual is injective over \(K\). There is a canonical isomorphism
\[
\boxed{
\operatorname{Hom}_R(H,K/R)
\cong
\operatorname{Tor}_R\operatorname{coker}(A^{\mathsf t}).
}
\tag{17a}
\]
To construct it, lift a character \(\chi\) along the finite free carrier to a functional \(x\in\operatorname{Hom}_R(\mathcal E_S,K)\). Every actual relation evaluates integrally, so \(A^{\mathsf t}x\in R^b\). Send
\[
\chi\longmapsto[A^{\mathsf t}x]
\quad\text{in}\quad
R^b/A^{\mathsf t}\mathcal E_S^*.
\tag{17b}
\]
Changing the lift adds an integral coboundary. Injectivity follows from the injectivity of \(A^{\mathsf t}\) over \(K\); conversely, a torsion class in the displayed cokernel has a preimage over \(K\), which supplies \(\chi\). This proves (17a).

Equivalently, the actual finite relation complex has the perfect torsion linking pairing
\[
H\times\operatorname{Tor}_R\operatorname{coker}(A^{\mathsf t})
\longrightarrow K/R,
\qquad
([e],[A^{\mathsf t}x])\longmapsto x(e)\bmod R.
\tag{17c}
\]
This is evaluation duality of the finite residue presentation. It is not an identification with the physical invariant form, the selected Gram line, or a self-duality of the complete chiral complex.

The torsion has therefore moved from degree-one homology to degree-two cohomology of an actual finite presentation. Vanishing of torsion-free vacuum self-extensions says that \(\operatorname{Hom}_R(H,R)=0\); it does not kill (17a). A proposed higher integral Ext comparison must still identify this specific residue Bockstein with an extension class in a category where a splitting theorem applies. That identification has not been supplied by the existing projectivity lemma. None of (17a)–(17c) rescales the original primitive or its selected Bockstein.

## An explicit translation residue removes the good indices

For homogeneous \(a\), \(m\ge0\), and
\(\varphi\in S_{\operatorname{wt}(a)-m-1}^\vee\), take the actual kernel \(z_2^{m+1}\) with insertions \(\omega,a\) and vacuum right endpoint. The five residues give
\[
\boxed{
\begin{aligned}
d_2\left(z_2^{m+1}\omega\otimes a\otimes\varphi\otimes\mathbf1\right)
={}&(m+1)Q(a,m;\varphi)\\
&+Q(a,m+1;\varphi\circ T)\\
&-Q(\omega,0;\varphi\circ a_{m+1}).
\end{aligned}
}
\tag{18}
\]
Indeed, the collision is \(-Q(Ta,m+1;\varphi)\), converted by the integral Hasse relation into the first term. The two infinity contacts are exactly the last two terms. The two finite-zero contacts vanish by vacuum creation. Thus no current endpoint has been dropped.

When \(p\nmid m+1\), (18) eliminates \(Q(a,m;\varphi)\) in favor of the translation slot \(Q(\omega,0;-)\) and the next index. Iterating terminates when the dual grade becomes negative. Therefore
\[
\boxed{
S_1^\vee\ \oplus\
\bigoplus_i\ \bigoplus_{\substack{0\le j<h_i\\p\mid j+1}}
S_{h_i-j-1}^{\vee}
\twoheadrightarrow H.
}
\tag{19}
\]
The first summand maps by \(Q(\omega,0;-)\); adjoining \(\omega\) to the chosen strong generating set does not change the argument.

**Low-weight vanishing criterion.** If \(S_1=0\) and the actual integral seed is strongly generated by states of weights \(<p\), then
\[
\boxed{H_1(C_\bullet^{(0)})=0.}
\tag{20}
\]
This does not require holomorphicity once the stated integral strong generation holds. In particular, weight-two strong generation and \(S_1=0\) remove this sphere-period group at three. The statement concerns the actual seed and cannot be transferred from a merely rational strong generating set without checking its integral span.

At general weights, the indices divisible by \(p\) in (19) are explicit remaining channels. Neither their torsion order nor their selected cubic or dyadic observation has yet been forced to vanish.

## The conformal and current defect retain small-characteristic channels

For a normalized extension put
\[
t=L_{-1}e\in S_1\otimes N,\qquad
s=L_0e\in N\mathbf1.
\tag{21}
\]
The whole translation and grading defects are determined by these vacuum values:
\[
\xi(\omega)_0(a)=a_{-1}t,\qquad
\xi(\omega)_1(a)=s\,a.
\tag{22}
\]
These follow by commuting \(L_{-1}\) and \(L_0\) with \(a_{-1}\) in (14).

Since \(L_1e=0\), the actual Virasoro relation gives
\[
L_1t=2s\mathbf1.
\]
The original strongly rational seed has \(L_1S_1=0\). Hence
\[
\boxed{2s=0.}
\tag{23}
\]
At an odd prime every extension in (7) is physically graded by \(L_0\). At two, an additional scalar grading defect can remain. A divided Möbius action on the middle module is an extra condition; the full state Hasse quotient alone does not silently supply that action.

For a current \(a\in S_1\), the same mode commutator gives
\[
a_0e=a_1t,\qquad a_0t=0.
\tag{24}
\]
Thus current-generator defects are the actual current pairing with the translation defect, which is central under the integral current action. These are precisely the weight-one specialization of (18), not new free scalar parameters.

More generally, if \(x_{a,m}=a_me\), then (18) is the exact recurrence
\[
(m+1)x_{a,m}
=a_{m+1}t-Tx_{a,m+1}.
\tag{25}
\]
A nonunit \(m+1\) cannot be canceled. This identifies the concrete residue-characteristic obstruction left after the finite reduction.

## Strict physical grading is an additional source quotient

Put \(q_\omega=[Q(\omega,1;\varphi_0)]\in H\). Equations (16) and (22) identify its value with the scalar grading defect:
\[
\chi(q_\omega)=s.
\]
It follows that the functor of extensions (6) satisfying the strict condition \(L_0|_{E_r}=rI\) is represented by
\[
\boxed{H_{\mathrm{phys}}=H/Rq_\omega.}
\tag{26}
\]
This is an exact consequence of the integral extension comparison. At odd primes it changes nothing, since (23) already gives \(q_\omega=0\). At two it can remove a genuine source class, as the companion calculation below demonstrates.

The quotient (26) is not a new boundary in the original residue complex. Algebraically one could realize it by adjoining a degree-two cell \(b\) with \(db=Q(\omega,1;\varphi_0)\); a geometric conformal-equivariant refinement would have to supply and justify that added relation. Taking ordinary invariants for the grading torus does not do so: this cycle already has total degree zero. Requiring the infinitesimal torus action to agree with the module's \(L_0\) is the extra compatibility condition.

In particular, a map from the selected physical Gram carrier into (26) must still extend its evaluator across the added cell, with the original Ward and logarithmic contact. The existence of the classified quotient alone cannot set that contact to zero.

## A sharp stress channel and an actual Griess relation

The companion [Hasse generator calculation](hasse-generator-period.md) proves that the universal integral Virasoro seed at \(c=24n\) has
\[
H_1(C_\bullet^{(0)})\cong R/2R,
\qquad [Q(\omega,1;\varphi_0)]\longmapsto1.
\tag{27}
\]
The upper bound is the literal boundary \(d_2(z_2^2\omega\otimes\omega\otimes\varphi_0\otimes\mathbf1)=2Q(\omega,1;\varphi_0)\). For the lower bound, an actual PBW Verma lattice is specialized over \((R/2R)[\epsilon]/(\epsilon^2)\) at highest weight \(\epsilon\), then quotiented by the singular vector \(L_{-1}v\). The resulting vacuum self-extension has \(L_0\) shifted by \(\epsilon I\) and every other Virasoro mode unchanged. Its complete module Jacobi identity detects (27) while annihilating all diagonal-pole and Hasse boundaries.

The same detector proves that \(Q(\omega,1;\varphi_0)^{\otimes4}\), in the signed external \(C_4\) Tate bidegree \((3,4)\), generates a nonzero \(R/2R\) period. Thus the residual channel is not merely a possible scalar defect. This universal detector is not asserted to extend through the additional states or relations of a target, nor to represent a target circle variation or its selected marked value.

There is a further actual relation involving non-Virasoro weight-two states. Suppose \(S_1=0\), and take \(a,b\in S_2\). The polynomial kernel \(z_1z_2\) gives
\[
d_2\left(z_1z_2a\otimes b\otimes\varphi_0\otimes\mathbf1\right)
=-Q(a_0b,2;\varphi_0)-Q(a_1b,1;\varphi_0).
\tag{28}
\]
All endpoint terms vanish: their possible dual functionals act through \(S_1=0\) or through a nonnegative mode on the vacuum. At a dyadic prime, (18) applied to the weight-three state \(a_0b\) gives \(3[Q(a_0b,2;\varphi_0)]=0\), with both other terms zero by their actual grades. Therefore
\[
\boxed{[Q(a_1b,1;\varphi_0)]=0.}
\tag{29}
\]
If the actual seed is strongly generated in weight two and \(S_1=0\), (2) and (29) give the sharper surjection
\[
\boxed{
S_2/(S_2\cdot S_2)\twoheadrightarrow H,
\qquad
a\longmapsto[Q(a,1;\varphi_0)],
\quad a\cdot b=a_1b.
}
\tag{30}
\]
This quotient is killed by two because \(\omega_1a=2a\). Additional full-state residue rows can make it smaller. In the universal Virasoro case, its only product is \(\omega_1\omega=2\omega\), and (27) shows that no further relation is available. Equation (30) uses the actual integral Griess product; it does not replace the original pairing with a chosen scalar form.

## Scope for the marked period

Equations (4), (7), and (19) describe the actual surviving sphere-period source and its torsion dual. They do not assert that every torsion extension is realized by a fixed original circle primitive variation, or that a selected elliptic evaluator extends across all of (6).

For a fixed original primitive, the cubic variation still factors through the established map
\[
\gamma:H/3H\longrightarrow
H_1\!\left(\widehat{\operatorname{Tot}}_{C_3}
((C_\bullet^{(0)})^{\otimes3})\right).
\]
The finite relation rows and the reductions above preserve that original normalization because they are literal integral boundaries. They do not rescale \(\alpha\), replace the canonical Bockstein, or identify the coefficient-pushout vacuum with the VOA vacuum.

The remaining arithmetic question is the selected value of the bad-index and translation classes in (19), with the original dual pairing and full Ward contact. Even when (20) makes the sphere variation group zero, that only proves independence of the fixed comparison from such primitive changes; it does not prove that the comparison itself is zero.

The new reduction and extension comparison are integral local source statements. They do not yet use an additional full holomorphic relation beyond the existing characteristic-zero vanishing used to make \(H\) torsion. Consequently they identify a finite target for such a relation and exact torsion channels that projectivity misses; they do not supply the missing universal annihilator.
