# Centered primary coordinate obstruction

Research date: 2026-10-27, batch 42. The [entry](../ENTRY.md) and current next step were read in full. The actual Joukowski coordinate vacuum cannot be a finite sum of centered primary collisions at one common radius, even with arbitrary scalar Laurent series. The proof computes its vacuum moment function and shows that no nonzero polynomial in the centered Ward operator annihilates it. An uncentered single primary pair is already excluded by its weight-three coefficient.

These are characteristic-zero obstructions to exact state equalities. They do not exclude the actual congruence modulo the full Zhu relation module and the residue prime required by the [mixed field certificate](mixed-field-coordinate-certificate.md#finite-realization-hypothesis).

## Setup and claim

Let \(A\) be the actual coordinate-stable order over the prescribed characteristic-zero DVR \(R\), with fraction field \(K\), central charge \(c=24n>0\), and translation \(T=L_{-1}\). Retain \(V_1=0\). Write

\[
Q(t)=U(z+t/z)\mathbf1
=\sum_{m\ge0}(-t)^m q_m,
\qquad q_0=\mathbf1,
\qquad q_1=\omega.
\tag{1}
\]

The coordinate states and their logarithmic derivative are those of the [coordinate binomial calculation](coordinate-binomial-zhu.md#the-all-weight-coordinate-calculation).

For actual primaries \(a,b\in A_h\) of the same positive weight, define the centered collision by the coefficient-finite translated expression

\[
\begin{aligned}
B_{a,b}(x)&=x^{2h}Y(a,x)b\in A[[x]],\\
S_{a,b}(s)&=e^{-sT}B_{a,b}(2s)
=\sum_{j,d\ge0}(-1)^j2^d s^{j+d}
T^{(j)}\bigl(a_{2h-d-1}b\bigr).
\end{aligned}
\tag{2}
\]

Here \(T^{(j)}\) is the integral Hasse translation. Every coefficient of (2) is a finite sum. The notation \((2s)^{2h}Y(a,s)Y(b,-s)\mathbf1\) will mean this translated collision; no direct substitution into an infinite iterated Laurent expansion is needed. If \(a_{2h-1}b=\epsilon\mathbf1\), its constant term is \(\epsilon\mathbf1\). No inverse of two occurs in (2).

The claim is that, for any finite list of such pairs with weights \(h_\nu\), any scalar series \(r_\nu(s)\in K((s))\), and any \(\kappa\in K^\times\), the identity

\[
Q(\kappa s^2)
=\sum_{\nu=1}^N r_\nu(s)S_{a_\nu,b_\nu}(s)
\tag{3}
\]

is impossible in \(A_K((s))\). The weights may vary between pairs, and no nonzero or unit pairing is required for the individual summands. Consequently the claim also covers integral, rational, and algebraic scalar series whenever they have the indicated Laurent expansions.

## Centered Ward identity

For a primary of weight \(h\),

\[
[L_m,Y(a,x)]
=\bigl(x^{m+1}\partial_x+(m+1)hx^m\bigr)Y(a,x)
\qquad(m\ge0).
\tag{4}
\]

Since \(b\) is also primary of weight \(h\), the normalized series \(B=B_{a,b}\) satisfies

\[
L_0B=x\partial_xB,
\qquad L_1B=xL_0B,
\qquad L_2B=x^2(L_0+h)B.
\tag{5}
\]

The finite translation conjugations are

\[
\begin{aligned}
e^{sT}L_0e^{-sT}&=L_0-sT,\\
e^{sT}L_1e^{-sT}&=L_1-2sL_0+s^2T,\\
e^{sT}L_2e^{-sT}&=L_2-3sL_1+3s^2L_0-s^3T.
\end{aligned}
\tag{6}
\]

Substitution of \(x=2s\) into (5), followed by (6), proves the exact identities

\[
\boxed{
L_1S_{a,b}=s^2TS_{a,b},
\qquad
L_2S_{a,b}=s^2(L_0+4h)S_{a,b}.
}
\tag{7}
\]

Thus, for

\[
D(t)=t^{-1}L_2-L_0,
\tag{8}
\]

the series \(S_{a,b}(s)\) is a \(4h\)-eigenvector of \(D(s^2)\). Both operators \(D(s^2)\) and \(L_1-s^2T\) are \(K((s))\)-linear: they do not differentiate the scalar parameter. This is why arbitrary scalar factors in (3) retain the same Ward identities.

## Coordinate Ward identity and universal transfer

The actual coordinate derivative is

\[
Q'(t)=-\sum_{r\ge0}t^rL_{-2r-2}Q(t),
\qquad Q(0)=\mathbf1.
\tag{9}
\]

We compute it in the rank-\(c\) zero-momentum Heisenberg vacuum module. Let

\[
[\alpha_i(m),\alpha_j(r)]
=m\delta_{ij}\delta_{m,-r},
\qquad
b_{i,r}=\alpha_i(-r)\quad(r>0),
\tag{10}
\]

and take \(L_m=\frac12\sum_{i,r}:\alpha_i(r)\alpha_i(m-r):\). Define

\[
\Psi(t)=
\exp\left(-\sum_{r\ge1}\frac{t^r}{2r}
\sum_{i=1}^{c}b_{i,r}^{\,2}\right)\mathbf1.
\tag{11}
\]

This rational calculation takes place in the generic fiber. It does not assert that the exponential presentation itself defines a new integral model.

For \(r>0\), commuting an annihilator through (11) gives

\[
\alpha_i(r)\Psi(t)=-t^r b_{i,r}\Psi(t).
\tag{12}
\]

For \(m>0\), the negative Virasoro mode is

\[
L_{-m}\Psi
=\sum_i\left(
\frac12\sum_{r=1}^{m-1}b_{i,r}b_{i,m-r}
-\sum_{r\ge1}t^r b_{i,m+r}b_{i,r}
\right)\Psi.
\tag{13}
\]

In \(\sum_{j\ge0}t^jL_{-2j-2}\Psi\), every off-diagonal monomial \(b_{i,r}b_{i,u}\), \(r>u\), occurs only when \(r,u\) have the same parity. Its creation term has coefficient \(t^{(r+u)/2-1}\), and its annihilator term has the opposite coefficient. The remaining diagonal term is

\[
\sum_{j\ge0}t^jL_{-2j-2}\Psi
=\frac12\sum_{r\ge1}t^{r-1}
\sum_i b_{i,r}^{\,2}\Psi
=-\Psi'(t).
\tag{14}
\]

The initial value is \(\mathbf1\), so coefficientwise uniqueness for the characteristic-zero equation (9) identifies the Heisenberg image of \(Q\) with \(\Psi\).

For a positive mode, the same normal-order calculation gives

\[
\begin{aligned}
L_m\Psi
={}&\sum_i\left(
-\sum_{r\ge1}t^{m+r}b_{i,m+r}b_{i,r}
+\frac{t^m}{2}\sum_{r=1}^{m-1}b_{i,r}b_{i,m-r}
\right)\Psi\\
&-\mathbf1_{2\mid m}\frac{cm}{4}t^{m/2}\Psi.
\end{aligned}
\tag{15}
\]

The last term comes from the unique possible contraction \(r=m-r=m/2\). Comparing (13) and (15) proves

\[
\boxed{
L_mQ(t)=t^mL_{-m}Q(t)
-\mathbf1_{2\mid m}\frac{cm}{4}t^{m/2}Q(t)
\qquad(m>0).
}
\tag{16}
\]

For the transfer, the universal Virasoro vacuum vertex algebra at \(c=24n>1\) is simple, as used in the [accepted universal vacuum construction](../../lin-pei-divisibility/work/coordinate-hull-cofiniteness-boundary.md#construction) and the [actual coordinate subalgebra](coordinate-binomial-zhu.md#the-model-and-the-native-presentation). Its nonzero conformal maps into the rank-\(c\) Heisenberg module and into the actual target are therefore injective. Every coefficient of the difference in (16) belongs to that universal vacuum algebra. Its vanishing in the Heisenberg image proves its vanishing in the universal algebra and hence in the actual target. No positivity or unitary structure of the target is used.

In particular, with \(a_0=c/2\),

\[
\boxed{
L_1Q=tTQ,
\qquad
L_2Q=t^2L_{-2}Q-a_0tQ.
}
\tag{17}
\]

## One-pair obstruction

Suppose \(a,b\) are primaries of weight \(h>0\) with \(a_{2h-1}b=\epsilon\mathbf1\), \(\epsilon\ne0\). An exact uncentered realization

\[
Q(\kappa s^2)=\epsilon^{-1}s^{2h}Y(a,s)b,
\qquad \kappa\ne0,
\tag{18}
\]

would force

\[
a_{2h-3}b=-\kappa\epsilon\omega,
\qquad a_{2h-4}b=0.
\tag{19}
\]

But the primary commutator gives

\[
L_1(a_{2h-4}b)=2a_{2h-3}b
=-2\kappa\epsilon\omega\ne0,
\tag{20}
\]

a contradiction. Here \(\omega\ne0\), since \(L_2\omega=(c/2)\mathbf1\). The weight-two stress comparison alone would give \(\kappa=-2h/c\); (20) excludes that candidate as well.

For an exact centered realization \(Q(\kappa s^2)=\epsilon^{-1}S_{a,b}(s)\), equations (7) and (17) give

\[
(\kappa-1)s^2TQ(\kappa s^2)=0.
\tag{21}
\]

The series \(TQ(\kappa s^2)\) is nonzero: its first nonzero term is \(-\kappa s^2T\omega\), and \(L_1T\omega=4\omega\ne0\). Hence \(\kappa=1\). Comparing the vacuum component after applying \(L_2\) then gives

\[
4h=-\frac c2\kappa,
\qquad h=-\frac c8,
\tag{22}
\]

which is impossible for \(h>0\). The next calculation excludes finite sums, where different primary weights and scalar coefficients prevent this one-pair stress comparison from finishing the argument.

## Vacuum moment

Let \(\ell_0\) denote the coefficient of \(\mathbf1\) in the weight-zero projection. It satisfies \(\ell_0L_0=\ell_0L_{-2}=0\). No perfect pairing on the selected order is required. Define

\[
F(y)=\ell_0\!\left(e^{(y/t)L_2}Q(t)\right)
=\sum_{m\ge0}\frac{(-1)^m}{m!}
\ell_0(L_2^m q_m)y^m.
\tag{23}
\]

Weight balance makes this independent of \(t\). The Virasoro commutator and its finite exponential conjugation give

\[
[L_2,L_{-2}]=4L_0+a_0,
\qquad
e^{uL_2}L_{-2}e^{-uL_2}
=L_{-2}+u(4L_0+a_0)+4u^2L_2.
\tag{24}
\]

Apply \(\ell_0e^{uL_2}\) to the second identity in (17), and write \(y=tu\). The two terms killed by \(\ell_0\) in (24) leave

\[
(1-4y^2)F'(y)=a_0(y-1)F(y),
\qquad F(0)=1.
\tag{25}
\]

Solving this first-order formal equation yields

\[
\boxed{
F(y)=(1-2y)^{c/16}(1+2y)^{-3c/16}.
}
\tag{26}
\]

For a low-degree check, the coordinate recurrence gives

\[
q_2=\frac{L_{-2}^2-L_{-4}}2\mathbf1,
\qquad
q_3=\frac{L_{-2}^3-3L_{-4}L_{-2}}6\mathbf1.
\tag{27}
\]

Direct Virasoro commutation and (26) both give

\[
\begin{aligned}
\ell_0(L_2q_1)&=a_0,\\
\ell_0(L_2^2q_2)&=a_0(a_0+1),\\
\ell_0(L_2^3q_3)&=a_0(a_0^2+3a_0+8).
\end{aligned}
\tag{28}
\]

In particular the third moment is not the next rising factorial suggested by the first two.

Now consider the moments of the operator (8):

\[
M(z)=\ell_0\!\left(e^{zD(t)}Q(t)\right).
\tag{29}
\]

Since \([L_0,L_2]=-2L_2\), the exact factorization is

\[
e^{zD(t)}
=e^{-zL_0}
\exp\left(\frac{1-e^{-2z}}{2t}L_2\right).
\tag{30}
\]

Applying \(\ell_0\) and using (26) gives the closed formula

\[
\boxed{
M(z)
=F\left(\frac{1-e^{-2z}}2\right)
=e^{-cz/8}\bigl(2-e^{-2z}\bigr)^{-3c/16}.
}
\tag{31}
\]

Each coefficient of \(z^r\) in (29) uses only \(q_m\) with \(m\le r\), so every displayed vacuum moment is a finite computation. The series (31) has rational coefficients and is independent of the formal parameter \(t\).

## Polynomial obstruction and finite sum

First work over \(\mathbb C\). The germ (31) is analytic at zero. Along the real interval

\[
z>z_*=-\frac{\log2}{2},
\tag{32}
\]

the displayed real branch tends to \(+\infty\) as \(z\downarrow z_*\), because \(c>0\). Hence this germ cannot extend to an entire function.

If a nonzero constant-coefficient polynomial differential operator annihilated \(M\), its finite vector of derivatives would solve a constant matrix differential equation. Its solution would be a matrix exponential, so \(M\) would be entire, contradicting (32). Thus \(M,M',\ldots,M^{(d)}\) are linearly independent over \(\mathbb Q\) for every \(d\).

This independence persists under every characteristic-zero scalar extension. Indeed, a finite independent family of rational power series has a nonsingular finite rational coefficient minor. The same minor remains nonsingular over any extension field, including \(K((t))\) or \(K((s))\).

If \(P(D(t))Q(t)=0\), with \(P\) a polynomial whose coefficients are scalars in \(K((t))\), applying \(\ell_0e^{zD(t)}\) would give \(P(\partial_z)M(z)=0\). Scalar coefficients commute with \(D(t)\). The preceding independence proves

\[
\boxed{
P(D(t))Q(t)\ne0
\quad\text{for every }0\ne P\in K((t))[X].
}
\tag{33}
\]

The identical argument after \(t=s^2\) proves (33) over \(K((s))\).

Finally, suppose (3) held. The common \(L_1\) identity in (7) and (17) forces \(\kappa=1\) by (21). Define

\[
P(X)=\prod_{\nu=1}^N(X-4h_\nu).
\tag{34}
\]

Every summand on the right of (3) is killed by \(P(D(s^2))\), including its arbitrary scalar factor. Equation (3) would therefore contradict (33). This proves the finite centered-collision obstruction.

## Scope and verification

All field outputs and all Virasoro descendants were retained. In particular, the argument applies unchanged when \(V_1=0\), and the Heisenberg module was used only as a faithful calculator for the universal vacuum sector.

The operators \(L_1\), \(L_2\), and \(D(t)\) have not been shown to preserve \(O^{\mathrm{pres}}_0(A)\). Consequently this proof does not act on that quotient and does not exclude a finite realization modulo \(O^{\mathrm{pres}}_0(A)+\pi A\). Extracting individual conformal weights from such an inhomogeneous congruence would also require an additional argument. The required full-circle return in the mixed field certificate remains open.

The finite-sum theorem uses one common centered radius \(s\), with equal weights within each pair. Different collision radii \(\zeta_\nu(s)\), nonprimary labels, and further insertions are outside the theorem. Arbitrary scalar factors at the stated common radius are already included.

Author verification checked the coefficient-finite definition (2), both centered Ward identities, the squeeze recurrence and contraction term, the universal transfer, the two exponential conjugations, the first three moments, and the scalar-extension step. The closed moment formula supplies the all-order obstruction; no bounded moment calculation is used as its proof.
