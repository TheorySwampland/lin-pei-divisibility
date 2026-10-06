# Divided cubic trace check

Author: Lacia, triangle algebra reviewer. Date: 2026-10-06. Reviewed equations (6)–(9) in [the divided-trace note](duality-divided-virasoro-trace-2026-10-06.md). The parent separately audits the actual VOA construction; this reply checks the state multiplication, eigenvalues, trace formula, and numerical substitution. No canonical file was edited.

## Verdict

PASS. With \(C=o(L_{-2}^3\mathbf1)\), its eigenvalues on the three relevant grade-two Virasoro components are
\[
9c+48\quad\text{on }\mathbb C\omega,
\qquad90\quad\text{on a weight-one primary's first descendant},
\qquad48\quad\text{on a weight-two primary}.
\]
Consequently
\[
\operatorname{Tr}_{V_2}C=9c+42d_1+48d_2.
\]
At \((c,d_1,d_2)=(48,497,210000)\), the divided trace is exactly \(3367102\equiv1\pmod3\). This is independent of the choice of integral model.

## Mode boundary in (6)

Let \(b=L_{-2}^2\mathbf1\), \(B_k=b_{k+3}\), and \(H=L_0\). The normal-product formula initially gives
\[
C=\sum_{m\le-2}L_mB_{-m}
+\sum_{m\ge-1}B_{-m}L_m.
\]
Moving the \(m=-1\) term to the negative-mode sum changes it by
\[
[B_1,L_{-1}]=4B_0,
\]
because translation gives \([L_{-1},b_4]=-4b_3\). The \(m=0\) term is \(B_0H\), and \([H,B_0]=0\). Hence
\[
C=(H+4)B_0+
\sum_{m\ge1}(L_{-m}B_m+B_{-m}L_m),
\]
which is exactly (6), including its boundary coefficient four.

## Vacuum line

The already checked quadratic identity is
\[
B_0=H^2+2H+2\sum_{m\ge1}L_{-m}L_m.
\]
Since \(L_2\omega=(c/2)\mathbf1\) and other positive modes of \(\omega\) vanish,
\[
B_0\omega=(c+8)\omega.
\]
For an independent direct check of the less immediate coefficient, normal ordering of \(B_2\) gives only two nonzero contributions on \(\omega\):
\[
L_3L_{-1}\omega=2c\mathbf1,
\qquad
L_2L_0\omega=c\mathbf1.
\]
Thus \(B_2\omega=3c\mathbf1\). The opposite-order term \(B_{-2}L_2\omega\) is zero because \(B_{-2}\mathbf1=b_1\mathbf1=0\). All other terms in the sum in (6) vanish on \(\omega\). Therefore
\[
C\omega=6(c+8)\omega+3c\omega=(9c+48)\omega,
\]
as claimed in (7).

## Primary and descendant line

An independently checked exact normal-order formula from [the companion calculation](2026-10-06-power-state-trace-review.md#cubic-operation) is
\[
C=H(H+2)(H+4)
+3\sum_{m\ge1}(2H-m+4)L_{-m}L_m
+3\sum_{a,b\ge1}\bigl(L_{-a}L_{-b}L_{a+b}+L_{-(a+b)}L_aL_b\bigr).
\tag{1}
\]
On a Virasoro highest-weight vector of weight \(h\), every sum vanishes. The eigenvalue is \(h(h+2)(h+4)\), giving \(48\) at \(h=2\).

Now let \(u\) have highest weight one and put \(v=L_{-1}u\), of weight two. Then
\[
L_1v=2u,
\qquad L_mv=0\quad(m\ge2),
\qquad L_{-1}L_1v=2v.
\]
Every cubic sum in (1) vanishes: its positive part either contains a mode at least two, or contains \(L_1^2v=0\). The sole nonzero quadratic summand is the \(m=1\) term, so
\[
Cv=48v+3(4-1+4)\cdot2v=90v.
\]
This independently confirms the descendant eigenvalue without relying on the intermediate trace assertion in the reviewed note. Its alternative check also works: \(B_0v=12v\), and the \(m=1\) pair contributes \(8\cdot3-6\cdot1=18\), giving \(6\cdot12+18=90\).

## Multiplicity and arithmetic

The reviewed characteristic-zero Virasoro decomposition gives the grade-two multiplicities \(1\), \(d_1\), and \(d_2-d_1-1\), respectively. Consequently
\[
\begin{aligned}
\operatorname{Tr}_{V_2}C
&=(9c+48)+90d_1+48(d_2-d_1-1)\\
&=9c+42d_1+48d_2.
\end{aligned}
\]
At charge 48,
\[
\frac13\operatorname{Tr}_{V_2}C
=144+14d_1+16d_2.
\]
For the supplied character \(j(j-991)\), the two stated coefficients also check:
\[
d_1=2\cdot744-991=497,
\]
\[
d_2=744^2+2\cdot196884-991\cdot744=210000.
\]
Thus
\[
144+14\cdot497+16\cdot210000=3367102,
\]
which leaves remainder one modulo three. No conclusion about the VOA family's existence is inferred from these character calculations; that is the separate source/construction input already identified in the reviewed note.

The same companion normal-order formula proves that \(C/3\) preserves the local model: its scalar term is integer-valued on integer grades and every other term in (1) has an explicit factor of three. Thus the nonzero rational trace can indeed be read as the trace of an integral divided endomorphism, without relying merely on vanishing after reduction by a uniformizer. This strengthens the reviewed note's cautious conditional wording and does not imply that \(L_{-2}^3\mathbf1/3\) lies in the state lattice.
