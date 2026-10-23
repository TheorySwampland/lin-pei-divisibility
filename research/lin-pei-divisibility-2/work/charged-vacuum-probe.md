# Charge selection and the marked vacuum probe

Research date: 2026-10-23. This continuation from `be338b4` reread the [entry](../ENTRY.md) and the [critical conformal deformation](holomorphic-vacuum-regularity.md). It derives an all-genus charge rule, a quantitative lower bound on the weight of a state detected by a marked block, and an actual VOA model showing why all-state OPE identities do not automatically turn a nonzero marked block into a nonzero vacuum value. The model is not holomorphic and has a negative-weight ordinary module; it is not a counterexample to the research target. These are author derivations, without a separate review pass.

## The critical hypothesis

Use the critical conformal structure from the preceding note. Thus \(H\) is nonnegatively graded, and there is \(u\in H_1\) such that

\[
D=u_0,\qquad D\omega_*=0,\qquad L_1^*u=1.
\tag{1}
\]

Its nondegenerate invariant form satisfies

\[
\beta_*(Dx,y)+\beta_*(x,Dy)=-\beta_*(x,y).
\tag{2}
\]

The derivation \(D\) commutes with the ordinary and square-bracket Virasoro operators. No semisimplicity of \(D\), current lift of its semisimple part, or unitarity is assumed here.

## The all-genus selection rule

A sphere correlation functional \(F_{0,n}\) obtained from vertex operators and \(\beta_*\) obeys

\[
\sum_{i=1}^n F_{0,n}(v_1,\ldots,Dv_i,\ldots,v_n)
=-F_{0,n}(v_1,\ldots,v_n).
\tag{3}
\]

This follows from the derivation identity for \(D\) and (2). For each finite sewing grade, its inverse-form tensor \(C_r^*\) satisfies

\[
(D\otimes1+1\otimes D)C_r^*=-C_r^*.
\tag{4}
\]

Consider a connected sewing graph with \(v\) sphere vertices and \(e\) internal edges. Apply (3) at every vertex. The total charge on all incident half-edges and external legs is \(-v\). Contracting an internal edge contributes \(-1\) by (4), leaving external charge \(e-v\). Since \(g=e-v+1\), the sewn marked functional satisfies

\[
\boxed{
\sum_{i=1}^n F_{g,n}(w_1,\ldots,Dw_i,\ldots,w_n)
=(g-1)F_{g,n}(w_1,\ldots,w_n).
}
\tag{5}
\]

The identity holds coefficientwise in the sewing parameters. One can equally start with vertices of positive genus: the contributions are \(\sum_v(g_v-1)+e=g-1\). Thus changing the pants decomposition or sliding a handle preserves the same charge rule. Such a change cannot convert a genus-two charge-one functional into a charge-zero vacuum value.

All Virasoro descendants of \(1\) have charge zero because \(D\omega_*=D1=0\). Consequently, inserting stress tensors or taking the corresponding moduli derivatives stays inside the vanishing sector for \(g\ne1\). Differentiating an identically zero vacuum amplitude does not reveal the charged marked functional.

The current transformation law gives the same obstruction geometrically. Equation (1) implies

\[
[L_m^*,Y(u,z)]
=z^{m+1}\partial_zY(u,z)+(m+1)z^mY(u,z)
+\frac{m(m+1)}2z^{m-1}\operatorname{Id}.
\tag{6}
\]

Thus the current has an inhomogeneous coordinate term equal to half the logarithmic derivative of the coordinate Jacobian. The associated connection term has degree \(g-1\), agreeing with (5). The charge rule is therefore compatible with the global current Ward identity rather than contradicted by it.

Module cyclicity does not remove this obstruction. A mode of a charged state changes charge, so the fact that \(H\) is generated from \(1\) by its modes does not make the kernel of a marked functional stable under those modes. In particular, \(F_{g,1}(1)=0\) does not inductively imply \(F_{g,1}(a_m1)=0\).

## The vacuum series at every higher genus

The regularity argument for genus two extends to every connected vacuum sewing. Return temporarily to the normalized original conformal vector and use

\[
\omega_t=\omega+tT^2b,\qquad
\lambda_t(a)=\lambda((1-2tb)a),\qquad
\lambda(1)=\lambda(b)=1,\quad b^2=0.
\tag{7}
\]

For \(t=(1-e^{-s})/2\), the isomorphism \(\phi_s=e^{sD}\) has

\[
\beta_t(\phi_sx,\phi_sy)=(1-2t)\beta_0(x,y).
\tag{8}
\]

A connected sphere sewing graph has \(v\) form-valued vertices and \(e\) inverse-form edges. After transport by \(\phi_s\), its scalar normalization changes by \((1-2t)^{v-e}\). External vacuum states are fixed. Consequently, after removing the common central-charge prefactor,

\[
Z_t^{(g)}=(1-2t)^{1-g}Z_0^{(g)}
\qquad(t\ne\tfrac12).
\tag{9}
\]

The preceding note proves that the finite-grade Gram matrices and their inverses are polynomial in \(t\), and that the coordinate-change operators are regular at \(t=\tfrac12\). Each fixed sewing coefficient is therefore regular there. For every \(g\ge2\), (9) forces

\[
\boxed{Z_0^{(g)}=0.}
\tag{10}
\]

This statement applies to connected vacuum sewing series. It does not assert that their full marked functionals vanish.

## The charge spectrum of a nonzero marked block

Suppose a one-mark sewn functional \(F_{g,1}\) is nonzero. Then some finite conformal grade contains an eigenvalue \(g-1\) of \(D\). Indeed, (5) gives

\[
F_{g,1}\circ D=(g-1)F_{g,1},
\tag{11}
\]

and its restriction to a finite grade can be nonzero only on the generalized eigenspace with that eigenvalue. Equation (2) pairs the generalized \(D\)-eigenspace of charge \(q\) nondegenerately with the generalized eigenspace of charge \(-1-q\) on the same conformal grade. Thus the detected grade also contains charge \(-g\).

In particular, nonzero one-mark sewings in every genus require the charge pairs

\[
(g-1,-g),\qquad g=0,1,2,\ldots.
\tag{12}
\]

This conclusion concerns eigenvalues of the existing derivation. It does not assert that its semisimple part is the zero mode of another weight-one state.

## A quadratic weight bound

The charge requirement has a quantitative consequence under \(C_2\)-cofiniteness without assuming that \(D\) is semisimple. The derivation \(D\) preserves \(C_2(H)\) and each finite conformal grade. Choose a finite homogeneous generalized eigenbasis of \(H/C_2(H)\), and homogeneous lifts \(X\subset H\) lying in the corresponding generalized eigenspaces. Such lifts exist by the generalized eigenspace decomposition of the finite-dimensional equivariant quotient in each grade. Write \(q_x\) for the generalized eigenvalue of \(x\in X\), and put

\[
K=\max_{x\in X}\operatorname{Re}(q_x).
\tag{13}
\]

The difference-one spanning theorem applies to nonnegative VOAs without assuming one-dimensional weight zero: see [Miyamoto, Lemma 2.4](https://arxiv.org/html/math/0209101#S2.SS5). Applied to the vacuum-generated module \(H\), it gives spanning monomials

\[
x^1_{-m_1}\cdots x^\ell_{-m_\ell}1,
\qquad m_1>\cdots>m_\ell>0,\quad x^i\in X.
\tag{14}
\]

The identity \((D-p-q)(a_n v)=((D-p)a)_n v+a_n((D-q)v)\) shows that generalized eigenvalues add under modes. Iterating it proves that every nonzero spanning monomial lies in the generalized eigenspace whose eigenvalue is the sum of its constituent eigenvalues. Their weights and generalized charges therefore obey

\[
\begin{aligned}
\operatorname{wt}
&=\sum_{i=1}^{\ell}(\operatorname{wt}x^i+m_i-1)
\ge \frac{\ell(\ell-1)}2,\\
\operatorname{Re}(q)
&=\sum_{i=1}^{\ell}\operatorname{Re}(q_{x^i})
\le K\ell.
\end{aligned}
\tag{15}
\]

If \(K\le0\), there are no positive real charges, so a nonzero one-mark genus-two block is already impossible. If \(K>0\), any positive real charge \(q\) first occurs at a weight at least

\[
\frac{L(L-1)}2,
\qquad L=\left\lceil\frac{q}{K}\right\rceil.
\tag{16}
\]

Hence the first state detected by a nonzero one-mark genus-\(g\) block has weight at least

\[
\frac{L_g(L_g-1)}2,
\qquad L_g=\left\lceil\frac{g-1}{K}\right\rceil.
\tag{17}
\]

There is also an absolute-value version. Set \(Q=\max_{x\in X}|q_x|\). At conformal weight \(r\), (15) bounds the length by \((1+\sqrt{1+8r})/2\), hence every charge satisfies

\[
|q|\le \frac Q2\left(1+\sqrt{1+8r}\right).
\tag{17a}
\]

Thus charge grows at most on the order of the square root of conformal weight, and the necessary marked probe grows at least quadratically with genus. The next example shows why sewing through low-weight internal states does not supply a conflicting linear bound on the external probe.

## An actual OPE model

Let \(L=\mathbb Z\alpha\), with \((\alpha,\alpha)=2\), and take the shifted lattice conformal vector

\[
\Omega_* =\omega_L+\frac12\alpha(-2)1.
\tag{18}
\]

The shifted-lattice construction and its conformal-weight formula are [Dong–Mason, Theorem 3.1 and equations (3.8)–(3.9)](https://arxiv.org/html/math/0411526#S3). Their [Theorem 4.1 and Theorem 4.4](https://arxiv.org/html/math/0411526#S4) give the module equivalence, regularity, and selfduality criterion \(2h\in L\). Here \(h=\alpha/2\), so

\[
c_*=-5,\qquad
\operatorname{wt}_*(e^{n\alpha})=n(n-1).
\tag{19}
\]

This is a simple regular self-contragredient nonnegative VOA. With

\[
b=e^\alpha,\qquad u=-\tfrac12\alpha(-1)1,
\tag{20}
\]

one has

\[
B=\mathbb C1\oplus\mathbb Cb,\quad b^2=0,\quad
L_1^*u=1,\quad De^{n\alpha}=-n e^{n\alpha}.
\tag{21}
\]

Normalize the critical invariant functional by

\[
\lambda_*(1)=0,\qquad\lambda_*(b)=1.
\tag{22}
\]

The state of charge \(g-1\)

\[
w_g=e^{-(g-1)\alpha}
\tag{23}
\]

has weight \(g(g-1)\). It produces a nonzero marked genus-\(g\) sewing coefficient even when all \(g\) handles use their weight-zero internal states. Indeed,

\[
C_0^*=1\otimes b+b\otimes1.
\tag{24}
\]

Each handle therefore contributes exactly one \(b\), with a choice between its two punctures. The \(g\) handles supply momentum \(g\alpha\); \(w_g\) supplies momentum \(-(g-1)\alpha\); and the remaining momentum \(\alpha\) is selected by \(\lambda_*\).

For any fixed choice of punctures \(x_1,\ldots,x_g\), and external position \(z_0\), the sphere coefficient is, in a compatible lattice cocycle convention,

\[
\prod_{i<j}(x_i-x_j)^2
\prod_{i=1}^{g}(x_i-z_0)^{-2(g-1)}.
\tag{25}
\]

Choose distinct real punctures away from \(z_0\). Every factor has an even exponent, so all \(2^g\) choices in (24) contribute with the same positive sign. Their sum is nonzero. This proves directly from the actual OPE that a nonzero high-weight charged marked block can coexist with vanishing vacuum evaluation. In particular, zero-grade internal sewing does not bound the external weight linearly in genus.

## A normalized form in the same model

The model also realizes the normalized noncritical deformation, not merely the critical form with zero vacuum norm. Set

\[
\Omega_t=\Omega_*+tT^2b,\qquad
\lambda_t(a)=\lambda_*((1-2tb)a).
\tag{26}
\]

This is the same direct mode construction as in the preceding note; the deformation and the following calculations are author derivations, rather than an assertion attributed to Dong–Mason. The top Gram matrix is

\[
\begin{pmatrix}-2t&1\\1&0\end{pmatrix},
\qquad\det=-1.
\tag{27}
\]

At \(t=-\tfrac12\),

\[
\Omega_{\mathrm{norm}}=\Omega_*-\tfrac12T^2b,
\qquad
\lambda_{\mathrm{norm}}(1)=\lambda_{\mathrm{norm}}(b)=1.
\tag{28}
\]

The translation operator, \(L_0\), central charge \(-5\), and all module gradings are unchanged. The VOA remains regular and self-contragredient.

Since \(D\Omega_*=0\) and \(Db=-b\), the automorphism \(\phi_s=e^{sD}\) sends \(\Omega_t\) to \(\Omega_{t e^{-s}}\), and

\[
\beta_{t e^{-s}}(\phi_sx,\phi_sy)=e^{-s}\beta_t(x,y).
\tag{29}
\]

Consequently the connected vacuum sewings satisfy

\[
Z_{t e^{-s}}^{(g)}=e^{s(g-1)}Z_t^{(g)}.
\tag{30}
\]

Their finite-grade coefficients are regular at \(t=0\), by the polynomial invariant-form reconstruction already established. Equation (30) forces \(Z_t^{(g)}=0\) for every \(g\ge2\) and every \(t\), including the normalized conformal structure (28).

## The precise missing condition

The model fails holomorphicity. Its other irreducible ordinary module is the lattice coset \(L+\alpha/2\), whose lowest shifted weight is

\[
\left(n+\tfrac12\right)^2-\left(n+\tfrac12\right)
=n^2-\tfrac14,
\qquad h_{\min}=-\tfrac14.
\tag{31}
\]

The improvement (26) leaves this negative weight unchanged. It therefore also fails the all-module nonnegativity possessed by the proposed holomorphic completion.

The general derivations establish a coherent all-genus background-charge mechanism and the quadratic requirement (17). The full-OPE model proves that Virasoro descendants, alternate pants decompositions, module cyclicity, and low internal sewing weights cannot by themselves force the vacuum evaluation to be nonzero. A successful continuation must use holomorphicity or all-module nonnegativity in a way that excludes this charged mechanism; neither property has been used to obtain a contradictory upper bound here.
