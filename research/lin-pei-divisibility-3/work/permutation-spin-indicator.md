# Ramond duality in the transposition super extension

This note studies the ordinary invariant form and graded duality of the Ramond module of the transposition fermionization. It gives a construction-level obstruction: the magnetic module containing the original coefficient has Frobenius–Schur indicator \(+1\), and the two Ramond parity summands are inequivalent self-dual modules of the even algebra. A direct coordinate calculation identifies the magnetic pairing with the original symmetric seed pairing. Thus neither ordinary duality nor an odd module automorphism supplies an alternating form on the original coefficient space.

## Module decomposition

Let \(V\) be a strongly rational holomorphic complex VOA of central charge \(24n\), with its usual integral grading, and let \(g\) exchange the factors of \(A=V\otimes V\). Put \(U=A^{\langle g\rangle}\). The cyclic orbifold construction has four irreducible simple-current modules, denoted \(a,e,m,\epsilon\), with fusion group \(D=\mathbb Z_2^2\). Here \(a=U\), \(e=A^-\), \(m\) is the integral-weight part of the \(g\)-twisted module, and \(\epsilon\) is its half-integral-weight part. Their conformal twists are

\[
\theta_a=\theta_e=\theta_m=1,
\qquad \theta_\epsilon=-1.
\]

The [Barron–Dong–Mason construction, arXiv:math/9803118v2, §3](https://arxiv.org/pdf/math/9803118v2) gives the transposition-twisted weight of a seed vector in \(V_r\) as

\[
h_g(r)=\frac r2+\frac{3n}{2}.
\]

Thus the coefficient at the Ramond critical weight \(2n\) in \(m\) is precisely \(V_n\), of dimension \(D_n=\dim V_n\). For odd \(n\), the twisted vacuum belongs to \(\epsilon\), at weight \(3n/2\).

Write \(f(\tau)=Z_V(\tau)\), \(A_2=\operatorname{CT}f^2\), and use the full central shift \(c_A/24=2n\). The character convention is

\[
\begin{aligned}
\operatorname{ch}_a&=\frac{f(\tau)^2+f(2\tau)}2,
&\operatorname{ch}_e&=\frac{f(\tau)^2-f(2\tau)}2,\\
\operatorname{ch}_m&=\frac{f(\tau/2)+f((\tau+1)/2)}2,
&\operatorname{ch}_\epsilon&=\frac{f(\tau/2)-f((\tau+1)/2)}2.
\end{aligned}
\]

Consequently

\[
\dim e_{2n}=\frac{A_2-D_n}{2},
\qquad \dim m_{2n}=D_n.
\]

The super extension is \(S=a\oplus\epsilon\). Its parity-twisted module has underlying \(U\)-module \(R=e\oplus m\), with a choice \(R^{\overline0}=e\), \(R^{\overline1}=m\); reversing both parity labels gives its parity reverse. The entire electric summand is retained throughout.

## Parity and rotation

The physical parity operator \(P_R\) is \(+1\) on \(e\) and \(-1\) on \(m\), for the stated choice. Both summands have integral conformal weights. Consequently

\[
e^{2\pi iL_0^R}=1
\qquad\text{while}\qquad
P_R|_m=-1.
\]

Thus Ramond parity cannot be replaced by conformal \(2\pi\)-rotation. On the full transposition-twisted space the rotation, including the ground-energy shift, is

\[
e^{2\pi iL_0^g}
=e^{\pi iL_0^V}e^{3\pi in}
=(-1)^{L_0^V+n}.
\tag{1}
\]

This is the lift of \(g\) that projects onto \(m\) with eigenvalue \(+1\). At the critical seed grade \(n\), (1) is \(+1\) even when \(n\) is odd. The apparently negative sign from odd seed degree is canceled by the twisted-vacuum phase. At the complete Ramond critical grade \(2n\), even a conformal half-turn acts as

\[
e^{\pi iL_0^R}|_{R_{2n}}=1.
\]

The central character shift is \(c_S/24=2n\), so replacing \(L_0^R\) by \(L_0^R-c_S/24\) does not change either displayed critical rotation. Inserting \(P_R\) into a bilinear form merely changes the magnetic block by a scalar \(-1\); it does not change its symmetry.

## The indicator

For this pointed category every simple quantum dimension is one and its global dimension is four. Bántay's formula, in [Möller, Proposition 3.3.4](https://tuprints.ulb.tu-darmstadt.de/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/download), gives

\[
\nu_2(x)
=\frac14\sum_{y,z\in D}N_{y,z}^{x}
\left(\frac{\theta_y}{\theta_z}\right)^2
=\frac14\sum_{y\in D}1=1
\qquad(x\in D).
\]

The last step uses only \(z=x-y\) and \(\theta_y^2=1\) for all four modules. In particular

\[
\boxed{\nu_2(m)=+1.}
\]

The VOA interpretation of this indicator is the symmetry type of the unique, up to a nonzero scalar, nondegenerate invariant bilinear form on the irreducible self-contragredient module. Hence the form on \(m\), and its nondegenerate restriction to each conformal grade including \(m_{2n}\cong V_n\), is symmetric.

This is also the immediate specialization of Möller's Proposition 3.3.14, which gives \(\nu_2(x)=q_\rho(x)^{-2}\) for a self-contragredient simple current under his positivity hypothesis. That hypothesis holds here: every nontrivial electric or transposition-twisted module has positive lowest conformal weight. No positive-definite Hermitian form on \(V\) is assumed.

## The original pairing on the cover

One can identify the pairing before passing to the categorical indicator. Normalize the original symmetric invariant form \(B_V\) by \(B_V(\mathbf1,\mathbf1)=1\). The Barron–Dong–Mason module \(T_g(V)\) is the vector space \(V\), with

\[
Y_g(u\otimes\mathbf1,x)
=Y_V(\Delta(x)u,x^{1/2}),
\qquad
\Delta(x)=\exp\!\left(\sum_{j\ge1}a_jx^{-j/2}L_j\right)
2^{-L_0}x^{-L_0/2}.
\]

Their coefficient convention is

\[
\exp\!\left(-\sum_{j\ge1}a_jt^{j+1}\partial_t\right)t
=t+\frac{t^2}{2}.
\]

For the ordinary contragredient-coordinate operator

\[
\mathcal A(y)=e^{yL_1}(-y^{-2})^{L_0},
\]

there is an exact identity on \(V\):

\[
\boxed{\mathcal A(x^{1/2})\Delta(x)
=\Delta(x^{-1})\mathcal A(x).}
\tag{2}
\]

Here the branch \(x^{-1/2}=(x^{1/2})^{-1}\) is used. To see (2), write \(s=x^{1/2}\) and represent \(L_j\) by \(-t^{j+1}\partial_t\). This representation is faithful on the group of formal coordinate changes generated by \(L_j\), \(j\ge0\); no Virasoro central term occurs in that subalgebra. The operator \(\Delta(x)\) acts on \(t\) as

\[
t\longmapsto 2st+t^2,
\]

while \(\mathcal A(y)\) acts as \(t\mapsto-y^2t/(1+yt)\). Both sides of (2) therefore send \(t\) to

\[
-\frac{s^3t(2+st)}{(1+st)^2}.
\]

The scalar factors and the first-order derivatives coincide as well, so the formal coordinate actions agree on every integral-weight \(V\)-state.

Apply invariance of \(B_V\) and then (2):

\[
\begin{aligned}
B_V\bigl(Y_g(u\otimes\mathbf1,x)v,w\bigr)
&=B_V\bigl(v,Y_V(\mathcal A(x^{1/2})\Delta(x)u,x^{-1/2})w\bigr)\\
&=B_V\bigl(v,Y_g(\mathcal A(x)u\otimes\mathbf1,x^{-1})w\bigr).
\end{aligned}
\tag{3}
\]

The corresponding identity for \(\mathbf1\otimes u\) follows by changing the sign of the square-root branch on both sides. These tensor-factor fields generate \(A\); the invariant adjunction identity is preserved by their VOA products. Hence \(B_V\) is the invariant bilinear form on the complete \(g\)-twisted module, with its normalization fixed by the seed vacuum.

Its restrictions to \(m\) and \(\epsilon\) are nondegenerate and symmetric, because these are sums of complete \(V\)-weight spaces and \(B_V\) pairs distinct weights orthogonally. In particular,

\[
\boxed{B_m|_{m_{2n}}=B_V|_{V_n}.}
\tag{4}
\]

Equation (4) is an identification through the actual transposition-cover construction, not a newly chosen form on a vector space of dimension \(D_n\). It also shows directly why an exchange of the two ramified insertion points does not manufacture an alternating form on \(V_n\).

## The graded obstruction

All four labels have order two, so \(e'\cong e\) and \(m'\cong m\) as \(U\)-modules. Since \(e\not\cong m\), Schur's lemma gives

\[
\operatorname{Hom}_U(e,m)=\operatorname{Hom}_U(e,m')=0.
\]

Any \(U\)-invariant bilinear form on \(R=e\oplus m\) is therefore block diagonal. Each nonzero block is symmetric. An odd map \(R\to R\) commuting with the even algebra, or an odd \(U\)-linear map \(R\to R'\), would have to exchange the two summands, so it is zero. In particular, the Ramond module is of matrix type rather than queer type: there is no odd automorphism in its module endomorphism algebra. This does not rule out odd field zero modes, which do not commute with the entire even algebra.

This conclusion does not depend on choosing one of the possible branch conventions in a super contragredient formula. On restriction to the even algebra it is an ordinary contragredient formula. Such a convention may change the relative scalar multiplying the two symmetric blocks, but cannot turn the \(m\)-block into an alternating form or produce the absent off-diagonal \(U\)-intertwiner. For the electric block, use the restriction of \(B_V\otimes B_V\) from \(A\); for the magnetic block, (3) fixes the cover normalization. Compatibility with an odd \(S\)-field can relate the two scalars, but cannot alter either symmetry type.

## Source

* J. van Ekeren, S. Möller and N. R. Scheithauer, [*Construction and classification of holomorphic vertex operator algebras*, arXiv:1507.08142v3](https://arxiv.org/html/1507.08142v3), especially the cyclic-orbifold simple-current construction in §5 and the dual-label rule in Theorem 3.1.
* K. Barron, C. Dong and G. Mason, [*Twisted sectors for tensor product vertex operator algebras associated to permutation groups*, arXiv:math/9803118v2](https://arxiv.org/pdf/math/9803118v2), §2 for the coordinate operator and §3 for the actual twisted-module construction.
* S. Möller, [*A Cyclic Orbifold Theory for Holomorphic Vertex Operator Algebras and Applications*](https://tuprints.ulb.tu-darmstadt.de/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/download), §3.3, Proposition 3.3.4 for Bántay's formula, Proposition 3.3.7 for agreement with the symmetry of the VOA invariant form, and Proposition 3.3.14 for its specialization to a self-dual simple current.
* T. Creutzig, J. F. R. Duncan and W. Riedler, [*Self-Dual Vertex Operator Superalgebras and Superconformal Field Theory*, arXiv:1704.03678v1](https://arxiv.org/pdf/1704.03678), §2.1 for the parity-stable canonical twisted-module convention and the distinction between a parity-graded module and its parity reverse.

These calculations are author derivations under the stated standard extension and orbifold theorems. They do not establish the desired divisibility and are not an independent review of another branch.
