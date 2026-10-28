# Divided Möbius stability from quasiprimary generation

Let \(V\) be a VOA of CFT type over a characteristic-zero field \(K\), with a nondegenerate normalized invariant bilinear form \(B\). Assume \(V\) is strongly finitely generated. These conditions hold for every number-field VOA obtained by [arithmetic specialization](arithmetic-finite-presentation.md), and the argument also applies over any characteristic-zero field of definition of an original target VOA. No unitarity is used.

This note proves two inputs for the [conformal DVR seed construction](conformal-dvr-seed.md): one can choose finitely many homogeneous quasiprimary strong generators containing \(\omega\), and the mode-closed span of their negative-mode words is automatically stable under both divided Möbius operators. The argument is an author derivation awaiting independent review.

## Quasiprimary strong generating set

Write \(T=L_{-1}\), and define

\[
P_h=\ker L_1\cap V_h.
\]

The invariant form gives \(L_1V_1=0\). Indeed, for \(v\in V_1\),

\[
B(L_1v,\mathbf1)=B(v,T\mathbf1)=0,
\]

and \(L_1v\in K\mathbf1\), with \(B(\mathbf1,\mathbf1)=1\). Thus \(V_1=P_1\).

The Möbius relations imply that, for \(p\in P_h\), \(h\ge1\), and \(a\ge1\),

\[
L_1T^ap=a(2h+a-1)T^{a-1}p.
\tag{1}
\]

Consequently

\[
V_m=\bigoplus_{h=1}^{m}T^{m-h}P_h
\qquad(m\ge1).
\tag{2}
\]

For the induction proving (2), suppose it holds in degree \(m-1\). On the summand \(T^{m-1-h}P_h\), the endomorphism \(L_1T\) is the nonzero scalar

\[
(m-h)(m+h-1).
\]

Hence \(L_1T:V_{m-1}\to V_{m-1}\) is an isomorphism. Every \(v\in V_m\) has a unique decomposition \(v=p+Tu\), with \(p\in P_m\) and \(u\in V_{m-1}\). This also proves injectivity of \(T\) in positive degree.

An explicit projector, useful for defining the generators over \(K\), is

\[
\operatorname{qp}_m
=\sum_{j=0}^{m-1}
\frac{(-1)^j}{j!\,(2m-2)(2m-3)\cdots(2m-j-1)}
T^jL_1^j
\quad(m\ge2),
\tag{3}
\]

where the denominator product is \(1\) for \(j=0\), and \(\operatorname{qp}_1=I\). To check (3), the coefficient of \(T^jL_1^{j+1}\) in \(L_1\operatorname{qp}_m\) cancels because successive coefficients \(b_j\) satisfy

\[
b_j+(j+1)(2m-j-2)b_{j+1}=0.
\]

The last term vanishes since \(L_1^mV_m=0\). Thus \(\operatorname{qp}_mv\in P_m\), while \(v-\operatorname{qp}_mv\in TV_{m-1}\).

Take any finite homogeneous strong generating set \(S\), enlarged to contain \(\omega\). Replacing every \(s\in S\cap V_h\) by \(\operatorname{qp}_hs\) preserves its class modulo \(C_1(V)\), because \(TV\subset C_1(V)\). The replacement therefore still strongly generates: this is exactly the strong-generator criterion \(V_+=\operatorname{span}(S)+C_1(V)\) in Li’s [*Vertex algebras and vertex Poisson algebras*, arXiv:math/0209310v2, Theorem 4.10](https://arxiv.org/html/math/0209310v2). Remove zero or repeated vectors. Since \(L_1\omega=0\), the conformal vector is unchanged.

All operations in (3) are over \(K\). If \(K\) is a number field, the resulting finite quasiprimary set is defined over that same number field. The rational coefficients in the projector may have nontrivial valuations; they are part of the initial finite change of generators and do not enter the integral divided-operator formulas below.

## Divided positive operator

Let \(u\) be quasiprimary of weight \(h\). The Virasoro commutator gives

\[
[L_1,u_r]=(2h-r-2)u_{r+1}.
\tag{4}
\]

Iteration yields

\[
\frac{(\operatorname{ad}L_1)^j}{j!}u_r
=\binom{2h-r-2}{j}u_{r+j}.
\tag{5}
\]

Therefore, writing \(L_1^{[a]}=L_1^a/a!\),

\[
\boxed{
L_1^{[a]}u_{-m}
=\sum_{j=0}^{a}
\binom{2h+m-2}{j}
u_{-m+j}L_1^{[a-j]},
\qquad m\ge1.
}
\tag{6}
\]

Every displayed coefficient is an integer. In particular, there is no division by \(a!\) left in the right side of (6).

Let \(R\subset K\) be any subring, and let \(M\) be the \(R\)-span of the negative-mode words in finitely many positive-weight quasiprimary generators \(u_i\), including \(\omega\). Suppose \(M\) is closed under all modes. For a word

\[
w=u_{i_1,-m_1}\cdots u_{i_r,-m_r}\mathbf1,
\qquad m_\ell\ge1,
\]

formula (6) gives the exact expansion

\[
\boxed{
L_1^{[a]}w
=
\sum_{\substack{a_1+\cdots+a_r=a\\a_\ell\ge0}}
\left(\prod_{\ell=1}^{r}
\binom{2h_{i_\ell}+m_\ell-2}{a_\ell}\right)
u_{i_1,-m_1+a_1}\cdots
u_{i_r,-m_r+a_r}\mathbf1.
}
\tag{7}
\]

Some mode indices on the right can be nonnegative; this is why mode closure is a premise. Once it holds, every term belongs to \(M\), and hence

\[
L_1^{[a]}M\subset M
\qquad(a\ge0).
\tag{8}
\]

This argument permits any rescaling of the quasiprimary generators by scalars in \(K\): quasiprimary status and the integer coefficients in (6) are unchanged.

## Divided translation

The translation relation, without any quasiprimary assumption, is

\[
[T,u_r]=-r\,u_{r-1}.
\]

It gives

\[
\frac{(\operatorname{ad}T)^j}{j!}u_{-m}
=\binom{m+j-1}{j}u_{-m-j}.
\]

Consequently

\[
\boxed{
T^{[a]}u_{-m}
=\sum_{j=0}^{a}
\binom{m+j-1}{j}u_{-m-j}T^{[a-j]}.
}
\tag{9}
\]

Since \(T\mathbf1=0\), the complete word expansion is

\[
\boxed{
T^{[a]}w
=
\sum_{\substack{a_1+\cdots+a_r=a\\a_\ell\ge0}}
\left(\prod_{\ell=1}^{r}
\binom{m_\ell+a_\ell-1}{a_\ell}\right)
u_{i_1,-m_1-a_1}\cdots
u_{i_r,-m_r-a_r}\mathbf1.
}
\tag{10}
\]

Here every output mode is still negative. Thus the negative-word span is stable under every \(T^{[a]}\) before any mode-closure theorem is applied. In particular, \(T^{[a]}u=u_{-a-1}\mathbf1\) introduces no additional generator or scalar denominator.

## Normalized form

For a quasiprimary generator \(u\) of weight \(h\), invariant-form adjunction simplifies to

\[
(u_r)^\dagger=(-1)^h u_{2h-r-2}.
\tag{11}
\]

Assume again that the negative-word span \(M\) is mode-closed. Moving its leftmost generator mode across \(B\) by (11), and inducting on word length, reduces \(B(w,v)\) to a vacuum coefficient of an element of \(M\). Because all generators have positive weight,

\[
M_0=R\mathbf1,
\qquad
B(M,M)\subset R.
\tag{12}
\]

Thus integral normalized pairings and divided-Möbius stability follow from mode closure of this particular quasiprimary word span. Neither conclusion asserts that the pairing is perfect.

## Mixed conformal product

The finite valuation argument in the parent construction rescales nonconformal quasiprimary generators \(s_i\) of weight \(h_i\) to \(u_i=\pi^{Nh_i}s_i\), while retaining \(\omega\). Descendants do not cause an additional loss: the scaling exponent of a word is the sum of the weights of its nonconformal generator occurrences, which is at most its conformal weight. Divided translations preserve that word span by (10), with the original scaling.

The three low forward products are exact:

\[
\omega_0u_i=Tu_i,\qquad
\omega_1u_i=h_i u_i,\qquad
\omega_2u_i=0.
\tag{13}
\]

For \(r\ge3\), the state \(\omega_r s_i=L_{r-1}s_i\) has weight \(h_i-r+1\). Every word in a chosen expansion has nonconformal generator cost at most \(h_i-r+1\). After rescaling, the coefficient gains valuation at least \(N(r-1)\), so its finitely many original denominators can be cleared by increasing \(N\). The first product in (13) is already the negative word \(u_{i,-2}\mathbf1\), so it does not require the incorrect assignment of an extra scaling factor to the derivative.

Reverse products require no new denominator estimate. Skew symmetry gives

\[
\boxed{
(u_i)_r\omega
=\sum_{j\ge0}
(-1)^{r+j+1}T^{[j]}
\bigl(\omega_{r+j}u_i\bigr),
\qquad r\ge0.
}
\tag{14}
\]

The sum is finite by the grading. Once all forward products on its right belong to the word span, (10) makes every term integral. In particular, the exponential in skew symmetry is used in divided-translation form, not as a new factorial denominator.

Finally, the conformal self-products are

\[
\omega_0\omega=T\omega,\quad
\omega_1\omega=2\omega,\quad
\omega_2\omega=0,\quad
\omega_3\omega=(c/2)\mathbf1,\quad
\omega_r\omega=0\ (r\ge4).
\tag{15}
\]

Thus \(c/2\in R\) is the only scalar condition appearing in these conformal self-products. For the target \(c=24n\), it is automatic at every prime. Equations (6), (10), and (14) show that neither descendants, reverse mixed products, nor divided Möbius stability obstruct the parent’s finite rescaling construction.
