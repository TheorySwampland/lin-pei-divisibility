# Quasiprimary projection and the fixed return conductor

Research date: 2026-10-27, continuing from clean commit 5d22ba2. The [entry](../ENTRY.md) and current checkpoint were reread. There is an actual obstruction to reducing the unrestricted dual-return channel by first splitting its inputs into quasiprimary and derivative rows. On one fixed standard self-dual maximal lattice model, the quasiprimary projector has unbounded integral conductor, even though the original pairing conductor and fixed-output return conductor are zero.

The obstruction has an explicit hypergeometric form. A scalar coefficient of the actual projected return satisfies a first-order recurrence with integral polynomial coefficients and an integral initial value, but its valuation tends to negative infinity along powers of three. The full unsplit states have zero pairing in the same example. The exact full-state anchor identity transfers this cancellation to the fixed weight-six channel; no complementary input or mode tail is omitted.

This does not disprove boundedness of the genuine dual-return channel for arbitrary maximal orders. It disproves the stronger intermediate assertion that generic finite generation, cofiniteness, holomorphy, or maximality makes the rational quasiprimary decomposition uniformly integral. A successful recurrence must preserve the cancellations before assigning separate denominator bounds.

## One fixed actual maximal model

Take the accepted standard integral lattice form of the single target

\[
V=V_{E_8^{\oplus3}},\qquad c=24,
\qquad A=V_{E_8^{\oplus3},R},
\tag{1}
\]

over a coefficient DVR \(R\), with fraction field \(F\) and uniformizer \(\pi\). Its standard integral pairing is self-dual and it is fully coordinate stable. These are the same accepted lattice properties used in the [mixed-primary maximal-model boundary](mixed-primary-coordinate-boundary.md#exact-binomial-polynomial-conductor). Thus

\[
\boxed{U=A^\#=A,\qquad A\text{ is maximal}.}
\tag{2}
\]

Indeed every normalized overorder lies in \(A^\#=A\). The target is strongly rational and holomorphic, and this model has [finite integral full \(C_2\)](primitive-lattice-c2-model.md). No variation of the VOA or divisibility verification is involved below; only the input height varies.

Choose primitive lattice vectors \(\alpha\) in the first \(E_8\) factor and \(\beta\) in the second. Unimodularity gives \(\alpha^\vee,\beta^\vee\) in their respective lattice factors with

\[
(\alpha,\alpha^\vee)=(\beta,\beta^\vee)=1.
\tag{3}
\]

Let \(a=\alpha(-1)\mathbf1\), \(b=\beta(-1)\mathbf1\) be the corresponding weight-one primary states. The third tensor factor remains the vacuum throughout.

The actual complete-symmetric states are

\[
\sum_{r\ge0}h_r(\gamma)t^r
=\exp\left(\sum_{q\ge1}\frac{\gamma(-q)}q\,t^q\right),
\qquad h_r(\gamma)\in A_r.
\tag{4}
\]

Their integrality is part of the [standard lattice basis](primitive-lattice-c2-model.md#integral-input-and-statement). Formula (4) specifies actual integral states; it is not a division of arbitrary vectors.

## An exact quasiprimary projector

For each integer \(H\ge2\), put

\[
e_j=T^{[j]}a\otimes T^{[H-2-j]}b,
\qquad 0\le j\le H-2,
\tag{5}
\]

and let \(W_H\) be their \(F\)-span, with \(W_1=0\). All \(e_j\) belong to \(A_H\), and their distinct tensor-factor grades make them linearly independent. The current creation identity gives \(T^{[j]}a=\alpha(-j-1)\mathbf1\), and similarly for \(b\).

The \((T,L_0,L_1)\) action preserves the sum of these spaces. For a weight-one primary \(u\),

\[
L_1T^{[j]}u=(j+1)T^{[j-1]}u\qquad(j\ge1).
\tag{6}
\]

It follows that the vector

\[
\boxed{
Q_H=\sum_{j=0}^{H-2}(-1)^j\binom H{j+1}e_j
}
\tag{7}
\]

is annihilated by \(L_1\): the coefficient at each basis vector of \(W_{H-1}\) is zero by

\[
(j+2)\binom H{j+2}
=(H-1-j)\binom H{j+1}.
\tag{8}
\]

The kernel of \(L_1:W_H\to W_{H-1}\) is one dimensional, since (6) recursively determines all coefficients from the first one. On the other hand,

\[
T\left(T^{[j]}a\otimes T^{[H-3-j]}b\right)
=(j+1)e_{j+1}+(H-2-j)e_j.
\tag{9}
\]

Therefore, in the quotient by \(TW_{H-1}\),

\[
e_j\equiv(-1)^j\binom{H-2}j e_0.
\tag{10}
\]

Vandermonde's identity now gives

\[
Q_H\equiv C_He_0\pmod{TW_{H-1}},
\qquad
C_H=\sum_{j=0}^{H-2}\binom H{j+1}\binom{H-2}j
=\binom{2H-2}{H-1}.
\tag{11}
\]

Thus \(W_H=FQ_H\oplus TW_{H-1}\), and its quasiprimary projector has the exact value

\[
\boxed{
\Pi_He_0
=\frac{Q_H}{C_H}
=\sum_{j=0}^{H-2}
\frac{(-1)^j\binom H{j+1}}{\binom{2H-2}{H-1}}e_j.
}
\tag{12}
\]

This is also the restriction of the usual characteristic-zero quasiprimary projection of the full VOA. That projection is the finite operator in \(T,L_1\) splitting \(\ker L_1\) from \(TV_{H-1}\); it preserves the current tensor sector and hence agrees with the uniquely specified projection above. No integral splitting of that decomposition is assumed.

## Actual dual tests and the exact conductor

For \(1\le k\le H-1\), take the actual state

\[
y_{H,k}=h_k(\alpha^\vee)\otimes h_{H-k}(\beta^\vee)\in A_H.
\tag{13}
\]

Different tensor-factor grades pair orthogonally. Moreover,

\[
B\bigl(\alpha(-k)\mathbf1,h_k(\alpha^\vee)\bigr)=-1.
\tag{14}
\]

To see (14), the only term in (4) pairing with the single oscillator is \(\alpha^\vee(-k)\mathbf1/k\). The invariant current pairing is \(-k(\alpha,\alpha^\vee)\), so its value is \(-1\). The same calculation in the second factor supplies a second minus sign. Consequently

\[
\boxed{
B(e_j,y_{H,k})=\delta_{j,k-1},
\qquad
B(\Pi_He_0,y_{H,k})
=\frac{(-1)^{k-1}\binom Hk}{C_H}.
}
\tag{15}
\]

This is an integral test on the full actual state, not on a rationally projected lattice. It also proves directly that every \(e_j\) is primitive in its actual tensor-grade component.

Let the residue characteristic be \(p\), and take \(H=p^s\), \(s\ge1\). The valuations are exact:

\[
v_p\binom{p^s}k=s-v_p(k)
\quad(1\le k<p^s),
\qquad
v_p\binom{2p^s-2}{p^s-1}=s.
\tag{16}
\]

For the first identity, use

\[
\binom{p^s}k=\frac{p^s}{k}
\prod_{j=1}^{k-1}\frac{p^s-j}{j};
\tag{17}
\]

every factor in the product is a \(p\)-adic unit. For the second, the factorial valuation formula gives one contribution from each \(p^r\), \(1\le r\le s\), and zero from larger powers:

\[
\left\lfloor\frac{2p^s-2}{p^r}\right\rfloor
-2\left\lfloor\frac{p^s-1}{p^r}\right\rfloor=1.
\tag{18}
\]

Hence the coefficient indexed by \(k\) in (12) has valuation exactly \(-v_p(k)\). If \(e_p=v_\pi(p)\), equations (12) and (15) prove the exact state conductor

\[
\boxed{
\{r\in R:r\Pi_{p^s}e_0\in A_{p^s}\}
=\pi^{e_p(s-1)}R=p^{s-1}R.
}
\tag{19}
\]

Sufficiency follows by multiplying all the integral \(e_j\)-coefficients in (12). Necessity is detected by the actual test (13) with \(k=p^{s-1}\). Define the projector conductor to be the least \(d\ge0\) such that \(\pi^d\Pi_H(A_H)\subseteq A_H\). It is finite in each fixed grade, but (19) gives

\[
\boxed{\sup_{H\ge2}\operatorname{cond}_\pi(\Pi_H:A_H\to V_H)=\infty}
\tag{20}
\]

on this self-dual maximal model. Equations (19)–(20) are compatible with its global pairing conductor being zero: \(\Pi_H\) need not preserve the actual input lattice.

## A holonomic scalar with unbounded ternary denominator

Specialize to three, set \(H=3M\), \(k=M\), and define

\[
f_M=\frac{\binom{3M}M}{\binom{6M-2}{3M-1}},
\qquad M\ge1.
\tag{21}
\]

This is, up to the displayed sign in (15), the scalar pairing of an actual test state with the actual rational quasiprimary component of an integral input. Its factorial formula gives the first-order recurrence

\[
\boxed{
\begin{aligned}
&16(M+1)(2M+1)^2(6M-1)(6M+1)f_{M+1}\\
&\hspace{2cm}=3M(3M+1)^2(3M+2)^2f_M,
\qquad f_1=\frac12.
\end{aligned}
}
\tag{22}
\]

Indeed the ratio is

\[
\frac{f_{M+1}}{f_M}
=\frac{3M(3M+1)^2(3M+2)^2}
{16(M+1)(2M+1)^2(6M-1)(6M+1)}.
\tag{23}
\]

All polynomial coefficients of (22) are integral and its initial value is a ternary unit. Nevertheless (16) gives

\[
\boxed{v_3(f_{3^r})=-r\qquad(r\ge0).}
\tag{24}
\]

Thus even this first-order hypergeometric recurrence does not bound the valuations. Its leading coefficient is not a unit uniformly in \(M\). Rational finite-order recursion with integral polynomial coefficients is insufficient for the intended DVR conclusion, in a coefficient arising from this actual maximal holomorphic VOA model.

For an explicit cancellation, put

\[
x_M=e_0=a\otimes T^{[3M-2]}b,
\qquad y_M=y_{3M,M}.
\tag{25}
\]

When \(M>1\), their tensor-factor grades differ, so

\[
\boxed{
B(x_M,y_M)=0,\qquad
B(\Pi_{3M}x_M,y_M)=(-1)^{M-1}f_M,
\qquad
B((1-\Pi_{3M})x_M,y_M)=-(-1)^{M-1}f_M.
}
\tag{26}
\]

Since \(T^\dagger=L_1\), the quasiprimary projection is self-adjoint. The middle term is therefore the quasiprimary-row pairing \(B(\Pi_{3M}x_M,\Pi_{3M}y_M)\). Its unbounded denominators cancel against the derivative rows in the full state. They are not denominators of the original integral pairing.

## Transfer to the fixed positive-output channel

Keep the same target at three and choose the fixed coordinate anchor

\[
\eta=\frac{L_{-2}^3\mathbf1}{6}\in A_6,
\qquad B(\eta,\eta)=640\in R^\times.
\tag{27}
\]

Its integrality and norm are the accepted coordinate-flow calculation. Since \(U=A\), the original channel is exactly integral:

\[
\operatorname{span}_R\{B(\eta,u_mv):
u,v\in U,\ \mathrm{wt}(u_mv)=6\}=R.
\tag{28}
\]

All its values are integral by mode closure, and \(u=\mathbf1\), \(v=\eta\), \(m=-1\) gives the unit \(640\).

For arbitrary rational homogeneous \(x,y\) of the same weight \(H\), use the complete actual return identity from [the dual-product channel](dual-product-return-collapse.md#one-scalar-return-channel). With \(x_j=L_1^{[j]}x\), define the scalar expression

\[
\begin{aligned}
\mathcal R_\eta(x,y)=(-1)^H\sum_{j\ge0}
\Bigl(&B\bigl(\eta,(x_j)_{2H-j-1}(\eta_{-1}y)\bigr)\\
&+\sum_{i\ge0}(-1)^i
B\bigl(\eta,(\eta_i x_j)_{2H-j-2-i}y\bigr)\Bigr).
\end{aligned}
\tag{29}
\]

Both sums are finite on the indicated states. Every product has literal output weight six. The full-state equality gives

\[
\boxed{\mathcal R_\eta(x,y)=640\,B(x,y).}
\tag{30}
\]

When \(x,y\in U\), every input in (29) belongs to \(U\); it is an actual integral combination of values in the original channel (28). In particular, each individual term in (29) is integral for the unsplit pair \((x_M,y_M)\), and their total is zero.

By contrast, apply the rational quasiprimary decomposition before estimating those terms. Equations (26) and (30) give

\[
\begin{aligned}
\mathcal R_\eta(\Pi_{3M}x_M,y_M)
&=640(-1)^{M-1}f_M,\\
\mathcal R_\eta((1-\Pi_{3M})x_M,y_M)
&=-640(-1)^{M-1}f_M.
\end{aligned}
\tag{31}
\]

At \(M=3^r\), \(r\ge1\), both values have valuation \(-r\,v_\pi(3)\), although their unsplit sum is zero and the genuine channel has conductor zero. At least one scalar term in each separated finite expression must have valuation at most that value. The projected input is outside \(U=A\) by (19); these separated terms cannot be reassigned to the original channel without retaining their growing input conductor.

This is an obstruction in the exact fixed positive-output setting, with the anchor, all actual state outputs, and all mode tails retained. It does not arise from dropping a complementary Virasoro output or replacing the full VOA by its rational vacuum summand.

## Consequence for a finite reduction

The result excludes a uniform integral reduction that first applies the characteristic-zero quasiprimary projector to arbitrary high dual inputs and then controls the resulting rows separately. It also gives an actual first-order recurrence showing why integral polynomial coefficients and finite rational order alone do not control the scalar valuations.

A successful reduction of the channel must instead preserve cancellation on the original full input lattice, or supply a separate uniform estimate on the recurrence's nonunit leading factors and their compensating numerators. Generic finite generation, generic \(C_2\)-cofiniteness, holomorphy, maximality, and even self-duality all hold in the example but do not provide the former projector bound.

The example does not show that the original fixed channel has unbounded denominator for any maximal model; here it has none. It identifies a specific reduction that can manufacture unbounded denominators out of bounded full-state returns. No finite all-height recurrence for the general original channel, and no universal pairing-conductor theorem, is established.

As a new finite calculation, the horizontal and quotient normalizations in (8)–(12) were checked exactly for \(2\le H\le60\), and (22) for \(1\le M\le60\). The all-height arguments and exact valuation formulas are the derivations above. No unchanged certificate or proof was rerun.
