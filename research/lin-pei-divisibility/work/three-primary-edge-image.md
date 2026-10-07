# Three-primary edge image

Status: proved; author readback and the sole independent whole-file review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown style skill is applied. This note concerns the prime three only; the existing prime-two coefficient theorem remains unchanged.

## Result

Let \(R_3=L_{K(2)}\mathrm{TMF}_{(3)}\), let \(n\geq1\), and use topological degrees \(|c_4|=8\), \(|c_6|=12\), \(|\Delta|=24\), with \(j=c_4^3/\Delta\). Put \(a_n=3/\gcd(3,n)\). The natural modular-form edge map has exactly the image

\[
\boxed{
\operatorname{im}\!\left(
\phi_3:\pi_{-48n}R_3\longrightarrow
\Delta^{-2n}\mathbb Z_3[[j]]\right)
=\Delta^{-2n}\left(a_n\mathbb Z_3+j\mathbb Z_3[[j]]\right).
}
\tag{1}
\]

The assertion includes the sufficiency of the constant-term condition. It does not construct a class with the character of an actual VOA.

## Completion input

Set \(A_* =\pi_*\mathrm{TMF}_{(3)}\), and let \(I=(3,\widetilde c_4)\), where \(\widetilde c_4\) is the homotopy lift of \(c_4\). [Behrens, Proposition 1.6.14, printed p.31](https://arxiv.org/pdf/1901.07990v2#page=31), explicitly applies to \(p=3\) and gives the natural graded completion

\[
\pi_*R_3\cong(A_*)^{\wedge}_I.
\tag{2}
\]

This is a theorem about actual homotopy groups, not just a descent spectral-sequence term. Its statement therefore already accounts for homotopy completion and excludes an additional derived-completion or \(\lim^1\) contribution to these groups. The identification is induced by restriction to the supersingular formal neighborhood, as in Proposition 1.6.8. Naturality of the \(\mathcal O^{\mathrm{top}}\) descent edge map identifies the local edge map with the continuous completion of the global edge map.

The global target, graded in topological degrees, is

\[
M_*=
\mathbb Z_{(3)}[c_4,c_6,\Delta^{\pm1}]
/(c_6^2-c_4^3+1728\Delta),
\qquad J=(3,c_4)\subset M_*.
\tag{3}
\]

The edge map sends \(I\) into \(J\). Behrens's Lemma 1.5.1 and equation (1.5.2), printed pp.21–22, give \(v_1=-a_2\) and \(c_4\equiv16a_2^2\pmod3\) in the indicated Weierstrass chart. Thus \(c_4\), and likewise \(j\), need not be an unramified deformation parameter. The argument below does not assume they are.

## Global image in the required degree

[Hopkins, Proposition 4.6, printed p.292](https://abel.math.harvard.edu/~dafr/M392C-2012/Readings/Hopkins.pdf#page=10), gives the integral connective edge-image basis \(a_{i,\epsilon,k}c_4^ic_6^\epsilon\Delta^k\). After localization at three, its multiplier is \(3/\gcd(3,k)\) when \(i=\epsilon=0\), and is a unit otherwise. The prime-three periodicity class has edge image \(\Delta^3\); [Behrens, Section 1.4, printed p.16](https://arxiv.org/pdf/1901.07990v2#page=16), records this permanent cycle and the resulting 72-periodicity. Inverting it extends the same basis description to \(k\in\mathbb Z\).

Use the normal form \(c_4^i c_6^\epsilon\Delta^k\), with \(i\geq0\), \(\epsilon\in\{0,1\}\), and \(k\in\mathbb Z\). The degree condition is

\[
8i+12\epsilon+24k=-48n.
\tag{4}
\]

Reduction modulo eight forces \(\epsilon=0\), after which \(i=3s\), \(s\geq0\), and \(k=-2n-s\). Consequently

\[
\begin{aligned}
M_{-48n}&=\Delta^{-2n}\mathbb Z_{(3)}[j],\\
\operatorname{im}(A_{-48n}\to M_{-48n})
&=\Delta^{-2n}
\left(a_n\mathbb Z_{(3)}+j\mathbb Z_{(3)}[j]\right).
\end{aligned}
\tag{5}
\]

For the constant term, \(3/\gcd(3,-2n)=a_n\); for \(s>0\), the positive \(c_4\) exponent makes the multiplier a unit. There is no \(c_6\) term in this degree.

## Target topology and constant term

In \(M_*\), the discriminant is a unit, so

\[
(3,j)\subseteq(3,c_4),\qquad
(3,c_4)^3\subseteq(3,j),
\qquad c_4^3=j\Delta.
\tag{6}
\]

The two filtrations are cofinal. Since \(3\) and \(j\) have degree zero, completing the degree in (5) therefore gives

\[
(M_*^{\wedge}_J)_{-48n}
=\Delta^{-2n}\mathbb Z_3[[j]].
\tag{7}
\]

This proves the target identification without replacing the supersingular stack by an unramified coordinate chart.

Define \(C_n(\Delta^{-2n}F(j))=F(0)\). Every homogeneous term of degree \(-48n\) divisible by a positive power of \(c_4\) has zero \(C_n\): put its remaining factor in the normal form used in (4); the final \(c_4\) exponent is positive and divisible by three, while the final \(c_6\) exponent is zero. Hence

\[
C_n\bigl((J^N)_{-48n}\bigr)
\subseteq3^N\mathbb Z_{(3)}.
\tag{8}
\]

Indeed, in the generators \(3^{N-r}c_4^r\) of \(J^N\), all terms with \(r>0\) contribute zero, and the remaining term is divisible by \(3^N\). Thus \(C_n\) extends continuously to (7), with values in \(\mathbb Z_3\).

## Necessity and sufficiency

For \(x\in\pi_{-48n}R_3\), equation (2) supplies global homogeneous classes approaching \(x\) in the \(I\)-adic topology. Their edge images approach \(\phi_3(x)\), and their constants belong to \(a_n\mathbb Z_{(3)}\) by (5). Continuity (8) and closedness of \(a_n\mathbb Z_3\) imply \(C_n(\phi_3(x))\in a_n\mathbb Z_3\). This proves the necessary inclusion in (1). It treats every local homotopy class supplied by (2), regardless of torsion in its global approximants; no exactness assertion about an arbitrarily chosen quotient by torsion is used.

For sufficiency, choose a global lift \(x_0\) of \(a_n\Delta^{-2n}\). For every \(s>0\), choose a global lift \(y_s\) of \(c_4\Delta^{-2n-s}\), which exists because its \(c_4\) exponent is positive. Define

\[
x_s=\widetilde c_4^{\,3s-1}y_s
\in A_{-48n}\cap I^{3s-1},
\qquad
\phi(x_s)=\Delta^{-2n}j^s.
\tag{9}
\]

For arbitrary \(u_s\in\mathbb Z_3\), scalar multiplication is defined in the completed ring through its completed unit map. The series

\[
x=u_0x_0+\sum_{s\geq1}u_sx_s
\in\pi_{-48n}R_3
\tag{10}
\]

converges by the increasing \(I\)-adic divisibility in (9), and its edge image is \(\Delta^{-2n}(a_nu_0+\sum_{s\geq1}u_sj^s)\). This proves every element on the right side of (1) is attained. The construction does not invert a hypothetical homotopy lift of \(\Delta\), and does not impose the modular-form relation in (3) on arbitrary homotopy lifts.

## Conditional character consequence

For a VOA in the fixed problem, write \(Z_V=\sum_{s=0}^n b_sj^s\). The [frozen character normalization](tmf-character-normalization.md#exact-image-criterion) gives \(b_0\equiv\dim V_n\pmod{24}\). Therefore an independently established absolute comparison

\[
\phi_3(x)=\Delta^{-2n}Z_V
\quad\text{for some }x\in\pi_{-48n}R_3
\tag{11}
\]

would imply \(a_n\mid\dim V_n\). This is precisely the three-primary factor of the target divisor. Formula (1) ensures that such a comparison would supply the needed arithmetic consequence, but neither class existence alone nor the coefficient theorem proves (11). No new divisibility assertion for an actual VOA is made here without that comparison.

## Review

The sole independent reviewer read the complete saved note and checked all eleven displays against the stated completion and edge-image sources. The review verified the degree calculation, cofinal topologies despite ramification, constant-term continuity, density argument without a torsion-quotient shortcut, the degrees and convergence of the explicit lifts, and the conditional scope of the character consequence. No correction was required. Author whole-file readback and the whitespace check also passed.
