# The transposition-twisted block of the squared-stress primary

Research date: 2026-10-28. The actual covering construction gives a complete zero-mode formula for the weight-four primary \(R_p\) on the transposition-twisted sector. Its Schwarzian, normal-ordering, and cross-sheet stress contacts are retained. For odd \(n\), the result has exact dyadic denominator \(64\) on every nonzero underlying physical grade: \(64\,o_\sigma(R_p)\) is integral and congruent to the identity modulo two. Thus an unscaled integral tensor primary does not yield an integral twisted action.

The formulas below are author derivations awaiting independent review. They do not assert integral twisted-module structure, an integral orbifold extension containing the unscaled primary, or a divisibility conclusion.

## The actual covering convention

Let \(V\) be the eligible VOA of central charge \(c=24n\), let \(\sigma\) exchange the two factors of \(V\otimes V\), and put
\[
H=L_0,\qquad T=L_{-1},\qquad
U=L_{-2}^2\mathbf1,\qquad W=L_{-4}\mathbf1=T^{[2]}\omega.
\]
The primary in question is the actual state
\[
R_p=30n(U^{(1)}+U^{(2)})
-(60n+11)(\omega\otimes\omega)
-18n(W^{(1)}+W^{(2)}).
\tag{1}
\]

Use the Barron–Dong–Mason twisted module on the underlying vector space \(V\). Their [covering construction, Sections 2–3](https://arxiv.org/pdf/math/9803118), gives
\[
Y_\sigma(v^{(1)},z)
=Y(\Delta_2(z)v,z^{1/2}),
\]
\[
\Delta_2(z)
=\exp\left(\sum_{j\geq1}a_jz^{-j/2}L_j\right)
2^{-L_0}z^{-L_0/2},
\qquad a_1=-\frac12,\quad a_2=\frac14.
\tag{2}
\]
The second sheet is obtained by \(z^{1/2}\mapsto-z^{1/2}\). These are characteristic-zero covering formulas; their displayed powers of two are not removed by choosing an integral untwisted seed.

Write \(w=z^{1/2}\) and \(\mathcal T(w)=Y(\omega,w)\). The exact stress fields are
\[
\boxed{
Y_\sigma(\omega^{(1)},z)
=\frac1{4z}\mathcal T(w)+\frac c{32}z^{-2},
\qquad
Y_\sigma(\omega^{(2)},z)
=\frac1{4z}\mathcal T(-w)+\frac c{32}z^{-2}.
}
\tag{3}
\]
The constant is the covering Schwarzian. It gives
\[
L^\sigma_k=\frac12L_{2k}+\frac c{16}\delta_{k,0},
\qquad
H_\sigma=\frac H2+\frac c{16}
=\frac H2+\frac{3n}{2}.
\tag{4}
\]
The total central charge is \(2c=48n\), so
\[
H_\sigma-\frac{2c}{24}=\frac{H-n}{2}.
\tag{5}
\]

## The single-sheet normal-product contact

It is efficient to retain the actual quasiprimary
\[
\Lambda=U-\frac35W.
\]
Its complete positive Virasoro action is
\[
L_1\Lambda=0,\qquad
L_2\Lambda=\left(c+\frac{22}{5}\right)\omega,
\qquad L_j\Lambda=0\quad(j\geq3).
\tag{6}
\]
Applying (2), including the second-order exponential term, therefore gives
\[
\boxed{
\Delta_2(z)\Lambda
=\frac1{16}z^{-2}\Lambda
+\frac{c+22/5}{64}z^{-3}\omega
+\frac{c(c+22/5)}{1024}z^{-4}\mathbf1.
}
\tag{7}
\]
The last coefficient uses
\(L_2^2\Lambda=(c+22/5)(c/2)\mathbf1\). It is not discarded as a vacuum normalization.

The two-sheet zero mode of (7) is
\[
o_\sigma(\Lambda^{(1)}+\Lambda^{(2)})
=\frac18o(\Lambda)+\frac{c+22/5}{32}H
+\frac{c(c+22/5)}{512}I.
\tag{8}
\]
The twisted translation identity gives, independently,
\[
o_\sigma(W^{(1)}+W^{(2)})
=3H_\sigma=\frac32H+\frac{3c}{16}I.
\tag{9}
\]
Combining (8)–(9) yields
\[
\boxed{
o_\sigma(U^{(1)}+U^{(2)})
=\frac18o(U)+\frac{c+26}{32}H
+\frac{c(c+62)}{512}I.
}
\tag{10}
\]
The ordinary normal-product zero mode is
\[
o(U)=H^2+2H+2\sum_{k\geq1}L_{-k}L_k.
\tag{11}
\]
Every sum is finite on a fixed underlying grade.

## The cross-sheet stress OPE

The distinct tensor factors have regular mutual OPE before twisting. Under the actual cover their product is the separated-sheet stress product at \(w,-w\), including its finite OPE contact. The exact stress OPE is
\[
\mathcal T(w_1)\mathcal T(w_2)
=
:\mathcal T(w_1)\mathcal T(w_2):
+\frac{c/2}{(w_1-w_2)^4}
+\frac{2\mathcal T(w_2)}{(w_1-w_2)^2}
+\frac{\partial\mathcal T(w_2)}{w_1-w_2}.
\tag{12}
\]
At \(w_1=w\), \(w_2=-w\), the coefficient of \(w^{-4}\) in the normal-ordered part is
\[
H^2-2H+2\sum_{k\geq1}(-1)^kL_{-k}L_k.
\]
The remaining three terms of (12) contribute respectively
\[
\frac c{32}I,\qquad \frac12H,\qquad H.
\]
Thus the cross-sheet coefficient is
\[
H^2-\frac12H
+2\sum_{k\geq1}(-1)^kL_{-k}L_k+\frac c{32}I.
\tag{13}
\]
This normal-order/OPE evaluation avoids assigning a value to a divergent un-ordered sum \(\sum_{k\in\mathbb Z}(-1)^kL_kL_{-k}\).

Multiplying the actual sheet fields (3), with both Schwarzian cross terms, now gives
\[
\boxed{
o_\sigma(\omega\otimes\omega)
=
\frac{H^2}{16}
+\frac{c-2}{64}H
+\frac18\sum_{k\geq1}(-1)^kL_{-k}L_k
+\frac{c(c+2)}{1024}I.
}
\tag{14}
\]
The cross-sheet central contact and the product of the two Schwarzian constants both occur in the last term.

There is an exact source identity connecting these formulas:
\[
L_{-2}^{\mathrm{tot}\,2}\mathbf1
=U^{(1)}+U^{(2)}+2(\omega\otimes\omega).
\tag{15}
\]
Using (4), its twisted zero mode is
\[
H_\sigma^2+2H_\sigma
+\frac12\sum_{k\geq1}L_{-2k}L_{2k}.
\]
This is exactly (10) plus twice (14), with the complete central and return terms included.

## The full bilocal covering field

The descendant coefficients in the actual primary have a useful exact cancellation:
\[
R_p=30n(\Lambda^{(1)}+\Lambda^{(2)})
-(60n+11)(\omega\otimes\omega).
\tag{15a}
\]
Let \(\mathcal L(w)=Y(\Lambda,w)\), and put \(B=60n+11\). Substituting (3) and (7) into (15a), the coefficient of
\(z^{-3}(\mathcal T(w)+\mathcal T(-w))\) is
\[
\frac{30n(c+22/5)}{64}-\frac{Bc}{128}=0.
\]
The two explicit Schwarzian-square vacuum coefficients cancel as well:
\[
\frac{30nc(c+22/5)}{512}-\frac{Bc^2}{1024}=0.
\]
The full actual covering-field map is consequently
\[
\boxed{
Y_\sigma(R_p,z)
=\frac1{16z^2}
\left[
30n\bigl(\mathcal L(w)+\mathcal L(-w)\bigr)
-B\,\mathcal T(w)\mathcal T(-w)
\right],
\qquad w=z^{1/2}.
}
\tag{15b}
\]
The product in (15b) is the separated-sheet OPE value defined by (12). It is not replaced by its normal-ordered part. In particular, cancellation of the explicit sheet Schwarzians does not remove the cross-sheet central contact \(c/(32w^4)\) in (13). That contact is the surviving vacuum contribution to the primary zero mode.

Formula (15b) is a bilocal covering field on the original \(V\), rather than an assertion that a finite integral one-point state at a single covering point represents the two sheets.

## The complete primary zero mode

Put
\[
A=120n+11,\qquad B=60n+11,\qquad P_k=L_{-k}L_k.
\]
Substitution of (9), (10), and (14) into the actual state (1) gives
\[
\boxed{
\begin{aligned}
o_\sigma(R_p)
={}&-\frac{11}{16}H^2
+\frac{84n+11}{32}H
-\frac{3n(60n+11)}{64}I\\
&+\frac{120n+11}{8}\sum_{\substack{k\geq1\\k\ {\rm odd}}}P_k
-\frac{11}{8}\sum_{\substack{k\geq1\\k\ {\rm even}}}P_k.
\end{aligned}
}
\tag{16}
\]
This acts on the underlying \(V\). No term in (16) is a replacement of an original state by an arbitrary endomorphism.

In particular, on the underlying vacuum it acts by
\[
-\frac{3n(60n+11)}{64}.
\tag{17}
\]
There is a stronger grade-wise statement. On every original integral grade \(S_m\),
\[
64\,o_\sigma(R_p)
=-44H^2+2(84n+11)H-3n(60n+11)I
+8A\sum_{k\ {\rm odd}}P_k-88\sum_{k\ {\rm even}}P_k.
\tag{18}
\]
For odd \(n\), this is integral and congruent to \(I\) modulo \(2R\). Its eigenvalues are therefore units over every finite extension of the dyadic field. Every eigenvalue of \(o_\sigma(R_p)|_{V_m}\) has normalized valuation \(-6\), whenever \(V_m\ne0\).

Consequently no full lattice on a nonzero finite twisted grade can be stable under this unscaled \(R_p\). This includes the underlying critical grade \(V_n\), independently of whether the twisted vacuum belongs to a chosen orbifold eigenspace. The assertion is a normalization obstruction for this actual twisted action; it is not a counterexample to the VOA divisibility statement.

## The complete twisted one-point trace

Write \(x=q^{1/2}\) and
\[
P(x)=\sum_{m\geq0}d_mx^m,\qquad
Z(x)=x^{-n}P(x),\qquad D_x=x\frac{d}{dx},
\]
\[
S_j(x)=\sum_{k\geq1}\frac{k^jx^k}{1-x^k}.
\]
The actual graded mode-return trace is
\[
\operatorname{Tr}_V(P_kx^H)
=\frac{x^k}{1-x^k}
\left(2kD_x+2n(k^3-k)\right)P(x).
\tag{19}
\]
Its second summand is the original central return.

Let
\[
\mathcal F_\sigma(\tau)
=\operatorname{Tr}_{T_\sigma(V)}
o_\sigma(R_p)\,q^{H_\sigma-2n}.
\]
Equation (16), with all the returns in (19), gives
\[
\begin{aligned}
\mathcal F_\sigma(\tau)
=x^{-n}\Bigg\{
&-\frac{11}{16}D_x^2P
+\left(\frac{84n+11}{32}
+\frac A4S_1(x)-B S_1(x^2)\right)D_xP\\
&+\left[
-\frac{3nB}{64}
+\frac n4
\left(A(S_3(x)-S_1(x))
-16B S_3(x^2)+4B S_1(x^2)\right)
\right]P
\Bigg\}.
\end{aligned}
\tag{20}
\]
The even-frequency relation \(S_j^{\rm even}(x)=2^jS_j(x^2)\) was used only after retaining the odd and even returns separately.

Equivalently, using \(E_2=1-24S_1\) and \(E_4=1+240S_3\), the same actual block is
\[
\boxed{
\begin{aligned}
\mathcal F_\sigma(\tau)
={}&-\frac{11}{16}D_x^2Z(x)\\
&+\left(\frac B{24}E_2(x^2)
-\frac A{96}E_2(x)\right)D_xZ(x)\\
&+\left(\frac{nA}{960}E_4(x)
-\frac{nB}{60}E_4(x^2)\right)Z(x).
\end{aligned}
}
\tag{21}
\]
Here \(D_x\) differentiates the covering variable. In particular \(D_qZ(q^{1/2})=\tfrac12D_xZ(x)\); replacing the two derivatives would lose another factor two. Formula (21) is derived from the actual twisted operator, not postulated from its modular weight.

Its leading term is
\[
-\frac{3nB}{64}\,q^{-n/2}.
\tag{22}
\]

## The transposition lift and its two phases

For clarity, first distinguish the auxiliary sheet-exchange normalization fixing the underlying ground state:
\[
\phi_0(\sigma)=(-1)^H.
\tag{23}
\]
It implements the transposition in (3), and acts on \(V_m\) by \((-1)^m\). The canonical type-zero centralizer lift used for the orbifold comparison is the conformal-spin lift
\[
\gamma=\phi_{\rm sp}(\sigma)=e^{2\pi iH_\sigma}
=(-1)^n(-1)^H.
\tag{24}
\]
It has order two and implements the same automorphism. Its \(+1\) eigenspace is exactly the integral-twisted-weight subspace, consisting of the underlying grades \(m\equiv n\pmod2\). Both normalizations are displayed to make their scalar difference unambiguous.

The zero mode (16) commutes with both lifts. Since \(x\mapsto-x\) also changes \(x^{-n}\) by \((-1)^n\), the actual twined traces are
\[
\boxed{
\operatorname{Tr}\!\left(
o_\sigma(R_p)\phi_0(\sigma)q^{H_\sigma-2n}
\right)
=(-1)^n\mathcal F_\sigma(\tau+1),
}
\tag{25}
\]
\[
\boxed{
\operatorname{Tr}\!\left(
o_\sigma(R_p)\phi_{\rm sp}(\sigma)q^{H_\sigma-2n}
\right)
=\mathcal F_\sigma(\tau+1).
}
\tag{26}
\]
Thus the ground-normalized eigenspace blocks are
\[
\frac12\left(
\mathcal F_\sigma(\tau)
\pm(-1)^n\mathcal F_\sigma(\tau+1)
\right),
\tag{27}
\]
whereas the conformal-spin eigenspace blocks are
\[
\boxed{
\mathcal F_{\sigma,\pm}^{\rm sp}(\tau)
=\frac12\left(
\mathcal F_\sigma(\tau)\pm\mathcal F_\sigma(\tau+1)
\right).
}
\tag{28}
\]
These equalities partition the actual underlying parity grades. They do not assert integral twisted action or discard the denominator in (16).

The twisted physical grade \(2n\) is precisely the underlying grade \(m=n\), by (4). It lies in the \(+\) conformal-spin eigenspace. Thus the constant coefficient of \(\mathcal F_\sigma\) is also the constant coefficient of \(\mathcal F_{\sigma,+}^{\rm sp}\).

## The exact critical return and its half-class

Let
\[
T_{\rm crit}
=\operatorname{Tr}_{V_n}o_\sigma(R_p),
\qquad D=d_n,
\qquad
w_k=
\begin{cases}
120n+11,&k\ \text{odd},\\
-11,&k\ \text{even}.
\end{cases}
\]
Extracting the critical coefficient from (19) gives
\[
\operatorname{Tr}_{V_n}P_k
=2k^2\sum_{a=1}^{\lfloor n/k\rfloor}
(nk-a)d_{n-ak}.
\tag{29}
\]
Consequently the full exact trace, with every lower-grade return, is
\[
\boxed{
64T_{\rm crit}
=
-n(56n+11)D
+16\sum_{k=1}^n w_k k^2
\sum_{a=1}^{\lfloor n/k\rfloor}
(nk-a)d_{n-ak}.
}
\tag{30}
\]
No critical projection was made before taking these actual mode returns.

The parent branch observes a particularly useful normalization directly in (18):
\[
64\,o_\sigma(R_p)\equiv(2H-n)I\pmod{4\operatorname{End}_R S_m}.
\]
On \(V_n\), this is \(nI\). Hence
\[
\boxed{
16T_{\rm crit}\equiv\frac{nD}{4}\pmod R.
}
\tag{31}
\]
On the residual odd-\(n\), even-\(D\) branch, this is the original marked dyadic half-class. Formula (31) identifies its actual twisted-primary trace source; it does not assert that \(16T_{\rm crit}\) is integral.

In fact, for odd \(n\), the operator obstruction (18) rules out integral action of the unscaled \(R_p\) on every nonzero finite twisted grade. A holomorphic permutation extension or a global integral model may require rescaling this nonconformal state. Treating its integral tensor expression (1) as an automatically integral action on the canonical twisted sector would incorrectly remove exactly the denominator displayed in (31).
