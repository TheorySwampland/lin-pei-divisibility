# Divided Virasoro trace defect

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. Status: independently reviewed PASS, including a complete final saved-file review after incorporating the cubic integral factorization; frozen as a bounded message pending parent promotion. This addresses [the bounded local-model question](root-local-model-next-question-2026-10-06.md), using [the actual local conformal model](../work/local-conformal-model.md). It does not assume perfectness, simplicity, rationality, or \(C_2\)-cofiniteness of the special fibre.

## Main finding

The first divided trace need not vanish, even for an actual strongly rational holomorphic VOA. For the already constructed charge-48 example

\[
W=U_{32}\otimes V_{E_8}^{\otimes2},
\qquad Z_W=j(j-991),
\qquad d_1=497,\quad d_2=210000,
\tag{1}
\]

put \(s_3=L_{-2}^3\mathbf1\), of weight six. The exact result is

\[
\boxed{\frac13\operatorname{Tr}_{W_2}o(s_3)
=3367102\equiv1\pmod3.}
\tag{2}
\]

Thus a proposed zero trace for this natural divided lift is false on the actual problem class. The exact cubic factorization below proves \(o(s_3)/3\) preserves the local model, so (2) is the nonzero trace of an actual integral divided endomorphism. No choice of a finite-free model can change that rational trace. Operator division does not assert membership of \(s_3/3\) in the state lattice.

The source for the actual VOA, its complete construction, and its character is [the reviewed framed family](../work/framed-generating-parity-barrier.md). No construction enumeration is rerun. Its degree-one coefficient is \(1488-991=497\), and its degree-two coefficient is \(947304-991\cdot744=210000\). The latter is divisible by 24, so this is a countertest to the proposed divided-trace vanishing, not to Lin–Pei.

## Division in the local model

Write \(p=u\pi^e\) in the DVR \(A\). Vanishing of an operator on \(V_A/\pi V_A\) only gives divisibility by \(\pi\). Division by \(p\) requires a stronger identity over \(A/pA\), or an independent integral factorization. The ring \(A/pA\) can be nonreduced and must not be identified with the residue field.

The weight-four and weight-six operators below have independent factorizations by 2 and 3 themselves. They therefore give divided endomorphisms over \(A\), including the ramified case. The proof does not infer division by \(p\) merely from vanishing on the residue field.

## Weight-four divided operator

Let

\[
s_2=(L_{-2}^2-L_{-4})\mathbf1,\qquad
A_m=L_{-m}L_m.
\]

Normal ordering gives the locally finite operator formulas

\[
o(L_{-2}^2\mathbf1)=L_0^2+2L_0+2\sum_{m\ge1}A_m,
\qquad
o(L_{-4}\mathbf1)=3L_0.
\]

Consequently,

\[
\boxed{\frac{o(s_2)}2
=\binom{L_0}{2}+\sum_{m\ge1}A_m.}
\tag{3}
\]

The right side preserves the local model: its grading binomial operator and all Virasoro modes are integral. This proves division by 2 itself, without using only special-fibre centrality.

For arbitrary grade \(N\), rectangular trace cyclicity and the Virasoro commutator give

\[
\operatorname{Tr}_{V_N}A_m
=\sum_{j=1}^{\lfloor N/m\rfloor}
\left(2m(N-jm)+2n(m^3-m)\right)d_{N-jm}.
\tag{4}
\]

At the critical grade this yields the exact integral formula

\[
\boxed{\operatorname{Tr}_{V_n}\frac{o(s_2)}2
=\binom n2d_n+
2\sum_{a=1}^n
\left(n\sigma_3(a)-a\sigma_1(a)\right)d_{n-a}.}
\tag{5}
\]

In particular, its reduction modulo 2 is \(\binom n2d_n\). The division retains information about the integer \(n\), but there is no new vanishing statement in (3)–(5). These identities are valid for every integer-graded Virasoro representation in the existing formal-module countertest.

For an additional full-product scope test, the universal vacuum Virasoro vertex algebra of charge 48 has \(d_0=d_2=1,d_1=0\). Equation (5) gives divided trace 25, which is odd. It has integral vacuum products and divided Möbius operations. It is not a holomorphic strongly rational VOA and is used only to show that these local algebraic identities alone do not force vanishing.

## Weight-six divided operator

Put \(H=L_0\), \(C=o(s_3)\), and

\[
\mathcal T=
\sum_{a,b\ge1}
\left(
L_{-a}L_{-b}L_{a+b}
+L_{-(a+b)}L_aL_b
\right).
\]

The independently checked normal-order calculation in [the power-state trace review](2026-10-06-power-state-trace-review.md) gives

\[
\boxed{
C=H(H+2)(H+4)
+3\sum_{m\ge1}(2H-m+4)A_m
+3\mathcal T.
}
\tag{5a}
\]

All sums are finite on each grade. Thus

\[
\boxed{
\frac C3=
\frac{H(H+2)(H+4)}3
+\sum_{m\ge1}(2H-m+4)A_m
+\mathcal T
}
\tag{5b}
\]

preserves the local model: the mode products are integral, and on grade \(N\) the first term is the integer

\[
\frac{N(N+2)(N+4)}3
=2\binom N3+6\binom N2+5N.
\]

This is operator integrality already available on any integrally graded Virasoro-stable lattice. It gives no automatic trace vanishing and makes no claim that \(s_3/3\) lies in the state lattice.

## Weight-six trace at grade two

Put \(b=L_{-2}^2\mathbf1\) and \(B_k=b_{k+3}\). Normal ordering and translation give

\[
C=(L_0+4)B_0+
\sum_{m\ge1}(L_{-m}B_m+B_{-m}L_m).
\tag{6}
\]

The weight-two vacuum descendant satisfies

\[
B_0\omega=(c+8)\omega,\qquad
B_2\omega=3c\mathbf1,\qquad
L_2\omega=\frac c2\mathbf1.
\]

The other terms in (6) acting on \(\omega\) vanish, giving

\[
C\omega=(9c+48)\omega.
\tag{7}
\]

For a highest-weight vector of weight \(h\), \(B_0\) acts by \(h(h+2)\), and \(C\) by \(h(h+2)(h+4)\). On its level-one descendant for \(h=1\), the trace of \(C\) is 90. One direct check uses

\[
\operatorname{Tr}_{M(c,1)_2} B_0=12,
\]

and, in (6), the \(m=1\) pair has trace \(8B_0-6L_0=18\) on the highest-weight line, so \(6\cdot12+18=90\).

The characteristic-zero Virasoro decomposition already proved in [the arithmetic note](../work/virasoro-arithmetic.md#a-global-virasoro-lattice) gives at grade two the vacuum line, \(d_1\) level-one descendants, and \(d_2-d_1-1\) weight-two primary lines. Therefore

\[
\boxed{\operatorname{Tr}_{V_2}o(s_3)
=9c+42d_1+48d_2.}
\tag{8}
\]

At \(c=48\), division by 3 gives

\[
144+14d_1+16d_2.
\tag{9}
\]

Substitution from (1) proves (2). The universal vacuum example instead gives \(480/3=160\equiv1\bmod3\). Thus the cubic divided trace is not forced to vanish by either the bare local vertex structure or the full generic hypotheses of the actual example.

## Grading and commutator comparison

The grading Frobenius lift gives, on grade \(N\),

\[
\frac{L_0^p-L_0}{p}
=\frac{N^p-N}{p}I.
\tag{10}
\]

The quotient is integral, but its trace is exactly that integer times \(d_N\), with no automatic zero. In particular, (10) is an integer-grading identity satisfied by the formal Virasoro countermodels.

Likewise,

\[
\frac{[L_m,L_{-m}]}{2m}
=L_0+n(m^2-1),
\qquad m\ne0.
\tag{11}
\]

The right side proves that this rationally written quotient is integral. On \(V_n\) it is \(nm^2I\), and at \(m=p\) it is already \(np^2I\). Taking a trace does not set it to zero: \(L_m,L_{-m}\) individually change grade, so their trace difference on \(V_n\) is not the trace of a commutator of two endomorphisms of \(V_n\). Equation (4) gives the exact shifted-grade contribution.

Finally, a divided trace attached only to the residue class of a central state is lift-dependent. Replacing a lift \(s\) by \(s+pt\) changes \(o(s)/p\) by \(o(t)\), and changes its trace accordingly. The displayed Virasoro polynomials choose concrete lifts, so their numerical defects are well defined. A residue-class invariant would require additional normalization or a quotient in which that ambiguity is controlled.

## Remaining scope

The calculations use actual zero modes and exact trace identities, rather than just the reduction \(12n=0\). They show that the natural divided lifts do retain integer data but do not acquire zero trace automatically. Most decisively, equation (2) prevents a universal vanishing claim for the cubic lift even after the full generic VOA hypotheses are retained.

A different combination of divided central states or an additional full-product operation is not excluded. Such an operation must explain its vanishing or its trace class; centrality after reduction and existence of the divided operator do not themselves provide it.

## Review

The [focused independent review](2026-10-06-triangle-divided-trace-review.md) passed equations (3)–(9), the grade-two decomposition, and the actual-family substitution. The parent independently read the complete actual-family construction and checked the same formulas. Equations (5a)–(5b) incorporate the separately reviewed cubic integral factorization from the [power-state trace review](2026-10-06-power-state-trace-review.md). The complete final saved-file review passed all statements and the exact operator/state distinction. Only this review-status update followed that gate.
