# Charged support gap comparison

Author derivation, 2026-10-27, bounded batch 46, from local `ccba9f2`. The [entry](../ENTRY.md) and current next step were read in full. The accepted primitive support gap removes one exact state coordinate from the low-weight part of the six-row comparison. It gives an exact cancellation of the collected canonical numerator, without asserting cancellation of its individual internal rows. The complete marked first and secondary returns retain every other coordinate.

## Exact low-weight matrix

Retain the actual states and marks of the [six-row comparison](charged-physical-ward-comparison.md#complete-paired-state-comparison):

\[
\begin{aligned}
W&=F_h-X_h,\qquad Y=Y_h^{\rm opp}=Y_h,\qquad
\mathfrak S=W-Y,\\
R_0&=F_0-W,\qquad R_-=F_--Y,\\
\Delta_h&=\mathsf Q_h(q)-F_0,\qquad
\Delta_N=\mathsf Q_N(q)-F_-.
\end{aligned}
\tag{1}
\]

The accepted [primitive endpoint result](charged-primitive-endpoint-residual.md#grouped-actual-state) is the literal state statement

\[
\mathfrak S_{[d]}=0\quad(d\le2h),
\qquad \operatorname{supp}\mathfrak S\subseteq[2h+1,10h].
\tag{2}
\]

No part of its proof is repeated here. For every \(0\le d\le2h\), (1) and (2) give the exact five-coordinate presentation

\[
\boxed{
\begin{pmatrix}
\mathsf Q_h\!\\\mathsf Q_N\!\\F_0\\F_-\\W\\Y
\end{pmatrix}_{[d]}
=
\underbrace{\begin{pmatrix}
1&0&1&0&1\\
0&1&0&1&1\\
0&0&1&0&1\\
0&0&0&1&1\\
0&0&0&0&1\\
0&0&0&0&1
\end{pmatrix}}_{C_{\rm low}}
\begin{pmatrix}\Delta_h\\\Delta_N\\R_0\\R_-\\Y\end{pmatrix}_{[d]}.}
\tag{3}
\]

The integral left inverse reads
\((\mathsf Q_h-F_0,\mathsf Q_N-F_-,F_0-Y,F_--Y,Y)\).
The column space of \(C_{\rm low}\) is exactly the kernel of the row \((0,0,0,0,1,-1)\). Thus the support gap removes precisely the relation \(W_{[d]}=Y_{[d]}\) from the formal six-coordinate carrier; it does not identify the physical-square coordinates.

For \(2h<d\le10h\), retain all six coordinates
\((\Delta_h,\Delta_N,\mathfrak S,R_0,R_-,Y)\).
For \(10h<d\le16h\), their only possibly nonzero coordinate is \(\Delta_N=(\mathsf Q_N)_{[d]}\), by the already established state-weight bounds. These reductions use actual state support, not a selected action.

## Collected numerator cancellation

Use the canonical paired bases and the common internal depth \(L_*\) of the six-row reconstruction, through internal neutral weight \(6h\). For each state row \(J\), write its actual coefficient as

\[
J_{[d]}=\sum_\Lambda
\pi^{-L_*-D_{d,\Lambda}}Z^J_{d,\Lambda}f_{d,\Lambda},
\qquad
Z^J_{d,\Lambda}
=\sum_{a,O}\pi^{L_*-D_{a,O}}
\mathcal N^J_{a,O;d}(e_{d,\Lambda}).
\tag{4}
\]

The accepted numerator tables retain both top duals, every raised charged state, and both index contractions of \(Y\). Equations (2) and (4) imply the exact new comparison identities

\[
\boxed{
\begin{aligned}
Z^{\mathfrak S}_{d,\Lambda}
&=Z^W_{d,\Lambda}-Z^Y_{d,\Lambda}=0,\\
Z^{R_0}_{d,\Lambda}&=Z^0_{d,\Lambda}-Z^Y_{d,\Lambda},\\
Z^{R_-}_{d,\Lambda}&=Z^-_{d,\Lambda}-Z^Y_{d,\Lambda}
\qquad(0\le d\le2h).
\end{aligned}}
\tag{5}
\]

Only the complete sum over \((a,O)\) in (4) is zero in the first line. In particular, (5) does not set \(\mathcal N^W_{a,O;d}-\mathcal N^Y_{a,O;d}\) to zero term by term, discard either neutral Gram denominator, or lower the clearing of the remaining rows.

Let \(c=\pi^\delta\) be the prescribed original top clearing. For the raw six-state tuple, the necessary and sufficient canonical integrality conditions at the original \(c^2\) are exactly

\[
\boxed{
v_\pi(Z^J_{d,\Lambda})
\ge L_*+D_{d,\Lambda}-2\delta,}
\tag{6}
\]

with the following remaining indices:

| Ordinary output weight | Retained state row \(J\) |
| --- | --- |
| \(0\le d\le2h\) | \(\Delta_h,\Delta_N,R_0,R_-,Y\) |
| \(2h<d\le10h\) | \(\Delta_h,\Delta_N,\mathfrak S,R_0,R_-,Y\) |
| \(10h<d\le16h\) | \(\Delta_N\) |

Any further zero component in these ranges makes its own inequality automatic. The equivalence follows from the actual basis reconstruction and the integral left inverse in (3), together with the six-row integral inverse above the gap. It is a criterion for these state coordinates, not a proof of their divisibility. The paired exterior coordinates retain their separate actual coefficient conditions.

## Complete correction matrix

Let \(\mathcal R\) be a specified integral finite state reduction or source-correction procedure, including its nonprimary outputs, reflected singular returns and endpoint placements. Write its actual coordinate matrix as

\[
\mathcal R(f_{d,\Lambda}\text{ in row }J)
=\sum_P R_{P;J,d\Lambda}u_P.
\tag{7}
\]

Here \(u_P\) is a basis of the specified finite free output carrier. If source records are included, their specified free lifts are additional coordinates; their original congruence moduli are retained separately in the augmented relation map.

When its input is the old six-state carrier, its low-weight block changes by the exact matrix multiplication \(R_{\rm old,d}C_{\rm low}\). Equivalently, in the new six coordinates its \(\mathfrak S\)-columns with \(d\le2h\) are absent. No other column is removed by (2).

Choose a common actual coefficient clearing \(\pi^b\) for this finite carrier and the retained paired/source coordinates, with \(b\ge L_*+\max D_{d,\Lambda}\). Let \(W_P^{\rm rest}\) be their actual combined numerator, including \(q_C,q_J,q\), every positive partner and any retained source record. The entire corrected numerator is

\[
\boxed{
W_P^{\rm tot}
=\sum_{(J,d,\Lambda)\text{ retained in (6)}}
\pi^{b-L_*-D_{d,\Lambda}}
R_{P;J,d\Lambda}Z^J_{d,\Lambda}
+W_P^{\rm rest}.}
\tag{8}
\]

Every sum is collected before valuation. The exact original-normalization test for the resulting actual output is

\[
\boxed{
c^2\mathcal R(\text{complete tuple})\in\bigoplus_P Ru_P
\iff
v_\pi(W_P^{\rm tot})\ge b-2\delta\quad\text{for every }P.}
\tag{9}
\]

Membership in \(2\bigoplus_P Ru_P\) or \(4\bigoplus_P Ru_P\) strengthens the right side by \(v_\pi(2)\) or \(2v_\pi(2)\), respectively. These are raw-coordinate criteria; membership modulo supplied circles instead uses their actual augmented relation matrix.

The gap is a statement about the input state weights. An actual coordinate or tensor reduction may lower output weight, so the columns \(R_{P;\mathfrak S,d\Lambda}\) for \(d>2h\) can still contribute to low endpoint rows \(P\). In particular, (2) does not erase the retained seed or multiple-slot endpoint residual of \(\mathfrak S\).

## Original marked return

Write \(\mathfrak S_>=\sum_{d=2h+1}^{10h}\mathfrak S_{[d]}\), so \(\mathfrak S=\mathfrak S_>\) as a state. With exactly the original marks and all-index states \(G_a\) from the six-row comparison, the complete selected return is

\[
\begin{aligned}
\operatorname{Tr}\mathsf M_c+2\mathsf S_c
={}&c^2\Bigl[
\tau_0(\mathfrak S_>+R_0)
+\tau_-(R_-)+(\tau_0+\tau_-)(Y)
-\epsilon\sum_{a=0}^{2N}\tau_a^\beta(G_a)\Bigr]\\
&+2\Bigl[c^2\Omega+e_2(cT_{\rm sel})
+\epsilon c^2\sum_{a=0}^{2N}\tau_a^\alpha(G_a)\Bigr].
\end{aligned}
\tag{10}
\]

The paired-source placement is likewise exactly

\[
\begin{aligned}
E_0/m
={}&\tau_{r,h}(\Delta_h+\mathfrak S_>+R_0+Y)
+\tau_{r,N}(\Delta_N+R_-+Y)\\
&+\mathsf T(q_C)+\mathsf T(q_J)+2\mathsf T(q).
\end{aligned}
\tag{11}
\]

Thus the secondary row is unchanged. The \(U_h\), \(P^-_h\) and \(U_N\) placements in (10)–(11) remain distinct; the two \(Y\)-returns are not doubled copies of one trace. Both coefficient extractions, every positive partner, the complete \(\Omega\) and \(e_2\), the exact even vacuum terms before reduction, and any \(H_D\) transport record remain. No additional mode is moved through a mark in this calculation.

In an augmented source presentation, the zero low-weight state output has an additional qualification. A particular labelled witness for that zero state may still have a nonzero old marked or secondary record. Equation (2) deletes its state coordinate; it does not declare that witness an exact augmented syzygy. Its original record remains in the lower rows of the Bockstein matrix. Only columns whose full augmented record is zero can be discarded as exact source syzygies.

The unchanged vacuum comparison illustrates the limitation: \(\varepsilon_0(\Delta_h)=D^2\), whereas \(\mathfrak S\) has no low-weight component. The accepted exterior vacuum row still accompanies it. The primitive gap therefore supplies no cancellation of this actual comparison row and no factor of two for the complete first trace.

The result is the split low-weight matrix (3), the exact collected cancellations (5), and the remaining necessary-and-sufficient coefficient tests (6), (9). The unreduced six-state support remains neutral output through \(16h\), internal neutral weight through \(6h\), and raised charged paths through \(7h\); the paired legs and their bounds are unchanged. These are input bounds for (7): a supplied endpoint or coordinate procedure retains its own output range and cost. Exactly the original two top duals remain. The original \(c^2\) suffices under the stated expanded state-map premise, while its canonical use still requires the displayed coefficient tests. The gap improves the support of one row and does not prove the full arithmetic relation.

Author checks verified the integral left inverse and kernel description in (3), the low-weight specialization of the six-row inverse, the common-denominator exponents in (8)–(9), and both unchanged marked evaluations. No accepted construction, support-gap proof or VOA-family divisibility was audited.
