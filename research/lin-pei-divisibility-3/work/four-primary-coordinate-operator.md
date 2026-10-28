# The four-primary logarithmic coordinate operator

Let \(A\) be a smooth one-dimensional coefficient algebra over \(R/4R\), where \(R\) is a characteristic-zero DVR above two. Work on a smooth or logarithmic coordinate chart with coordinate \(q\) and logarithmic derivation

\[
\delta=q\partial_q.
\]

At a marked logarithmic divisor, \(q\) is a local parameter; away from it, one can use an invertible étale coordinate. Let

\[
D=A\langle\delta\rangle,\qquad
[\delta,a]=\delta(a),
\qquad
\psi=\delta^2-\delta,
\qquad
G(\delta)=\delta(\delta-1)(\delta-2)(\delta-3).
\tag{1}
\]

The central relation \(G(\delta)\) does globalize under actual Euler-coordinate changes. If \(\delta'=a\delta\) is the logarithmic Euler derivation of another coordinate, then

\[
\boxed{
G(\delta')=a^4G(\delta),
\qquad
2(\delta'^2-\delta')=a^2\,2(\delta^2-\delta)
\quad\bmod4.
}
\tag{2}
\]

Consequently the quotient by the \(G\)-relation is intrinsically defined and locally free of rank four over \(A\). The exact ordinary differential-operator image on functions has the additional relation \(2\psi=0\), and is generally not locally free. Neither quotient discards the higher Hasse operators.

These are new algebraic derivations awaiting independent review.

## The correction to squared two-curvature

An integer polynomial computation gives

\[
G(\delta)
=\psi^2-2\psi-4\delta(\delta-1)(\delta-2).
\]

Thus

\[
\boxed{G(\delta)=\psi^2-2\psi\quad\bmod4.}
\tag{3}
\]

Modulo two this reduces to \(\bar\psi^2\). The term \(-2\psi\) is necessary modulo four and is precisely what makes the fourth-order relation transform as in (2).

The logarithmic Hasse operators

\[
E_r=q^r\partial_q^{[r]}
\]

satisfy the integral identity

\[
\delta(\delta-1)\cdots(\delta-r+1)=r!E_r.
\tag{4}
\]

In the actual action on functions,
\[
\psi=2E_2,\qquad G(\delta)=24E_4=0\quad\bmod4.
\tag{5}
\]

These identities prove annihilation without treating the fourth-power map as a ring endomorphism modulo four. The operator \(E_4\) itself survives: \(E_4(q^4)=q^4\). One cannot divide (5) by \(24\) or replace the full Hasse algebra by this ordinary fourth-order quotient.

## Centrality

Write \(a'=\delta(a)\), and similarly for higher derivatives. For every \(a\in A\),

\[
[\psi,a]=2a'\delta+(a''-a').
\tag{6}
\]

Because \(\delta\) is an Euler derivation, \(a''-a'\) is divisible by two; explicitly it is \(2q^2\partial_q^{[2]}a\). Thus \(\psi\) is central modulo two. It follows directly that \(2\psi\) and \(\psi^2\), and hence \(G(\delta)\), are central in \(D\) modulo four.

For example, if \([\psi,x]=2b\), then
\[
[\psi^2,x]=2(\psi b+b\psi)
=4b\psi+2[\psi,b]=0.
\]

There is also the sharper identity

\[
[\psi,a^2]=2(a')^2.
\tag{7}
\]

Indeed \(2\delta(a^2)\delta=0\) modulo four, while
\(\delta^2(a^2)-\delta(a^2)=2(a')^2+2a(a''-a')\), whose last term vanishes modulo four.

## Coordinate-change calculation

Let \(\delta'=a\delta\), with \(a\in A^\times\), be the Euler derivation for a second smooth or log coordinate. Set

\[
h=a^2+aa'-a.
\tag{8}
\]

Both Euler derivations satisfy \(\bar\delta^2=\bar\delta\) and
\(\bar\delta'^2=\bar\delta'\) as derivations in characteristic two. Since the tangent or log-tangent line is locally free and its anchor is injective on the coordinate chart, this implies

\[
h\in2A.
\tag{9}
\]

The exact Ore calculation is
\[
\psi'=\delta'^2-\delta'=a^2\psi+h\delta.
\tag{10}
\]

Equation (9) immediately gives \(2\psi'=a^2\,2\psi\). Write \(h=2b\). Since \(\psi\) is central modulo two, the mixed terms between \(a^2\psi\) and \(2b\delta\) in the square of (10) vanish modulo four. By (7),

\[
\psi'^2=a^4\psi^2+2a^2(a')^2\psi.
\tag{11}
\]

Consequently

\[
G(\delta')
=a^4\psi^2+2a^2\bigl((a')^2-1\bigr)\psi.
\tag{12}
\]

Dividing (8) by the unit \(a\) modulo two gives
\[
a'\equiv1-a\pmod2.
\]
Therefore \((a')^2-1+a^2\in2A\). Substituting this into (12) yields
\[
G(\delta')=a^4(\psi^2-2\psi)=a^4G(\delta),
\]
which proves (2).

Thus the derivative corrections do not vanish individually. They combine to the fourth-power transition factor only for actual Euler-coordinate changes.

## Arbitrary vector-field warning

For an arbitrary coefficient \(a\), the condition (9) need not hold. Normal ordering gives

\[
\begin{aligned}
G(a\delta)
={}&a^4\delta^4
+2a^3(a'+1)\delta^3\\
&+a^2\bigl(3(a')^2+2a'+3\bigr)\delta^2\\
&+\left[
a\bigl((a')^3+2(a')^2+3a'+2\bigr)
+2a^2a''+a^3a'''
\right]\delta
\quad\bmod4.
\end{aligned}
\tag{13}
\]

In particular, imposing \(G(v)=0\) for every vector field \(v\) would impose relations that do not hold on functions. Over a residue field containing an element \(\alpha\notin\mathbb F_2\), the derivation \(v=\alpha\delta\) acts on \(q\) by the eigenvalue \(\alpha\), and
\[
\overline{G(v)}q=(\alpha^2-\alpha)^2q
\]
need not vanish.

An intrinsic alternative uses the restricted square in characteristic two. For \(v\) a log vector field, choose a lift \(\widetilde{v^{[2]}}\) of its restricted square and put
\(\kappa(v)=v^2-\widetilde{v^{[2]}}\).
The operators \(2\kappa(v)\) and \(\kappa(v)^2\) are independent of the lift modulo four: changing the lift by \(2w\) changes the square by a term involving \(2[\kappa(v),w]\), which vanishes since \(\kappa(v)\) is central modulo two. In an Euler chart one can choose
\[
\widetilde{(a\delta)^{[2]}}=(a^2+aa')\delta,
\qquad
\kappa(a\delta)=a^2\psi.
\]
The ideal generated by these intrinsic relations is therefore locally
\[
(2\psi,\psi^2)=(2\psi,G).
\tag{14}
\]

## Finite quotient and exact image

Since \(G(\delta)\) is central and monic of degree four, the quotient

\[
\boxed{D/(G(\delta))}
\tag{15}
\]

is free over \(A\) on \(1,\delta,\delta^2,\delta^3\). The transformation law (2) glues the local ideals, and the usual triangular change of powers of \(a\delta\) glues these rank-four modules on the smooth or log curve. This is an actual finite intrinsic quotient of the ordinary enveloping algebra of log derivations.

On a flat coordinate chart, the full kernel of the ordinary action on functions is

\[
\boxed{
\operatorname{Ann}_D(A)=(2\psi,G)=(2\psi,\psi^2).
}
\tag{16}
\]

For a direct verification, reduce an operator modulo the monic \(G=P_4\) in the falling-factorial basis \(P_0,P_1,P_2,P_3\). Formula (4) identifies its action with
\[
a_0+a_1q\partial_q+2a_2q^2\partial_q^{[2]}
+6a_3q^3\partial_q^{[3]}.
\]
Independence of the Hasse differential operators, and the fact that \(q\) is a non-zero-divisor on a log chart, imply \(a_0=a_1=0\) and \(2a_2=2a_3=0\). Flatness over \(R/4R\) gives \(\operatorname{Ann}_A(2)=2A\), proving (16). Étale coordinate change preserves this calculation.

Thus the image is locally
\[
A^{\oplus2}\oplus(A/2A)^{\oplus2}
\tag{17}
\]
as an \(A\)-module. The quotient (15) retains the two additional doubled classes and is locally free; (16) is the faithful ordinary differential-operator image.

For a module \(M\) finitely generated over the ordinary enveloping algebra, the quotient by the full two-sided action \(GM\) is therefore coherent over the curve and locally generated by at most four times the number of differential generators. Identifying that two-sided source with an actual Ward relation module is a separate input.

## The Hodge-line scope

For \(\lambda^{12n}\) over \(R/4R\), frames obtained from local frames of \(\lambda\) have transition functions \(g^{12n}\), whose ordinary differentials vanish modulo four. They therefore define an ordinary connection with horizontal such frames. In these frames the annihilator is (16), so the rank-four relation (15) applies to the actual ordinary action on this line.

This does not give horizontal frames for the full Hasse connection. For instance,
\[
\partial^{[4]}(1+x)^{12}
=\binom{12}{4}(1+x)^8
=495(1+x)^8
\not\equiv0\pmod4.
\tag{18}
\]

Thus ordinary horizontality of the twelfth-power transition function does not trivialize all divided coordinate data. The finite quotient above concerns the ordinary enveloping algebra and its actual action. The full Hasse operators and their compatibility with any state-source enlargement must remain explicit.
