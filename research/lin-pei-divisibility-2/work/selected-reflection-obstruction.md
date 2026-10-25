# The trace reflection and its central OPE defect

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. This note continues the [marked Arf-plane reduction](selected-arf-plane.md) toward actual symmetry and derived compatibility. In the residual branch \(d\equiv2\pmod4\), a finite evaluation-and-coevaluation operation gives a quadratic isometry that fixes the selected critical operator and exchanges the two scalar-extended isotropic lines. Its exact multiplication defect is a central crossed contraction.

Under the normalized-pairing hypothesis already used in the [actual circle ambiguity](selected-circle-characteristic-ambiguity.md), the defect is witnessed by literal integral circle operators and equals the actual critical identity. Consequently higher homotopies cannot make this reflection a selfmap inducing the same operation on the physical zeroth algebra. This is an obstruction to a specific promising operation, not to every native quadratic comparison.

## The actual reflection

Retain the odd-\(n\) dyadic setup, the actual critical free module \(P=A_n\), and

\[
d=\operatorname{rank}_R P\equiv2\pmod4,
\qquad k=R/2R,
\qquad E=\operatorname{End}_R(P),
\qquad \nu=\frac n{12}.
\tag{1}
\]

The quadratic function on \(\overline E=E/2E\) is

\[
Q(X)=\nu\operatorname{Tr}(\widetilde X^2)\pmod R.
\tag{2}
\]

Define the integral linear operation

\[
\mathsf F(X)=X+\operatorname{Tr}(X)I_P.
\tag{3}
\]

It is a literal mixed evaluation-and-coevaluation operation:

\[
\mathsf F(p\otimes\phi)
=p\otimes\phi+\phi(p)\operatorname{coev}_P.
\tag{4}
\]

The canonical dual in (4) is the actual dual-state lattice. The type distinction between its vacuum line and the original VOA vacuum remains as recorded in [quadratic OPE descent](quadratic-ope-descent.md). Formula (4) is not by itself a module-intertwining sewing map.

Let \(\overline{\mathsf F}\) denote reduction modulo two. Since \(d\) is even,

\[
\overline{\mathsf F}^{\,2}=I,
\qquad
\overline{\mathsf F}(I_P)=I_P,
\qquad
\operatorname{Tr}\overline{\mathsf F}(X)
=\operatorname{Tr}X.
\tag{5}
\]

For an integral lift with \(t=\operatorname{Tr}X\), direct expansion gives

\[
\operatorname{Tr}(\mathsf F(X)^2)-\operatorname{Tr}(X^2)
=(d+2)t^2.
\tag{6}
\]

Since \(4\mid d+2\), equations (2) and (6) prove

\[
\boxed{Q(\overline{\mathsf F}X)=Q(X).}
\tag{7}
\]

The reflection preserves both selected characteristic coordinates, rather than merely the quadratic value. The integral scalar-shift formula gives

\[
c_2(\mathsf F X)-c_2(X)
=\left(d-1+\binom d2\right)(\operatorname{Tr}X)^2.
\tag{8}
\]

Its coefficient is even for \(d\equiv2\pmod4\), so \(c_2\) is unchanged modulo two. In particular, the actual selected operator \(T=\mathcal K_n^\circ\) has \(\operatorname{Tr}\overline T=0\), and hence

\[
\boxed{\overline{\mathsf F}(\overline T)=\overline T.}
\tag{9}
\]

The physical critical zero-mode order \(C_n\) is preserved by (3), since it contains its critical identity and every operator trace lies in \(R\). This asserts preservation as a module of operators; multiplicativity is the issue below. Reduction can be taken in the actual image \(\overline C_n\subseteq\operatorname{End}_k(P/2P)\), without identifying it with a saturated matrix algebra.

## The plane involution and scalar descent

The preceding note constructed

\[
\mathcal K=\{(X,X):\operatorname{Tr}X=0\},
\qquad
\mathcal K^\perp
=\{(X,X+sI_P)\},
\tag{10}
\]

inside the doubled quadratic carrier. Its quotient has coordinates \(t=\operatorname{Tr}X,s\), quadratic function

\[
q(t,s)=2\nu(t^2+st+s^2),
\tag{11}
\]

and marked vector \(v=(0,1)\), represented by \((0,I_P)\), with value \(q(v)=\nu d\ne0\).

The operation

\[
\mathsf U=I\oplus\overline{\mathsf F}
\tag{12}
\]

is an actual finite quadratic isometry, fixes \(\mathcal K\) pointwise, and preserves \(\mathcal K^\perp\). On the quotient it is

\[
\boxed{r(t,s)=(t,s+t).}
\tag{13}
\]

It fixes the marked vector and exchanges the two isotropic lines \(s=\zeta t\) and \(s=\zeta^2t\) after adjoining \(\zeta^2+\zeta+1=0\). Thus the involution needed to compensate quadratic Frobenius is available as a concrete mixed contraction. It is not merely an abstract isometry of the plane.

For example, over \(\mathbb F_4/\mathbb F_2\), let \(\sigma\) be Frobenius. The modified semilinear datum \(r\sigma\) fixes

\[
u=(1,\zeta),\qquad v=(0,1).
\tag{14}
\]

Its descended quadratic plane is hyperbolic: in the basis \(u,v\), its polynomial is \(ab+b^2\). The line through \(u\) descends and is isotropic. The marked vector \(v\) still has nonzero value, and lies outside that line. Hence even this explicit mark-preserving change of descent does not make the marked vector isotropic or annihilate the selected characteristic value.

The further obstruction is that (12) does not arise from a multiplication-compatible symmetry of the mixed endomorphism algebra.

## The exact crossed multiplication defect

For \(X,Y\in\overline E\), put \(t_X=\operatorname{Tr}X\) and \(t_Y=\operatorname{Tr}Y\). In characteristic two,

\[
\boxed{
\begin{aligned}
\Delta(X,Y)
&=\overline{\mathsf F}(XY)
 -\overline{\mathsf F}(X)\overline{\mathsf F}(Y)\\
&=t_XY+t_YX+
\bigl(\operatorname{Tr}(XY)+t_Xt_Y\bigr)I_P.
\end{aligned}}
\tag{15}
\]

The signs coincide modulo two. Each term is a definite finite evaluation-and-coevaluation contraction. On trace-zero inputs this simplifies to

\[
\boxed{
t_X=t_Y=0
\quad\Longrightarrow\quad
\Delta(X,Y)=\operatorname{Tr}(XY)I_P.
}
\tag{16}
\]

The remaining scalar is the crossed contraction that occurs in the polarization of the actual circle-boundary characteristic defect. It cannot be discarded on the ground that the individual inputs have zero trace.

In the full mixed matrix carrier, take \(X=E_{12}\), \(Y=E_{21}\). Both are fixed by the reflection, while

\[
\overline{\mathsf F}(XY)=E_{11}+I_P,
\qquad
\overline{\mathsf F}(X)\overline{\mathsf F}(Y)=E_{11}.
\tag{17}
\]

Thus their defect is the nonzero actual critical identity. Equation (17) already shows why the contraction in (12) is not conjugation by an automorphism of \(P\).

## A witness in the actual circle order

There is a version of (17) using the original state order, without substituting arbitrary canonical-dual matrix units. Retain the conformal-line channel with \(n\ge3\), and let

\[
S(x,y)=\nu B(x,y),
\qquad
\mathcal J=P\otimes_R S(P,-)\subseteq C_n.
\tag{18}
\]

The [localized circle construction](selected-circle-characteristic-ambiguity.md#the-actual-boundary-order) gives every element of \(\mathcal J\) a finite integral circle preimage with zero action on every earlier grade.

Suppose the reduction of \(S\) modulo the maximal ideal has rank at least two. The integral splitting proved in that note supplies a unimodular orthogonal summand \(W\subseteq P\) of rank at least two. Choose basis vectors \(p_1,p_2\) and their \(S\)-dual vectors \(w_1,w_2\) inside \(W\), and define

\[
x=p_1\otimes S(w_2,-),
\qquad
y=p_2\otimes S(w_1,-).
\tag{19}
\]

They vanish on the orthogonal complement, have integral trace zero, and satisfy

\[
xy=p_1\otimes S(w_1,-),
\qquad \operatorname{Tr}(xy)=1.
\tag{20}
\]

Both \(x\) and \(y\) are literal physical circle operators from (18). Their product is taken in the actual associative physical order. Combining (16) and (20) proves

\[
\boxed{\Delta(\overline x,\overline y)=I_P
\quad\text{in the actual reduced critical order}.}
\tag{21}
\]

The witness holds over a ramified DVR as well: the unimodular summand and the equalities in (19)–(20) are integral. Its stated normalized-pairing premise is essential. No assertion is made that the entire physical order is a matrix algebra, or that every integral model has this residual pairing rank.

## The obstruction to higher-homotopy repair

An \(A_\infty\) map between differential graded models induces a multiplicative map on zeroth homology. This follows directly from its arity-two identity: the defect of its linear term is the differential of its quadratic homotopy on closed inputs.

Consequently, suppose a proposed derived selfmap has zeroth algebra equal to the actual reduced critical order, and its linear term induces \(\overline{\mathsf F}\). Applying its arity-two identity to the actual closed representatives of (19) would make the class in (21) zero in zeroth homology. But that class is the identity acting on the nonzero free module \(P/2P\). Therefore

\[
\boxed{
\text{Under the premise of (19), no such derived selfmap can induce}
\ \overline{\mathsf F}\text{ on the same physical zeroth algebra.}
}
\tag{22}
\]

This excludes repairing (3) only by adding higher homotopies while leaving its physical zeroth action fixed. A larger relative complex could contain a primitive for the central defect, but its comparison must then explain how the critical identity and its selected characteristic value survive. Killing the critical unit in an ordinary unital differential graded block would make that block acyclic, so it is not a normalization-preserving solution.

## Strict physical symmetry

For comparison, an actual grade-preserving VOA automorphism acts on \(E\) by conjugation. It preserves the trace, the identity, \(\mathcal K\), and \(\mathcal K^\perp\), and acts trivially on the coordinates \((t,s)\) of (11). The marked lift \((0,I_P)\) is fixed strictly. Thus ordinary physical conjugation supplies a strict equivariant reduction, but no nontrivial permutation of the two scalar-extended isotropic lines.

This statement persists on the full group-bar complex. For a group \(G\) acting in this way, the coefficient map

\[
\eta:k\longrightarrow\mathcal K^\perp,
\qquad a\longmapsto(0,aI_P)
\tag{23}
\]

has the \(G\)-equivariant retraction \((X,X+sI_P)\mapsto s\). Applying group chains gives a split subcomplex carrying the mark. In particular its ordinary degree-zero class cannot be a boundary. For a finite cyclic group of even order, both differentials in the periodic Tate complex of this trivial summand are zero, so the mark survives in every Tate degree. No new quadratic cancellation follows merely from adding these strict finite symmetries.

The compensation (13) lies outside that strict action. It is supplied by the finite mixed trace reflection, but (21) prevents promoting it to the proposed multiplicative symmetry whenever the actual circle witness exists. A physical conjugation twist of scalar Frobenius therefore cannot replace (13), and the reflection itself needs a genuinely different native relation retaining its central crossed term.

The remaining task is not to find an abstract plane isometry: (12) already realizes the relevant one by finite contractions and fixes the mark. It is to construct a native relation that handles (15) without killing or renormalizing the selected critical identity. The calculation supplies that exact defect and an actual witness, but does not prove either characteristic bit vanishes.
