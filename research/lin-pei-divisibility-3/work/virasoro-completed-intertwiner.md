# A nonlocal Möbius completion of the charged intertwiner

Research date: 2026-10-28. The actual \(C_4\times C_1\to C_5\) intertwiner has an explicit nonlocal completion that commutes with the Möbius algebra and is finite on every conformal grade. It uses the original primary pairings and descendant Shapovalov factors. Its opposite-cap return has the expected rectangular trace identity, while its index is exactly the original \(C_1-C_5\) character difference. Completion is not multiplicative: the complete lower-primary correction is an explicit finite sum of actual mode returns. Its first scalar coefficient has three-adic valuation \(-1\).

The full [entry](../ENTRY.md) was reread. These are author derivations awaiting independent review. The construction stays with the Möbius algebra; no semisimplicity theorem for the full Virasoro algebra and no Hermitian positivity is invoked. The [charged-module setup and original caps](graded-reflection-intertwiner.md#original-charged-module), and the [accepted positive module weights](inner-twist-positivity.md), remain unchanged.

## Actual module and pairing

Write \(M_x=C_x\) for the charged modules, and put

\[
c_C=24n-1,\qquad
M_4\boxtimes M_1=M_5,\qquad
M_8\boxtimes M_5=M_1,\qquad M_4'=M_8.
\]

All weights of \(M_1,M_5\) lie in \(23/24+\mathbb Z\), and all are positive. Let

\[
T=L_{-1},\qquad E_+=L_1,
\qquad
P_i(p)=\ker L_1\cap M_i[p]
\quad(i\in\{1,4,5,7,8,11\}).
\tag{1}
\]

The original contragredient forms pair \(M_i\) with \(M_{-i}\), not \(M_1\) with \(M_5\). Their Virasoro adjunction is \(L_m^\dagger=L_{-m}\). Consequently, for \(a\in P_i(p)\), \(a'\in P_{-i}(p)\),

\[
\boxed{
B_i(T^ka,T^ka')=s_{p,k}B_i(a,a'),
\qquad s_{p,k}=k!(2p)_k.
}
\tag{2}
\]

Here \((2p)_k=(2p)(2p+1)\cdots(2p+k-1)\). Formula (2) is the original Möbius Shapovalov factor. It follows directly from

\[
L_1T^ka=k(2p+k-1)T^{k-1}a.
\tag{3}
\]

Every factor is nonzero because \(p>0\). These are algebraic inequalities on the known conformal weights, not positivity of a state norm.

## Finite primary projector

On \(M_i[p]\), the exact projector to \(P_i(p)\) along \(T M_i[p-1]\) is

\[
\boxed{
\Pi_{i,p}
=\sum_{j\ge0}
\frac{(-1)^j}{j!\prod_{a=2}^{j+1}(2p-a)}
T^jL_1^j.
}
\tag{4}
\]

The empty product is one. The sum is finite because \(L_1\) is locally nilpotent. If the lowest weight of \(M_i\) is \(h_i\), only \(j\le p-h_i\) can contribute. Every retained denominator is nonzero: for \(j\ge1\), \(p\ge h_i+j\), and \(2p-j-1\ge2h_i+j-1>0\).

To verify the projector, commute \(L_1\) through \(T^j\). The coefficient of \(T^jL_1^{j+1}\) in \(L_1\Pi_{i,p}\) is

\[
a_j+(j+1)(2p-j-2)a_{j+1},
\]

which vanishes for the coefficients in (4). The operator is the identity on \(\ker L_1\), and all its nonconstant terms lie in \(TM_i[p-1]\). Induction on the grade, using (3), gives the direct decomposition

\[
\boxed{M_i[g]=\bigoplus_{k\ge0}T^kP_i(g-k).}
\tag{5}
\]

Different summands in (5) are orthogonal to the corresponding contragredient summands of different primary weight. Thus the primary pairing is nondegenerate. If \(G_{i,p}\) is its original Gram matrix, the descendant block is exactly \(s_{p,k}G_{i,p}\), and its inverse is \(s_{p,k}^{-1}G_{i,p}^{-1}\). No primary Gram matrix is replaced by a perfect pairing.

The coefficient-extraction identity for (5) is

\[
\boxed{
I_{M_i[g]}=
\sum_{k\ge0}\frac{T^k\Pi_{i,g-k}L_1^k}{s_{g-k,k}}.
}
\tag{6}
\]

Indeed, after applying \(L_1^k\) and \(\Pi_{i,g-k}\), every primary string except the one starting at \(g-k\) is killed; its remaining factor is (2).

## Completed actual map

Choose a fixed quasiprimary \(u\in M_4[d]\), for example an actual ground state, and retain the original intertwiner \(\mathcal Y_{4,1}^{5}\). Its local grade-preserving coefficient is

\[
A_u=u_{d-1}:M_1[g]\to M_5[g].
\]

Define the actual primary coupling

\[
\phi_{u,p}=\Pi_{5,p}A_u\big|_{P_1(p)}:
P_1(p)\to P_5(p).
\tag{7}
\]

Extend it along each original descendant string by

\[
\widehat A_u(T^ka)=T^k\phi_{u,p}(a)
\qquad(a\in P_1(p)).
\]

Equivalently, the finite formula on grade \(g\) is

\[
\boxed{
\widehat A_u\big|_{M_1[g]}
=\sum_{k\ge0}
\frac{T_5^k\Pi_{5,g-k}A_u\Pi_{1,g-k}L_{1,1}^k}
{k!(2(g-k))_k}.
}
\tag{8}
\]

Equation (3) proves directly that \(\widehat A_u\) commutes with \(L_{-1},L_0,L_1\). Thus this is a genuine Möbius-linear completion of the original intertwiner coefficient. It is generally not a finite sum of local charged zero modes: the projectors and the number of retained primary strings vary with the outer grade. The [finite local Casimir obstruction](graded-reflection-intertwiner.md#local-möbius-obstruction) therefore does not apply.

The completion can be zero if all actual diagonal primary couplings (7) vanish. Nonzero fusion alone has not been shown here to force one of these particular couplings to be nonzero or invertible. No full Virasoro-intertwining property is asserted.

At the selected critical weight

\[
g=E=n-\frac1{24},
\]

all possible primary weights are \(p=23/24+j\), \(0\le j\le n-1\). Every sum in (4), (6), and (8) is therefore bounded by \(n-1\), using only original outer-module grades at most \(E\), together with the chosen charged state and its actual intertwiner.

## Opposite map and original return

Choose a quasiprimary \(v\in M_8[d]\) paired with \(u\) by the original opposite cap. Put \(B_v=v_{d-1}:M_5\to M_1\), using \(\mathcal Y_{8,5}^{1}\), and define

\[
\psi_{v,p}=\Pi_{1,p}B_v\big|_{P_5(p)},
\]

with \(\widehat B_v\) extended by exactly the same formula as (8). This is the actual reverse charged map; it is not declared to be the adjoint or inverse of \(\widehat A_u\). The outer contragredients are \(M_{11}\) and \(M_7\), as retained above.

Their completed return acts on the weight-\(g\) descendants from \(P_1(p)\) by \(\psi_{v,p}\phi_{u,p}\). Hence

\[
\begin{aligned}
\operatorname{Tr}_{M_1[g]}\widehat B_v\widehat A_u
&=\sum_{p\le g}\operatorname{Tr}_{P_1(p)}\psi_{v,p}\phi_{u,p}\\
&=\sum_{p\le g}\operatorname{Tr}_{P_5(p)}\phi_{u,p}\psi_{v,p}
=\operatorname{Tr}_{M_5[g]}\widehat A_u\widehat B_v.
\end{aligned}
\tag{9}
\]

The sum runs through the same fractional weight class. To retain the entire original quasiprimary charged cap, choose a basis of the full finite space \(P_4(d)\) and its original dual basis in \(P_8(d)\), and sum (9) over those pairs. The resulting complete cap return is basis independent; its outer pairings and all the descendant factors (2) remain present. In particular, when \(d\) is the charged ground weight, this retains the entire original ground cap.

## The full lower-primary correction

Completion is not compatible with multiplication of actual zero modes. On \(P_1(p)\), the difference between completing the product \(B_vA_u\) and multiplying the two completed maps is

\[
\mathcal R_{u,v;p}
=\Pi_{1,p}B_v(1-\Pi_{5,p})A_u\Pi_{1,p}.
\tag{10}
\]

Using the exact decomposition (6), this is the finite original-mode sum

\[
\mathcal R_{u,v;p}
=\sum_{k\ge1}\frac{
\Pi_{1,p}B_vT_5^k\Pi_{5,p-k}L_{1,5}^kA_u\Pi_{1,p}
}{k!(2(p-k))_k}.
\tag{11}
\]

For quasiprimary \(u,v\), the actual intertwiner derivative and Möbius relations in [Huang–Lepowsky–Zhang, equations (3.34)–(3.35)](https://arxiv.org/html/1012.4196) give

\[
L_1^kA_u\Pi_{1,p}
=(d-1)_{\underline k}\,u_{d-1+k}\Pi_{1,p},
\qquad
\Pi_{1,p}B_vT^k
=(d-1)_{\underline k}\,\Pi_{1,p}v_{d-1-k},
\]

where \((d-1)_{\underline k}=(d-1)(d-2)\cdots(d-k)\). Thus the complete correction is

\[
\boxed{
\mathcal R_{u,v;p}
=\sum_{k\ge1}
\frac{((d-1)_{\underline k})^2}{k!(2(p-k))_k}
\Pi_{1,p}v_{d-1-k}\Pi_{5,p-k}
u_{d-1+k}\Pi_{1,p}.
}
\tag{12}
\]

Only lower primary spaces \(P_5(p-k)\) occur. Both charged intertwiners are retained, and the sum terminates when \(p-k<h_5\). Extending (12) along the original descendant strings is precisely

\[
\widehat{B_vA_u}-\widehat B_v\widehat A_u.
\]

The first retained term is

\[
\boxed{
\frac{(d-1)^2}{2(p-1)}
\Pi_{1,p}v_{d-2}\Pi_{5,p-1}u_d\Pi_{1,p}.
}
\tag{13}
\]

An individual term, including (13), can vanish in a particular commutant. Neither simple-current fusion nor opposite-cap normalization has forced the complete sum (12) to vanish. Moreover, the fusion identity \(M_8\boxtimes M_4=M_0\) is not already an operator identity \(B_vA_u=I\); its full OPE contacts remain as in [the original cap calculation](graded-reflection-intertwiner.md#original-opposite-cap-return). Formula (12) is the additional obstruction to carrying any such composition identity through this primary projection.

## Exact denominator at three

Normalize \(v_3(3)=1\). For \(p\in23/24+\mathbb Z\), every factor \(2p-j\), \(j\in\mathbb Z\), has valuation \(-1\). Hence the universal coefficients in (4), and the reciprocal Shapovalov factors in (8), satisfy

\[
v_3(a_j)=j-v_3(j!),\qquad
v_3(s_{p,k}^{-1})=k-v_3(k!).
\tag{14}
\]

These scalar coefficients are three-integral. This does not make the original mode matrices or primary inverse Gram matrices integral.

For \(d\in1/3+\mathbb Z\), every factor \(d-j\) has valuation \(-1\). The exact coefficient of the \(k\)-th lower-primary return in (12) therefore has

\[
\boxed{
v_3\!\left(
\frac{((d-1)_{\underline k})^2}{k!(2(p-k))_k}
\right)
=-k-v_3(k!).
}
\tag{15}
\]

In particular, (13) has scalar valuation \(-1\). Thus the nonlocal completion exposes a concrete original OPE pairing at the first possible denominator three. It does not show that the whole operator or its trace has that valuation, since the projected mode factors can contribute cancellations.

## Index and remaining relation

At every finite grade,

\[
\begin{aligned}
\operatorname{ind}(\widehat A_u|_{M_1[g]})
&=\sum_{p\le g}\left(
\dim\ker\phi_{u,p}-\dim\operatorname{coker}\phi_{u,p}\right)\\
&=\dim M_1[g]-\dim M_5[g].
\end{aligned}
\tag{16}
\]

This equality does not depend on the rank of the chosen primary coupling. On the critical grade \(E\), it is exactly the index left by the [actual reflection interface](graded-reflection-intertwiner.md#the-actual-common-fixed-point-interface), and its residue is the ternary quantity identified in the [rank-one theta cancellation](anisotropic-current-embedding.md#a-rank-one-theta-cancellation).

The completed map is therefore a genuine nonlocal Möbius construction, but no new divisibility follows from its index or its opposite trace alone. The next actual fusion obligation is to control (12), beginning with the projected lower-primary pairing (13), together with the full opposite OPE contact. No acyclicity, invertibility, or ternary cancellation of this completed complex has been proved.
