# Extension of the complete critical trace form

Research date: 2026-10-28. The full integral genus-one two-insertion kernel supplies the trace-form map into the algebraic dual of the original grade-two seed. Two further constructions are now explicit: the actual dual trace jets generate a finite differential algebra with integral multiplication operators, and a corrected trace form has a finite integral operator-valued source that removes the derivative-current sector. Their characteristic polynomials retain the physical normalization problem: the first construction has nilpotent positive-\(q\) multiplication, while the second evaluates \(12n\) times the desired corrected eigenvalue.

No holomorphic relation or canonical integral operator proving that the selected eigenvalue \(nD/12\) is integral has been obtained. The Gram cone and its marked conformal column remain in both comparisons. The universal proposition is unresolved; these are author derivations awaiting independent review.

## Original source and two-insertion coefficient

Use the eligible arithmetic representative and [global integral coordinate seed](integral-coordinate-action.md), with coefficients in a DVR \(R\) above two or three and fraction field \(K\). Let

\[
c=24n,\qquad P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
M=S_2,\qquad E=\operatorname{End}_R(P).
\tag{1}
\]

The seed contains the vacuum and conformal vector, is mode closed, and preserves the divided Möbius and full integral coordinate operators. It is not assumed self-dual. Arithmetic replacement preserves the original entire character and the selected scalar; it need not preserve the original complex isomorphism class.

For \(a,b\in M\), the actual integral two-insertion kernel of [integral-chiral-evaluation.md](integral-chiral-evaluation.md#an-integral-tate-two-point-kernel) is

\[
F_{a,b}(t,q)=
\sum_{m\ge0}q^m\operatorname{Tr}_{S_m}(a_1b_1)
+\sum_{j=0}^{3}K_{2,j}(t,q)\,\mathsf Z(a_jb;q),
\tag{2}
\]

\[
K_{2,j}(t,q)=\sum_{r\ge1}
\frac{\binom{1+r}{j}t^r-\binom{1-r}{j}(q/t)^r}{1-q^r}.
\tag{3}
\]

Every mode is composed before tracing; intermediate grades are not truncated individually. The \(j=0,1,2,3\) terms retain the weight-three, weight-two, current, and vacuum products respectively. In particular, \(a_3b\) is not silently identified with \(B(a,b)\) for non-quasiprimary inputs.

The kernels in (3) have no constant annular coefficient. Thus the literal critical trace form is the integral coefficient

\[
\mathsf T_n(a,b)
=[q^n]\operatorname{CT}_tF_{a,b}(t,q)
=\operatorname{Tr}_{P}(\rho_n(a)\rho_n(b)),
\qquad \rho_n(a)=a_1|_P.
\tag{4}
\]

The integral vacuum-normalized evaluator divides by the unit
\(P_V(q)=\sum_m(\dim V_m)q^m\). To recover (4), that normalization is multiplied back before taking the coefficient. The vacuum shift is similarly restored only by \(q^{-n}\); no shift is hidden in (4).

The same source proves the complete period cancellation and Hasse residue Ward identities. Its holomorphic generic fiber has one vacuum channel. Those full-source facts, rather than a finite collection of zero-mode observations, are the additional holomorphic input available for an extension.

## The integral diagram before physical dualization

The ordinary trace pairing on \(E\) is perfect. It gives an integral adjoint

\[
\rho_n^\star:E\longrightarrow M^\vee,\qquad
\rho_n^\star(X)(a)=\operatorname{Tr}_P(X\rho_n(a)).
\tag{5}
\]

Write

\[
G:M\longrightarrow M^\vee,\qquad G(a)=B(a,-),
\qquad
T_n=\rho_n^\star\rho_n:M\longrightarrow M^\vee.
\tag{6}
\]

Equation (4) identifies this \(T_n\) with a coefficient of the actual two-insertion evaluator, not an arbitrary integral bilinear form. The physical state operator is

\[
K_n=G_K^{-1}T_n.
\tag{7}
\]

Its complete state realization is the previously established descendant map

\[
\Phi_n(X)=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}Xu_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i,
\qquad K_n=\Phi_n\rho_n,
\tag{8}
\]

where \(u_i,u^i\) are the original grade-\(n\) dual bases. All descendant terms remain, including those needed when \(V_1\ne0\).

Let \(\ell_n=\rho_n^\star(I)\in M^\vee\). The complete holomorphic trace identity and the conformal action give

\[
G_K^{-1}\ell_n=\tau_n=\frac D{12}\omega,
\qquad
T_n\omega=n\ell_n,\qquad
K_n\omega=\frac{nD}{12}\omega.
\tag{9}
\]

The selected eigenvalue is \(\lambda=nD/12\). The original complete cubic is also retained by this diagram:

\[
\operatorname{Tr}_{V_n}(\rho_n(\tau_n)^2)
=B(\tau_n,K_n\tau_n).
\tag{10}
\]

Expanding (8) in (10) keeps the three original coevaluations.

## The physical Gram cone

The two-term coefficient cone is

\[
C_G=[M\xrightarrow{G}M^\vee],
\qquad
H^1(C_G)=M^\#/M.
\tag{11}
\]

The integral map \(T_n:M\to M^\vee\) gives an actual degree-one morphism into this cone. Its obstruction class at \(a\in M\) is \(K_na+M\). In particular, its conformal value is the marked class

\[
[T_n\omega]=nt_n,\qquad t_n=\tau_n+M.
\tag{12}
\]

On the finite elliptic residue complex, the same comparison is the full three-term Gram cone constructed in [integral-elliptic-duality.md](integral-elliptic-duality.md#the-physical-pairing-as-a-three-term-complex). Its two cohomological copies of \(M^\#/M\) are both retained. Ordinary Serre duality supplies a perfect pairing with \(M^\vee\), not an integral inverse to \(G\).

The integral two-insertion evaluator therefore produces (5)–(6). A state-valued extension proving that its conformal column lifts through \(G\) still requires an actual source relation. Nothing in this working record assumes \(K_n(M)\subseteq M\), perfectness of \(B\), or an unmarked cancellation of the Gram cone.

## A finite algebra generated by the actual dual jets

There is a constructive integral extension on which characteristic polynomials can be computed, but its spectrum does not contain the desired coefficient. This distinction can be proved for the actual dual trace values rather than an arbitrary matrix model.

Fix \(N\ge n\), \(A_N=R[q]/(q^{N+1})\), and \(K_N=K[q]/(q^{N+1})\). Let \(I_{N,2}\subset K_N\) be the finite fractional module from [the dual trace formula](integral-chiral-evaluation.md#the-actual-finite-ideal-of-dual-trace-values):

\[
I_{N,2}=A_N+\sum_i A_Ng_i(q),\qquad
(g_1,\ldots,g_s)
=P_V(q)^{-1}\sum_{m=1}^{N}q^m r_mG^{-1}.
\tag{13}
\]

Here the rows \(r_m\) are the original integral zero-mode trace rows of a basis of \(S_2\). This is the actual image of invariant-form dual states under the normalized evaluator. Every \(g_i\) has zero constant coefficient.

Write \(\Theta=q\,d/dq\), and define the subalgebra

\[
\boxed{
\mathcal J_N
=A_N[\Theta^r g_i:1\le i\le s,\ 0\le r\le N]
\subset K_N.
}
\tag{14}
\]

This definition is independent of the chosen basis: it is the algebra generated by \(I_{N,2}\) and its first \(N\) Euler derivatives. The product rule shows that using the displayed finite generators or the whole \(A_N\)-module \(I_{N,2}\) gives the same algebra.

**Finite integral envelope.** The algebra \(\mathcal J_N\) is finite free of rank \(N+1\) over \(R\), contains \(A_N\), and is preserved by \(\Theta\).

Indeed, every added generator lies in \(qK_N\). Products containing more than \(N\) such generators vanish, so finitely many monomials span the algebra over \(A_N\), and hence over \(R\). It is torsion-free as a submodule of \(K_N\), so it is free over the DVR. Its rank is \(N+1\), since it contains \(A_N\) and is contained in its generic fiber. Finally,

\[
\prod_{m=0}^{N}(\Theta-m)=0
\quad\text{on }K_N.
\tag{15}
\]

This monic identity reduces every higher derivative to an \(R\)-linear combination of the derivatives already adjoined. Leibniz then proves \(\Theta\)-stability. No Gram perfection or coefficientwise integrality of the original \(g_i\) was used.

This is an algebra of the actual trace values under ordinary multiplication of scalar jets. It is not asserted to be a multiplication theorem for chiral coinvariants.

For the following specialization, apply the seed refinement from the elliptic duality construction before forming (13). It makes \(e=\omega/12\) an actual dual state, so its selected jet belongs to (14):

\[
g_e(q)=\pi_N(e)=\frac1{12}\frac{qP_V'(q)}{P_V(q)},
\qquad
g_\tau(q)=Dg_e(q).
\tag{16}
\]

Thus multiplication by either selected jet is a genuine integral endomorphism of a finite free module. Both are nilpotent, since their constant terms vanish. Their characteristic polynomial is \(X^{N+1}\).

More generally, for any \(g\in\mathcal J_N\cap qK_N\), the operator

\[
\nabla_g=\Theta+m_g
\tag{17}
\]

preserves \(\mathcal J_N\), and its characteristic polynomial is

\[
\boxed{\det(X-\nabla_g)=\prod_{m=0}^{N}(X-m).}
\tag{18}
\]

Use the saturated filtration \(\mathcal J_N\cap q^mK_N\). Each nonzero graded quotient has rank one, \(\Theta\) acts on it by \(m\), and \(m_g\) raises the filtration. This proves (18). The notation in (17) records an ordinary Euler derivation plus multiplication; no identification with a separate geometric chiral connection is claimed.

Consequently these canonical integral operators do not make the coefficient

\[
[q^n]\mathsf Z(e;q)=\frac{nD}{12}
\tag{19}
\]

an eigenvalue. It remains a coefficient relative to the original scalar-jet lattice \(A_N\), while (14) can contain fractional positive-\(q\) coefficients. Nilpotence is exactly what allows that finite extension.

## The logarithmic contact is the nonnilpotent step

The accepted actual coordinate identity is

\[
\pi_N(U(\log(1+z))\tau_n)=g_\tau(q)+\lambda,
\qquad \lambda=\frac{nD}{12}.
\tag{20}
\]

The logarithmic coordinate is not an integral formal coordinate. Equation (20) retains the vacuum contact proved in [integral-chiral-evaluation.md](integral-chiral-evaluation.md#the-logarithmic-contact-and-the-marked-quadratic).

Adjoining this transformed value changes (14) precisely by adjoining the scalar \(\lambda\):

\[
\mathcal J_N[g_\tau+\lambda]=\mathcal J_N[\lambda].
\tag{21}
\]

This algebra is finite over \(R\) exactly when \(\lambda\in R\). Necessity follows because the scalar would be integral over the integrally closed DVR; sufficiency is immediate. Equivalently, an integral lift on a full finite lattice of
\(\nabla_{g_\tau}+\lambda I\) would have eigenvalues
\(\lambda,\lambda+1,\ldots,\lambda+N\), so its monic characteristic polynomial would force \(\lambda\in R\).

This gives a precise actual-source distinction. All finite positive-\(q\) dual trace jets admit the integral envelope (14), with honest integral multiplication and Euler operators. The selected logarithmic vacuum contact is a scalar, and those nilpotent-envelope arguments do not extend across it automatically. The target is not inferred from an integral characteristic polynomial whose eigenvalues are only the integer energies.

## A corrected source that retains the current sector

The companion [trace-form construction](trace-form-characteristic.md) proves an additional actual spectral relation. Put

\[
\Sigma_n=\sum_{r=1}^n\sigma_1(r)\dim V_{n-r},
\qquad \beta=D-24\Sigma_n.
\]

The full two-current recursion, skew adjunction of current zero modes, and the complete critical trace identity give

\[
\boxed{K_n|_{TV_1}=-\frac{\beta}{24}I.}
\tag{22}
\]

The cross terms with \(\ker L_1\) vanish for both the physical pairing and the trace form. This is a rational orthogonal decomposition, not an integral splitting assumption.

Consequently the whole original \(K_n\) cannot universally be integral. The actual central-charge-24 holomorphic VOA with Lie algebra \(C_{4,10}\), constructed in [van Ekeren–Möller–Scheithauer, arXiv:1507.08142v2, Theorem 8.1](https://arxiv.org/html/1507.08142v2#S8), has \(D=36\), \(\beta=12\). Its derivative-current eigenvalue is \(-1/2\), while the desired conformal eigenvalue is \(3\). This single actual source excludes full-operator integrality as a replacement for the selected assertion.

There is nevertheless a canonical current quotient that keeps the original conformal line. With \(J=2I-TL_1\), set

\[
L=\left(I-\frac12TL_1\right)(R\omega+12S_2)
=R\omega+6J(S_2)\subset S_2\cap\ker L_1.
\tag{23}
\]

This is an actual integral lattice, full in \(\ker L_1\), with saturated conformal line \(R\omega\). It is the quotient of the specified refined source by its intersection with \(TV_1\). Its induced physical form satisfies \(B(L,L)\subset12R\). This refinement and quotient do not identify its entire discriminant with that of \(S_2\); the physical form and the selected conformal normalization remain the original ones.

Define

\[
H_n=2K_n+\frac{\beta}{12}I,\qquad
H_n\omega=\nu\omega,\qquad
\nu=\frac{(2n+1)D}{12}-2\Sigma_n.
\tag{24}
\]

It kills \(TV_1\). At two with odd \(n\), integrality of \(\nu\) is equivalent to integrality of \(nD/12\), since both \(n\) and \(2n+1\) are units.

The companion constructs the actual symmetric state
\(m(a,b)=(a_1b+b_1a)/4\in S_2\) for \(a,b\in L\).
Its integral expansion retains the current correction; commutativity of \(a_1b\) is not assumed. On the finite superspace

\[
\mathscr W_n=S_n\oplus
\bigoplus_{r=1}^n
\left(S_{n-r}^{\oplus\,2\sigma_1(r)}\right)_{\mathrm{odd}},
\]

an explicit integral operator \(\Omega_n(a,b)\) acts on the even summand by
\(\rho_n(a)\rho_n(b)+\rho_n(b)\rho_n(a)+o(m(a,b))\),
and on every lower odd summand by \(B(a,b)I\). The complete critical trace identity proves

\[
\boxed{\operatorname{str}_{\mathscr W_n}\Omega_n(a,b)=B(H_na,b).}
\tag{25}
\]

Thus this is a finite integral operator-valued realization of the corrected two-insertion form, including the actual half-product and all lower-grade contacts. It gives an integral map \(L\to L^\vee\), with generic state map \(H_n\), through one retained physical Gram cone.

At \((a,b)=(\omega,\omega)\), its characteristic series is

\[
\operatorname{sdet}(I+z\Omega_n(\omega,\omega))
=\frac{(1+n(2n+1)z)^D}{(1+12nz)^{2\Sigma_n}}
\in R[[z]].
\tag{26}
\]

The linear coefficient is \(12n\nu=B(H_n\omega,\omega)\). Its actual parity blocks have eigenvalues \(n(2n+1)\) and \(12n\), not \(\nu\). Dividing the characteristic parameter by \(12n\) is precisely the physical normalization still requiring an integral comparison. Neither (25) nor the two-insertion evaluator makes that division automatically.

## Remaining holomorphic comparison

The [full coefficient triangle](dual-node-evaluation.md#an-exact-derived-triangle) retains \(S\to S^\#\to S^\#/S\), with its relative evaluator to \(A_N\to K_N\to K_N/A_N\). Its dual torsion-free image is the actual fractional image, not an asserted integral vacuum line. Pulling back the selected raw coefficient gives the literal vacuum-marked extension

\[
\frac{R\mathbf1\oplus Rz}{(12z-nD\mathbf1)};
\]

the source, unit, and coefficient map are specified in [the selected extension theorem](dual-node-evaluation.md#the-selected-coefficient-keeps-the-vacuum-unit). Its normalized splitting, rather than generic rank one or torsionfreeness of its middle term, is still required. The [bounded selected module](selected-dual-residue.md) keeps the \(e\)-source inside \(S^\#\cap(1/12)S\). The finite envelope (14) concerns the finite grade-two trace-image module (13); it makes no finite-generation assertion about the entire dual coinvariant image.

The constructions above supply actual integral operators without the requested eigenvalue: the dual jet envelope sees integer energies and nilpotent multiplication, while the corrected finite characteristic source sees the physical pairing \(12n\nu\). A successful comparison must still use the full holomorphic state/module quotient and identify the conformal column (9), the scalar contact (20), or the corrected marked column (24), with an integral primal evaluation. It must preserve (8), the Gram cone, and the original current products in (2). The nonholomorphic affine boundary prevents replacing this additional input by the scalar critical trace identity or a finite trace-form calculation alone.
