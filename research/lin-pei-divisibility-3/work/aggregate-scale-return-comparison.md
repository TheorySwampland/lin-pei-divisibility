# The complete scale-return trace comparison

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fifteenth batch. The [complete aggregate](aggregate-antipodal-cap.md), its positive BPZ seam, original reciprocal-three rational Virasoro component, and complementary-cap qualification are inputs. This note compares the two actual raised-scale endpoints using the **full original graded coevaluation**. No rational orthogonal component is deleted, and no fieldwise integral extension is assumed.

The new derivations are author work awaiting review. The exact transport cancellation is (4); the remaining complete current trace is (9). At the critical grade its central lower-return coefficient is a three-unit. The repeated-odd contact in that formula remains paired with a divided Ward coefficient, so it cannot be discarded merely because its undivided elliptic moment is divisible by three.

## Actual finite endpoint

Write \(H_x(e)=M_x[e]\), \(c=24n-1\), \(E=c/24\), and \(e_-=e-2\). The original forward and opposite maps are

\[
A_e:H_1(e)\longrightarrow H_5(e),\qquad
B_e:H_5(e)\longrightarrow H_1(e).
\]

Each still has its two charged field labels. Throughout this note,

\[
\sum_{\Omega_U}
=\sum_{i,j,a,b}(G_U^{-1})^{ia}(G_U^{-1})^{jb}
\]

means contraction of the forward labels \((i,j)\) and opposite labels \((a,b)\) with the **original** charged tensor-square coevaluation. Thus its symmetric-square form has the original off-diagonal factor two. Every trace below also uses the entire original outer coevaluation at its stated grade, including all complementary lattice mixing.

Let \(P_A(e):H_1(e_-)\to H_5(e)\) and \(P_B(e):H_5(e_-)\to H_1(e)\) be the actual raised-scale maps, obtained by inserting

\[
p_2^-(z)=z_1^{-2}+z_2^{-2},\qquad
p_2^-(w)=w_1^{-2}+w_2^{-2}
\]

in their respective complete characteristic-zero coherent operations. All fixed elliptic kernels, mixed Heisenberg factors on composition, and ground projections are retained. These are maps defined from the actual fields, not extensions assumed integral on the original source.

The two aggregate endpoint differences are

\[
\begin{aligned}
X_1(e)&=\sum_{\Omega_U}\bigl(P_B(e)A_{e_-}-B_eP_A(e)\bigr),\\
X_5(e)&=\sum_{\Omega_U}\bigl(P_A(e)B_{e_-}-A_eP_B(e)\bigr).
\end{aligned}
\tag{1}
\]

These are precisely the \(\Xi_2\) contacts in the two physical charge directions. For \(X_1(E)\), the two intermediate physical grades are \(n\) and \(n+2\). They have not been identified by a charge translation or an altered scale circle.

The original grade-two coevaluation seam needs an actual lowering map to make a scalar. Put

\[
D_x=L_2^C:H_x(e)\to H_x(e_-),\qquad
J_x=L_{-2}^C:H_x(e_-)\to H_x(e),
\]

and define the complete two scalar traces

\[
T_1(e)=\operatorname{Tr}_{H_1(e_-)}(D_1X_1(e)),\qquad
T_5(e)=\operatorname{Tr}_{H_5(e_-)}(D_5X_5(e)).
\tag{2}
\]

These are the actual current contractions of the two-ended seam. They are not the unweighted selected index, or the unweighted traces of the opposite returns.

## Transport cancels and both Ward contacts remain

Keep both actual lowering Ward defects

\[
U_A(e)=D_5A_e-A_{e_-}D_1,
\qquad
U_B(e)=D_1B_e-B_{e_-}D_5.
\tag{3}
\]

Finite rectangular trace cyclicity, with each original Gram coefficient retained, gives

\[
\boxed{
T_1(e)+T_5(e)
=-\sum_{\Omega_U}
\left[
\operatorname{Tr}_{H_5(e_-)}\bigl(U_A(e)P_B(e)\bigr)
+\operatorname{Tr}_{H_1(e_-)}\bigl(U_B(e)P_A(e)\bigr)
\right].
}
\tag{4}
\]

For example, the first endpoint trace can be written
\(\operatorname{Tr}_{H_5(e_-)}(A_{e_-}D_1P_B)\). Subtracting the corresponding term from the opposite endpoint leaves \(-\operatorname{Tr}(U_AP_B)\). The other two terms give \(-\operatorname{Tr}(U_BP_A)\). Thus (4) is a genuine cancellation of transport terms, with the two complete current contacts left explicit.

The plus sign is required for the source-obstruction comparison. The forward source charge is \(1\), and the opposite source charge is \(-7\). Their linear ground-relation coefficients are respectively \(4\) and \(-28\). Consequently the difference of the two source-mark traces has linear part \(4T_1+28T_5\), reducing to \(T_1+T_5\) modulo three after the **actual** common conductor is applied. Their repeated-oscillator aggregate contacts vanish at that first residue only after the complete conductor-cleared antipodal evaluation. Neither individual scalar trace is declared zero.

## Exact Ward kernel and the paired odd contact

Put \(k=d-1\) and \(\alpha=3k=3\Delta-5\), a three-unit integer. Let \(P_{11,A},P_{11,B}\) be the actual raised-scale maps with respective insertions
\((z_1^{-1}+z_2^{-1})^2\) and \((w_1^{-1}+w_2^{-1})^2\).

The original two-field Möbius density gives the full Ward identities

\[
\begin{aligned}
U_A&=k\,\mathscr S_A[(z_1-z_2)^2],\\
V_A&:=A_eJ_1-J_5A_{e_-}
=k\,\mathscr S_A[(z_1^{-1}-z_2^{-1})^2],
\end{aligned}
\tag{5}
\]

and the same formulas for \(B\) with its own actual fields and cap direction. They follow by integrating the primary Ward relation with vector fields \(z^3\partial_z\) and \(z^{-1}\partial_z\); every original scale selection is retained. In particular, the latter bracket is \(- (z_1^{-1}-z_2^{-1})^2\) in \([L_{-2},A]\), giving the positive sign for \(V_A\).

The exact identity
\((z_1^{-1}-z_2^{-1})^2=2p_2^-(z)-(z_1^{-1}+z_2^{-1})^2\) gives

\[
\boxed{
P_A=\frac1{2k}V_A+\frac12P_{11,A},\qquad
P_B=\frac1{2k}V_B+\frac12P_{11,B}.
}
\tag{6}
\]

Define the complete traces

\[
\begin{aligned}
K_e={}&\sum_{\Omega_U}
\left[\operatorname{Tr}_{H_5(e_-)}(U_AV_B)
+\operatorname{Tr}_{H_1(e_-)}(U_BV_A)\right],\\
O_e={}&\sum_{\Omega_U}
\left[\operatorname{Tr}_{H_5(e_-)}(U_AP_{11,B})
+\operatorname{Tr}_{H_1(e_-)}(U_BP_{11,A})\right].
\end{aligned}
\tag{7}
\]

Then (4) becomes the exact equality
\(T_1+T_5=-K_e/(2k)-O_e/2\).
The odd contact \(O_e\) still has \(k=\alpha/3\) in its other Ward leg. Its undivided factor-three moment does not prove that \(O_e\) vanishes modulo three. This is the paired contact that is lost by dropping translation rows before the current trace.

## Full lower return and central contact

Put

\[
R_1(e)=\sum_{\Omega_U}B_eA_e,\qquad
R_5(e)=\sum_{\Omega_U}A_eB_e,
\qquad
\tau_{e_-}=\operatorname{Tr}R_1(e_-)=\operatorname{Tr}R_5(e_-).
\]

The last equality is ordinary rectangular trace cyclicity and retains the complete original cap. Define

\[
S_e=\operatorname{Tr}_{H_1(e)}(J_1D_1R_1(e))
+\operatorname{Tr}_{H_5(e)}(J_5D_5R_5(e)),
\]

and let \(S_{e_-}\) use the actual grades \(e_-\) and \(e-4\). Retain the two cross returns

\[
C_e=\sum_{\Omega_U}
\operatorname{Tr}_{H_1(e_-)}
\left(B_{e_-}D_5A_eJ_1+D_1B_eJ_5A_{e_-}\right).
\]

Expanding both products in \(K_e\), then applying cyclicity, gives

\[
\boxed{
K_e=S_e+S_{e_-}-2C_e+2\kappa_e\tau_{e_-},
\qquad
\kappa_e=4(e-2)+\frac c2.
}
\tag{8}
\]

The central term comes from the actual relation \(DJ=JD+4L_0+c/2\) on the lower grade. It is a sum of the two lower-return traces, not their difference. Consequently equality of the two ordinary return traces does not annihilate this contribution.

Combining (6)–(8) gives the complete finite comparison

\[
\boxed{
T_1(e)+T_5(e)
=-\frac{S_e+S_{e_-}-2C_e}{2k}
-\frac{\kappa_e}{k}\tau_{e_-}
-\frac12O_e.
}
\tag{9}
\]

At the actual critical grade \(e=E=n-1/24\), put \(\beta=48n-26\). Then

\[
\kappa_E=\frac\beta3,\qquad
\frac{\kappa_E}{k}=\frac\beta\alpha\in R^\times,
\qquad
\boxed{
T_1(E)+T_5(E)
=-\frac3{2\alpha}(S_E+S_{E-2}-2C_E)
-\frac\beta\alpha\tau_{E-2}
-\frac12O_E.
}
\tag{10}
\]

Both \(\alpha\) and \(\beta\) are congruent to one modulo three. Thus the central lower-return coefficient is a specified three-unit. This is an exact obstruction to discarding the lower endpoint merely because a formula displays a factor three. It is not a nonvanishing assertion for the full sum (10).

Every quantity in (8)–(10) is a trace on the **whole actual finite space**. The rational level-two reciprocal-three component and every complementary lattice row are included automatically. No block-diagonal integral lattice, unimodularity, Virasoro complete reducibility, or factor-compatible Heisenberg order is assumed.

## Original conductor and remaining implication

The equations above hold over the actual arithmetic fraction field. To reduce them, retain the common finite conductor of **all** displayed original capped maps and current traces; it can be larger than the conductor needed for the bare aggregate. If \(\delta\) clears these precise traces, (10) gives

\[
\boxed{
\delta(T_1(E)+T_5(E))
\equiv\delta(O_E-\tau_{E-2})\pmod{3R}.
}
\tag{11}
\]

No division by \(\delta\) follows. A positive three-adic valuation can hide an unscaled obstruction. Formula (11) therefore identifies the remaining complete residue comparison: the paired odd Ward contact must match the original lower opposite-cap return, with the same conductor and original normalization. Neither term is an isolated oscillator coefficient.

The current-free condition \(C[1]=0\) kills a neutral weight-one state, but it does not kill the weight-two Ward kernels in (5), the central term in (8), or the full lower returns. No such vanishing is used.

The underlying original source quotient, target Koszul torsion, and any integral cap conductor remain. A scalar trace can forget target torsion, and the use of a conductor does not produce a chain homotopy. Even an unscaled equality of (2) would still need comparison with the original **unweighted** selected dimension difference; the auxiliary lowering/raising current is part of this trace and cannot be normalized to the identity.

Both elliptic Hodge costs retain valuation \(3/4\), the original scale-circle complexes retain their opposite-sign unit Bocksteins, and the inverse quantum trace retains \(\zeta_3^{-b}\). The asymmetric cubic graph source uses a different charged tensor and has not been identified with these opposite-cap endpoint traces.

The present bounded result is the exact cancellation of transport in (4), with its complete remaining Ward, lower-grade and central return in (9)–(11). No unscaled aggregate integrality or cancellation of the original selected scalar has been established.
