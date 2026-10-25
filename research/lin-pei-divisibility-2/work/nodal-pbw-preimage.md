# Nodal PBW preimage

Author derivation, 2026-10-25, continuing from clean commit 47c991a. The [entry](../ENTRY.md) and current next step were read in full. A terminating PBW reduction constructs finite rational nodal preimages of the specified divided-string witness. Its circle-operator recursion introduces no denominator divisible by three. For this witness, all three numerator inputs are actual coordinate states, but two divided inputs have exact dual-row conductor \(\varpi^s\), detected by the actual weight-six unit line. An invariant excludes every member of the known second-generator gauge family from making both of those inputs actual.

The inputs are the [actual divided-kernel witness](actual-divided-kernel-witness.md), the [ordered coordinate basis](cubic-coordinate-distribution.md#integral-ordered-distribution-basis), the [triangular presentation](divided-triangular-source.md), and [actual projected dual row](actual-translation-source-conductor.md). The new [certificate](nodal-pbw-preimage.py) reduces only the specified finite state and its required preimages. It does not enumerate entire trace or Gram systems in successive grades, or rerun an old certificate.

## Fixed input

Work over the coefficient DVR \(S\) above three, with fraction field \(F\), uniformizer \(\varpi\), and

\[
c=24n=2\kappa,\qquad 3\nmid n,\qquad e=v_\varpi(3).
\tag{1}
\]

Keep the actual projected dual lattice and full coordinate row

\[
\mathcal U=\pi U=(A\cap\mathcal W)^\#,
\qquad \mathcal B_c=S\mathbf1\oplus\mathcal B\subseteq A\cap\mathcal W.
\tag{2}
\]

Let \(z\) be the weight-eight coordinate generator, with actual glue exponent \(r>0\), and retain

\[
0<s\le\min(r,e),\qquad
u=(\mathsf F_6+\mathsf F_3)z,
\qquad \mathsf F_j=L_{-2}^j/j!.
\tag{3}
\]

Use the actual divided-flow section

\[
w_m=\frac{L_{-2}^m\mathbf1}{m!},
\qquad
\sigma P(w_m)=w_m.
\tag{4}
\]

The fixed first output is

\[
v=\frac{u-\sigma(P_u)}{\varpi^s}\in\mathcal K,
\qquad P_v=0.
\tag{5}
\]

The new calculation constructs its preimages under the original operators

\[
A_0=L_{-3}+2L_{-2}+T,
\quad
B_0=L_{-5}+3L_{-4}+3L_{-3}+L_{-2},
\quad
H=T+L_0.
\tag{6}
\]

No coordinate conjugation or removal of the \(B_0\)-column is made.

## Circle operator recursion

Put

\[
C_m=L_{-m}+2L_{-(m-1)}+L_{-(m-2)}\qquad(m\ge3).
\tag{7}
\]

The exact Virasoro commutators, with no central term in these modes, are

\[
[H,C_m]=(m-1)C_{m+1}+(m-2)C_m,
\]
\[
[C_3,C_k]=(k-3)(C_{k+3}+2C_{k+2}+C_{k+1}).
\tag{8}
\]

Write an operator preimage as

\[
C_m=A_0\mathcal P_m+B_0\mathcal Q_m+H\mathcal R_m,
\qquad \mathbf h_m=(\mathcal P_m,\mathcal Q_m,\mathcal R_m).
\tag{9}
\]

The initial triples are

\[
\mathbf h_3=(1,0,0),
\quad
\mathbf h_4=\frac12(-(H+1),0,A_0),
\quad
\mathbf h_5=\frac12(H+1,2,-A_0).
\tag{10}
\]

For \(m\ge6\) with \(m\not\equiv2\pmod3\), use

\[
\mathbf h_m=
\frac1{m-2}
\left(
-\mathcal P_{m-1}(H+m-3),
-\mathcal Q_{m-1}(H+m-3),
C_{m-1}-\mathcal R_{m-1}(H+m-3)
\right).
\tag{11}
\]

For \(m\ge8\) with \(m\equiv2\pmod3\), use

\[
\begin{aligned}
\mathbf h_m={}&\frac1{m-6}
\left(
C_{m-3}-\mathcal P_{m-3}A_0,
-\mathcal Q_{m-3}A_0,
-\mathcal R_{m-3}A_0
\right)\\
&-2\mathbf h_{m-1}-\mathbf h_{m-2}.
\end{aligned}
\tag{12}
\]

Every denominator in (10)–(12) is prime to three. The designated generators remain leftmost, so these are actual preimage identities, not only Lie-generation statements. Their maximum weight increases are respectively \(m-3,m-5,m-1\). In particular, ordinary-mode stability gives

\[
C_m\mathcal U\subseteq
A_0\mathcal U+B_0\mathcal U+H\mathcal U.
\tag{13}
\]

## Terminating state reduction

For a PBW word beginning with \(L_{-m}\), \(m\ge3\), use the literal identity

\[
L_{-m}b=C_mb-2L_{-(m-1)}b-L_{-(m-2)}b.
\tag{14}
\]

Record \(\mathbf h_m b\) as its three preimage contributions, put the two remaining states into negative-mode PBW order, and repeat. Their conformal weights are strictly smaller, so this recursion terminates. Its normal states are exactly the pure words \(L_{-2}^j\mathbf1\), including the vacuum. Their highest-weight polynomials

\[
P(L_{-2}^j\mathbf1)=\prod_{i=0}^{j-1}(x+2i)
\tag{15}
\]

are monic of different degrees. Every \(C_m\) has zero \(P\)-polynomial. Therefore a state with \(P=0\) has zero normal remainder. Equations (9)–(14) supply explicit finite rational inputs without solving an unrestricted linear system.

Apply this fixed recursion to

\[
R\varpi^s v=R\bigl(u-\sigma(P_u)\bigr),
\qquad R=4200\kappa^2+6610\kappa-251.
\tag{16}
\]

The section in (4) is obtained by monic polynomial reduction in the basis (15). Thus (9)–(16), together with the established seven-term vector \(z\), specify the preimages completely without listing hundreds of PBW coefficients. Denote the resulting three states by \(a_R,b_R,t_R\). The certificate verifies the exact identity

\[
\boxed{
R\varpi^s v=A_0a_R+B_0b_R+Ht_R.
}
\tag{17}
\]

Their maximum weights are \(17,15,19\). The unexpanded recursion adds no power of three to the denominators of its input. Their ordinary PBW coefficient polynomials, after \(\kappa=12n\), lie in \(3^{-2}\mathbb Z_{(3)}[n]\).

## Actual coordinate numerator

The apparent PBW denominators are absorbed by the actual coordinate basis. For a mode \(m\ge3\), let

\[
Q_{m,j}=[s^j]U(z+s z^{1-m}).
\]

Its exact coefficient recurrence is

\[
Q_{m,0}=1,
\qquad
jQ_{m,j}=-\sum_{i=0}^{j-1}(m-1)^i
L_{-(i+1)m}Q_{m,j-1-i}.
\tag{18}
\]

To obtain (18), write \(g_{s+\epsilon}=g_s\circ(\mathrm{id}+\epsilon z^{1-m}/g_s'(z))\) to first order, expand \(1/g_s'(z)=\sum_{i\ge0}(m-1)^is^iz^{-im}\), and use the pullback operator order. These coefficients belong to the literal integral coordinate family; the division in (18) is used only to compute their characteristic-zero PBW expressions. Use \(\mathsf F_j\) for mode two, and \((-1)^jQ_{m,j}\) for higher modes, in descending operator order. For a partition with mode multiplicities \(j_m\), the basis vector has leading PBW coefficient \(1/\prod_mj_m!\), and every other term has smaller PBW length. This gives a finite triangular conversion for each of the three specified states.

The certificate performs that conversion and checks every coefficient after \(\kappa=12n\). All coefficients belong to \(\mathbb Z_{(3)}[n]\). Consequently

\[
\boxed{a_R,b_R,t_R\in\mathcal B_c.}
\tag{19}
\]

Since \(R\equiv1\pmod{3S}\), the required rational preimages are

\[
\boxed{
a_0=\frac{a_R}{R\varpi^s},\qquad
b_0=\frac{b_R}{R\varpi^s},\qquad
t_0=\frac{t_R}{R\varpi^s}.
}
\tag{20}
\]

Thus all three become actual after multiplication by \(\varpi^s\). Coordinate membership of their numerators alone does not permit cancelling that factor.

## Exact dual-row conductor

Use the actual coordinate state

\[
w_3=\frac{L_{-2}^3\mathbf1}{6}\in A\cap\mathcal W.
\tag{21}
\]

The new pairing calculation gives the following coefficientwise congruences, again after \(\kappa=12n\):

\[
\boxed{
B(w_3,a_R)\equiv-n,\qquad
B(w_3,b_R)\equiv n,\qquad
B(w_3,t_R)\equiv0
\pmod{3S}.
}
\tag{22}
\]

Both first coefficients are units because \(3\nmid n\). Duality in (2) therefore proves

\[
\boxed{
\operatorname{Ann}_S[a_0]
=\operatorname{Ann}_S[b_0]
=\operatorname{Ann}_S[(a_0,b_0,t_0)]
=\varpi^sS,
}
\tag{23}
\]

where the first two classes lie in \(\mathcal W/\mathcal U\), and the last lies in its third power. The upper bound follows from (19)–(20); the matching lower bound follows by pairing with \(w_3\). In particular, this rational presentation has two nonactual inputs for every allowed \(s>0\), including ramified \(S\).

The same row sees cancellation in \(a_0+b_0\), since \(3/\varpi^s\in S\), but it detects the same exact conductor in \(2a_0+b_0\). These are row statements, not sufficient membership tests for those combined states.

## Obstruction within the known gauge family

The complete zero-output second-generator gauge has first-column changes

\[
\Delta a_0=-\frac{H^2-1}{6}\zeta,
\qquad \Delta b_0=\zeta,
\qquad
\Delta t_0=-\frac{HA_0-2A_0H}{6}\zeta.
\tag{24}
\]

Its parameter \(\zeta\) may be any finite rational state. The vector

\[
Z=6a_0+(H^2-1)b_0
\tag{25}
\]

is unchanged by every such gauge, including its complete higher-column version.

The weight-six part of \((H^2-1)b_R\) is

\[
35(b_R)_6+11T(b_R)_5+T^2(b_R)_4.
\tag{26}
\]

Both \(L_1w_3\in A[5]=I[5]\) and \(L_1^2w_3\in A[4]=I[4]\). Their pairing with the coordinate state \(b_R\) belongs to \(3S\). Equations (19), (22) and (26) therefore give

\[
B(w_3,R\varpi^s Z)
\equiv35n\equiv-n\pmod{3S}.
\tag{27}
\]

In particular \(Z\notin\mathcal U\), and its class has exact annihilator \(\varpi^sS\). If a gauge in (24) made both \(a_0\) and \(b_0\) actual, ordinary-mode stability would make \(Z\) actual, a contradiction. Hence

\[
\boxed{
\text{No member of the explicit gauge family (24) makes both first-column inputs actual.}
}
\tag{28}
\]

This excludes that entire specified gauge orbit of the constructed preimage. It does not assert that the displayed gauges generate every rational syzygy, or that another nodal preimage cannot have all inputs in \(\mathcal U\). The source-calibrated seed and the remaining simultaneous lift remain separate. Even actual projected dual preimages would still require a compatible original unprojected presentation.
