# Positive Hasse C2 defect

Research date: 2026-10-25. The [entry](../ENTRY.md) was reread in full. The actual coordinate hull has a precise obstruction to descending its positive-coordinate distributions to the full \(C_2\)-quotient. Every positive-weight quotient class can be recovered, modulo the residue characteristic, by applying a sufficiently high positive Möbius distribution to a single \(C_2\)-element. This happens at arbitrarily large distribution orders even for a fixed strong generator. The calculation also isolates the leading defect of a finite operator corrected by negative-coordinate distributions.

This is an obstruction to an uncorrected or finitely corrected quotient operation. It does not rule out a different construction of a Cartier operation with additional data from actual relations. In particular, it does not prove or disprove eventual vanishing of the [actual coordinate Frobenius tower](coordinate-frobenius-tower.md).

## The actual quotient

Let \(R\) be the supplied characteristic-zero DVR, \(\pi\) its uniformizer, and \(k\) its residue field of characteristic \(p\). Retain the selected strong-word model \(M=M_N\), its coordinate hull \(H\), and the integral quotient

\[
C_2(H)=\operatorname{span}_R\{a_{-j}b:j\ge2\},
\qquad A_H=H/C_2(H),
\qquad \overline A_H=A_H/\pi A_H.
\tag{1}
\]

The full negative-product definition in (1) is used throughout. Divided translations and positive Möbius distributions preserve \(H\): write

\[
T^{(r)}=\frac{L_{-1}^r}{r!},
\qquad E_r=\frac{L_1^r}{r!}.
\tag{2}
\]

These are actual integral operators supplied by the coordinate structure. The notation does not authorize division in a quotient. Creation gives \(T^{(r)}a=a_{-r-1}\mathbf1\), so \(T^{(r)}a\in C_2(H)\) whenever \(r\ge1\).

The [negative-coordinate character theorem](negative-coordinate-c2-character.md) proves that every negative distribution \(D\) preserves \(C_2(H)\) and acts on \(A_H\) by multiplication by \([D\mathbf1]\). Positive distributions behave differently, as the following exact identity shows.

## The Möbius coefficient

For homogeneous \(a\in H\) of weight \(h\), any \(b\in H\), and integers \(r\ge0\), \(j\ge1\), one has

\[
\boxed{
E_r(a_{-j}b)
=\sum_{u+v+q=r}
\binom{2h+j-2-u}{q}
(E_u a)_{q-j}E_v b.
}
\tag{3}
\]

All indices in the sum are nonnegative. Generalized integer binomial coefficients are used when necessary. The sum is finite, and every term is integral.

To derive (3), use the characteristic-zero Möbius covariance identity

\[
e^{tL_1}Y(a,z)b
=Y\left(e^{t(1-tz)L_1}(1-tz)^{-2L_0}a,
\frac{z}{1-tz}\right)e^{tL_1}b.
\tag{4}
\]

For homogeneous \(a\), the state in the right-hand field is
\(\sum_{u\ge0}t^u(1-tz)^{u-2h}E_u a\). In the term of mode index \(n\), the coordinate substitution contributes \(z^{-n-1}(1-tz)^{n+1}\). Extracting \(z^{j-1}\) puts \(n=q-j\); extracting \(t^r\) then gives (3). Thus the resulting equality uses only the actual divided operators and integer binomial coefficients. It holds in \(H\), since the original integral lattice embeds in its characteristic-zero scalar extension.

For a generator of \(C_2(H)\), so \(j\ge2\), the terms with \(q\le j-2\) remain in \(C_2(H)\). Therefore

\[
\boxed{
[E_r(a_{-j}b)]
=\sum_{\substack{u+v+q=r\\q\ge j-1}}
\binom{2h+j-2-u}{q}
[(E_u a)_{q-j}E_v b].
}
\tag{5}
\]

In particular, the defect is zero for \(r<j-1\). At the first possible escaping order, only one term remains:

\[
\boxed{
[E_{j-1}(a_{-j}b)]
=\binom{2h+j-2}{j-1}[a][b].
}
\tag{6}
\]

No quasiprimary assumption on \(a\) or \(b\) is needed. At this first order all positive descendants of either input still occur inside \(C_2(H)\).

## Recovery at arbitrarily high order

Fix a positive weight \(h\), and choose \(r=p^e>2h-1\). The integer binomial coefficient in (6), with \(j=r+1\), satisfies

\[
\binom{2h+r-1}{r}\equiv1\pmod p.
\tag{7}
\]

Indeed \(0\le2h-1<p^e\), so the base-\(p\) digits of the upper entry have a single additional digit one at place \(e\), with no carry from the lower positions. Equation (6) consequently gives the actual special-fiber identity

\[
\boxed{
\overline{[E_{p^e}(a_{-p^e-1}b)]}
=\overline{[a]}\,\overline{[b]}
\qquad(p^e>2h-1).
}
\tag{8}
\]

Taking \(b=\mathbf1\) proves

\[
\boxed{
E_{p^e}T^{(p^e)}a
\equiv a\pmod{C_2(H)+\pi H}
\qquad(p^e>2\operatorname{wt}(a)-1).
}
\tag{9}
\]

The argument uses every sufficiently large \(e\), not merely one selected distribution. In particular, if a fixed strong generator has nonzero class, its \(C_2\)-derivative witnesses a nonzero defect at arbitrarily high positive Hasse orders. A finite upper bound on generator weights cannot bound those orders.

Let \(K=C_2(H)+\pi H\). Equation (9) says that the image of
\(\sum_{r\ge0}E_r C_2(H)\) in \(H/K\) contains every positive-weight component. Consequently any submodule containing \(K\) and stable under all \(E_r\) contains every positive-weight state modulo \(\pi H\). Replacing \(C_2\) by its positive-Hasse-stable enlargement therefore removes precisely the positive-weight information under investigation. It cannot supply a descended action on the original quotient while retaining that information.

For the actual tower states \(q_{p^s}\in H_{2p^s}\), equation (9) gives, at both \(p=2\) and \(p=3\),

\[
\boxed{
E_{p^{s+2}}T^{(p^{s+2})}q_{p^s}
\equiv q_{p^s}\pmod K.
}
\tag{10}
\]

Here \(p^{s+2}>4p^s-1\), including the equality case before subtracting one when \(p=2\). Formula (10) applies whether the class survives or vanishes. If it survives, it is an explicit obstruction to descending that positive distribution. Thus the failure occurs at every potentially surviving height of the actual target's tower, not only in an auxiliary Virasoro example.

## The leading corrected-operator defect

Let

\[
P=\sum_{r=0}^{R_0}D_rE_r,
\qquad c_r=[D_r\mathbf1]\in A_H,
\tag{11}
\]

where the \(D_r\) are negative-coordinate distributions or finite linear combinations of them. Apply \(P\) to \(a_{-R_0-1}b\in C_2(H)\). All terms of order \(r<R_0\) remain in \(C_2(H)\) by (5), and the subsequent negative distribution preserves that submodule. Equations (6) and the negative multiplication action give

\[
\boxed{
[P(a_{-R_0-1}b)]
=\binom{2h+R_0-1}{R_0}c_{R_0}[a][b].
}
\tag{12}
\]

Hence lower positive-Hasse orders, even after negative-coordinate corrections, cannot cancel this leading defect. If its binomial coefficient and \(\overline c_{R_0}\) are units and \(\overline{[a][b]}\ne0\), then \(P\) does not descend to \(\overline A_H\).

This assertion has a necessary grading qualification. For an adjacent tower-weight map from \(2p^{s+1}\) to \(2p^s\), the Möbius order is \(R_0=2(p-1)p^s\). The witness \(T^{(R_0)}q_{p^s}\) lies in the exact source grade, and its coefficient in (12) is

\[
\binom{2(p+1)p^s-1}{2(p-1)p^s}
\equiv
\begin{cases}
2 & (p=3),\\
0 & (p=2)
\end{cases}
\pmod p.
\tag{13}
\]

Thus at three, restricting to these source and target weights does not remove the obstruction to a unit-leading Möbius-Hasse lift. The same witness does not rule out that particular weight restriction at two. Formula (12) also does not rule out corrections whose leading coefficient annihilates the target class, or operations outside the displayed finite operator form. A general impossibility statement about Cartier operations would exceed this calculation.

## Higher L2 distribution at three

When two is invertible in \(R\), the positive flow \(f_t(z)=z(1-2tz^2)^{-1/2}\) has integral coordinate coefficients. Hence \(F_r=L_2^r/r!\) is an actual integral positive distribution. Use the integral coordinate covariance of \(e^{tL_2}\), rather than dividing an ordinary iterated commutator relation by \(r!\).

For an input \(a_{-(2r+1)}b\), the output after \(F_r\) has weight \(h+\operatorname{wt}(b)\). A covariance term whose transformed first state has weight \(h-j\) and whose terminal state is \(F_vb\) can therefore use only mode index \(-j-2v-1\). All coefficients of those transformed states are integral by the positive-coordinate coaction. Every term with \(j+2v>0\) consequently lies in \(C_2(H)\). The remaining contribution is the original \((-1)\)-product, multiplied by the coefficient of \(t^rz^{2r}\) in the weight-preserving state factor \(f_t'(z)^h=(1-2tz^2)^{-3h/2}\). This gives the integral identity

\[
\boxed{
[F_r(a_{-(2r+1)}b)]
=2^r\binom{r-1+3h/2}{r}[a][b].
}
\tag{14}
\]

The coefficient is integral over \(\mathbb Z[1/2]\), so (14) is valid at three. One way to see the integrality is to read it as a coefficient of \((1-2t)^{-3h/2}\); for integral \(h\), this series has only powers of two in its coefficient denominators.

For the fixed conformal generator \(a=\omega\), one has \(h=2\). If \(r=3^e\), then

\[
2^r\binom{r+2}{2}\equiv-1\pmod3,
\qquad
\overline{[F_{3^e}(\omega_{-(2\cdot3^e+1)}b)]}
=-\overline{[\omega][b]}.
\tag{15}
\]

Thus the full positive \(L_2\)-Hasse family has defects at arbitrarily high orders even with the fixed weight-two input. This remains a separate issue from any descent available for the ordinary operator \(L_2\) on a further quotient.

## Consequence for the tower kernel

Let \(J_V\) denote the kernel of the actual map \(\Gamma_R(x)\to A_H\). An exact generic \(C_2\)-relation can be acted on by any integral coordinate distribution inside \(H\). Its right-hand side, however, need not remain a \(C_2\)-relation under a positive distribution: (5) gives the missing terms, and (9)–(10) show that they can contain any surviving positive-weight class, including every potentially surviving tower class.

The existing finite strong generating set therefore does not, by its weight bound alone, make positive covariance into a Cartier or Frobenius stability law for \(J_V\). Any successful such law must control the displayed escaping-mode terms using additional compatible information about the actual relation witnesses. Taking a positive-Hasse-stable closure or appending lower-order negative-coordinate corrections does not provide that control in the cases established above. The eventual membership \(q_{p^s}\in C_2(H)+\pi H\) remains open.
