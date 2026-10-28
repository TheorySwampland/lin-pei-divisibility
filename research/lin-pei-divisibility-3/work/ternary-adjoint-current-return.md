# Adjoint of the marked stress-current return

The literal stress-current circle operator is self-adjoint for the original invariant form. Consequently its marked current-dual state \(\kappa_r^B\) depends only on the self-adjoint part of the actual mode-word mark. The current-zero-mode projection \(u_r(B,x)\) depends only on the skew-adjoint part. These are exact generic-fiber identities with the original Gram matrix; the integral adjoint of an actual primal mode word follows from its full opposite-mode formula, rather than from a perfect seed pairing.

The full marked state column has a finite adjoint transformation involving its lower-weight trace states. A cyclic seam reverses orientation under adjunction. Its restoration to the chosen orientation also permutes the marked leg, while the original point coefficient is pulled back by inversion. Thus the local self-adjointness calculation alone does not give reflection invariance of the selected source.

The [entry](../ENTRY.md) was read in full for this batch. The input is the original trace-state projection in [marked-ternary-polarization.md](marked-ternary-polarization.md), with the finite operator/coeval source in [ternary-marked-orbit-return.md](ternary-marked-orbit-return.md). The derivations below retain the fixed \(\alpha^3\), \(\Xi_\alpha\), original physical dual, vacuum endpoint, polar coefficient, and node scale. They await independent review.

## Full mode adjoint

Write \(\langle-,-\rangle\) for the original invariant bilinear form. On \(P_r=S_r\), its Gram matrix is \(G_r\), invertible over \(K\), with no unit-determinant assumption. For an actual rectangular map \(A:P_r\to P_s\),
\[
A^\dagger=G_r^{-1}A^{\mathsf t}G_s.
\tag{1}
\]
This is a bilinear adjoint, so it does not conjugate scalar coefficients. A homogeneous state \(a\) of weight \(h\) has the full actual mode adjoint
\[
\boxed{
(a_m)^\dagger
=(-1)^h\sum_{j\ge0}(L_1^{[j]}a)_{2h-m-j-2}.
}
\tag{2}
\]
The sum is finite. The arithmetic seed retains these divided positive-coordinate operations, so (2) preserves the original seed for primal inputs. Products reverse in the usual way, \((AB)^\dagger=B^\dagger A^\dagger\). A general integral rank-one endomorphism need not have an integral invariant adjoint; its original Gram denominator is retained.

For a current \(x\in V_1\), \(L_1x=0\). Therefore
\[
L_p^\dagger=L_{-p},
\qquad x_p^\dagger=-x_{-p}.
\tag{3}
\]
The actual finite circle return on \(P_r\) is
\[
C_r(x)=o(\omega\circ x)|_{P_r}
=\sum_{p=1}^r p(L_{-p}x_p-x_{-p}L_p)|_{P_r}.
\tag{4}
\]
Every summand keeps its intermediate grade \(r-p\). Equation (3) gives
\[
\boxed{C_r(x)^\dagger=C_r(x).}
\tag{5}
\]
No cyclic reordering or mode-number division is used in (5).

## Exact state and current projection

For every weight \(h\), retain the complete original trace state
\[
\langle\tau_{r,h}^B,a\rangle
=\operatorname{Tr}_{P_r}(B_r o(a)),
\qquad a\in V_h.
\tag{6}
\]
The zero-mode specialization of (2), trace invariance under adjunction, and the original adjoint \((L_1^{[j]})^\dagger=T^{[j]}\) give
\[
\boxed{
\tau_{r,h}^{B^\dagger}
=(-1)^h\sum_{j=0}^h T^{[j]}\tau_{r,h-j}^B.
}
\tag{7}
\]
In particular,
\[
\tau_{r,4}^{B^\dagger}
=\tau_{r,4}^B+T\tau_{r,3}^B
+T^{[2]}\tau_{r,2}^B+T^{[3]}\tau_{r,1}^B.
\tag{8}
\]
The omitted weight-zero term is \(T^{[4]}\tau_{r,0}^B=0\). Thus the adjoint of a marked weight-four coevaluation is not represented by that weight-four column alone.

Set
\[
u=\langle L_1^{[3]}\tau_{r,4}^B,x\rangle,
\quad w=\langle L_1L_2\tau_{r,4}^B,x\rangle,
\quad v=\langle L_3\tau_{r,4}^B,x\rangle,
\quad \kappa=\langle\kappa_r^B,x\rangle
=\operatorname{Tr}_{P_r}(B_rC_r(x)).
\tag{9}
\]
The parent's exact projection satisfies \(v-2w+3u=3\kappa\). From (3)–(5), with all original marks retained,
\[
\boxed{
\kappa_r^{B^\dagger}=\kappa_r^B,
\qquad
u(B^\dagger,x)=-u(B,x),
\qquad
w(B^\dagger,x)=-w(B,x)-2\kappa,
\qquad
v(B^\dagger,x)=-v(B,x)+2\kappa.
}
\tag{10}
\]
For a direct finite verification, write
\[
\chi=\operatorname{Tr}B_rx_0,
\quad A_p=\operatorname{Tr}B_rL_{-p}x_p,
\quad D_p=\operatorname{Tr}B_rx_{-p}L_p.
\]
Adjunction gives \(\chi(B^\dagger)=-\chi(B)\), \(A_p(B^\dagger)=-D_p(B)\), and \(D_p(B^\dagger)=-A_p(B)\). Substitution in the complete normal-order formulas of the parent proves (10), including the current-zero-mode contacts.

At the prime three, two is a unit. Whenever the actual mark and its full adjoint preserve the source lattice, define \(B^\pm=(B\pm B^\dagger)/2\). Then
\[
\boxed{
\kappa_r^{B^-}=0,
\qquad u(B^+,x)=0,
\qquad w(B^+,x)=-\kappa,
\qquad v(B^+,x)=\kappa.
}
\tag{11}
\]
In particular every actual skew-adjoint mode-word mark has zero \(\kappa\), exactly over \(K\), before pairing with another physical dual. The residual current projection is
\[
\Upsilon_{\tau_{r,4}^B}
=\frac{3}{2(24n-1)}\kappa_r^{B^+}.
\tag{12}
\]
Equation (12) retains its original current-dual lattice and does not cancel any conductor from a later physical-dual cap.

## Reflection at the actual circle state

Let \(\theta=e^{L_1}(-1)^{L_0}\), the full opposite state operator. Its finite sums are the ones in (2). For the original current and stress descendants,
\[
\theta x=-x,
\quad \theta\omega=\omega,
\quad \theta(Tx)=Tx+2x,
\quad \theta(T\omega)=-T\omega-4\omega.
\tag{13}
\]
The literal circle state is
\[
\omega\circ x=L_{-3}x+2L_{-2}x+Tx.
\]
The full descendant expansions give the stronger state equality
\[
\boxed{\theta(\omega\circ x)=\omega\circ x.}
\tag{14}
\]
Indeed,
\[
\begin{aligned}
\theta(L_{-3}x)&=L_{-3}x+4L_{-2}x+6Tx+4x,\\
\theta(L_{-2}x)&=-L_{-2}x-3Tx-3x.
\end{aligned}
\]
Together with (13), these give (14) term by term. In particular the self-adjointness in (5) has an actual source-state representative. The signs in (13) must not be applied separately to \(\omega\) and \(x\) while leaving the circle coefficient and its coordinate orientation unchanged.

## Centered mixed projection

Set \(z=w+\kappa\). Equation (10) says that both \(u\) and \(z\) are odd under the actual mark adjoint, whereas \(\kappa\) is even. At the fixed original point and fixed current-dual label, the mixed block from the parent is
\[
F_{B,x}(P)
=aY\left(Xu-\frac{u+w}{\beta}\right).
\]
Its exact transformation is
\[
\boxed{
F_{B^\dagger,x}(P)
=-F_{B,x}(P)+\frac{2aY}{\beta}\kappa,
\qquad
\widetilde F_{B,x}(P)
=F_{B,x}(P)-\frac{aY}{\beta}\kappa,
\qquad
\widetilde F_{B^\dagger,x}=-\widetilde F_{B,x}.
}
\tag{15}
\]
The separated \(1/\beta\) and physical-dual conductor in this expression are unchanged. The point involution also has \(X(-P)=X(P)\), \(Y(-P)=-Y(P)\); applying it is an additional operation, with the current and opposite-dual frame still to be transported. Formula (15) concerns adjunction at fixed point and fixed label, not a claimed parity of the full geometric block.

For three actual marked slots, the trilinear detector written in the centered pair \((u,z)\) is odd under simultaneous adjunction. For the parent's original detector
\[
\Lambda(u,w)
=\sum_iw_i\prod_{j\ne i}u_j
-\sum_iu_i\prod_{j\ne i}w_j,
\]
the exact transformation is instead
\[
\boxed{
\begin{aligned}
\Lambda^{\dagger}
={}&-\Lambda
-2\sum_i\kappa_i\prod_{j\ne i}u_j\\
&+2\sum_i u_i(\kappa_jw_k+w_j\kappa_k)
+4\sum_i u_i\kappa_j\kappa_k,
\qquad \{i,j,k\}=\{1,2,3\}.
\end{aligned}}
\tag{16}
\]
The two-index expressions are symmetric in \(j,k\), so there is no ordering choice in (16). All terms are evaluated in their original value module. A reduction modulo three is justified only after that module is identified; a second physical-dual contraction can still have a denominator.

A skew-adjoint mark is sufficient for \(\kappa=0\), but an arbitrary marked Ward commutator is not skew-adjoint. If \(A^\dagger=\epsilon_AA\), \(B^\dagger=\epsilon_BB\), then
\[
[A,B]^\dagger=-\epsilon_A\epsilon_B[A,B].
\tag{17}
\]
In particular a commutator of a self-adjoint operator and a skew-adjoint current zero mode is self-adjoint. The literal stress-current operator (4) is another even source. These terms are not killed by (11).

## Original coevaluation and reversed cyclic seam

Under the original form, the physical coevaluation of \(P_r\) is
\[
\widehat c_r=\sum_i e_i\otimes e^i,
\qquad e^i=\sum_j(G_r^{-1})_{ji}e_j.
\]
The inverse Gram matrix is symmetric. Therefore the actual interchange of the two ends gives
\[
\boxed{
\operatorname{flip}(\widehat c_r)=\widehat c_r,
\qquad
\operatorname{flip}\bigl((B\otimes1)\widehat c_r\bigr)
=(B^\dagger\otimes1)\widehat c_r.
}
\tag{18}
\]
This identity retains the original physical dual. It does not assert that either leg separately belongs to the primal seed. It also holds term by term in the complete graded coevaluation \(\sum_{r=0}^Nq^r\widehat c_r\); the bilinear adjoint fixes \(q\) and the original physical factor \(q^{-3n}\).

On \(U_d\), the sheet cycle is an isometry and hence \(\sigma^\dagger=\sigma^{-1}\). With the original convention
\(\tau_{\sigma,B}(T)=\operatorname{Tr}(\sigma BT)\), finite trace adjunction gives
\[
\boxed{
\tau_{\sigma,B}(T)
=\tau_{\sigma^{-1},\,\sigma B^\dagger\sigma^{-1}}(T^\dagger).
}
\tag{19}
\]
The conjugation of the mark is its exact change of leg across the reversed seam. If it is replaced by \(B^\dagger\), the omitted term is precisely
\[
\tau_{\sigma^{-1},\,\sigma B^\dagger\sigma^{-1}-B^\dagger}(T^\dagger).
\tag{20}
\]
It vanishes for an invariant mark, but not for an arbitrary pinned physical leg.

To return from \(\sigma^{-1}\) to the chosen orientation \(\sigma\), choose the actual leg reflection \(J\) exchanging the second and third factors, so \(J\sigma J=\sigma^{-1}\). Equation (19) becomes
\[
\tau_{\sigma,B}(T)
=\tau_{\sigma,\,J\sigma B^\dagger\sigma^{-1}J}
(JT^\dagger J).
\tag{21}
\]
For an invariant mark the new mark is \(JB^\dagger J\). The complete graded identity coevaluation is fixed under \(J\), but the inserted word, ordered points, and their coefficient need not be.

The original creator cube has cyclic return \(D\) in either orientation and literal vacuum coefficient \(D^3\). Thus reflection preserves the seam correction \(D^3-D\), rather than making it odd. The intrinsic critical energy mark is also self-adjoint and retains \(nD\). Its transported vacuum propagator mark remains \(nD^3\). The finite coherent source identity for these endpoints is unchanged:
\[
c_n^{\otimes3}-D^3c_0^{\otimes3}
=\sum_i(c_i^{\otimes3}-c_0^{\otimes3})
+\mathsf N(\Omega_n-\nu_Dc_0^{\otimes3}),
\qquad \nu_D=\frac{D^3-D}{3}.
\tag{22}
\]
Nothing in adjunction replaces either endpoint by the other normalization.

## Grade reversal and the marked node

For the actual path \(p=(Y\mid X)\) through \(U_r,U_s\), where \(s=r+k\), let
\[
p^\dagger=(X^\dagger\mid Y^\dagger).
\]
It visits the same two retained grades. Its weighted boundary satisfies
\[
\boxed{
dp^\dagger
=q^k[X^\dagger Y^\dagger]_r-[Y^\dagger X^\dagger]_s
=(dp)^\dagger.
}
\tag{23}
\]
The finite cutoff and every \(r=0\) endpoint are therefore preserved. A marked product reverses its insertion order:
\[
(BT)^\dagger=T^\dagger B^\dagger,
\qquad
T^\dagger B^\dagger-B^\dagger T^\dagger
=[T^\dagger,B^\dagger].
\tag{24}
\]
The last coevaluation is retained before passing to a closed ordinary trace. A cyclic or unclosed physical cap uses (19)–(20), not an unqualified deletion of (24).

For a degree-changing mode \(A:P_r\to P_s\), the original marked node defect is \(AB_r-B_sA\). Its exact reversed defect is
\[
\boxed{
(AB_r-B_sA)^\dagger
=-(A^\dagger B_s^\dagger-B_r^\dagger A^\dagger).
}
\tag{25}
\]
This is the original primal action minus dual precomposition, with the two ends exchanged. In particular the intrinsic energy contact changes direction along with the mode shift; it is not removed. The full weighted mode-path formula for \(\Psi_N\) transports (23)–(25) term by term, retaining its marked Ward row and zero-frequency commutator.

At the node, the exact original transport of a state of weight \(h\) remains
\[
\Theta_{q,z}a
=(-1)^h\sum_{j\ge0}q^{h-j}z^{j-2h}L_1^{[j]}a.
\tag{26}
\]
It includes
\[
\begin{aligned}
\Theta_{q,z}(T\omega)&=-q^3z^{-6}T\omega-4q^2z^{-5}\omega,\\
\Theta_{q,z}(Tx)&=q^2z^{-4}Tx+2qz^{-3}x.
\end{aligned}
\tag{27}
\]
Here \(z\) is the node coordinate and \(x\) is the retained current. Both lower-state terms are necessary. The original functional transforms by the inverse transpose of the state matrix, as in the [marked node calculation](selected-polar-cech-seam.md#literal-endpoint-and-coordinate-action). For example the shifted infinity functional is still \(\sum_j\varphi\circ L_1^{[j]}\) on the retained finite window. Reflection is not permission to replace that sum by a grade-one dual.

The actual attachment \(q_{\mathrm{node}}=a_{\mathrm{node}}Y\), \(a_{\mathrm{node}}^2=-3\beta\), is transported on both original state and opposite-dual legs. Its nonunit powers remain. This local attachment coordinate is distinct from the Tate sewing modulus \(q\), which is fixed by point inversion.

## The fixed coefficient under point reflection

Let \(\iota:x\mapsto x^{-1}\), fixing the Tate modulus. The actual collective kernel is even:
\[
K(x,q)=\Delta_3X(x,q),
\qquad K(x^{-1},q)=K(x,q).
\]
For the original scalar coefficient and Cauchy coefficient,
\[
k(x,q)=(x-1)^2K(x,q),
\qquad
F(x_1,x_2)=\frac{k(x_2,q)}{x_1-x_2},
\]
the exact pullbacks are
\[
\boxed{
\iota^*k=x^{-2}k,
\qquad
(\iota\times\iota)^*F=-\frac{x_1}{x_2}F.
}
\tag{28}
\]
Thus the scalar defect is \((x^{-2}-1)k\), not zero. If reversal also exchanges the two ordered current points, the actual transformed Cauchy coefficient is
\[
\boxed{
F(x_2^{-1},x_1^{-1})
=\frac{x_2}{x_1}\frac{k(x_1,q)}{x_1-x_2},
\qquad
F(x_2^{-1},x_1^{-1})-F(x_1,x_2)
=\frac{(x_2/x_1)k(x_1,q)-k(x_2,q)}{x_1-x_2}.
}
\tag{29}
\]
These are raw coefficient equalities. The numerator of the final expression vanishes on the ordinary diagonal, but its original polar divisor remains.

The corresponding differential pulls back by \(dx\mapsto-x^{-2}dx\). At a point with coordinate value \(x\), the original centered state map for inversion is
\[
U_{\iota,x}a
=(-1)^h\sum_{j\ge0}x^{j-2h}L_1^{[j]}a.
\tag{30}
\]
Together, (28)–(30), the ordered-point permutation, and the inverse-transpose physical dual specify the reflected row. They allow a cancellation if the full original source supplies it; the coefficient difference in (28) alone is neither discarded nor declared an uncancelled invariant. In particular, (13) or the primary weight alone cannot replace the full descendant transport (30).

The exact Hasse change of variable is also finite and integral. For \(j\ge1\),
\[
\boxed{
\partial_x^{[j]}(f\circ\iota)
=(-1)^j\sum_{a=1}^j
\binom{j-1}{a-1}x^{-j-a}
(\partial_x^{[a]}f)\circ\iota.
}
\tag{31}
\]
It follows by expanding \((x+t)^{-1}-x^{-1}=-t/(x(x+t))\). For example the third Hasse coefficient contains all three terms
\[
-x^{-4}(\partial f)\circ\iota
-2x^{-5}(\partial^{[2]}f)\circ\iota
-x^{-6}(\partial^{[3]}f)\circ\iota.
\tag{32}
\]
Hence the original \(T^{[3]}\)-current contact with \(k\) does not transform by a bare cubic sign. Its lower Hasse faces are the displayed terms and the divided product rule applied to the prefactor \(x^{-2}\) in (28).

The polar divisor is preserved with its original multiplicities. At either nonidentity cubic torsion point, the centered coordinates obey \(t'=-t/(1+t)\), and
\[
\frac{dt'}{27t'^2}=-\frac{dt}{27t^2}.
\tag{33}
\]
The two points are interchanged. Their separate \(1/27\) normalization remains. At the identity the full sixth-, fifth-, fourth-, and second-order principal part of \(K\,d\log x\) is sent to its negative, in agreement with \(\iota^*(K\,d\log x)=-K\,d\log x\). All original zero, infinity, diagonal, and torsion-point residues must be transported; selecting only the double-pole cap would not implement reflection of the polar primitive.

## Point bar and coefficient differential

Retain the distinct sheet and ordered-point actions \(g,\rho\), with \(\sigma=\rho^{-1}g\). Let \(\mathcal R\) be simultaneous original adjoint/reversal and point reflection, mapping the source to its reflected coordinate presentation. It conjugates both cyclic actions to their inverses. Thus it preserves their norms as operators, but it acts on their coefficients:
\[
\mathcal R M_k=M_{k^{\mathcal R}}\mathcal R,
\qquad k^{\mathcal R}=\mathcal R(k).
\tag{34}
\]
For the actual point-bar chain
\[
\mathcal B_k(T)=\sum_{j=1}^2[\rho^{-j};k g^jT],
\]
reindexing \(j\mapsto3-j\) gives
\[
\boxed{
\mathcal R\mathcal B_k(T)
=\mathcal B_{k^{\mathcal R}}(\mathcal RT).
}
\tag{35}
\]
Its original coefficient-action face is consequently transported to
\[
\mathcal A_{k^{\mathcal R}}(\mathcal RT)
=\sum_{j=1}^2(\rho^{-j}k^{\mathcal R}-k^{\mathcal R})\sigma^j\mathcal RT.
\tag{36}
\]
Comparison with the original \(k\) leaves precisely the same expression with \(k^{\mathcal R}-k\). The point boundary, its current/residue face, the Hasse face, and the original Čech and node faces remain on the same reflected chain.

This can be expressed without omitting any component. Let \(D\) be the complete raw source differential and \(D^{\mathcal R}\) its reflected presentation, with the actual mode, state, differential, and ordinary-dual transports above. Then \(\mathcal RD=D^{\mathcal R}\mathcal R\). For the full coefficient defect \(\mathfrak C_k=[D,M_k]\),
\[
\boxed{
\mathcal R\mathfrak C_k
=[D^{\mathcal R},M_{k^{\mathcal R}}]\mathcal R.
}
\tag{37}
\]
In a common raw coordinate presentation the difference from using the unchanged coefficient is
\[
\bigl[D^{\mathcal R},M_{k^{\mathcal R}-k}\bigr]\mathcal R.
\tag{38}
\]
This includes (31)–(32), the original nonelliptic overlap of \(k\) and \(F\), and every reflected polar endpoint. It is not an assertion that the selected cycle is identified with its reflected cycle. Such an identification would additionally have to supply the original point, cap, and node comparison.

## What can cancel in the actual selected sum

For a complete adjoint pair of retained marks and already transported common current label, suppose the actual source gives \(B_{\lambda'}=sB_\lambda^\dagger\), \(s=\pm1\), with its actual coefficients \(k_\lambda,k_{\lambda'}\). Then the exact two-term values are
\[
\boxed{
\begin{aligned}
\kappa(k_\lambda B_\lambda+k_{\lambda'}B_{\lambda'})
&=(k_\lambda+s k_{\lambda'})\kappa(B_\lambda),\\
u(k_\lambda B_\lambda+k_{\lambda'}B_{\lambda'},x)
&=(k_\lambda-s k_{\lambda'})u(B_\lambda,x).
\end{aligned}}
\tag{39}
\]
The state-current mixing in (10), the cyclic-leg correction (20), and the coefficient/point faces (28)–(38) specify what is needed before applying this formula to a geometric reversal pair. They cannot be inferred from unmarked trace cyclicity.

The established result is therefore a concrete reduction: every actual skew-adjoint mode-word component has zero residual current \(\kappa\), and the surviving component is its exact self-adjoint projection. The complete original graded coevaluation respects adjunction, including all lower trace-state columns. The cyclic seam and fixed coefficient respect it only with their displayed orientation, mark, point, and coordinate transports. No reflection invariance of the complete selected source, cancellation of \(\alpha^3\), or removal of the \(D^3-D\), physical-dual, \(1/27\), or node-scale terms has been proved by this reduction.

## The two-skew marked sector

The parent observes a useful consequence of the exact splitting (11). Expand the three actual marks into their \(+\) and \(-\) parts before applying the trilinear detector. A genuine simultaneous adjoint pairing kills the sectors with an odd number of skew-adjoint marks, provided their original coefficients and all reflected faces are paired as well. The sector with three self-adjoint marks is already zero because every \(u_i\) is zero.

Thus the only potentially nonzero even sector has two skew-adjoint marks and one self-adjoint mark. Suppose legs one and two are skew and leg three is self-adjoint. Their actual projected values satisfy
\[
\kappa_1=\kappa_2=0,
\qquad u_3=0,
\qquad w_3=-\kappa_3.
\]
Direct substitution in the original detector gives
\[
\boxed{
\Lambda(B_1^-,B_2^-,B_3^+)
=\kappa_3\bigl(-u_1u_2+u_1w_2+u_2w_1\bigr).
}
\tag{40}
\]
The other placements are obtained by the actual leg permutation. This is an exact finite marked obstruction, not a claim that it is nonzero. Its coefficient module still includes the original current-dual conductors. In particular the reflection defect of \(k\), the pinned-leg term (20), and the point/Hasse/node faces prevent applying the simultaneous pairing automatically to the selected source.

## An opposite witness at the same clearing scalar

There is an explicit integral source lift of the opposite Zhu witness at the prime three. For homogeneous \(a\in S_h\), the full Möbius covariance is
\[
\theta Y(a,z)\theta^{-1}
=(-1)^h\sum_{j\ge0}(1+z)^{-2h+j}
Y(L_1^{[j]}a,-z/(1+z)).
\tag{41}
\]
Every sum in the state labels is finite. Multiplying by the actual circle coefficient \((1+z)^hz^{-2}\) and substituting \(w=-z/(1+z)\) gives
\[
\begin{aligned}
\theta(a\circ b)
&=(-1)^{h+1}\sum_{j\ge0}
\operatorname{Res}_w
\frac{(1+w)^{h-j}}{w^2}
Y(L_1^{[j]}a,w)\theta b\\
&=-\,(\theta a)\circ(\theta b).
\end{aligned}
\tag{42}
\]
The circle on inhomogeneous states means the finite homogeneous expansion. The minus sign comes from the exact residue change of variable, including its derivative. No quotient by a Zhu relation is used in (42).

On the literal bilinear circle source put
\[
\Theta_0=\theta,
\qquad
\Theta_1[a,b]=-[\theta a,\theta b].
\]
Equation (42) gives \(d\Theta_1=\Theta_0d\), and \(\Theta_1^2=1\). If the original witness is
\[
H_\alpha=\sum_i[a_i,b_i],
\qquad dH_\alpha=\alpha\omega,
\]
then \(\theta\omega=\omega\) and the bilinear adjoint fixes \(\alpha\). Since two is a unit in the original DVR above three, the actual integral source
\[
\boxed{
H_\alpha^{\mathrm{sym}}
=\frac12(H_\alpha+\Theta_1H_\alpha),
\qquad
dH_\alpha^{\mathrm{sym}}=\alpha\omega,
\qquad
\Theta_1H_\alpha^{\mathrm{sym}}=H_\alpha^{\mathrm{sym}}
}
\tag{43}
\]
has exactly the same clearing scalar. This does not multiply or divide \(\alpha\) by any new element. The half is a specified unit operation on the actual source; it is not a division by three.

The critical mode pairing is explicit. For degree-shifting notation, (2) says
\[
(a_d)^\dagger=(\theta a)_{-d}.
\]
The original upper-grade terms are
\[
B_{i,t,+}=t(a_i)_t(b_i)_{-t},
\qquad
B_{i,t,-}=-t(b_i)_t(a_i)_{-t}.
\]
The opposite pair \(-[\theta a_i,\theta b_i]\) supplies
\[
\boxed{
\begin{aligned}
-t(\theta a_i)_t(\theta b_i)_{-t}&=B_{i,t,-}^\dagger,\\
\phantom{-}t(\theta b_i)_t(\theta a_i)_{-t}&=B_{i,t,+}^\dagger.
\end{aligned}}
\tag{44}
\]
Thus (43) contains \(B_\lambda/2\) and \(B_\lambda^\dagger/2\) with the same original intermediate grade \(P_{n-t}\), including the vacuum endpoint when \(t=n\). Every \(L_1^{[j]}\) contribution in \(\theta a_i,\theta b_i\) is retained. The complete critical sum is still \(\alpha nI\).

This explicit linear symmetrization changes the original primitive by the actual cycle
\[
z=H_\alpha^{\mathrm{sym}}-H_\alpha
=\frac12(\Theta_1H_\alpha-H_\alpha),
\qquad dz=0,
\qquad \Theta_1z=-z.
\tag{45}
\]
Its cubic period is not discarded. In the original signed Tate cube, put
\[
P_H=\alpha^2H\omega\omega+\alpha HH\omega-HHH.
\]
The [actual primitive-variation identity](ternary-conformal-transgression.md#primitive-variation-retains-a-nonlinear-period) gives the finite chain
\[
\begin{aligned}
Q(H,z)={}&-\alpha^2z\omega\omega
&&\text{in bidegree }(-1,1)\\
&-\alpha(Hz\omega+H\omega z+zz\omega)
&&\text{in bidegree }(0,2)\\
&+(HHz+Hzz)
&&\text{in bidegree }(1,3)
\end{aligned}
\]
with the exact differential
\[
\boxed{
\mathbb DQ(H_\alpha,z)
=P_{H_\alpha^{\mathrm{sym}}}-P_{H_\alpha}+z^{\otimes3}.
}
\tag{46}
\]
The cycle \(z^{\otimes3}\) is odd under the lifted simultaneous opposite involution, but no invariance of the selected geometric evaluator under that involution has been supplied. Its period therefore remains. The diagonal higher-circle presentation and its \(\Xi_\alpha\) must also be recomputed by the original finite mode and witness-orbit formula when (43) is used; a cubic operation does not turn the half in (43) into a linear half-average of the original diagonal row.

Equations (43)–(46) answer the witness question at the fixed normalization: an integral same-\(\alpha\) paired witness is available, with every actual adjoint mode term explicit. It is not a replacement of the original selected cycle without its cycle period, coefficient-action, reflected point, polar/Hasse, and node comparison.
