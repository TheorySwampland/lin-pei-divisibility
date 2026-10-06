# Remove the Eisenstein constant in the even residue

This is a short exact observation for the new [even fourth-sector residue](2026-10-06-arithmetic-even-fourth-residue.md). It does not prove its remaining cancellation.

For every polynomial $P\in\mathbb Z[j]$,

\[
\boxed{\operatorname{CT}(E_2P(j))\equiv P(0)\pmod{720}.}
\]

Indeed $E_4=1+240A$ with $A\in q\mathbb Z[[q]]$, so

\[
E_4^3-1=720A+172800A^2+13824000A^3
\in720q\mathbb Z[[q]].
\]

For every $k\ge1$, $E_4^{3k}-1$ has the same divisibility. Also

\[
D\Delta^{-k}=-kE_2\Delta^{-k},
\qquad
\operatorname{CT}(E_2\Delta^{-k})=0,
\]

because a derivative has zero constant term over the rational Laurent series. Consequently

\[
\operatorname{CT}(E_2j^k)
=\operatorname{CT}\bigl(E_2\Delta^{-k}(E_4^{3k}-1)\bigr)
\in720\mathbb Z.
\]

All series in the last product are integral Laurent series, so no division by $k$ enters the congruence. Linearity proves the assertion.

In particular, because $48\mid720$, the proposed and independently audited even-branch condition can be written

\[
48\mid P_L(0)+P_J(0).
\]

This simplification concerns the polynomial constants, not the seed critical dimensions. Those are not interchangeable modulo 48 without a separate argument. The new form may make a theta comparison or a local Gaussian invariant easier to investigate. Please independently check this short identity and incorporate it in the formal residue note if useful; it is not a new numerical computation and needs none.
