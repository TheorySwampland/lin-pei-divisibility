# Elliptic residue duality with the marked Gram defect

There is an explicit finite elliptic residue complex for the accepted integral state sheaf. Its algebraic Serre duality is perfect, but comparison with the physical invariant form retains the actual discriminant module in two cohomological degrees. Ordinary determinant cancellation removes their unmarked Euler characteristic, not the marked trace.

A further integral seed refinement supplies a second bounded class \(e=[\omega/12]\). Its residue linking with the actual trace class is

\[
\boxed{b(t,e)=\frac{nD}{12}\pmod R.}
\]

This pairing is also the exact vacuum contact in transporting the trace state to the additive formal coordinate at the Tate cusp. The construction supplies a geometric source and its precise torsion correction. It does not prove that this contact is a global holomorphic Ward boundary.

These fifth-batch author derivations await independent review. The full integral formal-coordinate theorem is used as accepted input.

## Elliptic frame and finite complex

Let \(R\) be a characteristic-zero DVR at two or three, \(K\) its fraction field, and \(E/R\) a smooth proper elliptic curve with zero section \(P\). Choose a formal parameter \(z\) at \(P\) and an invariant differential \(\eta\), normalized by

\[
\eta=(1+\beta_1z+\beta_2z^2+\cdots)\,dz.
\tag{1}
\]

These choices do not require a formal logarithm. The group difference map

\[
E\times_RE\longrightarrow E,\qquad (x,y)\longmapsto y-x
\]

identifies the formal diagonal with \(E\times_R\widehat E_P\). Thus \(z(y-x)\) gives a global section of the formal-coordinate torsor over \(E\). In this translation frame, every finite weight filtration of the [integral state sheaf](integral-coordinate-action.md#state-sheaf-on-a-smooth-integral-curve) becomes the constant vector bundle with its original finite projective coefficient lattice. This is a trivialization of the underlying bundle; it does not trivialize its Hasse stratification.

For \(N\geq1\), put

\[
L_N=H^0(E,\mathcal O_E(NP)),\qquad
P_N=z^{-N}R[[z]]/R[[z]]
=\bigoplus_{j=1}^{N}Rz^{-j}.
\tag{2}
\]

The two modules have rank \(N\). For any finite free coefficient module \(Q\), define

\[
C_N(Q)=
\left[
Q\otimes_RL_N
\xrightarrow{\operatorname{pp}}
Q\otimes_RP_N
\right],
\tag{3}
\]

in cohomological degrees zero and one. The differential takes the principal part at \(P\).

For the state sheaf, \(Q\) can be a finite weight filtration, or a homogeneous summand selected in the fixed translation frame. A homogeneous summand is not silently declared invariant under arbitrary coordinate changes.

The exact residue sequence is

\[
0\longrightarrow R
\longrightarrow L_N
\xrightarrow{\operatorname{pp}}P_N
\xrightarrow{r_\eta}R
\longrightarrow0,
\qquad
r_\eta(p)=\operatorname{Res}_{P}(p\eta).
\tag{4}
\]

Here \(H^1(E,\mathcal O_E(NP))=0\): on every fiber, Serre duality identifies it with the dual of \(H^0(\mathcal O_E(-NP))=0\). Riemann–Roch then gives rank \(N\), and cohomology and base change give the displayed relative sequence. The residue map annihilates global principal parts, and \(r_\eta(z^{-1})=1\), fixing its normalization. The relative dualizing input and its base-change compatibility are recorded in [Stacks, Section 109.19](https://stacks.math.columbia.edu/tag/0E6N); the fiber calculation is [Stacks, Lemma 53.5.2](https://stacks.math.columbia.edu/tag/0B5B).

Consequently

\[
H^0C_N(Q)=Q,\qquad H^1C_N(Q)=Q.
\tag{5}
\]

Without the chosen \(\eta\), the second module is \(Q\otimes\lambda^{-1}\), where \(\lambda=H^0(E,\Omega^1_{E/R})\).

## An integral contraction

Sequence (4) gives a concrete contraction, not merely a rank calculation. Let \(\operatorname{ct}_z(f)\) denote the constant Laurent coefficient of \(f\in L_N\). For \(p\in P_N\), there is a unique \(h(p)\in L_N\) such that

\[
\operatorname{pp}(h(p))
=p-r_\eta(p)z^{-1},
\qquad
\operatorname{ct}_z(h(p))=0.
\tag{6}
\]

Existence follows from (4), and uniqueness follows because the kernel of principal part is the constant functions. All maps are \(R\)-linear. They obey

\[
\operatorname{pp}\,h
=I-z^{-1}r_\eta,\qquad
h\,\operatorname{pp}
=I-\mathbf1\,\operatorname{ct}_z.
\tag{7}
\]

Thus constants and the residue class of \(z^{-1}\) give an explicit integral deformation retraction of (3) onto \(Q\) in degree zero and \(Q\) in degree one. No factorial, inverse Gram matrix, or perfect physical pairing is used.

This gives the normalized vacuum residue evaluation in the geometric complex. It does **not** extend that evaluation automatically to the quotient by the full VOA Ward relations. Such an extension is a separate chain-map statement.

## The physical pairing as a three-term complex

Let \(M\) be a finite free state lattice with integral nondegenerate generic-fiber pairing \(B\), and write

\[
b_M:M\longrightarrow M^\vee,\qquad
x\longmapsto B(x,-),\qquad
A_M=\operatorname{coker}(b_M)=M^\#/M.
\tag{8}
\]

The geometric dual in Serre duality is the algebraic dual \(M^\vee\), for which evaluation is perfect. Replacing it by the original physical lattice gives the actual map of finite complexes

\[
b_M:C_N(M)\longrightarrow C_N(M^\vee).
\tag{9}
\]

The map (9) uses the specified translation frame. The physical bilinear form is not a scalar metric invariant under the full coordinate group. A change of frame must transport the source and its normalization; the explicit vacuum contact below is part of that comparison.

Its cone is explicitly

\[
M\otimes L_N
\xrightarrow{x\mapsto(b_Mx,-\operatorname{pp}x)}
(M^\vee\otimes L_N)\oplus(M\otimes P_N)
\xrightarrow{(y,z)\mapsto\operatorname{pp}y+b_Mz}
M^\vee\otimes P_N,
\tag{10}
\]

in degrees \(-1,0,1\). Using (7), its cohomology is

\[
\boxed{H^0\operatorname{Cone}(b_M)=A_M,\qquad
H^1\operatorname{Cone}(b_M)=A_M.}
\tag{11}
\]

These two copies are represented concretely by a constant dual state and by a dual state times \(z^{-1}\). The physical Gram defect is retained, not absorbed into the geometric residue normalization.

Ordinary determinant cancellation now has an exact scope. Both terms of \(C_N(M)\) have coefficient multiplicity \(N\), so the determinant of the map (9) is

\[
(\det b_M)^N/(\det b_M)^N=1.
\tag{12}
\]

Equivalently, the two torsion groups in (11) have equal lengths and opposite Euler signs. Before trivializing the Hodge line, the determinant of the underlying complex is

\[
\det C_N(Q)\simeq\lambda^{\operatorname{rank}Q}.
\tag{13}
\]

Neither statement kills a distinguished element of (11), supplies a marked Pfaffian trivialization, or trivializes the full discriminant character.

## Two actual bounded marks

Use an eligible arithmetic representative of the original character and its full-coordinate integral seed \(S\). Shrink it to

\[
S^{(12)}
=\bigl(S\cap\operatorname{Vir}(\omega)\bigr)+12S.
\tag{14}
\]

The same product expansion as in the established evenization proves mode closure. The full coordinate action preserves both summands. In grade two, conformal-line saturation gives

\[
M=S^{(12)}_2=R\omega+12S_2.
\tag{15}
\]

This lattice is even, since \(B(\omega,\omega)=12n\), and

\[
B(\omega,M)\subset12R.
\]

Therefore the two states

\[
x_0=\frac{\omega}{12}\in M^\#,\qquad
\tau=\frac D{12}\omega=D x_0\in M^\#
\tag{16}
\]

define bounded classes

\[
e=[x_0],\qquad t=[\tau]=De\quad\text{in }A_M.
\tag{17}
\]

The second assertion uses the complete holomorphic trace-state identity

\[
B(\tau,a)=\operatorname{Tr}_{V_n}o(a),\qquad
\tau=(D/12)\omega.
\tag{18}
\]

It is retained as an actual state identity, not replaced by a finite-level approximation to \(L_0\). Both marks have annihilator dividing twelve. The second mark \(e\) is a specified divided stress state made dual-integral by (14), rather than a chosen abstract dual element.

Let \(\ell_n=b_M(\tau)\in M^\vee\) and \(\epsilon_0=b_M(x_0)\in M^\vee\). In (10), \(\epsilon_0\otimes1\) is a degree-zero cycle and \(\ell_n\otimes z^{-1}\) represents a degree-one class. Their residue linking is

\[
\begin{aligned}
\operatorname{Res}_{P}
\bigl(\epsilon_0(b_M^{-1}\ell_n)z^{-1}\eta\bigr)
&=B(x_0,\tau)\\
&=\frac{nD}{12}.
\end{aligned}
\tag{19}
\]

Reduction modulo \(R\) is independent of representatives: changing either dual state by an element in the image of \(b_M\) changes (19) by an integral scalar. Hence (19) is the discriminant linking

\[
\boxed{b(t,e)=\frac{nD}{12}\pmod R.}
\tag{20}
\]

The target is vanishing of this particular linking value. It is not the stronger condition \(t=0\). For comparison, the two copies of the trace mark give \(b(t,t)=nD^2/12\), and the even quadratic refinement gives \(nq(t)=n^2D^2/24\), exactly as in the [quadratic carrier](discriminant-quadratic.md).

## Exact lift obstruction

The pole \(\ell_nz^{-1}\) in \(C_N(M^\vee)\) has residue \(\ell_n\). Its class lifts through (9) precisely when \(\ell_n\in b_M(M)\), which would force \(D/12\in R\). That is too strong in general.

The \(n\)-fold marked class has the correct strength:

\[
n[\ell_nz^{-1}]
\text{ lifts through }H^1(b_M)
\quad\Longleftrightarrow\quad
n\tau\in M
\quad\Longleftrightarrow\quad
\frac{nD}{12}\in R.
\tag{21}
\]

Equivalently, its connecting class in \(H^1\operatorname{Cone}(b_M)\) is \(nt\). Formula (20) gives a one-dimensional residue evaluation of the same target obstruction. The explicit contraction (7) shows that increasing the pole cutoff or adding unmarked geometric principal parts cannot remove it.

## Formal logarithm contact

There is a second geometric realization of (20). With (1), the generic-fiber formal logarithm is

\[
\ell(z)=z+\frac{\beta_1}{2}z^2+\frac{\beta_2}{3}z^3+\cdots.
\tag{22}
\]

It is not asserted to be an integral formal coordinate. The accepted stress formula nevertheless gives the exact finite-jet identities

\[
\begin{aligned}
U(\ell)\omega
&=\omega+(4n\beta_2-3n\beta_1^2)\mathbf1,\\
U(\ell)\tau
&=\tau+nD
\left(\frac{\beta_2}{3}-\frac{\beta_1^2}{4}\right)\mathbf1.
\end{aligned}
\tag{23}
\]

The first correction is integral. The second retains the marked arithmetic obstruction.

For the integral Weierstrass parameter \(z=-x/y\),

\[
\eta=
\bigl(1+a_1z+(a_1^2+a_2)z^2+\cdots\bigr)\,dz.
\]

These coefficients follow from the universal Weierstrass expansion; see [Silverman, *The Arithmetic of Elliptic Curves*, IV.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf). With the usual \(b_2=a_1^2+4a_2\), equation (23) becomes

\[
\boxed{
U(\ell)\omega=\omega+n b_2\mathbf1,\qquad
U(\ell)\tau=\tau+\frac{nD b_2}{12}\mathbf1.
}
\tag{24}
\]

The vacuum contact is consequently

\[
b_2\,b(t,e)\in K/R.
\tag{25}
\]

It has a literal residue representative in the vacuum complex:

\[
\frac{nD b_2}{12}\,z^{-1}
\quad\text{in}\quad
H^1\!\left(C_N(R)\otimes_R(K/R)\right).
\tag{26}
\]

At the multiplicative formal group, \(\eta=dz/(1+z)\), so \(\beta_1=-1\), \(\beta_2=1\), and the contact is exactly \(nD/12\). This is the local Tate-cusp calculation; extending the smooth elliptic complex through the nodal degeneration is the separate nodal comparison task. Full integral \(\operatorname{Aut}(\mathcal O)\) does not authorize substituting the nonintegral logarithm in every state.

## Full Hasse relation and the Ward comparison

The safe algebraic current source is the Laurent-polynomial affinization with full Hasse relations:

\[
\mathfrak g_R(S)=
\frac{S\otimes_RR[z,z^{-1}]}
{\sum_{a\geq1}\operatorname{im}\mathcal D^{[a]}},
\qquad
\mathcal D^{[a]}=\sum_{i=0}^{a}T^{[i]}\otimes\partial_z^{[a-i]}.
\tag{27}
\]

The [Hasse residue construction](integral-hasse-residue.md) proves that it is an alternating Lie ring, including at two, with

\[
[u[m],v[r]]
=\sum_{j\geq0}\binom mj(u_jv)[m+r-j].
\tag{28}
\]

Its residue dual uses the algebraic state dual and every adjoint Hasse equation. No identification of that dual with \(S\) by a perfect physical pairing is made.

The finite complex (3) is the underlying coherent residue complex, not the quotient by all relations (27). A current of specified energy and pole order has a finite representative, and its required Hasse relations must be mapped into sufficiently large finite state and pole cutoffs before applying (7). A finite weight cutoff is not silently treated as a translation-stable vertex subalgebra.

Likewise, one must not close the entire state-valued Hasse image in the plain \(z\)-adic topology. Such a completion admits formal antiderivatives with unbounded \(T^j u\), can erase regular currents, and does not make their brackets with polar currents continuous. The companion note retains finite state support and states the separate completion requirement for annular series.

The companion [integral nodal trace construction](integral-chiral-evaluation.md#an-actual-derived-current-evaluator) now constructs the complementary evaluator from actual mode traces and paired node sections. For \(A_N=R[q]/(q^{N+1})\), its actual full-Hasse current quotient \(M_N\) has an integral vacuum-normalized map \(\pi_N:M_N\to A_N\). The characteristic-zero holomorphic coinvariant comparison then gives

\[
\ker\pi_N=\operatorname{tors}_R M_N,\qquad
M_N=A_N[\mathbf1]\oplus\operatorname{tors}_R M_N.
\tag{29}
\]

This is the constructed primal vacuum functional; it is not left as an unspecified premise. The companion keeps the actual global current relations and uses full generic holomorphic rank one in obtaining (29).

The remaining comparison concerns the physical dual and the mark. The companion's [finite dual-value ideal](integral-chiral-evaluation.md#the-actual-finite-ideal-of-dual-trace-values) explicitly retains the original inverse Gram matrix. One must compare that extension with the Gram cone (10), and show that the full Hasse-Ward evaluator kills the marked contact (26), or gives an equivalent marked null-homotopy, with the literal trace source (18) and logarithmic correction (24) retained. Primal vacuum normalization and the unmarked determinant cancellation (12) do not prove this extension.

This missing comparison must use full holomorphicity. A finite circle relation whose zero mode agrees with \(L_0\) on a bounded set of vacuum grades is insufficient: such finite-level relations also occur for rational nonholomorphic VOAs. The literal trace-state identity and the rank-one global holomorphic channel cannot be discarded.

## Outcome

The constructed finite geometric complex identifies exactly where non-perfectness survives Serre duality. It supplies a normalized integral residue, a complete Gram cone, two actual bounded stress/trace marks, and a finite logarithmic contact whose value is the target fraction. None of the geometric contractions eliminates that marked value automatically. The remaining step is a source-compatible holomorphic Ward or nodal comparison annihilating it.
