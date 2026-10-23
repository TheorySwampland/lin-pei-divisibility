# Common stress flow defect

Author derivation, 2026-10-23, from clean `9e0a74f`; the [research entry](../ENTRY.md) was reread in full. This note tests two specified common cofinal probe families against the simultaneous first inhomogeneous Virasoro Ward system. Both families fail a fixed genuine global current/input equation. These are defects of the candidate families, not finite incompatibility certificates for the full module \(H_I\). The complete all-input stress system is the [three-generator relation](simultaneous-virasoro-relation.md); the individual endpoint repairs were established in [the preceding tail construction](ternary-stress-tail-repair.md).

Work above three, with \(\kappa=12n\), \(\nu=n/12\), and \(3\nmid n\). Put

\[
w_m=L_{-2}^m\mathbf1/m!\in A,
\qquad a=\omega/\kappa\in U.
\]

All probe pairings below are taken after the actual translation transport \(\Xi_P\). Its normalizers equal one modulo three, so the coefficientwise finite notation \((e^T b)_P\) computes the same linking values. Since the probes lie in \(\nu I/A\), changing an integral numerator by \(3A\) changes the displayed linking values by an integer. No exponential is applied to an uncontrolled product completion.


## Actual common completed functionals

The cofinal families below define actual elements of the completed allowed module, not only compatible values on the displayed stress tests. Put \(K=\nu I/A\), with linking dual \(K^\vee=U/(A+3U)\). For a fixed finite state input \(u\in U\), define

\[
\Phi_u(s)=B(e^T u,\exp(sL_{-2})\mathbf1),
\]

coefficientwise by conformal weight. The actual positive-coordinate covariance expresses this as the vacuum component of the positive-coordinate transform of \(u\), using the centered normalized coordinate

\[
\gamma_s(t)=\frac{f_s(1+t)-f_s(1)}{f_s'(1)}
=(1-2s)\left[(1+t)
\left(1-\frac{2s}{1-2s}(2t+t^2)\right)^{-1/2}-1\right].
\tag{C1}
\]

Every finite jet of \(\gamma_s\) lies in \(\mathbb Z[1/2,s,(1-2s)^{-1}]\). The output scaling has no effect on the vacuum component. Since a finite input uses only finitely many positive coordinate distributions and these preserve \(U\),

\[
\boxed{\Phi_u(s)\in S[s,(1-2s)^{-1}].}
\tag{C2}
\]

The same statement holds for the two probe generating functions. The finite Baker–Campbell–Hausdorff identities give

\[
\begin{aligned}
F_u^{(1)}(s)
&=B(e^T u,T\exp(sL_{-2})\mathbf1)
=\Phi_{(L_1+2L_0+T)u}(s),\\
F_u^{(3)}(s)
&=B(e^T u,L_{-3}\exp(sL_{-2})\mathbf1)\\
&=\Phi_{(L_3+4L_2+6L_1+4L_0+T)u}(s).
\end{aligned}
\tag{C3}
\]

Again every coefficient is finite. No exponential is evaluated on a completed input.

For \(F(s)\in S[s,(1-2s)^{-1}]\), decompose it into a polynomial and finitely many terms \(a_d(1-2s)^{-d}\). Reduce coefficients modulo three. For \(j=1,3\), let \(\ell_r=(3^r-j)/2\), with sign \(\sigma_{1,r}=(-1)^{r+1}\) and \(\sigma_{3,r}=(-1)^r\). Then

\[
\sigma_{j,r}2^{\ell_r}=-1\pmod3,
\qquad
\ell_r\longrightarrow-j/2\quad\text{three-adically}.
\]

The polynomial part eventually contributes zero. Every fixed binomial coefficient stabilizes, giving

\[
\boxed{
\lim_r\sigma_{j,r}[s^{\ell_r}]F(s)
=-\sum_{d\ge1}a_d(-1)^{d-1}\binom{j/2}{d-1}\pmod{3S}.
}
\tag{C4}
\]

For an elementary coefficient justification, choose \(3^a>d\). Modulo three, the first \(d\) coefficients of \((1+t)^\ell\) depend only on \(\ell\bmod3^a\). The half-integral exponent on the right has coefficients in \(\mathbb Z[1/2]\), so (C4) does not need completion of the base DVR. Equivalently, the common limit is the finite residue

\[
-\operatorname{Res}_{v=0}
F((1-v)/2)(1-v)^{j/2}\,dv\pmod{3S}.
\tag{C5}
\]

For the finite linking carrier, \(\Xi_P\) has all normalizers equal to one modulo three. Therefore the actual pairings of the normalized probes with every finite input stabilize by (C2)–(C4), not just those with the selected endpoints. The limit kills \(A+3U\), because every probe lies in \(K_P\). The linking duality supplies two definite completed vectors

\[
\boxed{k^{(1)},k^{(3)}\in\widehat K.}
\tag{C6}
\]

They are invariant under every formal translation distribution. For each finite weight range, a sufficiently high probe reconstructs a partial invariant by the accepted inverse-limit formula. Its stabilized components consequently satisfy every fixed finite set of distribution equations. This proves the assertion on the whole completion.

In particular, the calculations below test two actual common completed functionals. There is no independent choice of a correction for each current. The revised vector also has zero conformal weight-two component: pairing its transported conformal line with \(L_{-3}w_{(P-3)/2}\) introduces the factor \(P+3\), which is divisible by three. This agrees with one low feature of a top-minus-physical trace proposal, but does not identify the two constructions; the higher-pole defect below prevents that identification from being used as a Ward proof.

## Common two-point kernel

Write

\[
f_s(z)=z(1-2sz^2)^{-1/2},
\qquad
K_s(z,w)=\frac{f_s'(z)^2f_s'(w)^2}
 {(f_s(z)-f_s(w))^4}.
\tag{1}
\]

This is the coefficient linear in \(\kappa\) in the connected two-stress pairing against \(\exp(sL_{-2})\mathbf1\). Inserting \(L_{-j}\) on the probe applies the ordinary Virasoro covariance operator

\[
D_j=z^{j+1}\partial_z+2(j+1)z^j
+w^{j+1}\partial_w+2(j+1)w^j
\tag{2}
\]

to that connected coefficient. For \(j=3\), the scalar commutator anomaly is \(4\kappa z\) on a single stress field. In a two-stress pairing it is multiplied by a one-point expectation of order \(\kappa\), hence contributes only order \(\kappa^2\). Such terms vanish in the linking pairing with input \(\omega/\kappa\), because \(\nu\kappa=n^2\in S\).

The coefficient for \(L_{-b}\omega\) is the nonnegative jet
\([u^{b-2}v^0]D_jK_s(1+u,1+v)\). Ordered diagonal poles have no such nonnegative jets. The formulas below in fact become regular at \(u=v=0\) at the selected cofinal flow coefficients.

The one-point kernel divided by \(\kappa\) is

\[
A_s(z)=\frac{s(1-sz^2)}{(1-2sz^2)^2},
\qquad
[s^m]A_s(z)=(m+1)2^{m-2}z^{2m-2}\quad(m\ge1).
\tag{3}
\]

## The original translation probe has the wrong sign

For \(P=3^r\), set \(m=(P-1)/2\), and consider

\[
k_P=(-1)^{r+1}\nu Tw_m.
\tag{4}
\]

Let \(\mathcal C_1\sum a_ms^m=\sum a_{3m+1}s^m\). The connected jets of \(D_1K_s\), reduced modulo three, satisfy

\[
\begin{aligned}
\mathcal C_1 F_{L_{-2}\omega}&=0,&
\mathcal C_1 F_{L_{-4}\omega}&=0,\\
\mathcal C_1 F_{L_{-3}\omega}&=\frac{s}{(1+s)^2},&
\mathcal C_1^2F_{L_{-3}\omega}&=\frac1{1+s}.
\end{aligned}
\tag{5}
\]

These follow directly from the already derived Cartier kernel

\[
\mathcal C_1D_1K_s
=\frac{(z-w)A^2B^2(zA+wB)}{z^3A-w^3B},
\quad A=(1+sz^6)^{-1/2},\quad B=(1+sw^6)^{-1/2}.
\]

For example, after \(z=1+u,w=1+v\), every denominator and every \(A,B\) factor depends only on \(u^3,v^3\). The residue class for the \(u^1v^0\) jet leaves \((A+B)A^2B^2\), and its constant quotient jet is \(s/(1+s)^2\); the \(u^0v^0\) and \(u^2v^0\) jets vanish.

The single-state contribution is

\[
F_{T\omega,m}=(2m-1)(m+1)^2 2^{m-1}
\equiv(-1)^{r+1}\pmod3.
\tag{6}
\]

The primal nodal currents on \(a\) are

\[
R_{x,0}a=\kappa^{-1}(L_{-3}+2L_{-2}+T)\omega,
\quad
R_{y,0}a=-\kappa^{-1}(L_{-4}+3L_{-3}+3L_{-2}+T)\omega.
\]

Equations (5)–(6) give, for all \(r\ge2\),

\[
\langle\Xi_P R_{x,0}a,k_P\rangle=0,
\qquad
\boxed{\langle\Xi_P R_{y,0}a,k_P\rangle=-\nu.}
\tag{7}
\]

But \(B(R_{y,2}a,v_\nu)=+\nu\). Thus every limit of this common normalized family fails the \(y\)-current equation, even though it gives the desired value \(-\nu\) on \(S_2\).

## The revised probe has an exact cofinal kernel

Now set

\[
P=3^r,\qquad m=(P-3)/2,\qquad
q_P=(-1)^r\nu L_{-3}w_m.
\tag{8}
\]

The state \(L_{-3}w_m\) belongs to \(I\): the actual Frobenius quotient \(A/I\) has zero ordinary conformal field, so each ordinary \(L_j\) acts as zero there. Its grade is exactly \(P\).

For every \(r\ge2\), put \(\alpha=(-1)^{r+1}=(-1)^m\). There is an exact characteristic-three identity

\[
\boxed{
[s^m]D_3K_s(z,w)
=\frac{\alpha(z^{P-1}+w^{P-1})
-z^3w^3(z^2+w^2)^{m-2}}{(z+w)^3}.
}
\tag{9}
\]

Here is a direct derivation. In characteristic three put \(a=1+sz^2\), \(b=1+sw^2\), and \(h=z^2+w^2\), \(d=z^2-w^2\). Rationalizing the square roots in (1) yields

\[
K_s=
\frac{z^4b/a+w^4a/b+zw(h-sz^2w^2)(ab)^{-1/2}}{d^4}.
\tag{10}
\]

The ternary digits of \(m\) are zero followed by \(r-1\) ones. Since

\[
(1+t)^{-1/2}=\prod_{i\ge0}(1+t^{3^i})\quad\text{in characteristic three},
\]

coefficient extraction gives

\[
[s^m](ab)^{-1/2}=h^m,
\qquad
[s^{m-1}](ab)^{-1/2}=z^2w^2h^{m-3}.
\tag{11}
\]

The rational terms of (10) have coefficient
\(\alpha d(z^{P-1}-w^{P-1})\), while
\(h^4-z^4w^4=d^2(z^4+w^4)\). Consequently

\[
[s^m]K_s
=\alpha\frac{z^{P-1}-w^{P-1}}{d^3}
+\frac{zw(z^4+w^4)h^{m-3}}{d^2}.
\tag{12}
\]

Apply \(D_3=z^4\partial_z+2z^3+w^4\partial_w+2w^3\). Derivatives of \(d^3\) and \(h^{m-3}\) vanish. The first summand becomes
\(\alpha(z^{P-1}+w^{P-1})/(z+w)^3\). The second becomes
\(-z^3w^3h^{m-2}/(z+w)^3\), proving (9).

The one-point coefficient for the revised probe, for \(m\ge1\), is

\[
[s^m](z^4\partial_z+8z^3)A_s(z)
=(m+3)(m+1)2^{m-1}z^{2m+1}.
\tag{13}
\]

It is zero modulo three because \(3\mid m\). All of its jets vanish too. The one-point commutator anomaly is supported at \(m=0\), and hence is irrelevant here. Thus (9) is the entire linking evaluation on every nodal current applied to \(\omega/\kappa\).

## The fixed-jet limit is a common algebraic functional

At \(z=1+u,w=1+v\), let

\[
g(z,w)=(-z^2-w^2)^{1/2},\qquad g(1,1)=1.
\]

Since \(g^P=1+O((u,v)^P)\), equation (9), multiplied by \((-1)^r\), stabilizes in every fixed jet to

\[
\boxed{
\mathcal H(z,w)=
\frac{-z^{-1}-w^{-1}+z^3w^3g(z,w)^{-7}}{(z+w)^3}.
}
\tag{14}
\]

Indeed \(z^{P-1}=z^{-1}+O(u^P)\), and
\(\alpha(z^2+w^2)^{m-2}=g^{-7}+O((u,v)^P)\). The denominator \((z+w)^3\) is a unit at \((1,1)\).

Therefore this is one common cofinal functional on every fixed nodal-current boundary with input \(a\). If \(v_f(u)=(1+u)f_0(1+u)\), then

\[
\lim_r\langle\Xi_{3^r}(R_{f,0}a),q_{3^r}\rangle
=\nu\operatorname{Res}_{u=0}v_f(u)\mathcal H(1+u,1)\,du.
\tag{15}
\]

This formula retains the input and the global current together. It does not assign independent functionals to separate endpoints.

The beginning of the required single-variable series is

\[
\mathcal H(1+u,1)
=1+u+2u^2+2u^3+u^4+2u^5+u^9+O(u^{11}).
\tag{16}
\]

It follows either directly from (14), using
\(g(1+u,1)^2=1+u-u^2\), or from (9) at any \(P>10\).

## A genuine global current detects the defect

Take \(f=x^4y\), a member of the integral affine Tate basis. At the node

\[
x_0=\frac z{u^2},\qquad y_0=-\frac{z^2}{u^3},
\qquad v_{f,0}=zf_0=-\frac{z^7}{u^{11}}.
\]

Its endpoint is the fixed finite state

\[
R_{f,0}a=-\kappa^{-1}\sum_{j=0}^7\binom7jL_{j-12}\omega.
\tag{17}
\]

Equations (15)–(16) give

\[
\begin{aligned}
\nu\operatorname{Res}v_{f,0}\mathcal H\,du
&=-\nu[u^{10}](1+u)^7\mathcal H(1+u,1)\\
&=-\nu(0+1+2\cdot0+2\cdot0+1+2)\\
&=2\nu=-\nu\pmod S.
\end{aligned}
\tag{18}
\]

This holds already for every \(P=3^r\) with \(r\ge3\), not merely along an unspecified subsequence.

Its actual prescribed source is zero. Indeed the Tate expansions modulo three are

\[
x_1=u^2/z,\quad x_2=-u^4/z^2,
\qquad y_1=u/z,\quad y_2=u^3/z.
\]

Since \(\binom42=0\) modulo three,

\[
[Q^2](zx^4y)
\equiv 2z^4u^{-5}+z^2u^{-3}\pmod3.
\tag{19}
\]

Its coefficient of \(u^3\) is zero. The exact coefficient vanishes as well: before reduction, the four product-rule terms for \([Q^2](zx^4y)\) have Laurent degree at most zero. As \(L_2\omega=\kappa\mathbf1\), this says

\[
\boxed{B(R_{x^4y,2}a,v_\nu)=0.}
\tag{20}
\]

The values (18) and (20) are incompatible for this common candidate family with \(h(Q)=Q^2k^{(3)}\) and \(h_0=h_1=0\). Every completion point obtained from the normalized probes (8) has the same defect. The low tests \(x,y,x^2,xy\) do not see it: (15) gives respectively \(0,+\nu,0,+\nu\), and the selected \(S_2\) value is \(-\nu\).

The calculation does not rule out a different common functional, a linear combination of other actual cofinal probe families, or the larger \(L/A\) part of \(H_I\). A finite incompatibility for the original problem would require a relation killed in the actual translation direct limit with nonzero prescribed vacuum source; no such relation is asserted here.


## The defect lies in the three-generator current algebra

The current \(x^4y\) is not an additional independent generator. This can be seen by an explicit finite Lie expression, valid on the full Tate curve. Put \(\delta=z\partial_z\), and use the coefficient bracket

\[
\{f,g\}=g\delta f-f\delta g.
\]

It is the bracket of the actual stress residue operators; the global central residue vanishes. The Tate identities are

\[
\delta x=2y+x,\qquad
\delta y=3x^2-y+a_4,\qquad
 y^2+xy=x^3+a_4x+a_6.
\]

They give, successively,

\[
\begin{aligned}
y&=(\delta x-x)/2,\\
xy&=(\delta(x^2)-2x^2)/4,\\
x^3&=-\{x,y\}+a_4x+2a_6,\\
x^5&=-\{x^2,xy\}+a_4x^3+2a_6x^2,\\
x^4y&=(\delta(x^5)-5x^5)/10.
\end{aligned}
\tag{21}
\]

The denominators \(2,4,10\) are units above three, and \(\delta f=\{f,1\}\). Thus every operator in (17) belongs to the Lie algebra generated by the actual holomorphic current and the \(x,x^2\) currents. A vector annihilated by those generators on all actual inputs would necessarily satisfy the \(x^4y\) equation as well. The failure found here therefore detects a failure of at least one generator equation on a higher actual input; it is not an artifact of testing an unrelated extra current.

## Their span cannot repair this defect

Let \(\ell_T\) and \(\ell_3\) be the linking functionals of the actual completed vectors \(k^{(1)}\) and \(k^{(3)}\) constructed above. On the same three fixed endpoints their known values are

\[
\begin{array}{c|cc|c}
&\ell_T&\ell_3&\text{required source}\\ \hline
S_2&-\nu&-\nu&-\nu\\
R_{y,0}a&-\nu&+\nu&+\nu\\
R_{x^4y,0}a&\text{not needed}&-\nu&0.
\end{array}
\]

For an \(S\)-linear combination \(A\ell_T+B\ell_3\), the first two rows force
\(A+B=1\) and \(-A+B=1\) in \(S/3S\). Hence \(A=0\), \(B=1\), and the last row still fails. Thus this entire two-family span fails the simultaneous system with \(h_0=h_1=0\). This remains a restriction on the displayed span, not a nonexistence result in the full completion.
