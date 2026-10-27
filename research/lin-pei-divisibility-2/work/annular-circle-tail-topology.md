# Annular topology of the literal circle tail

Author derivation, batch 45. The [entry](../ENTRY.md) and current next step were read in full. The actual [Wightman completion](annular-wightman-trace.md) and [translation contraction](annular-translation-sewing.md) are accepted inputs. The question here is the infinite second endpoint in the [complete transfer state](charged-complete-transfer-state.md#literal-circle-split-and-the-second-endpoint).

The divided descendants of any fixed positive grade form a complemented Schwartz sequence space in the actual Wightman completion. This gives an exact convergence criterion for a fixed translation source. The literal integral vacuum-circle approximants supplied by the [algebraic boundary calculation](circle-completion-return-boundary.md) are unbounded in this topology, although they converge by weights. A continuous operator-valued row agrees with the original charged-bottom zero-mode return on this fixed source and detects its retained finite endpoint.

The same conclusion applies directly to the bare second coefficient extraction. Annular damping gives convergence but changes the original circle return, already for the first vacuum circle. No global continuity theorem for the bottom zero-mode map, and no assertion that the constructed row annihilates every circle from unrelated labels, is used.

## Actual translation carrier

Let \(U\) be the actual neutral vertex algebra, with its physical conformal grading and its original invariant bilinear form \(B\), normalized by \(B(\mathbf1,\mathbf1)=1\). Work in its complex Wightman completion \(E\). Write

\[
H=L_0,\qquad D=L_{-1},\qquad
P_r:E\longrightarrow U_r
\]

for the actual energy operator, translation operator and continuous energy projector. The integer \(d>0\) below is a physical state weight in \(U\); it is not the dimension of a selected space or a seed weight before the permutation coordinate change.

Set \(P=U_d\), and define

\[
I_j=D^{[j]}|_P,\qquad
T_j=P_dL_1^{[j]}P_{d+j},\qquad
K_j=T_jI_j
\quad(j\ge0).
\tag{1}
\]

Here \(D^{[j]}=D^j/j!\), and similarly for \(L_1^{[j]}\). The accepted translation calculation gives

\[
T_jI_l=\delta_{jl}K_j,\qquad
B(I_ju,x)=B(u,T_jx).
\tag{2}
\]

The second equality uses the original bilinear pairing and the actual adjoint relation between \(D^{[j]}\) and \(L_1^{[j]}\).

For clarity, the generic Möbius decomposition is

\[
U_d=\bigoplus_{\alpha=0}^{d-1}
D^\alpha Q_{d-\alpha},
\qquad Q_h=\ker L_1|_{U_h}.
\tag{3}
\]

On the \(\alpha\)-th summand,

\[
K_j=b_{\alpha,j}I,\qquad
b_{\alpha,j}
=\binom{j+\alpha}{\alpha}
\binom{j+2d-\alpha-1}{2d-\alpha-1}.
\tag{4}
\]

Every displayed integer is nonzero. The fixed spectral projectors obtained from \(K_1=L_1D|_P\) consequently give

\[
K_j^{-1}=\sum_{\alpha=0}^{d-1}b_{\alpha,j}^{-1}E_\alpha.
\tag{5}
\]

A zero summand in (3) contributes a zero projector. Each \(b_{\alpha,j}\) is a polynomial in \(j\) of degree \(2d-1\) with positive leading coefficient. In any fixed finite-dimensional norm,

\[
\|K_j^{-1}\|\le C(1+j)^{-(2d-1)}.
\tag{6}
\]

Only a polynomial bound would be needed below. No integral perfect-pairing or Hermitian positivity premise enters (1)–(6).

## Split Schwartz source

Let \(s(P)\) be the space of rapidly decreasing \(P\)-valued sequences, with seminorms

\[
q_N((x_j))=\sup_{j\ge0}(1+j)^N\|x_j\|,
\qquad N\ge0.
\tag{7}
\]

**Proposition.** The maps

\[
\boxed{
\begin{aligned}
\iota:s(P)&\longrightarrow E,
&\iota((x_j))&=\sum_{j\ge0}I_jx_j,\\
\beta:E&\longrightarrow s(P),
&\beta_j(x)&=K_j^{-1}T_jx
\end{aligned}}
\tag{8}
\]

are continuous and satisfy \(\beta\iota=1\). Thus \(\iota(s(P))\) is a closed complemented subspace of \(E\), with precisely the Schwartz topology.

**Proof.** Choose a basis \(u_1,\ldots,u_r\) of \(P\). Every \(I_ju_i=(u_i)_{-j-1}\mathbf1\) is a Fourier coefficient of the fixed actual one-field word \(Q_{u_i}\), of physical weight \(d+j\). Continuity of these finitely many word maps gives, for each continuous seminorm \(p\) on \(E\),

\[
p(I_jx_j)\le C_p(1+j)^{M_p}\|x_j\|.
\tag{9}
\]

Hence the series defining \(\iota\) converges in the complete space \(E\), and its \(p\)-seminorm is bounded by a constant times \(q_{M_p+2}\).

For the coefficient map, retain the original Gram matrix

\[
G=(B(u_i,u_k))_{i,k},
\qquad
r_j(x)=(B(I_ju_i,x))_i.
\]

Equation (2) gives the coordinate formula

\[
\beta_j(x)=K_j^{-1}G^{-1}r_j(x).
\tag{10}
\]

Joint continuity of \(B\) supplies continuous seminorms \(p,q\) with \(|B(v,x)|\le p(v)q(x)\). Apply (9) to this \(p\). Since \(H\) is a continuous actual mode, every \(H^k\) is continuous. Invariance and the physical weight \(d+j\) give

\[
\begin{aligned}
|B(I_ju_i,x)|
&=(d+j)^{-k}|B(I_ju_i,H^kx)|\\
&\le C(1+j)^{M-k}q(H^kx).
\end{aligned}
\tag{11}
\]

The finite matrix \(G^{-1}\), together with (6), therefore yields a constant \(C'\), independent of \(j\), such that

\[
\|\beta_j(x)\|
\le C'(1+j)^{M-k}q(H^kx).
\tag{12}
\]

For each \(N\), choose \(k\ge M+N\). This bounds \(q_N(\beta x)\) by one continuous seminorm of \(x\), proving continuity into \(s(P)\).

Finally, grading and (2) give \(\beta_j(I_lx_l)=\delta_{jl}x_l\). Continuity extends this identity to the convergent series in (8). The operator \(\iota\beta\) is consequently a continuous projection. \(\square\)

The inverses in (10) construct a complex analytic detector. They do not replace the original integral state labels or insert a new dual tensor into the circle source.

An immediate exact criterion is

\[
\boxed{
\sum_{j\ge0}D^{[j]}x_j
\text{ converges by its partial sums in }E
\quad\Longleftrightarrow\quad
(x_j)\in s(P).
}
\tag{13}
\]

For necessity, every partial sum lies in the closed range of \(\iota\); apply its continuous inverse \(\beta\) to a hypothetical limit. Sufficiency is (8). This is a source-specific statement, not a description of every series in \(E\).

## Same-label circle boundary

Fix \(0\ne a\in U_d\), and write \(a_j=D^{[j]}a\). Retain the literal pair of field labels \((a,\mathbf1)\). Its full circles are

\[
C_q(a,\mathbf1)
=\operatorname{Res}_w
\frac{(1+w)^d}{w^{q+2}}Y(a,w)\mathbf1,
\qquad q\ge0.
\tag{14}
\]

For \(q=j+d-1\), the creation identity gives

\[
C_{j+d-1}(a,\mathbf1)
=\sum_{l=0}^d\binom dl a_{j+l}.
\tag{15}
\]

Set

\[
b_j=\binom{d+j-1}{j},\qquad
S_N=\sum_{j=0}^N(-1)^j b_jC_{j+d-1}(a,\mathbf1).
\tag{16}
\]

The [finite algebraic boundary](circle-completion-return-boundary.md) is

\[
\boxed{
S_N=a+(-1)^N\sum_{r=1}^d q_{N,r}a_{N+r},
\qquad
q_{N,r}
=\binom{N+d}{N+r}\binom{N+r-1}{N}.
}
\tag{17}
\]

Equivalently, multiply the truncated series \(\sum_{j=0}^N(-1)^jb_jt^j\) by \((1+t)^d\). In particular,

\[
q_{N,d}=b_N,\qquad
\beta_{N+d}(S_N-a)=(-1)^Nb_Na.
\tag{18}
\]

Thus \(S_N\to a\) in the product by physical weights, but

\[
q_k(\beta(S_N-a))
\ge (1+N+d)^k b_N\|a\|
\longrightarrow\infty
\qquad(k\ge1).
\tag{19}
\]

The literal approximants are therefore unbounded in the actual Wightman topology. In particular, they do not converge there.

This is a fixed-conductor statement. If a nonzero scalar \(\lambda\) makes the original label \(\lambda a\) integral, all divided descendants, circles and coefficients in (14)–(17) remain integral after that same multiplication. The circles still use the single pair \((\lambda a,\mathbf1)\). No conductor depending on \(N\) has been introduced. Multiplication by the fixed nonzero scalar \(\lambda\) does not change the divergence in (19).

## Continuous fixed-source return

Let \(W\) be an original finite-dimensional lowest space of an ordinary \(U\)-module, including the specified charged deck bottom when it is used. Put

\[
f=o_W|_{U_d}:P\longrightarrow\operatorname{End}(W).
\]

The derivative identity gives the exact bottom return

\[
o_W(D^{[j]}a)=(-1)^jb_j\,o_W(a).
\tag{20}
\]

Define a continuous operator-valued row on \(E\) by

\[
\boxed{
\Lambda_{W,d}(x)
=\sum_{j\ge0}(-1)^jb_j\,f(\beta_jx).
}
\tag{21}
\]

The sum converges absolutely because \(\beta x\) is rapidly decreasing and \(b_j\) has degree \(d-1\). Its norm is bounded by a constant times \(q_{d+1}(\beta x)\). Consequently (21) is continuous and agrees with the original bottom zero-mode map on every finite state in the fixed translation carrier \(\sum_jD^{[j]}U_d\).

For the same pair \((a,\mathbf1)\), it kills every full circle (14). Indeed, their returned coefficients are the positive-degree coefficients of

\[
(1+t)^d\sum_{j\ge0}(-1)^jb_jt^j=1.
\tag{22}
\]

In particular,

\[
\Lambda_{W,d}(S_N)=0,\qquad
\Lambda_{W,d}(a)=o_W(a),\qquad
\Lambda_{W,d}(S_N-a)=-o_W(a)
\tag{23}
\]

for every finite \(N\). The endpoint in (17) retains this exact value; increasing its physical weight does not make its original return small.

For \(a=\omega_U\), use \(d=2\). On a charged bottom of nonzero physical conformal weight \(h_W\),

\[
o_W(\omega_U)=h_WI_W\ne0.
\tag{24}
\]

This gives an explicit continuous detector of the proposed circle limit without proving continuity of the global state-to-bottom map on all of \(E\). The construction does not assert that \(\Lambda_{W,d}\) annihilates circles from arbitrary other field labels.

## Bare second endpoint

The same source gives a direct model of the second coefficient extraction in the complete transfer. Its literal series is

\[
\xi\mathcal C_0(a,\mathbf1;\xi)
=(1+\xi)^d\sum_{j\ge0}\xi^ja_j-a.
\tag{25}
\]

Under \(\xi=(1-y)/y\), each separate circle term has

\[
[y^0]\xi^{q+1}=(-1)^{q+1}.
\]

The finite extracted sum is therefore

\[
R_N=\sum_{q=0}^N(-1)^{q+1}C_q(a,\mathbf1).
\]

For \(N\ge d-1\), the finite binomial identity
\(\sum_{l=0}^k(-1)^l\binom dl=(-1)^k\binom{d-1}{k}\) gives

\[
\boxed{
R_N=-a+(-1)^{N+1}
\sum_{k=0}^{d-1}\binom{d-1}{k}a_{N+1-k}.
}
\tag{26}
\]

Hence \(R_N\to-a\) by weights, but its highest coefficient is

\[
\beta_{N+1}(R_N+a)=(-1)^{N+1}a.
\tag{27}
\]

Again the sequence is unbounded in \(E\). Its retained finite endpoint has return \(+o_W(a)\), canceling the return \(-o_W(a)\) of its apparent weightwise limit. Every finite \(R_N\) has zero original bottom return.

For this fixed source, the displayed series (25) converges in \(E\) for \(|\xi|<1\). It does not converge by its circle partial sums for \(|\xi|\ge1\): their highest descendant coefficient has magnitude \(|\xi|^{N+1}\|a\|\), contradicting (13).

There is also no continuous \(E\)-valued radial boundary at \(\xi=-1\). For \(0<r<1\), (25) becomes

\[
(1-r)^d\sum_{j\ge0}(-r)^ja_j-a.
\tag{28}
\]

After adding back the fixed state \(a\), its source coefficient seminorm of order \(k\) is

\[
(1-r)^d\sup_{j\ge0}(1+j)^kr^j\|a\|,
\]

which is unbounded as \(r\uparrow1\) for \(k>d\). Every expression (28) has return zero under (21), whereas its weightwise boundary is \(-a\). A finite scalar zero of order \(d\) at the endpoint does not control all Schwartz seminorms.

## Annular damping changes the return

Let \(A_\rho=\rho^H\), with \(0<|\rho|<1\), be the actual continuous annulus. On the source (8),

\[
\beta_j(A_\rho x)=\rho^{d+j}\beta_j(x).
\tag{29}
\]

For each fixed \(\rho\), the finite boundary in (17) therefore tends to zero in \(E\), and

\[
A_\rho S_N\longrightarrow\rho^da.
\tag{30}
\]

This is a genuine convergent annular regularization. It does not preserve the original circle return. Already

\[
C_0(a,\mathbf1)=Da+da
\]

has

\[
\boxed{
o_W(A_\rho C_0(a,\mathbf1))
=d\,\rho^d(1-\rho)o_W(a).
}
\tag{31}
\]

Thus a nonzero-width annulus need not carry even this first original vacuum circle to a bottom-annihilating state.

More generally, the exact returned generating function is

\[
\boxed{
\Lambda_{W,d}\!\left(
A_\rho\bigl[\xi\mathcal C_0(a,\mathbf1;\xi)\bigr]
\right)
=\rho^d
\left[
\left(\frac{1+\xi}{1+\rho\xi}\right)^d-1
\right]o_W(a).
}
\tag{32}
\]

It follows either from (20) and (25), or by summing the polynomially bounded source coefficients. The damped source series converges for \(|\rho\xi|<1\). At \(\xi=-1\), (32) equals \(-\rho^do_W(a)\); damping has made this substitution available by changing the original return.

If \(\rho\in R\), damping also preserves integrality of these finite state coefficients after the original fixed conductor. Thus the failure in (31) is not repaired by coefficient integrality. It is a failure to preserve the original labelled circle relation and its return.

The order of the limits makes the loss explicit when \(o_W(a)\ne0\):

\[
\lim_{\rho\uparrow1}\lim_{N\to\infty}
\Lambda_{W,d}(A_\rho S_N)=o_W(a),
\qquad
\lim_{N\to\infty}\lim_{\rho\uparrow1}
\Lambda_{W,d}(A_\rho S_N)=0.
\tag{33}
\]

The inner limit on the right concerns a fixed finite state; it is ordinary continuity of the annulus. The inner limit on the left is (30).

## Remaining finite comparison

The product-by-weight completion cannot by itself justify the second endpoint while retaining the original bottom return: it identifies the displayed circles with a finite state having a different return. The actual Wightman completion avoids that identification; the fixed-source approximants are unbounded there. Annular damping gives an actual analytic sum but contributes the explicit return correction (31)–(32).

These statements do not exclude a finite cancellation in the complete paired source. In particular, the exterior OPE tail and the circle tail may cancel before their separate substitutions, and different original labels can have a cancelling total returned endpoint. The result requires those cancellations to be retained and proved. It supplies neither a global annihilator of every circle in \(E\) nor a finite algebraic descent theorem for an arbitrary convergent sum.

For a proposed comparison lying in the fixed translation carrier, (13) is an exact analytic test on its combined coefficients. The original finite endpoint and conductor must still be retained when passing back to the algebraic circle module. No new divisibility conclusion is asserted.

The author check consists of the displayed split-source estimates, the actual Gram and adjoint orientation, the two finite binomial boundary identities, and the original zero-mode derivative return. In addition, 584 exact checks covered the two boundary formulas and their returns for weights one through eight, truncations through fifteen, and the damped return at \(\rho=2/5\). No independent review is claimed.
