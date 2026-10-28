# The exterior compression of an actual two-copy mode

Research date: 2026-10-28. The invariant two-copy state \(a\otimes a\) gives an actual integral zero mode whose compression to the physical equal-grade block \(\Lambda^2(S_n)\) is \(\Lambda^2(o(a)|_{S_n})\). The complete original dual source realizes its second characteristic coefficient. For \(a=\omega\), its trace is \(n^2\binom D2\), so this is a concrete mode carrier for the remaining parity.

The construction retains two important contacts. The inherited tensor pairing on antisymmetric states is twice the determinant pairing, and compression fails to preserve products by explicit mode returns through grades \(n+s,n-s\). A finite holomorphic circle witness yields a four-mode relation for the second characteristic coefficient, but with its clearing scalar squared. No parity theorem follows from these identities alone.

The unit entry was reread in full. The complete coevaluation and mode-transfer sources from [the holomorphic relation](holomorphic-trace-source.md) and [the discriminant trace](discriminant-trace.md) are retained. These are author derivations awaiting independent review; no new Tate or Wu construction is used here.

## Exterior lattice and its physical pairing

Work over the dyadic DVR \(R\) with fraction field \(K\), using the character-preserving arithmetic representative and the conformal integral seed. Put

\[
P=S_n,\qquad D=\operatorname{rank}_R P,\qquad
Q=\Lambda^2_RP,\qquad M=S_2.
\tag{1}
\]

The normalized original invariant form induces the determinant pairing

\[
B_\wedge(u\wedge v,\alpha\wedge\beta)
=B(u,\alpha)B(v,\beta)-B(u,\beta)B(v,\alpha).
\tag{2}
\]

Its literal dual is \(Q^\#=\Lambda^2(P^\#)\). For original dual bases \(e_i,e^i\), the canonical exterior coevaluation is

\[
c_\wedge=\sum_{i<j}(e_i\wedge e_j)\otimes(e^i\wedge e^j)
\in Q\otimes Q^\#.
\tag{3}
\]

This uses the original dual lattice, not a perfect replacement of \(P\). The distinction between a dual integral module and an integral vertex algebra is as in [McRae, arXiv:1401.2505v2, §6](https://arxiv.org/html/1401.2505v2#S6).

The canonical antisymmetric embedding is

\[
\iota_-:Q\longrightarrow P\otimes P,\qquad
u\wedge v\longmapsto u\otimes v-v\otimes u.
\tag{4}
\]

Over the torsion-free DVR it identifies \(Q\) with the kernel of \(1+\sigma\). The form inherited from the actual two-copy VOA obeys

\[
\boxed{
(B\otimes B)(\iota_-q,\iota_-\eta)=2B_\wedge(q,\eta).
}
\tag{5}
\]

Consequently the physical dual of \(\iota_-Q\) inside its generic antisymmetric space is

\[
(\iota_-Q)^{\#,\mathrm{phys}}
=\frac12\iota_-(Q^\#).
\tag{6}
\]

Thus the original anti-sector coevaluation uses \(\iota_-q_a\) and \(\frac12\iota_-q^a\). Using \(\iota_-q^a\) without this half gives twice the identity contraction. Equation (5) holds regardless of whether \(P\) is perfect. The literal exterior dual remains integral as a module dual; its conversion to the inherited tensor pairing has the displayed factor two.

## An actual mode with the second characteristic coefficient

Let \(a\in S\) be homogeneous of weight \(h\), and write

\[
U_s=a_{h-1-s}:S_r\longrightarrow S_{r+s}.
\tag{7}
\]

The invariant tensor state \(a\otimes a\in(S\otimes S)^\sigma\) has weight \(2h\). Its actual zero mode is

\[
\boxed{
o(a\otimes a)=\sum_{s\in\mathbb Z}U_s\otimes U_{-s}.
}
\tag{8}
\]

This follows directly from the tensor-product vertex operator \(Y(a\otimes a,z)=Y(a,z)\otimes Y(a,z)\). On \(P\otimes P\), only \(-n\le s\le n\) can contribute, because the two output grades are \(n+s,n-s\). The invariant state preserves the actual antisymmetric tensor sector.

Let \(E\) be the integral projection in total physical grade \(2n\) onto the equal-grade summand \(P\otimes P\). It commutes with the swap. Transport its antisymmetric restriction through (4), and define

\[
C_a=\iota_-^{-1}E\,o(a\otimes a)\,\iota_-
\in\operatorname{End}_R(Q).
\tag{9}
\]

Only \(s=0\) survives this compression. Therefore

\[
\boxed{
C_a=\Lambda^2(U_0),\qquad
\operatorname{Tr}_Q C_a=e_2(U_0),
}
\tag{10}
\]

where \(e_2(A)\) is the coefficient of \(t^2\) in \(\det(1+tA)\). Integrally,

\[
e_2(A)=\sum_{i<j}(A_{ii}A_{jj}-A_{ij}A_{ji}).
\tag{11}
\]

The formula \(((\operatorname{Tr}A)^2-\operatorname{Tr}(A^2))/2\) is a consequence over \(K\), not a definition requiring division in \(R\).

For the conformal vector, \(U_s=L_{-s}\), and

\[
\boxed{
C_\omega=n^2I_Q,\qquad
\operatorname{Tr}_Q C_\omega=n^2\binom D2.
}
\tag{12}
\]

When \(n\) is odd and \(D\) even, evenness of this actual mode trace is equivalent to \(4\mid D\). Equation (12) constructs the mode operation; its evenness is not proved here.

## The complete original trace source

Retain the full weight-two map

\[
\Phi(u,\alpha)=(-1)^n\sum_{j,k\ge0}(-1)^j
(L_1^{[k]}u)_{2n-j-k-3}L_1^{[j]}\alpha
\in M^\#,
\tag{13}
\]

with its actual characterization

\[
B(\Phi(u,\alpha),a)=B(\alpha,o(a)u)
\quad(a\in M).
\tag{14}
\]

All sums and divided Möbius terms are retained.

First, the linear exterior trace is obtained by the integral partial contraction

\[
\begin{aligned}
\mathcal C((u\wedge v)\otimes(\alpha\wedge\beta))
={}&B(\beta,v)\,u\otimes\alpha
-B(\alpha,v)\,u\otimes\beta\\
&+B(\alpha,u)\,v\otimes\beta
-B(\beta,u)\,v\otimes\alpha.
\end{aligned}
\tag{15}
\]

For \(A\in\operatorname{End}_R(P)\), the infinitesimal exterior action is
\(d\Lambda^2(A)(u\wedge v)=Au\wedge v+u\wedge Av\). Pairing (15) against \(A\) is precisely its trace on the corresponding rank-one exterior tensor. Hence \(\Phi\mathcal C\) is the complete trace-state map for this linear action. At the marked coevaluation,

\[
\mathcal C(c_\wedge)=(D-1)c_n,\qquad
\boxed{\Phi\mathcal C(c_\wedge)=(D-1)\tau_n.}
\tag{16}
\]

The linear action is itself an actual two-copy zero mode, that of \(a\otimes\mathbf1+\mathbf1\otimes a\). For \(a=\omega\) it has the physical energy \(2n\) on \(Q\), and its trace is \(2n\binom D2\). On the even-\(D\) branch, \(D-1\) is a dyadic unit, so the discriminant class in (16) has exactly the same annihilator as \(t_n=[\tau_n]\). Linear exterior trace does not remove the bounded class.

The quadratic operation is different. Let \(\odot\) denote the ordinary product in the symmetric square. There is an integral alternating-source map

\[
\begin{aligned}
\Psi_\wedge:Q\otimes Q^\#&\longrightarrow\operatorname{Sym}^2(M^\#),\\
(u\wedge v)\otimes(\alpha\wedge\beta)
&\longmapsto
\Phi(u,\alpha)\odot\Phi(v,\beta)
-\Phi(u,\beta)\odot\Phi(v,\alpha).
\end{aligned}
\tag{17}
\]

Commutativity of \(\odot\) makes the expression alternating in both input pairs. On \(Q\otimes\Lambda^2P\), it lands in \(\operatorname{Sym}^2(M)\). This is a tensor of actual complete trace states; no product of arbitrary dual-lattice states is asserted to lie in the VOA seed.

For \(a\in M\), let \(L_a(x)=B(x,a)\). The integral evaluation
\(L_a^{[2]}(x\odot y)=L_a(x)L_a(y)\) gives

\[
\boxed{
L_a^{[2]}\Psi_\wedge(c_\wedge)
=\sum_{i<j}\left(
B(e^i,o(a)e_i)B(e^j,o(a)e_j)
-B(e^j,o(a)e_i)B(e^i,o(a)e_j)
\right)
=e_2(o(a)|_P).
}
\tag{18}
\]

Thus (17) supplies the original coevaluation source for the actual mode compression (10), including its off-diagonal return term. For \(a,b\in M\), its polarized value is

\[
e_2(o(a+b))-e_2(o(a))-e_2(o(b))
=\operatorname{Tr}o(a)\operatorname{Tr}o(b)
-\operatorname{Tr}(o(a)o(b)).
\tag{19}
\]

This is an actual two-insertion trace, not a scalar substitution for the exterior rank.

## The antisymmetric current moment and its adjoint

There is also a genuinely alternating weight-one OPE map. Define

\[
\boxed{
\kappa_n(u\wedge v)=
(-1)^{n+1}\sum_{j,k\ge0}(-1)^j
(L_1^{[k]}u)_{2n-j-k-2}L_1^{[j]}v
\in S_1.
}
\tag{20}
\]

Its defining mode identity is

\[
B(\kappa_n(u\wedge v),x)=B(v,x_0u)
\qquad(x\in S_1).
\tag{21}
\]

For completeness, invariant adjunction applied to the summands in (20) produces, at divided \(L_1\)-order \(r\), the coefficient
\(\sum_{k=0}^r(-1)^k\binom rk\). All positive \(r\) cancel. Moving the remaining divided \(L_1\) off \(v\) leaves
\(\sum_j(-1)^jT^{[j]}u_jx\), with the weight-one mode indices understood; skew symmetry identifies it with \(-x_0u\), and the extra sign in (20) gives (21). Every intermediate state remains an actual mode product.

The invariant form gives \(L_1S_1=0\), and hence \(x_0^\dagger=-x_0\). Equation (21) is therefore alternating in \(u,v\). Its diagonal is zero already over the torsion-free seed, so (20) factors through \(\Lambda^2P\) without division by two.

Let \(\kappa_n^\dagger:S_{1,K}\to Q_K\) be the adjoint for \(B\) and \(B_\wedge\). For \(x\in S_1\), integrality of (20) implies only \(\kappa_n^\dagger x\in Q^\#\). The exact trace identity is

\[
\boxed{
\operatorname{Tr}_P(x_0y_0)
=-2B_\wedge(\kappa_n^\dagger x,\kappa_n^\dagger y).
}
\tag{22}
\]

It follows by expanding a skew-adjoint matrix in a \(B\)-dual basis: each unordered pair contributes twice to the trace, with a minus sign. The right side pairs two dual vectors, so the explicit factor two is not a proof that the trace lies in \(2R\). Nor is \(\kappa_n^\dagger\) known to land in \(Q\). If \(S_1=0\), the entire map (20) vanishes, so this current moment alone cannot supply a universal exterior-parity argument.

## Compression retains actual energy-return contacts

Although (9) is integral, the middle block is not a module for the full invariant VOA by compression alone. Write \(V_s=b_{\operatorname{wt}b-1-s}\) for another homogeneous state \(b\). The exact defect is

\[
\begin{aligned}
&E\,o(a\otimes a)o(b\otimes b)\,E-C_aC_b\\
&\hspace{1cm}=
\left.
\sum_{s\ne0}
U_{-s}V_s\otimes U_sV_{-s}
\right|_{\text{antisymmetric middle block}}.
\end{aligned}
\tag{23}
\]

Here the notation on the left transports the middle block through \(\iota_-\). The sum on the right is invariant under simultaneous exchange of the factors and \(s\leftrightarrow-s\), so its indicated restriction is defined. Its intermediate physical grades are \(n+s,n-s\), and each sum is finite.

Equation (23) is the actual mode form of
\(E T_a(1-E)T_bE\). These returns must be retained when using a mode relation or a holomorphic module argument on the parity-carrying compression. Commutator versions contain the difference of (23) with \(a,b\) reversed. A statement that the compressed zero modes satisfy every original VOA relation would require these contacts to vanish, which has not been established.

## A finite holomorphic relation for the second coefficient

Use the literal holomorphic witness, with its clearing scalar unchanged,

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad0\ne\alpha\in R.
\tag{24}
\]

Its complete mode identity on \(P\) is

\[
\alpha nI_P
=\sum_{i,s\ge1}s
\left(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s}\right).
\tag{25}
\]

The sum is finite and uses intermediate grades \(n-s\), \(1\le s\le n\). Enumerate its signed summands as
\(\lambda_\ell A_\ell B_\ell\), where
\(A_\ell:P_{r_\ell}\to P\),
\(B_\ell:P\to P_{r_\ell}\),
\(r_\ell=n-s_\ell\), and \(\lambda_\ell=\pm s_\ell\).

Keep all summand labels, even when their grades coincide, and set

\[
W=\bigoplus_\ell P_{r_\ell},\qquad
U|_{P_{r_\ell}}=\lambda_\ell A_\ell,\qquad
V=(B_\ell)_\ell,\qquad
K=VU.
\tag{26}
\]

These are integral maps on the original finite state lattices. They satisfy

\[
UV=\alpha nI_P,\qquad
K_{\ell k}=\lambda_kB_\ell A_k,\qquad
K^2=\alpha nK.
\tag{27}
\]

A block \(K_{\ell k}\) has actual mode degree \(r_\ell-r_k=s_k-s_\ell\). Thus \(K\) is a labeled sum of physical mode transfers; it is not being declared a single degree-zero VOA mode on \(W\). Closed traces keep the degrees and multiplicity labels.

Integral Cauchy–Binet, or the equality
\(\det(1+tUV)=\det(1+tVU)\), now gives

\[
\boxed{
e_2(K)=\alpha^2n^2\binom D2.
}
\tag{28}
\]

This has a complete lower-grade expression. Put
\(Y_\ell=B_\ell A_\ell\in\operatorname{End}_R(P_{r_\ell})\). Then

\[
\begin{aligned}
e_2(K)={}&
\sum_\ell\lambda_\ell^2e_2(Y_\ell)\\
&+\sum_{\ell<k}\lambda_\ell\lambda_k
\left(
\operatorname{Tr}(Y_\ell)\operatorname{Tr}(Y_k)
-\operatorname{Tr}_{P_{r_\ell}}
(B_\ell A_kB_kA_\ell)
\right).
\end{aligned}
\tag{29}
\]

The last term is a four-mode return through the two labeled lower grades. Formula (29) follows from polarization (19), rectangular cyclic trace, and \(e_2(A_\ell B_\ell)=e_2(B_\ell A_\ell)\). Every trace can be written with the canonical original lower-grade coevaluation. The crossed product is part of the source and cannot be dropped.

Thus holomorphicity supplies a finite actual four-mode relation for the parity carrier, beyond the identity giving its rank. The obstruction is still visible: if \(\alpha\) is a nonunit, (28) does not allow cancellation of \(\alpha^2\) modulo two. If \(\alpha\in2R\), its left marked factor vanishes modulo two for every value of \(\binom D2\). The existing examples of unbounded conformal Zhu torsion preclude a universal unit-clearing premise. Over a ramified DVR, a nonunit \(\alpha\) may retain part of the modulus, but cancellation is still not valid.

The formulas make no assertion that a trace-commutator relation alone makes \(e_2\) even. Its polarization contains the genuine trace of a product in (19), and the corresponding actual four-mode return remains in (29).

## The remaining mode condition

The mode compression (9), complete quadratic source (17), current moment (20), and holomorphic return identity (28) are available on the original integral lattices. They do not prove
\[
\operatorname{Tr}_{\Lambda^2P}C_\omega\in2R.
\]
On the residual odd-\(n\), even-\(D\) branch that assertion is exactly the desired final divisibility.

A successful holomorphic argument here must control the parity of the complete two-insertion exterior observation, or remove the squared clearing scalar in (28) through an actual source relation retaining the four-mode contacts. Linear exterior trace only gives the odd multiple \((D-1)t_n\). The physical anti-sector pairing retains the factor two in (5), and the compressed action retains the returns in (23). Naming an exterior rank, changing its physical dual normalization, or treating the middle compression as an ordinary holomorphic module would omit one of these concrete conditions.
