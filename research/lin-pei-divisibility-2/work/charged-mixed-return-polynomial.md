# Charged mixed return polynomial

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were reread. The whole same-charge inserted family has an exact interpretation as a difference of two actual returns at complementary neutral and charge-two grades. Its charged gap makes the complete neutral convolution eventually polynomial, and gives an integer interpolation formula for the entire Ward endpoint using only complete neutral returns.

The highest finite difference is the actual lowest same-charge component from [four-top crossing](charged-four-top-crossing.md). It has a local one-dual scalar bound and vanishes for odd charged top weight. The other coefficients and the complete endpoint retain their two-dual conductor. This is a full return identity, not a new parity conclusion, an integral circle witness, or permission to move an intermediate rank mark through a field.

## Whole top and actual return

Retain

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad
P^0=U,\qquad
\sigma P^c=P^{-c},\qquad
h=nm,\qquad N=2h.
\tag{1}
\]

The odd prime \(m>3\) makes \(P^2\) nonzero charge, with lowest weight \(h\). On \(\mathcal T=A\otimes A\), use

\[
B=U\otimes U,\qquad
\mathcal M_N=P^+_h\otimes P^-_h,\qquad
\mathcal D=P^2\otimes U,\qquad
r=1\otimes\sigma,\qquad Q=rJ.
\tag{2}
\]

Choose the unchanged original invariant-form dual top bases \(x_I,y^I\), and put

\[
z_I=Jx_I,\qquad a_I=Qx_I=rz_I.
\tag{3}
\]

Their weights are \(N\), which is even. Their charges are
\((1,-1),(-1,1),(1,-1),(1,1)\), respectively for
\(x_I,y^I,z_I,a_I\).

For every integer \(k\), define the literal finite-grade returns

\[
\begin{aligned}
\mathfrak F_k
&=\sum_I\operatorname{Tr}_{B_k}
\left(r\,(y^I)_{2N-k-1}(z_I)_{k-1}\right),\\
\mathfrak G_k
&=\sum_I\operatorname{Tr}_{\mathcal D_k}
\left(r\,(z_I)_{2N-k-1}(y^I)_{k-1}\right).
\end{aligned}
\tag{4}
\]

A trace on a nonexistent grade is zero. In particular,

\[
\mathfrak F_k=0\quad(k<0),\qquad
\mathfrak G_k=0\quad(k<h),\qquad
\mathfrak F_0=D,\qquad D=\dim P^+_h.
\tag{5}
\]

Each return passes through the same full tensor top:

\[
B_k\longrightarrow\mathcal M_N\longrightarrow B_k,
\qquad
\mathcal D_k\longrightarrow(P^+_h\otimes P^+_h)
\longrightarrow\mathcal D_k,
\tag{6}
\]

up to the displayed final reflection. Neither top coevaluation is replaced by a new inverse Gram matrix.

In terms of the original one-factor matrices, the first return is

\[
\boxed{
\mathfrak F_k
=\sum_{a+b=k}\operatorname{Tr}_H
(\mathcal C_{a,0}\mathcal R_{b,0}),
\qquad H=P^+_h.}
\tag{7}
\]

The charge-two return has the equally exact formula

\[
\boxed{
\mathfrak G_k
=\sum_{b=0}^{k-h}
\operatorname{Tr}_H
(\mathcal T_{N-k+b,0}\mathcal R_{b,0})
\quad(k\geq h).}
\tag{8}
\]

Here the charge-two matrix from [cross-grade singular return](charged-cross-grade-singular-return.md) is used at every integer index:

\[
(\mathcal T_{a,0})_{ij}
=(-1)^h
\operatorname{Tr}_{P^2_{N-a}}
\left((u_j)_{a-1}(v^i)_{N-a-1}\right).
\tag{9}
\]

Negative \(a\) are actual regular creation paths and have not been discarded. For example, a tensor input of first weight \(k-b\) in (4) gives \(a=N-k+b\) in (9). The second factor gives \(\mathcal R_{b,0}\) by the same reflection and bilinear-adjoint calculation as in the Ward endpoint. The two primary signs cancel. At \(k=N\), (7)–(8) are exactly \(S_0,S_2\).

## Complete inserted family

Define the actual finite state polynomial

\[
\begin{aligned}
C_Q(t)
&=\sum_{I,\ell=0}^{3h-1}
\binom{N+t-1}{\ell}(a_I)_\ell y^I,\\
\mathfrak P(t)
&=\operatorname{Tr}_{\mathcal M_N}
\left(r\,o(C_Q(t))\right).
\end{aligned}
\tag{10}
\]

The bound \(3h-1\) is the charged gap: a summand has weight \(2N-\ell-1\geq h\). Thus \(\mathfrak P(t)\) is a characteristic-zero polynomial of degree at most

\[
L=3h-1.
\tag{11}
\]

Its natural coordinates are the integer binomial polynomials in (10), not monomials with discarded factorial denominators.

**Whole mixed-family identity.** For every integer \(t\),

\[
\boxed{
\mathfrak P(t)
=\mathfrak F_{N+t}-\mathfrak G_{N-t}.}
\tag{12}
\]

**Proof.** Put
\(p=N+t-1\) and \(q=N-t-1\).
The actual mode commutator gives

\[
[ (a_I)_p,(y^I)_q]
=\sum_{\ell\geq0}\binom p\ell
o((a_I)_\ell y^I),
\tag{13}
\]

since \(p+q=2N-2\). This formula remains valid for negative integer \(p\); the charge gap makes its state sum finite.

In the first ordering, \((y^I)_q\) maps \(\mathcal M_N\) to \(B_{N+t}\). Cycle that map through the finite trace and use \(ra_I=z_I\):

\[
\begin{aligned}
\operatorname{Tr}_{\mathcal M_N}
r(a_I)_p(y^I)_q
&=\operatorname{Tr}_{B_{N+t}}
(y^I)_q r(a_I)_p\\
&=\operatorname{Tr}_{B_{N+t}}
r(y^I)_q(z_I)_p.
\end{aligned}
\tag{14}
\]

This is the first line of (4). In the second ordering, \((a_I)_p\) maps \(\mathcal M_N\) to \(\mathcal D_{N-t}\). Since \((a_I)_p r=r(z_I)_p\),

\[
\operatorname{Tr}_{\mathcal M_N}
r(y^I)_q(a_I)_p
=\operatorname{Tr}_{\mathcal D_{N-t}}
r(z_I)_p(y^I)_q.
\tag{15}
\]

This is the second line of (4). Summing (13)–(15) proves (12). Every intermediate charge and physical grade is retained. \(\square\)

The known selected points now belong to one actual family:

\[
\boxed{
\begin{aligned}
\mathfrak P(0)
&=\mathfrak F_N-\mathfrak G_N=b_{N-1},\\
\mathfrak P(N)
&=\mathfrak F_{2N}
=G_{\mathrm{sh}}/m,\\
\mathfrak P(-N)
&=D-\mathfrak G_{2N}.
\end{aligned}}
\tag{16}
\]

The first equality uses the sign convention of [the complete Ward return](charged-zero-mode-ward-return.md): its averaged Ward term is \(-b_{N-1}\).

## Neutral tail and its highest difference

For every integer \(t>h\), the second grade in (12) satisfies \(N-t<h\), so the charge-two return is zero. Therefore

\[
\boxed{\mathfrak F_k=\mathfrak P(k-N)
\qquad(k>3h).}
\tag{17}
\]

Similarly,
\(\mathfrak G_k=-\mathfrak P(N-k)\) for \(k>2N\).
These are polynomial tails of actual complete returns, not extrapolations obtained by removing individual regular OPE terms.

Let \(\Delta f(k)=f(k+1)-f(k)\). Equation (10) and
\(\Delta\binom{N+t-1}{\ell}=\binom{N+t-1}{\ell-1}\)
give

\[
\boxed{
\Delta^{3h}\mathfrak F_k=0,\qquad
\Delta^{3h-1}\mathfrak F_k
=\lambda_+(c_{Q,h})
=D\,B(\kappa_-,\kappa_+)
\quad(k>3h).}
\tag{18}
\]

Here
\(c_{Q,h}=\sum_I(a_I)_{3h-1}y^I\) and
\(\kappa_\pm\) are exactly the original states in the four-top calculation. That calculation proves

\[
c_{Q,h}=(-1)^h\mathbf1\otimes\kappa_+,
\qquad
h\text{ odd}\Longrightarrow c_{Q,h}=0.
\tag{19}
\]

Thus odd \(h\) lowers the degree in (11) to at most \(3h-2\), and the highest difference in (18) vanishes identically. The remaining differences need not vanish or share the highest difference's smaller conductor.

## Entire endpoint from a neutral tail

The full Ward endpoint can be recovered from the neutral tail with integer coefficients. For an arbitrary polynomial \(P\) of degree at most \(L\), and a positive integer \(a\), consecutive-node interpolation gives

\[
P(0)=
\sum_{j=0}^{L}(-1)^j
\binom{a+L}{L-j}\binom{a+j-1}{j}P(a+j).
\tag{20}
\]

The displayed coefficients are integers. One proof first expands \(P\) in the Newton basis at \(a\), then uses
\(\binom{-a}{r}=(-1)^r\binom{a+r-1}{r}\).
Equivalently the coefficient of \(P(a+j)\) is the integral simplification of
\(\prod_{0\leq i\leq L,\ i\ne j}(-a-i)/(j-i)\).
No division is performed on the actual return values.

Apply (20) to (10), with \(a=h+1\) and \(L=3h-1\), and use (17):

\[
\boxed{
b_{N-1}
=\sum_{j=0}^{3h-1}(-1)^j
\binom{4h}{3h-1-j}\binom{h+j}{j}
\mathfrak F_{3h+1+j}.}
\tag{21}
\]

Thus the entire original endpoint, including its charge-two contribution in (16), is an integer combination of the complete neutral convolutions
\(\mathfrak F_{3h+1},\ldots,\mathfrak F_{6h}\).
The intermediate charge-two returns have not been individually declared zero; they are recovered by the whole polynomial identity.

When \(h\) is odd, the reduced degree \(L'=3h-2\) gives the shorter exact formula

\[
\boxed{
b_{N-1}
=\sum_{j=0}^{3h-2}(-1)^j
\binom{4h-1}{3h-2-j}\binom{h+j}{j}
\mathfrak F_{3h+1+j}.}
\tag{22}
\]

These coefficients do not themselves force a factor of two or three: their sum is one, by applying (20) to the constant polynomial. Equations (21)–(22) are complete source comparisons at unchanged normalization, not arithmetic annihilation.

## Selected scalar conductor

A finite neutral-composite premise already suffices for the scalar identities above. Suppose a fixed DVR \(R\) and \(c=\pi^\delta\) satisfy

\[
c\mathcal C_{a,0}\in\operatorname{Mat}_D(R)
\quad(0\leq a\leq3h),\qquad
c\mathcal R_{a,0}\in\operatorname{Mat}_D(R)
\quad(0\leq a\leq N).
\tag{23}
\]

Use the exact singular polynomials from cross-grade reciprocity:

\[
\mathcal C_{a,0}=\mathsf P(a)+\mathcal T_{a,0},
\qquad
\mathcal R_{a,0}=\mathsf Q(a)+\mathcal R_{N-a,0},
\tag{24}
\]

where \(\deg\mathsf P\leq N-1\), \(\deg\mathsf Q\leq h-1\), and
\(\mathcal T_{a,0}=0\) for \(a>h\).
Their binomial coefficients are recovered by integer finite differences and integer translation from exactly the ranges in (23).

It follows that \(c\) clears every \(\mathcal C_{a,0}\) and
\(\mathcal R_{a,0}\) at nonnegative \(a\). It also clears
\(\mathcal T_{a,0}\) for every integer \(a\): for \(a<0\),
\(\mathcal C_{a,0}=0\) and
\(\mathcal T_{a,0}=-\mathsf P(a)\).
Consequently (7)–(8) give the uniform fixed-\(m\) scalar bound

\[
\boxed{
c^2\mathfrak F_k,\qquad
c^2\mathfrak G_k,\qquad
c^2\mathfrak P(t),\qquad
c^2b_{N-1}\in R
\quad(k,t\in\mathbb Z).}
\tag{25}
\]

Every comparison and finite difference in (12) and (18)–(22) therefore preserves this same conductor. This does not bound \(\delta(m)\) uniformly, and does not replace any originally chosen tensor clearing scalar by a smaller one.

The highest difference has a sharper scalar scope. In the all-weight top-trace matrices of [the complete Casimir return](charged-all-weight-casimir-return.md), \(U_0=D I_H\) and

\[
\lambda_+(c_{Q,h})=D\operatorname{Tr}_H V_h.
\tag{26}
\]

The matrix \(V_h\) is an integer combination of the reflected matrices in (23), so

\[
\boxed{c\,\Delta^{3h-1}\mathfrak F_k
=c\,\lambda_+(c_{Q,h})\in R
\qquad(k>3h).}
\tag{27}
\]

This one-dual scalar estimate now follows from the reflected neutral-composite bound alone. Integral state actions of \(\kappa_+\) or \(c_{Q,h}\) under that weaker premise are not inferred. The full magnetic model still supplies the stronger state-level statement of the four-top note.

## Remaining comparison

The new full-family relation is (12), with the finite neutral-tail reconstruction (21). It includes the entire endpoint and the trace of every retained same-charge state coefficient through the finite polynomial (10). The separate [all-weight rational source](charged-all-weight-casimir-return.md) additionally reconstructs the traces of regular OPE coefficients.

The primitive and secondary operators of [the exterior norm](charged-exterior-norm-return.md) can carry an intermediate neutral rank mark. The cyclicity in (14)–(15) has no such additional mark. Moving one through the creation and annihilation maps produces its actual commutator return; (12) does not discard that return or identify the primitive trace with an unmarked convolution.

Likewise (10) is an actual magnetic state family, but its polynomial return identities do not exhibit a physical permutation-circle witness. The [primitive state source](charged-primitive-state-source.md) supplies a distinct finite magnetic associator expression. A specific return of that source to physical twisted higher circles must retain its lower seed-sector values; the general containment is excluded by [the magnetic relation boundary](permutation-tensor-normal-form.md#magnetic-relation-and-selected-higher-level).

To obtain arithmetic vanishing, a further actual relation must constrain the complete neutral values in (21), or their marked primitive and secondary combination. The highest-difference gain in (27), the odd-\(h\) boundary cancellation, and the integer interpolation do not by themselves supply that relation. The original stress contribution, \(\Xi\), \(2\Omega\), and the elementary-symmetric correction remain in the complete defect.
