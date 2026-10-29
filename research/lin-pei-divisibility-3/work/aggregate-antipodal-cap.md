# The aggregate antipodal ground relation

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fourteenth batch. This note derives the ground-relation contact of the **complete original opposite-cap aggregate**, directly from its four dressed fields. No fieldwise integral extension is assumed. The accepted [fieldwise counterexample](antipodal-ground-relation.md) is not recalculated and does not decide this aggregate.

The new derivations are author work awaiting review. The principal new formula is the difference of the two original scale endpoints in (12), after the actual finite conductor has been retained. The aggregate also has a specified coevaluation seam and an additional level-two Gram cost. Neither formula presently proves cancellation of the original selected scalar.

## Original aggregate and its scale

Put \(U=M_8[d]\), \(V=M_4[d]\), \(\Delta=d+2/3\in\mathbb Z\), and choose original primal bases \(u_i\), \(v_a\). Write

\[
G_{ia}=\langle u_i,v_a\rangle,
\qquad Q^{ia}=(G^{-1})^{ai}.
\]

Every coefficient \(Q^{ia}\) below belongs to the **original** opposite cap. It is not replaced by an integral dual-basis normalization. Dress the \(u_i\) with momentum \(-h/3\), and the \(v_a\) with momentum \(+h/3\). Their charges are \(-4,+4\), their weights are \(\Delta\), and \([h_m,h_{-m}]=12m\).

Let \(z=(st,s)\), \(w=(ru,r)\). With the \(w\) insertions outside the \(z\) insertions, define the complete ordered cap

\[
\mathbb O(w,z)=
\sum_{i,j,a,b}Q^{ia}Q^{jb}
Y(v_a,w_1)Y(v_b,w_2)Y(u_i,z_1)Y(u_j,z_2).
\tag{1}
\]

Thus every ordered pair is present. Equivalently, on the symmetric square, a diagonal original Gram matrix gives coefficients \(g_i^{-2}\) and \(2(g_i g_j)^{-1}\) for \(i<j\), exactly as in [the original symmetric cap](charged-opposite-cap.md#the-exact-symmetric-cap).

Keep the actual evaluators

\[
\begin{aligned}
\mathcal E_-(X)&=I_t\operatorname{CT}_s
\bigl(s^{2\Delta-2}\varepsilon_-^{-1}t(t-1)^{2\Delta-4}X\bigr),\\
\mathcal E_+(X)&=I_u\operatorname{CT}_r
\bigl(r^{2\Delta+2}\varepsilon_+^{-1}u^3(u-1)^{2\Delta-4}X\bigr),
\end{aligned}
\tag{2}
\]

and \(\mathcal E=\mathcal E_+\mathcal E_-\). The two physical shifts are \(+2,-2\). The reverse exponent and the factor \(u^3\) are not copied from the forward kernel.

The exact mixed coherent-translation factor from [the composition calculation](charged-elliptic-index.md#exact-mixed-translation-and-its-cancellation) is

\[
\mathscr B(w,z)=\prod_{i,j=1}^2(1-z_i/w_j)^{4/3}.
\tag{3}
\]

It is part of the full source comparison. Its fractional coefficients must not be evaluated separately from \(\mathbb O\). On original ground matrix coefficients it cancels the mixed Heisenberg contraction and recovers the actual four-commutant-field product.

## Direct neutral source comparison

Put

\[
d_m(w,z)=w_1^{-m}+w_2^{-m}-z_1^{-m}-z_2^{-m},
\qquad
\mathscr T_0=
\exp\!\left(\sum_{m>0}\frac{d_m}{3m}h_m\right).
\tag{4}
\]

The two source-preserving coherent translations multiply to \(\mathscr T_0\). Consequently the full characteristic-zero aggregate is

\[
\boxed{\mathbb F=\mathcal E(\mathscr B\mathbb O\mathscr T_0).}
\tag{5}
\]

This equality follows by moving the reverse translation through the entire forward product once. It does not compose two putative integral extensions. The underlying current identity is

\[
h_{-m}^{\mathrm{out}}\mathbb O
=\mathbb O(h_{-m}^{\mathrm{in}}+4d_m),
\qquad
\mathscr T_0h_{-m}=(h_{-m}+4d_m)\mathscr T_0.
\]

Thus (5) commutes with every creator over the fraction field and fixes the specified ground input before the actual field product is applied.

For a charge-one original ground vector \(b\), set

\[
\Phi_0(b)=\mathcal E(\mathscr B\mathbb O b),\qquad
\Xi_m(b)=\mathcal E(d_m\mathscr B\mathbb O b),\qquad
\Xi_{i,j}(b)=\mathcal E(d_i d_j\mathscr B\mathbb O b).
\tag{6}
\]

All quantities retain (1)–(3). They are complete aggregate coefficients, rather than products of separately evaluated scalar moments.

Commuting the positive modes in (4) through the independent descendant gives

\[
\mathscr T_0L_{-2}b
=L_{-2}b+\frac{d_1}{3}h_{-1}b
+\frac{d_2+2d_1^2}{3}b.
\]

Moving the remaining creator through \(\mathbb O\) then gives the exact formula

\[
\boxed{
\mathbb F(L_{-2}b)
=\Phi_0(L_{-2}b)
+\frac{h_{-1}}3\Xi_1(b)
+\frac{\Xi_2(b)-2\Xi_{1,1}(b)}3.
}
\tag{7}
\]

The signs in (7) are determined by the **difference** of the two charged pair currents. Summing the two earlier fieldwise extension residues would not give (7): it would omit the mixed factor and the source translation of the second operation.

The original ground vector is still

\[
g_2(b)=12L_{-2}b-h_{-2}b-\frac12h_{-1}^2b
=12L^C_{-2}b.
\tag{8}
\]

Writing \(q_0\) for the ordinary creation-Koszul quotient, all paired contacts give

\[
\boxed{
q_0\Phi_0(g_2(b))
=12q_0\Phi_0(L_{-2}b)
+4q_0\Xi_2(b)-8q_0\Xi_{1,1}(b).
}
\tag{9}
\]

Equation (9) is the aggregate marked extension condition. It includes the independent Virasoro term, the single even oscillator, the repeated odd oscillator, and the complete opposite coevaluation. It does not assume that either individual ground extraction extends to the original source.

## Actual conductor and the antipodal endpoint

Fix the original finite source and target grades. The coefficient selections in (6)–(9) use finitely many coefficients of (3), by lower truncation of the intermediate physical grade. Let \(\mathfrak d\subset R\) be a common nonzero conductor ideal which puts **all** these selected vector-valued coefficients, including the \(L_{-2}b\) row and the original inverse Gram factors, in the actual target creation closure tensored with

\[
\mathcal A_2=R[t^{\pm1},(1-t)^{-1},u^{\pm1},(1-u)^{-1}].
\]

Choose \(\delta\in\mathfrak d\). This is a recorded multiplication on the original carrier, not a replacement carrier. No division by \(\delta\) is made afterward. Since the identities hold as actual vectors after this multiplication, they descend to the original integral \(H_0\), including its torsion.

The fixed evaluator obeys

\[
I_tI_u(f)\equiv f(-1,-1)\pmod{3R}
\qquad(f\in\mathcal A_2).
\tag{10}
\]

At the full antipodal configuration \(z=(-s,s)\), \(w=(-r,r)\),

\[
d_1=0,\qquad d_2=2(r^{-2}-s^{-2}).
\tag{11}
\]

Therefore the **complete** repeated-odd-oscillator contact in (9) vanishes at this first residue. With
\(\kappa=(\varepsilon_-\varepsilon_+)^{-1}(-2)^{4\Delta-8}\), the remaining aggregate class is

\[
\boxed{
\begin{aligned}
[q_0\delta\Phi_0(g_2(b))]
={}&8\kappa\,q_0\operatorname{CT}_{s,r}
\Bigl[
s^{2\Delta-2}r^{2\Delta+2}(r^{-2}-s^{-2})\\[-2mm]
&\hspace{33mm}\cdot
\delta\mathscr B\mathbb O b\big|_{t=u=-1}
\Bigr]
\quad\text{in }H_0/3H_0.
\end{aligned}}
\tag{12}
\]

The expression on the right means the finite, conductor-cleared coefficient selection before specialization. It does not specialize an unbounded fractional binomial series or erase the original radial continuation.

The \(r^{-2}\) term raises the grade on the reverse leg, while the \(s^{-2}\) term raises it on the forward leg. For \(b\) of physical grade \(n-2\), the two intermediate physical grades are respectively \(n\) and \(n+2\); both finish in grade \(n\). Thus (12) is an equality of two specified **different scale endpoints**. Net charge zero alone does not identify them.

If \(\delta\) has positive three-adic valuation, (12) may lose part or all of the unscaled extension obstruction. The exact fractional formula (9), the original conductor, and the target torsion must then be kept. In particular a vanishing conductor-cleared class is not a constructed unscaled integral extension.

## Original coevaluation seam

Let \(H_x(e)=M_x[e]\), \(E=n-1/24\), and let \(\Omega_x(e)\) denote the original coevaluation of \(H_x(e)\) with \(H_{-x}(e)\). The [adjoint calculation](aggregate-ground-adjoint.md) gives

\[
\boxed{
(12L^C_{-2}\otimes1)\Omega_x(E-2)
=12(1\otimes L^C_2)\Omega_x(E).
}
\tag{13}
\]

Both original Gram matrices are present. For the full opposite return \(R_1(E)\), contraction of the charged parameter coevaluation yields

\[
\sum Q^{ia}Q^{jb}
(B_{ab,E}A_{ij,E}\,12L^C_{-2}\otimes1)\Omega_1(E-2)
=12(R_1(E)\otimes L^C_2)\Omega_1(E).
\tag{14}
\]

This is a two-ended tensor in different grades. It is not a scalar trace identity, and its displayed factor twelve cannot be discarded or treated as a modulo-three vanishing before the actual cap conductor is applied.

The child gives an explicit new cost at that seam. On a nonzero original lower primary block of weight \(h=E-2\), the full level-two Virasoro Gram matrix, including its translation row, has orthogonal coefficient

\[
\kappa_Q=4h+\frac{c_C}{2}-\frac{9h}{2h+1},
\qquad v_3(\kappa_Q)=-1.
\tag{15}
\]

The literal integral corrected ground mark \(w_Q=12Qb\) has paired block \(144\kappa_QG_h\), whose scalar factor has valuation one. Its rational orthogonal coevaluation component therefore carries one reciprocal-three relative to the original lower Gram inverse. This statement retains the original complementary rows and their possible integral mixing; it does **not** assert nonunimodularity of the full original ground lattice. It explains concretely why (13) does not itself annihilate the aggregate mark, even when the commutant has no currents.

## Current-free scope and retained source

The full-rank condition \(C[1]=0\) kills the neutral weight-one OPE return. It does not remove (12), whose two endpoints differ by two physical grades, or the coefficient in (15). Both are present on the current-free branch without using transverse lattice currents. To prove aggregate cancellation one must identify the two original endpoints in (12), or supply an unscaled marked homotopy through their actual original cap and torsion carriers.

The original source quotient \(M/\mathcal T(M)\), higher creation-Koszul homology, target quotient torsion, and both charged and outer cap conductors remain. A scalar pairing of (12) can forget target torsion; it is only a necessary scalar test and does not replace the homological extension condition.

The missing scale circles retain their original complexes \([R\xrightarrow{\zeta_3^{\pm1}-1}R]\) and opposite-sign unit Bocksteins. Each elliptic factor retains \(\omega=3u^{-1}\omega_{\mathrm{good}}\), of valuation \(3/4\). The inverse quantum trace still has its factor \(\zeta_3^{-b}\) under elliptic translation. No actual cap, Hodge frame, quantum phase, or selected index is normalized away.

The result is the complete aggregate ground-relation map (9), its conductor-sensitive antipodal endpoint formula (12), and the exact original coevaluation seam (13)–(15). No cancellation of the unscaled selected aggregate, no fieldwise integral extension, and no Lin–Pei divisibility theorem is asserted.
