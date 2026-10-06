# An actual framed character with an odd weight-two coefficient

The [projective-code proposal](framed-projective-test-2026-10-06.md) yields an actual holomorphic framed VOA of central charge 72 with

\[
\dim V_1=0,\qquad \dim V_2=285.
\]

Actual realization uses the fully reviewed [Clifford construction](../work/framed-clifford-phase.md), including its theorem that every allowed bilinear twist is realized. The calculation is preserved in the [exact script](framed-projective-family-check-2026-10-06.py) and [result certificate](framed-projective-family-check-2026-10-06.json). No claim about the critical coefficient \(\dim V_3\) is made.

## Code

Order the 29 generators of \(D_0=\operatorname{RM}(2,7)\) as the constant polynomial, the seven coordinate functions, and the 21 quadratic monomials \(x_ix_j\), \(i<j\), in lexicographic order. A column is encoded by an integer whose bit zero corresponds to the constant polynomial. The 128 base columns are their evaluation vectors on \(\mathbb F_2^7\).

Adjoin the 16 columns of the affine four-dimensional space

\[
o+\langle d_1,d_2,d_3,d_4\rangle,
\]

where addition means bitwise XOR and

```text
o  = 0xfd568eb
d1 = 0x029a2e68
d2 = 0x1591a34e
d3 = 0x092bb604
d4 = 0x1d5970e2
```

All 144 columns are distinct, the directions have rank four, and every extra column has constant coordinate one. Consequently the resulting code is the graph of a linear map \(\phi:D_0\to\operatorname{RM}(1,4)\) satisfying \(\phi(\mathbf1)=\mathbf1\). It has dimension 29 and contains the all-one word. Both component codes are triply even, hence so is the graph. The script also directly verifies divisibility by eight of basis weights, by four of pair intersections, and by two of triple intersections; the inclusion-exclusion weight formula makes these checks sufficient for triply evenness of the complete code.

The minimum weight of \(\operatorname{RM}(2,7)\) is 32. One direct proof reduces the alternating polar form of a quadratic polynomial to rank \(2r\). Its nonbalanced weights are \(64\pm2^{6-r}\), with \(r\le3\); its remaining nonconstant weights are 64. Weight 32 occurs exactly for a product of two independent affine linear functions. Therefore there are

\[
4\frac{(2^7-1)(2^7-2)}{(2^2-1)(2^2-2)}=10668
\]

minimum supports. The script enumerates all of them, checks their polynomial coefficients against their actual evaluation vectors, and finds that exactly 317 have \(\phi(\beta)=0\). These, and only these, have weight 32 in the graph. The graph has no nonzero support of weight below 32.

For each of these 317 supports, restriction of the graph code to the support has rank 16. Mathematically this is the restriction of \(\operatorname{RM}(2,7)\) to an affine five-dimensional space, hence \(\operatorname{RM}(2,5)\). Thus every weight-32 sector has multiplicity

\[
2^{32/2-16}=1.
\]

## Sector

For the canonical section associated to the displayed ordered basis, none of the 317 weight-32 sectors has the outside-vacuum constituent. Choose the sector with coordinate mask \(\mathtt{0x700}\), namely

\[
\beta=x_0(x_1+x_2+x_3)
\]

on the base coordinates and zero on the added coordinates. Impose

\[
B(\beta,u)=t_\beta(u)\qquad(u\in H_\beta)
\]

on the allowed symmetric bilinear twist \(B\), with \(B_{ii}=B_{0i}\) for \(i>0\). These are 12 independent equations in 407 binary parameters. The 13th kernel direction supplies the automatic grading constraint. The script solves the equations and records an exact 407-bit solution in the result certificate. Twist coordinates are \(B_{00}\), followed by \(B_{ij}\) for \(i<j\) in lexicographic order; the remaining diagonal entries are forced as above.

For this exact solution, the outside-vacuum test passes in precisely one of the 317 sectors, namely \(\mathtt{0x700}\). Every other sector fails at least one kernel equation. This is a test on a basis of \(H_\gamma\), sufficient because the absolute phase is linear on \(H_\gamma\). It does not select outside cosets independently.

The script evaluates each reference row in two separate ways: the vector-valued linear/quadratic/cubic formula for its values on the code basis, followed by its known polarization; and direct multiplication of the selected singular generators evaluated on each kernel vector. It also checks the twist both by its equation encoding and by multiplication with the reconstructed symmetric matrix.

## Dimension

Put \(C=D^\perp\). Distinct columns imply that \(C\) has no weight-two word. Its weight-four count is 140, obtained independently by pair-XOR collision counts and direct triple-XOR lookup. The all-one word in \(D\) makes \(C\) even.

At weight one, neither the ordinary code sector nor any nonzero support sector contributes. At weight two, the ordinary sector contributes 144 individual Ising conformal vectors and one highest-weight vector for each of the 140 weight-four words. A nonzero support can contribute only if it has weight 32 and outside label zero; these sectors have multiplicity one. The exact count above supplies one such sector. Hence

\[
\boxed{\dim V_2=144+140+1=285.}
\]

Writing \(\chi_V=P(j)\), the coefficient of \(j\) in the degree-three polynomial \(P\) is odd, since \(j\equiv\Delta^{-1}\pmod2\) and the coefficients at grades one and two in \(j^3\) are even. In the notation of the [critical parity note](../work/framed-critical-parity-count.md),

\[
R_3(z)=z^6P(z^{-2})=1+z^4+P(0)z^6\pmod2.
\]

Thus universal claims \(R_n=1\) or \(R_n\in\mathbb F_2[z^8]\) fail on an actual framed VOA. This example does not by itself refute membership in \(\mathbb F_2[z^4]\), and does not determine \(P(0)\bmod2\). It is not a counterexample to Lin–Pei.

## Verification

Run from the repository root:

```sh
uv run python research/lin-pei-divisibility/msg/framed-projective-family-check-2026-10-06.py
```

The complete saved script passes, including all 10668 minimum-support evaluations, all 317 kernel computations, direct phase replay, and the two independent weight-four counts. The mathematical realization premise is the previously reviewed Clifford theorem. A separate reader should review this diagnostic before promoting its conclusion to a canonical result.
