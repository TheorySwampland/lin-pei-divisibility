# Physical dual contraction of the good-CM block

The original physical coevaluation cancels its inverse Gram matrix on actual endomorphism and complete adjoint-transport rows. It also kills the accepted weight-four-primary/current mixed CM channel before any denominator is introduced. The remaining mixed block is measured by an explicit discriminant-trace map on its actual CM coefficient matrices. Its complete low-weight OPE rows include the original critical stress fraction.

This note uses the [accepted primal multipoint evaluator](wild-evaluated-obstruction.md#integral-evaluation-of-every-primal-collision-block) on the fixed good-CM curve and preserves its Hodge normalization, collective pole divisor, original invariant pairing, and all marked residues. The [entry](../ENTRY.md) was reread in full. These are author derivations awaiting independent review; no general cancellation of the selected Lin–Pei class is claimed.

## Actual global coefficient matrix

Let \(R\) be the arithmetic DVR above three, let \(E/R\) be the fixed good equianharmonic curve, and use its fixed invariant differential and integral state frames. Let

\[
P=S_r,\qquad G=(B(u_i,u_j))_{i,j}
\tag{1}
\]

for an original basis \(u_1,\ldots,u_d\) of \(P\). The generic pairing is nondegenerate; no integral inverse of \(G\) is assumed.

For the actual two-point CM block, or the actual three-point block with all other primal insertions fixed, write

\[
F_{ij}=\mathcal F_{\mathrm{CM}}(u_i,u_j;\text{retained insertion and position}).
\tag{2}
\]

Every entry is integral in the corresponding separated-configuration ring with its stated pole divisor, by the accepted primal proposition. The same holds for every fixed coefficient in a finite principal-part or Hasse expansion. Passing to a physical dual cap gives exactly

\[
\boxed{\operatorname{Cap}_P(F)=\operatorname{Tr}(G^{-1}F).}
\tag{3}
\]

Indeed the cap is the original tensor
\(\sum_{i,j}(G^{-1})_{ij}u_i\otimes u_j\).
Under a basis change \(C\), both matrices become \(C^{\mathsf t}GC\) and \(C^{\mathsf t}FC\), so (3) is unchanged. This is the contraction of the given global block, not a new choice of integral lattice.

Every integral residue operation and every retained Hasse coefficient commutes with this contraction:

\[
\operatorname{Res}\operatorname{Tr}(G^{-1}F)
=\operatorname{Tr}(G^{-1}\operatorname{Res}F),
\qquad
\partial^{[j]}\operatorname{Tr}(G^{-1}F)
=\operatorname{Tr}(G^{-1}\partial^{[j]}F).
\tag{4}
\]

The equalities use the original constant Gram matrix in the chosen frame. If a frame changes, its actual dual transport is applied as well, and basis independence gives the same statement.

## Exact cancellation by an actual mode endomorphism

If an actual coefficient row is \(F=GA\) with \(A\in\operatorname{End}_R(P)\), then

\[
\boxed{\operatorname{Cap}_P(F)=\operatorname{Tr}_P A\in R.}
\tag{5}
\]

This applies when the block has genuinely reduced to the original invariant pairing with an integral mode word. It is not inferred merely from integrality of the entries of (2).

There is a larger cancellation that does not require \(F=GA\). Let \(A:P\to P\) be an actual integral mode word whose full invariant adjoint \(A^\dagger\) preserves \(P\). The opposite-mode formula supplies that adjoint, including every divided \(L_1\) term. The two endpoint rows are

\[
F(Au,v),\qquad F(u,A^\dagger v).
\]

Their matrices are \(A^{\mathsf t}F\) and \(FA^\dagger\), with
\(A^\dagger=G^{-1}A^{\mathsf t}G\). Consequently

\[
\boxed{
\operatorname{Tr}\bigl(G^{-1}(A^{\mathsf t}F-FA^\dagger)\bigr)=0.
}
\tag{6}
\]

The cancellation holds for the actual global meromorphic block and hence for each complete residue or Hasse coefficient. It holds before making any integrality conclusion about the individual capped rows. Thus a complete adjoint Ward face can cancel its inverse-Gram cost even when neither endpoint term is separately integral.

For a rectangular mode \(A:P_r\to P_s\), let \(F\) be the actual bilinear block on \(P_s\times P_r\). Its full adjoint is

\[
A^\dagger=G_r^{-1}A^{\mathsf t}G_s.
\]

The two original caps satisfy the exact rectangular identity

\[
\boxed{
\operatorname{Tr}_{P_r}(G_r^{-1}A^{\mathsf t}F)
=
\operatorname{Tr}_{P_s}(G_s^{-1}FA^\dagger).
}
\tag{7}
\]

This retains both original Gram matrices. It applies in particular to the translation pair \(T:P_r\to P_{r+1}\) and \(L_1:P_{r+1}\to P_r\). Where a node is sewn, the corresponding grade-dependent sewing factors must also be kept, as in the [actual node transport](nodal-twisted-trace.md#the-integral-sewing-identity-and-the-finite-cutoff). A single unmatched endpoint or a moved marked insertion is not the difference in (6) or (7).

## An accepted mixed CM zero

The [good-CM mixed-period calculation](cm-mixed-period-saturation.md) supplies the following actual vanishing, adopted here with its hypotheses: if \(b\in S_4\) is a true integral Virasoro-primary state and \(a\in V_1\) is any current, then the full good-CM two-point block

\[
\boxed{\mathcal F_{\mathrm{CM}}(a,b)=0}
\tag{8}
\]

vanishes identically. Its complete singular bracket-state rows have one-point weights four, three, two, and one; the vacuum coefficient vanishes by primariness, and the remaining constant has weight five. The stated CM evaluation makes those complete rows zero.

In a basis of the original current lattice \(S_1\), the whole primal row is therefore zero before multiplication by \(G_1^{-1}\). Every contraction with the original physical-dual current is exactly zero. In particular, the evaluated mixed period \(Q(b,2;\varphi_1)\) vanishes for the original \(\varphi_1\), without scaling it into a primal state.

This cancellation does not identify a nonprimary generator with an integral primary projection and does not apply automatically to higher dual grades or to a block with another nonvacuum insertion.

## Complete opposite-OPE coefficient map

The integral map that converts a retained grade-\(r\) physical cap into a weight-\(k\) insertion is explicit. For \(u,v\in S_r\), define

\[
\boxed{
\Phi_{r,k}(u,v)
=(-1)^{r+k}
\sum_{j,\ell\ge0}(-1)^j
(L_1^{[\ell]}u)_{\,2r-k-j-\ell-1}\,
L_1^{[j]}v.
}
\tag{9}
\]

Every sum is finite and lies in the original \(S_k\). Skew symmetry, divided translation, and the full invariant adjoint give

\[
\boxed{
B(\Phi_{r,k}(u,v),a)=B(o(a)u,v)
\qquad(a\in S_k).
}
\tag{10}
\]

For clarity, skew symmetry first writes
\(a_{k-1}u=\sum_j(-1)^{k+j}T^{[j]}u_{k+j-1}a\).
Moving \(T^{[j]}\) across the invariant form gives \(L_1^{[j]}v\); moving the \(u\)-mode across it gives the remaining sum in (9). This proves (10) with every descendant and sign retained.

A literal generating expression for these coefficients is

\[
\boxed{
\sum_{k\ge0}z^k\Phi_{r,k}(u,v)
=(-1)^r z^{2r}
Y(e^{-z^{-1}L_1}u,-z)\,
e^{z^{-1}L_1}v.
}
\tag{11}
\]

The exponentials denote the existing finite divided-\(L_1\) sums on the retained states. Formula (11) is a Laurent-coordinate expression for the original opposite transport; it does not declare an Abel logarithm integral.

Contracting (9) with the original cap gives the actual trace state

\[
\tau_{r,k}
=\sum_{i,j}(G^{-1})_{ij}\Phi_{r,k}(u_i,u_j),
\qquad
B(\tau_{r,k},a)=\operatorname{Tr}_{S_r}o(a).
\tag{12}
\]

Thus \(\tau_{r,k}\in S_k^\#\), and no stronger primal membership is asserted. Applying the actual good-CM one-point evaluator gives the coefficient

\[
\operatorname{Cap}_P
\bigl(\epsilon_{\mathrm{CM}}(\Phi_{r,k}(u_i,u_j))\bigr)
=\epsilon_{\mathrm{CM}}(\tau_{r,k}).
\tag{13}
\]

With another primal insertion \(b\), the corresponding three-point OPE row is exactly

\[
\operatorname{Cap}_P
\bigl(\mathcal F_{\mathrm{CM}}(\Phi_{r,k}(u_i,u_j),b)\bigr)
=\mathcal F_{\mathrm{CM}}(\tau_{r,k},b).
\tag{14}
\]

Actual geometric coordinate corrections are applied to (9)–(14) through the original integral state-coaction matrices before the coefficient is extracted. The resulting rows are finite integral linear combinations of these mode expressions, with all lower-weight outputs retained. Equations (13)–(14) identify actual local coefficients of the global CM blocks; they are not an assertion that the global block is determined by a single vacuum contraction.

## Low OPE row and first Hasse row

The first cap-to-state coefficients can be computed without inverting the seed pairing integrally:

\[
\boxed{
\tau_{r,0}=d_r\mathbf1,\qquad
\tau_{r,1}=0,\qquad
2\tau_{r,3}=-T\tau_{r,2},
}
\tag{15}
\]

where \(d_r=\operatorname{rank}S_r\). The first equality follows from (10) with the vacuum. For a weight-one state \(a\), \(L_1a=0\) and the zero mode is skew-adjoint, so its trace vanishes. For a weight-three state \(a\), the full zero-mode adjoint gives

\[
2\operatorname{Tr}_{S_r}o(a)
=-\sum_{j\ge1}\operatorname{Tr}_{S_r}o(L_1^{[j]}a)
=-\operatorname{Tr}_{S_r}o(L_1a).
\tag{16}
\]

The weight-one term has just been shown to vanish, and the weight-zero term is zero because \(L_1^3a\) pairs with the vacuum as \(a\) pairs with \(T^3\mathbf1=0\). Moving \(L_1\) across the invariant form proves the last equality in (15).

At the critical grade, the accepted complete trace-state identity therefore gives

\[
\boxed{
\tau_{n,2}=\frac D{12}\omega,\qquad
\tau_{n,3}=-\frac D{24}T\omega.
}
\tag{17}
\]

These are exact coefficients of the full physical cap, including all descendant terms in (9). They show both a cancellation and a residual: the vacuum row is integral and the weight-one row is zero, while the stress row retains the original \(D/12\). The first Hasse row has no independent trace state beyond that stress row. Two is a unit at the ternary prime.

In the specified odd good-CM coordinates \(z=-X/Y\) at infinity and \(Y\) at a two-torsion attachment, the involution \([-1]\) sends the local parameter to its negative. Its action on the output Hodge power \(\lambda^{12n}\) is trivial. Hence every odd-weight one-point insertion has zero actual value, including

\[
\epsilon_{\mathrm{CM}}(\tau_{r,3})=0.
\tag{17a}
\]

This is a genuine first-Hasse one-point cancellation. A block with another insertion is only constrained by the total state weights and the positions transformed by the involution; (17a) is not promoted to a global mixed three-point vanishing.

There is a frame-specific good-CM evaluation of this row. At an original good attachment, with the integral \(Y\)-coordinate and the fixed covering vacuum value \(a=P_V(0)\), the accepted [stress evaluation](wild-ternary-cover-evaluation.md#evaluation-and-the-original-sheet-scale) is

\[
\epsilon_{\mathrm{CM}}(\omega_Y)=-8n\beta a,\qquad \beta^2=-3.
\tag{18}
\]

Consequently

\[
\boxed{
\epsilon_{\mathrm{CM}}(\tau_{n,2})
=-\frac{2nD\beta a}{3}
=\frac{2nDa}{\beta}.
}
\tag{19}
\]

This is the channel with the extra critical cap. It is not identified with the full selected wild scalar \([8na]\), and its factor \(D\) is not removed. If the actual source next uses the original \(q=2u^3Y\) tangent frame, its specified additional scale must still be applied; (19) has not changed that frame.

For completeness, the same one-point coefficient at any retained grade is determined by

\[
B(\tau_{r,2},\omega)=r d_r,\qquad L_1\tau_{r,2}=0.
\]

Over the generic field, subtracting \((r d_r/(12n))\omega\) leaves a weight-two primary. Its CM one-point value is zero. This rational decomposition is used only to compute a value, not to assert an integral primary splitting. Thus

\[
\boxed{
\epsilon_{\mathrm{CM}}(\tau_{r,2})=\frac{2r d_r a}{\beta}
}
\tag{20}
\]

in the same attachment frame.

## Complete geometric coefficient and marked residue

The general coefficient calculation keeps the actual CM coordinate data. In a collision coordinate \(t\), write the retained integral state transports as

\[
U_1(t)=\sum_{\alpha\ge0}t^\alpha U_{1,\alpha},\qquad
U_2(t)=\sum_{\gamma\ge0}t^\gamma U_{2,\gamma},
\]

and put \(J(t)=\sum_{b\ge0}j_b t^b\) for the specified scalar differential/frame factor. In a common collision coordinate the actual local OPE coefficient has the finite expression

\[
\boxed{
\mathcal C_s(u,v)
=
\sum_{\alpha+b+\gamma-m-1=s}
j_b\,
(U_{1,\alpha}u)_m(U_{2,\gamma}v).
}
\tag{21}
\]

Every map and coefficient here is taken from the original state and Hasse coaction. State truncation and the fixed coefficient index make the sum finite. For a two-point block its matrix row is
\(\epsilon_{\mathrm{CM}}(\mathcal C_s(u_i,u_j))\);
for a three-point block it is
\(\mathcal F_{\mathrm{CM}}(\mathcal C_s(u_i,u_j),b)\).
The critical Gram matrix remains \(G_r\) throughout, even when the individual maps \(U_{i,\alpha}\) lower state weight.

For the first derivative, differentiating the literal expression
\(J(t)Y(U_1(t)u,t)U_2(t)v\)
retains four rows:

\[
\begin{aligned}
&J'(t)Y(U_1u,t)U_2v,\\
&J(t)Y(TU_1u,t)U_2v,\\
&J(t)Y(U_1'u,t)U_2v,\\
&J(t)Y(U_1u,t)U_2'v.
\end{aligned}
\tag{22}
\]

Thus a first Hasse contact is not evaluated by keeping only \(Tu\). Formula (4) applies to the complete sum (22). The algebraic translation Ward relation includes the corresponding row at every other insertion and at the marked endpoint; after those rows are included it is a genuine zero relation of the given global block. Its complete physical cap therefore remains zero by (4), (6), and (7). Removing one marked row would change that relation.

For a regular matrix-valued test \(F(t)=F_0+tF_1+\cdots\), a marked double-pole coefficient
\(h(t)=h_{-2}t^{-2}+h_{-1}t^{-1}+\cdots\)
and invariant differential
\(\eta=(1+e_1t+\cdots)dt\)
give the exact residue matrix

\[
\boxed{\operatorname{Res}(hF\eta)
=h_{-2}F_1+(h_{-1}+e_1h_{-2})F_0.}
\tag{23}
\]

In the specified odd good-CM coordinates, \(e_1=0\), as in [the actual Hasse expansion](cm-primary-evaluation-ideal.md#actual-hasse-correction). The \(F_1\) in (23) is the full geometric row (22). For a singular OPE test one uses the complete coefficient sum

\[
\operatorname{Res}(hF\eta)
=\sum_{\ell+m+j=-1}h_\ell F_m e_j,
\tag{24}
\]

with all negative OPE coefficients retained. The physical contraction is \(\operatorname{Tr}(G^{-1}(\cdot))\) of (23) or (24). No marked double pole has been replaced by evaluation on a constant test.

## Cyclic contraction and the energy mark

When a complete mixed diagram reduces to integral mode words around closed physical caps, the inverse Gram matrices cancel successively. Explicitly, for actual maps \(A_i:P_{r_i}\to P_{r_{i+1}}\), with the last target \(P_{r_1}\), the original cyclic contraction of the pairing matrices is

\[
\boxed{\operatorname{Tr}_{P_{r_1}}(A_\ell\cdots A_1).}
\tag{25}
\]

Every intermediate original Gram appears once with its inverse and once through its invariant pairing. Equation (25) is integral, and it retains the full mode products before a cutoff. It does not apply to an unevaluated CM block matrix merely because its entries are integral; that block must first be identified with the indicated mode-path contraction.

For the original energy mark \(e=\omega/12\), the marked cap at grade \(r\) is \(r/12\) times the unmarked cap. Thus the rectangular cancellation (7) leaves the exact contact

\[
\boxed{
\frac{r-s}{12}\,
\operatorname{Tr}_{P_r}(G_r^{-1}A^{\mathsf t}F)
}
\tag{26}
\]

when the mark is moved between its two cuts. If the complete row has already reduced to (25), this is the corresponding integral mode trace multiplied by \((r-s)/12\). Otherwise the actual discriminant cost of the CM block remains in the trace in (26). The energy mark is therefore not moved through a mixed cap by unmarked cyclicity alone.

Likewise, the central term of a stress coordinate change is a vacuum row, not an adjoint commutator. For the critical trace state,

\[
U(f)\tau_{n,2}
=a_1^2\tau_{n,2}
+nD\left(\frac{a_3}{a_1}-\frac{a_2^2}{a_1^2}\right)\mathbf1.
\tag{27}
\]

After CM evaluation its vacuum factor is the original \(a\). The actual ramified or good-CM coordinate coefficients from the source must be used. Equations (6) and (25) do not cancel this affine vacuum term.

## Exact surviving discriminant trace

Let \(\mathfrak D(P)=P^\#/P\). Every actual integral coefficient matrix \(F\) defines a map

\[
\overline F:P\longrightarrow\mathfrak D(P),
\qquad
\overline F(v)=G^{-1}Fv\bmod P.
\tag{28}
\]

Because \(P\) is free, such a map has a lift to \(\operatorname{Hom}_R(P,P^\#)\), and changing its lift changes its ordinary trace by an element of \(R\). Therefore there is a basis-independent map

\[
\boxed{
\operatorname{tr}_{\mathfrak D}:
\operatorname{Hom}_R(P,\mathfrak D(P))
\longrightarrow K/R,\qquad
\operatorname{tr}_{\mathfrak D}(\overline F)
=\operatorname{Tr}(G^{-1}F)\bmod R.
}
\tag{29}
\]

This is the residual physical-dual cap. Endomorphism rows (5), complete adjoint differences (6)–(7), and the zero row (8) lie in its kernel for the reasons proved above. An antisymmetric matrix also has zero contraction since \(G^{-1}\) is symmetric; this observation applies to an actual state-index antisymmetry at fixed positions, not automatically to a kernel that exchanges insertion points as well.

Choose the finite actual coefficient rows \(F_\alpha\) required by the selected complete CM collision and marked residues. Their exact fractional value module is

\[
\boxed{
\mathfrak I_{\mathrm{CM},P}
=R+\sum_\alpha R\,\operatorname{Tr}(G^{-1}F_\alpha)
=\frac{1}{\det G}
\bigl(\det G,\{\operatorname{Tr}(\operatorname{adj}(G)F_\alpha)\}_\alpha\bigr).
}
\tag{30}
\]

This is an ideal of actual values, built from the original Gram and the accepted primal CM matrices. Its residue is the image of (29) on their actual coefficient span. If \(v_R(\det G)=d\) and the numerator ideal on the right has valuation \(j\le d\), its exact annihilator is

\[
\boxed{\operatorname{Ann}_R(\mathfrak I_{\mathrm{CM},P}/R)
=\pi^{d-j}R.}
\tag{31}
\]

The same construction applies coefficientwise to the retained collective principal-part module before passing to a particular CM attachment. It does not replace coalescing discs by separate integral evaluations.

For the complete selected mixed cycle, combine its actual rows first:
\(F_{\mathrm{sel}}=\sum_\alpha c_\alpha F_\alpha\),
including every source coefficient, first-Hasse term, and marked contact. The residual scalar is then the single specified value

\[
\boxed{
\operatorname{tr}_{\mathfrak D}(\overline F_{\mathrm{sel}})
=\operatorname{Tr}(G^{-1}F_{\mathrm{sel}})\bmod R.
}
\tag{32}
\]

The proved cancellations allow complete adjoint and cyclic path faces to be removed from this expression without changing its value. The primary-four/current row is an additional genuine zero. The low opposite-OPE rows reduce to (15)–(20), retaining the stress fraction and the original good-CM scale. Nonprimary rows, higher dual-grade rows, and mixed three-point OPE rows not covered by those identities remain in (32).

Thus a nontrivial part of the full physical coevaluation has been cancelled by actual VOA identities. The remaining task is to show that the specific full source combination \(F_{\mathrm{sel}}\), rather than every allowed bilinear matrix, has zero discriminant trace and the required wild-boundary component. Primal multipoint integrality alone does not establish that last equality, and the original constant \(R/3R\) and geometric \(sR/\beta R\) channels remain distinct.
