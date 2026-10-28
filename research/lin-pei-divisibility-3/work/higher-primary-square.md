# A weight-six primary operation from the divided square

Research date: 2026-10-28. For odd \(n\), the actual self-OPE of the integral primary \(b=b_4(s)\) gives a further integral primary state

\[
\boxed{\mathfrak b_6(s)=2(n+1)\,\pi_6(b_1b)\in S_6\cap\mathcal P_6.}
\tag{1}
\]

Here \(\pi_r\) is the characteristic-zero projection onto Virasoro primaries of weight \(r\); the projection is not assumed integral. The source-specific norm and product divisibility proved below make the normalized operation (1) integral. Its full trace satisfies

\[
F_{\mathfrak b_6(s)}
\equiv-(\theta+n)F_{\pi_4(b_3b)}
\pmod{2R((q))}.
\tag{2}
\]

The middle primary \(\pi_4(b_3b)\) is itself integral on this source. Thus the next even operation has a genuine primary lift, with all Virasoro descendants retained. It does not force the surviving critical constant to vanish. An accompanying integral descendant calculation shows explicitly why the second Serre derivative's apparent factor of one half is canceled by a coordinate contact.

These are author derivations awaiting independent review. The [entry](../ENTRY.md) was reread in full. The existing \(b_4\) theorem is an input; no unchanged result was re-audited and no VOA family was scanned.

## Scope and retained source

Let \(V\) be an eligible arithmetic representative of the original character, and let \(S\) be its conformal seed over a DVR \(R\) above two, as supplied by the [global model theorem](conformal-dvr-seed.md#global-model-over-a-number-field). Put \(c=24n\), \(D=\dim V_n\), \(T=L_{-1}\), and

\[
F_v(q)=\operatorname{Tr}_V o(v)q^{L_0-n},
\qquad \theta=q\frac{d}{dq}.
\tag{3}
\]

Keep the original seed, including its possibly nonperfect pairing. Its divided translations are integral.

Take

\[
s\in S_2\cap\ker L_1,\qquad b=b_4(s)\in S_4\cap\mathcal P_4.
\tag{4}
\]

The diagonal construction of \(b_4\) in [the preceding note](marked-quadratic-relation.md#an-integral-divided-primary-operation) requires that \(s\) be quasiprimary. The assumption \(V_1=0\) makes every \(s\in S_2\) satisfy this condition, but the calculation below applies to the displayed domain in general. In particular, no non-diagonal identity \(a_2b=0\) for distinct weight-two states is used.

For the source states

\[
g=s_1s,\qquad h=B(\omega,s),\qquad z=B(s,s),
\qquad
U=L_{-2}^2\mathbf1,\quad W=L_{-4}\mathbf1,
\]

the accepted \(b_4\) congruence and trace identity are

\[
b\equiv-L_{-2}g+(h^2+z)(U+W)\pmod{2S_4},
\qquad
F_b\equiv-(\theta+n)F_g\pmod{2R((q))}.
\tag{5}
\]

The second formula makes \(F_b\) supported modulo two only in odd physical grades. It does not remove its critical coefficient when \(n\) is odd.

## Two divisibilities of the actual next-square source

Write

\[
x=B(b,b),\qquad g_2=b_5b,\qquad
g_4=b_3b,\qquad g_6=b_1b.
\tag{6}
\]

The marked \(b_4\) source gives

\[
\boxed{x\in4R,\qquad g_2\in2S_2.}
\tag{7}
\]

These statements use the actual OPE, not a general claim about an integral primary.

For the norm, write \(v=-L_{-2}g+(h^2+z)(U+W)\), so \(b-v\in2S_4\). Integrality of \(B\) gives \(B(b,b)\equiv B(v,v)\pmod{4R}\). Since \(L_1g=0\), \(L_2g=2z\mathbf1\), and \(B(\omega,g)=2z\),

\[
\begin{aligned}
B(L_{-2}g,L_{-2}g)
&=(8+12n)B(g,g)+4z^2\in4R,\\
B(L_{-2}g,U+W)&=4z(12n+7)\in4R,\\
B(U+W,U+W)&=72n(4n+5)\in8R.
\end{aligned}
\tag{8}
\]

Thus \(B(v,v)\in4R\), proving the first assertion.

For the second, primarity of \(b\) gives

\[
[b_5,L_{-2}]=8b_3,\qquad
b_5g=0,\qquad b_5U=b_5W=0.
\tag{9}
\]

The scalar \(b_5g\) vanishes by invariant adjointness: its vacuum pairing is the pairing of \(g\) with \(b_1\mathbf1=0\). The other two vanish by commuting the positive \(b\)-mode through their Virasoro creation operators. Apply \(b_5\) to the first congruence in (5). Its error remains in \(2S\), and its leading term is \(-8b_3g\). Hence \(b_5b\in2S_2\).

Self-skew symmetry also gives \(b_6b=0\), regardless of whether \(V_1\) vanishes: \(2b_6b=T(b_7b)=0\). There is therefore no omitted weight-one output in the diagonal square.

## The integral middle primary

Put

\[
u=g_2-\frac{8x}{c}\omega
=g_2-\frac{x}{3n}\omega.
\tag{10}
\]

Then \(u\in\mathcal P_2\). For odd \(n\), (7) gives \(u\in2S_2\).

The exact primary component of \(g_4\) is

\[
\boxed{
\begin{aligned}
v=\pi_4(g_4)={}&g_4
-\frac{42L_{-2}+\tfrac34(c-8)T^2}{5c+44}\,u\\
&-x\left(
\frac{168}{c(5c+22)}U
+\frac{12(c-4)}{c(5c+22)}W
\right).
\end{aligned}
}
\tag{11}
\]

For example, its positive-mode source is

\[
L_1g_4=\frac32Tg_2,\quad
L_2g_4=6g_2,\quad
L_3g_4=0,\quad
L_4g_4=12x\mathbf1.
\]

The same level-two and vacuum descendant matrices used in the preceding weight-four calculation give (11), with these different source coefficients.

At \(c=24n\), the descendant coefficients in (11) are

\[
\frac{21}{2(30n+11)},\quad
\frac{3(3n-1)}{2(30n+11)},\quad
\frac7{2n(60n+11)},\quad
\frac{6n-1}{n(60n+11)}.
\tag{12}
\]

For odd \(n\), their factors of two are canceled by \(u\in2S_2\) and \(x\in4R\). Hence

\[
\boxed{v\in S_4\cap\mathcal P_4\qquad(n\ \text{odd}).}
\tag{13}
\]

More precisely,

\[
v\equiv g_4-L_{-2}(g_2/2)\pmod{2S_4}.
\tag{14}
\]

Here \(T^2=2T^{[2]}\) removes the derivative term modulo two, and \(u/2-g_2/2=-x\omega/(6n)\) is even.

## The complete weight-six primary projection

The actual primary \(w=\pi_6(g_6)\) is given by

\[
\boxed{
w=g_6-\mathcal D_{4,2}v-\mathcal D_{2,4}u
-x\mathcal D_{0,6}\mathbf1.
}
\tag{15}
\]

All operators in (15) are specified below. In particular,

\[
\mathcal D_{4,2}
=\frac{28}{3(c+24)}L_{-2}
+\frac{5c+64}{36(c+24)}T^2.
\tag{16}
\]

This coefficient is fixed by the actual primary source. The Gram matrix on \(L_{-2}v,T^2v\), divided by \(B(v,v)\) when that scalar is nonzero or interpreted universally, is

\[
\begin{pmatrix}16+c/2&24\\24&144\end{pmatrix},
\qquad \det=72(c+24),
\]

and the source vector is \((8,20)^{\mathsf T}\). Multiplication by its inverse gives (16). This is a state relation and remains valid when an individual \(v\) is isotropic.

For the next block, set

\[
\Delta_2=(c+15)(5c+44)(35c-34).
\]

The operator \(\mathcal D_{2,4}\) is the sum of the following words with their displayed coefficients:

| Word | Coefficient |
| --- | --- |
| \(L_{-4}\) | \((440c^2+2537c-18258)/\Delta_2\) |
| \(L_{-3}T\) | \(5(295c^2+3886c+6144)/(4\Delta_2)\) |
| \(L_{-2}^2\) | \(180(36c+13)/\Delta_2\) |
| \(L_{-2}T^2\) | \((440c^2-1351c-19662)/(2\Delta_2)\) |
| \(T^4\) | \((25c^3-940c^2-8798c+35844)/(24\Delta_2)\) |

For the vacuum block, set

\[
\Delta_0=c(2c-1)(5c+22)(7c+68).
\]

The operator \(\mathcal D_{0,6}\) is:

| Word | Coefficient |
| --- | --- |
| \(L_{-6}\) | \(16(5c^3+5c^2-764c-116)/\Delta_0\) |
| \(L_{-4}L_{-2}\) | \(8(176c^2+117c-2528)/\Delta_0\) |
| \(L_{-3}^2\) | \(2(295c^2+2592c+2048)/\Delta_0\) |
| \(L_{-2}^3\) | \(96(72c+13)/\Delta_0\) |

Here is a finite derivation of the entire block formula. For a primary of weight \(H=4\), the positive action on the diagonal OPE coefficient of total weight \(N\) is

\[
L_m(b_{7-N}b)
=\bigl(N+(m-1)H-m\bigr)b_{7-N+m}b.
\tag{17}
\]

In particular,

\[
\begin{aligned}
L_1g_6&=\frac52Tg_4-\frac5{24}T^3g_2,&
L_2g_6&=8g_4,\\
L_3g_6&=\frac{11}2Tg_2,&
L_4g_6&=14g_2,\\
L_5g_6&=0,& L_6g_6&=20x\mathbf1.
\end{aligned}
\tag{18}
\]

For a Virasoro descendant basis \(L_{-\lambda}\) above a primary of weight \(h\), let \(G_{h,d}\) be its level-\(d\) Shapovalov matrix. Repeated application of (17) gives the source column with entries

\[
\gamma_\lambda
=\prod_i\left(N_i+3m_i-4\right),
\qquad
N_1=h+d,\quad N_{i+1}=N_i-m_i,
\tag{19}
\]

where \(m_i\) are the successive positive modes adjoint to the negative word. The coefficients are the exact solutions of \(G_{h,d}\alpha=\gamma\). In the vacuum block use partitions with parts at least two. Solving at \((h,d)=(4,2),(2,4),(0,6)\) gives (16) and the two tables. Substitution kills every positive mode in (18). All odd primary channels of a diagonal product vanish by self-skew symmetry, since they are total derivatives in characteristic zero. Thus (15) retains every possible descendant channel.

The finite symbolic calculation for these new blocks used the Virasoro commutator and checked \(G\alpha=\gamma\); it did not test a family of VOAs or assume an integral primary projector.

## Integral normalization and trace of the next operation

Assume \(n\) is odd. In (16), substitution of \(c=24n\) gives

\[
\mathcal D_{4,2}
=\frac7{18(n+1)}L_{-2}
+\frac{15n+8}{108(n+1)}T^2.
\tag{20}
\]

Thus the source contains an actual \(n+1\) denominator before normalization. The proposed operation (1) cancels it exactly:

\[
2(n+1)\mathcal D_{4,2}v
=\frac79L_{-2}v+\frac{15n+8}{27}T^{[2]}v.
\tag{21}
\]

Both coefficients are integral dyadic units.

The other blocks have a different arithmetic cost. In \(\mathcal D_{2,4}\), the valuations of the five displayed coefficients at odd \(n\) are respectively

\[
-2,\ -1,\ -1,\ -3,\ -4.
\tag{22}
\]

These are rational two-adic valuations; ramification multiplies them by \(v_\pi(2)\). The factors \(u\in2S_2\), \(T^2=2T^{[2]}\), and \(T^4=24T^{[4]}\) imply

\[
\mathcal D_{2,4}u\in\tfrac12 S_6.
\]

Since \(n+1\) is even,

\[
2(n+1)\mathcal D_{2,4}u\in2S_6.
\tag{23}
\]

For the vacuum block, the four coefficient valuations are \(0,0,1,-1\), respectively. Together with \(x\in4R\), they give \(x\mathcal D_{0,6}\mathbf1\in2S_6\). These exact valuations follow by substituting \(c=24n\) in the displayed polynomials; every remaining denominator factor is odd.

Equations (15), (21), and (23) prove integrality of \(\mathfrak b_6=2(n+1)w\). They also prove its complete source reduction

\[
\boxed{
\mathfrak b_6(s)
\equiv-L_{-2}v-T^{[2]}v
\pmod{2S_6}.
}
\tag{24}
\]

For a primary \(v\) of weight four, ordinary normal ordering gives

\[
F_{L_{-2}v}
=\left(\theta+n+\frac{13}{3}-\frac{E_2}{3}\right)F_v,
\qquad
F_{T^{[2]}v}=10F_v.
\]

Reduction of (24) therefore gives (2). In particular \(\mathfrak b_6\) has even trace in even physical grade. The operation is a characteristic-zero primary, unlike a descendant that becomes primary only after reduction.

At the critical grade, (14) also gives

\[
\boxed{
\operatorname{Tr}_{V_n}o(\mathfrak b_6(s))
\equiv\operatorname{Tr}_{V_n}o(v)
\equiv\operatorname{Tr}_{V_n}o(b_3b)
\pmod{2R}
\qquad(n\ \text{odd}).
}
\tag{25}
\]

For the second congruence, \(q=g_2/2\) is integral and quasiprimary, with \(L_2q=2x\mathbf1\). Its stress descendant has critical trace congruent to \(n\operatorname{Tr}_{V_n}o(q)\) modulo two. The complete critical trace formula gives \(\operatorname{Tr}_{V_n}o(q)=Dx/6\in2R\), since \(x\in4R\) and \(n\) is odd. Thus the descendant removed in (14) has even critical trace.

As holomorphic primary one-point functions, write

\[
F_v=E_4P(j),\qquad
F_{\mathfrak b_6}=E_6Q(j),
\qquad P,Q\in R[j].
\tag{25a}
\]

When \(V_1=0\), both polynomial degrees are at most \(n-2\), since the vacuum and weight-one traces vanish. With currents present, the general bound is \(n-1\). These statements follow from the usual one-point modularity and the required zeros at the elliptic points; integrality of the polynomial coefficients follows successively from the unit leading \(q\)-coefficients of \(E_4,E_6,j\).

The source congruence (2), together with \(E_4\equiv E_6\equiv1\), \(\theta E_4\equiv0\), and \(\theta j\equiv j\pmod2\), gives the explicit polynomial relation

\[
\boxed{Q(j)\equiv jP'(j)+nP(j)\pmod{2R[j]}.}
\tag{25b}
\]

For odd \(n\), \(Q(0)\equiv P(0)\). The \(q\)-constant also agrees directly by taking the constant term of (2), since \(\operatorname{CT}(\theta F_v)=0\). Thus the actual primary lift transfers the surviving constant of the middle primary \(v=\pi_4(b_3b)\) to a weight-six primary modular function; it does not kill that coefficient. The input here is \(v\), not the original \(b=b_4(s)\), whose trace is a different quantity.

## The integral descendant chain and its half-contact

There is a complementary calculation valid for every integral weight-four primary \(b\), independently of the source restrictions (7). Define

\[
Q_6=L_{-2}b-\frac13T^{[2]}b,\qquad
Q_8=L_{-2}Q_6-\frac3{13}T^{[2]}Q_6.
\tag{26}
\]

Both states are integral and quasiprimary. The first has

\[
L_2Q_6=12(n+1)b,\qquad L_mQ_6=0\quad(m\geq3).
\tag{27}
\]

For the second, with \(k=12(n+1)\),

\[
\begin{aligned}
L_2Q_8&=\frac{6(52n+69)}{13}Q_6
+\frac{8(n+1)}{13}T^2b,\\
L_3Q_8&=-\frac{12k}{13}Tb,\qquad
L_4Q_8=\frac{48k}{13}b,\qquad
L_mQ_8=0\quad(m\geq5).
\end{aligned}
\tag{28}
\]

Hence both become primary modulo two, although they are descendants in characteristic zero.

The exact trace relations are

\[
\boxed{
\begin{aligned}
F_{Q_6}
&=\left(\theta+n+1-\frac{E_2}{3}\right)F_b,\\
F_{Q_8}
&=\left(\theta+n+\frac{43}{26}-\frac{E_2}{2}\right)F_{Q_6}\\
&\quad+\frac{12(n+1)}{720}(E_4+10E_2-11)F_b.
\end{aligned}
}
\tag{29}
\]

For completeness, if a quasiprimary state \(v\) of weight \(k_0\) satisfies \(L_2v=\kappa b\) and all higher positive modes vanish, stress-tensor normal ordering gives

\[
F_{L_{-2}v}
=\left(\theta+n+\frac{13k_0}{12}
-\frac{k_0E_2}{12}\right)F_v
+\frac{\kappa}{720}(E_4+10E_2-11)F_b.
\]

This gives (29) after taking the traces of the divided-translation terms. It retains the lower-state correction from (27).

The apparently nonintegral coefficient in the second line of (29) is

\[
\frac{43}{26}-\frac{E_2}{2}
=\frac{15}{13}
+12\sum_{r\geq1}\sigma_1(r)q^r\in R[[q]].
\tag{30}
\]

The half in the second Serre derivative is canceled by the actual ordinary-coordinate contact \(43/26\). It cannot be isolated as an integrality condition on the constant of \(F_b\).

When \(b=b_4(s)\), (5) implies

\[
F_{Q_6}\equiv F_b,\qquad F_{Q_8}\equiv0\pmod{2R((q))}.
\tag{31}
\]

Indeed \(F_{Q_6}\equiv(\theta+n)F_b\), and \(F_b\) has only odd physical grades. The next factor is \(\theta+n+1\), which kills that parity support. This vanishing is a precise descendant relation, not vanishing of \(F_b\) itself.

## Coefficient artifact

The [coefficient script](primary-square-coefficient.py) and its [saved JSON table](primary-square-coefficient.json) retain the exact descendant-block calculation. Each record gives the primary weight, descendant level, ordered partition basis, and rational coefficient vector solving the corresponding Gram system. The additional weight-eight records retain exploratory projection data; they do not assert a complete integral normalization at weight eight.

From the repository root, reproduce the table with:

```sh
uv run research/lin-pei-divisibility-3/work/primary-square-coefficient.py
```

The script declares Python `>=3.10` and the pinned dependency `sympy==1.14.0` in its inline script metadata. It writes `primary-square-coefficient.json` beside itself, checks each Gram matrix is symmetric, and checks each solved residual is exactly zero.

## Remaining source constraint

The new primary operation (1) and complete projection (15) retain the actual \(b_4\) self-OPE. Its middle product \(b_3b\) is also the contact in the [restricted zero-mode square considered by the parent branch](higher-primary-marked-relation.md). No lower output is discarded when comparing these constructions.

What is still missing is a relation controlling the critical constant of \(F_b\) or of the middle primary \(v\). Equation (25) places the latter trace inside a genuine integral weight-six primary operation, but holomorphic weight-six modularity still permits a constant. The integral descendant chain shows why the naive next Serre derivative does not remove it. The weight-eight primary projection contains further actual descendant blocks; no complete integral normalization with a new constraint on the surviving constant has been established here.
