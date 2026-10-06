# Rank-forty cancellation review

This is an independent complete mathematical and saved-file review of [the rank-forty neighbor cancellation](2026-10-06-arithmetic-rank40-neighbor-cancellation.md). The saved candidate was read in full, together with the exact [dual-theta criterion](2026-10-06-arithmetic-even-dual-theta-gate.md), the [rank-sixteen exchange proof](2026-10-06-rank16-swap-review.md), and the needed [Niemeier coset identities](../work/niemeier-coset-parity.md). The result is **PASS**: the proposed argument closes the actual \(n=3,r=8,m=1\) gate.

## Integral construction

The exchange classification follows already from the actual rootless fixed lattice \(P^\rho\cong\sqrt2E_8\) of rank eight; no additional assumption on the negative lattice is necessary. Thus the original actual coupling has an orthogonal decomposition

\[
J/2J=H\perp E_1\perp E_2,
\]

with three plus spaces of dimension eight, where \(\bar\iota\) exchanges \(E_1,E_2\). Let \(N=1+\bar\iota\). The identity \((1+\iota)(1-\iota)=2\) gives

\[
2J\subset(1+\iota)J\subset J.
\]

The determinant of \(1+\iota\) is \(2^{12}\), so \((1+\iota)J/2J\) has dimension twelve. Hence \(N\) has rank twelve on the full reduction. Its rank on the exchanged pair is eight, leaving rank four on \(H\). Moreover \(N^2=0\), and

\[
q(N\bar y)=b(\bar y,\bar\iota\bar y)=0.
\]

The last equality follows from the exact equality \(B(y,\iota y)=0\), which holds because \(\iota\) is orthogonal and \(\iota^{-1}=-\iota\). Consequently \(\Lambda=NH\) is a maximal totally singular four-space, and \(\bar\iota\) fixes it pointwise. The half-dimension assertion has therefore been proved from the determinant and the actual exchange, rather than inferred from nilpotence.

Put \(M=P\perp J\). The code

\[
C=\operatorname{graph}(f)\perp\Lambda\subset M/2M
\]

has dimension twenty and is totally singular. If \(K\) is its inverse image in \(M\), then \([M:K]=2^{20}\), \(\det K=2^{40}\), and \(K/\sqrt2\) has determinant one. Its pairing is integral because \(C\) is polar-isotropic, and its norms are even because \(C\) is quadratically singular. Therefore the candidate \(T=K/\sqrt2\) is indeed an even unimodular positive definite lattice of rank forty. This uses the original \(f\), with no substituted coupling.

The exact dual formula is

\[
Q^*=\left\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\right\}.
\]

Thus \(R=\sqrt2Q^*\) is exactly the \(h=0\) sublattice of \(T\). Distinct \(h\in\Lambda\) specify disjoint cosets, so the later subtraction counts every vector once.

## Rank-forty coefficient

The weight-twenty scalar modular-form space has basis \(E_4^5,E_4^2\Delta\). The theta series is

\[
\Theta_T=E_4^5+cE_4^2\Delta,
\qquad c=|T_2|-1200\in2\mathbb Z.
\]

Direct multiplication gives

\[
[q^2]E_4^5=5\cdot2160+10\cdot240^2=586800,
\qquad
[q^2]E_4^2\Delta=480-24=456.
\]

Their residues are zero and eight modulo sixteen. Since \(c\) is even, \(16\mid|T_4|\). The coefficient is 456, as correctly stated in the candidate; the earlier prospect's 216 is a harmless historical arithmetic typo, with the same residue modulo sixteen.

## Pure coset count

A norm-four vector of \(T\setminus R\) has preimage \((x,y)\) with \(x^2+y^2=8\) and \(h\in\Lambda\setminus\{0\}\). When \(x=0\), the count is \(\sum_{h\ne0}j_h(4)\). Each such \(h\) is singular and nonzero. In the frozen identity

\[
j_h(4)=R_h+48-24j_h(2),
\]

antipodal pairing makes \(j_h(2)\) even, so its last term is divisible by sixteen. The constants sum to \(15\cdot48=720\), also divisible by sixteen. For each root, the character sum over \(\Lambda\setminus\{0\}\) is either fifteen or minus one, and is therefore minus one modulo sixteen. Thus the pure contribution is exactly

\[
\sum_{0\ne h\in\Lambda}j_h(4)\equiv-|J_2|\pmod{16}.
\]

This conclusion includes the rootless Niemeier case.

## Mixed coset count

The required \(E_8\) coset coefficients are \(2,16,56\). The first two were independently checked in [the exchange coupling bridge](2026-10-06-dyadic-rank72-coupling-bridge.md#low-coset-coefficient). The third can be verified entirely from the frozen Niemeier identity: embed an anisotropic \(E_8/2E_8\) class as \((a,0,0)\) in \(E_8^3/2E_8^3\). It is a root class, the other two zero cosets have minimum norm eight, and the root-class formula there gives \(j_a(3)=2(h-2)=2(30-2)=56\). Thus the three coefficient lists for \(P=E_8^2\) in the candidate are exact.

For \(x^2=y^2=4\), the single-singular coefficients are sixteen. The remaining coefficient is four on the pair of anisotropic projections. That entire permitted set of \(y\), with nonzero \(h\in\Lambda\), is \(\iota\)-stable and has free four-element orbits. Its contribution is therefore divisible by sixteen.

For \(x^2=6,y^2=2\), the coefficients are thirty-two or fifty-six. In the latter case each root fiber is antipodally paired, so \(56\cdot2\) is divisible by sixteen. This establishes the required divisor class by class.

For \(x^2=2,y^2=6\), the two single-anisotropic sets are exchanged by \(\iota\). Each has coefficient two, so their combined contribution is exactly \(4G\) with \(G\) as in the candidate, not \(2G\). It remains to check \(4\mid G\).

All \(120\cdot15\) summed classes are anisotropic, so the norm-six identity applies to every term. Its constant contribution is \(3600\), divisible by four, and its \(-4\) root-count term is manifestly divisible by four. The Fourier remainder is a sum over roots of

\[
\frac{S(v)}8\,T(w),
\]

where \(v\) and \(w\) are the \(E_1\) and \(H\) projections,

\[
S(v)=\begin{cases}
120,&v=0,\\
-8(-1)^{q(v)},&v\ne0,
\end{cases}
\qquad
T(w)=\begin{cases}
15,&w\in\Lambda,\\
-1,&w\notin\Lambda.
\end{cases}
\]

Here \(\Lambda^\perp=\Lambda\) inside \(H\), which justifies the second formula. Each \(S(v)\) is already divisible by eight, so taking this division before reducing modulo four is legitimate. It gives

\[
\frac{S(v)}8\equiv-(-1)^{q(v)}\pmod4,
\qquad T(w)\equiv-1\pmod4.
\]

The Fourier remainder is therefore congruent to

\[
\sum_{\rho\in J_2}(-1)^{q(\operatorname{pr}_{E_1}\bar\rho)}
=24h_J-2\#\{\rho\in J_2:q(\operatorname{pr}_{E_1}\bar\rho)=1\}.
\]

The selected root set is antipodally paired, so this integer is divisible by four. Hence \(4\mid G\), proving sixteen-divisibility of the last mixed contribution. No illicit division or pointwise root-orbit assumption is used.

Finally \(x^2=8,y=0\) is impossible outside \(R\), since \(f(\bar x)+h=0\) in \(E\perp H\) forces \(h=0\). These cases exhaust the possible even norms.

## Exact closure

The reviewed counts prove

\[
|(T\setminus R)_4|\equiv-|J_2|\pmod{16},
\qquad
|R_4|\equiv|J_2|\pmod{16}.
\]

At \(m=1\), the constant theta terms in the dual difference cancel. Multiplication by \(\eta^{-24}=q^{-1}(1+24q+\cdots)\) then selects exactly the coefficient of \(q\), namely \(|R_4|-|J_2|\). Any half-integral exponents in \(\Theta_{Q^*}\) cannot pair with this integral-power oscillator series. Thus the exact dual-theta criterion gives

\[
C_{L_c}+C_J\equiv0\pmod{16}.
\]

Both constants are already divisible by twenty-four. Their sum is consequently divisible by forty-eight, and the frozen companion transfer and fourth-sector criterion close the stated rank-seventy-two even-form, defect-one branch.

No remaining mathematical condition is hidden in the proposed neighbor: its construction and every coefficient comparison use the original actual coupling. The argument makes no claim for \(m>1\). Whole-file mathematical review: **PASS**.

## Final saved-file review

The complete formal note [Rank-seventy-two even defect one](../work/order-eight-even-rank72.md) was then read from its saved file, including the new Result, the compressed rank-sixteen classification, the new modular derivation of the \(E_8\) coset coefficients, every displayed equation (1)–(7), and the final divisibility step. Final saved-file mathematical review: **PASS**.

The Result retains the actual order, type, full-content, even-form, glue and defect hypotheses. Its specialization \(8\mid r\), \(0<r\le9\), \(m=3-r/4\) correctly gives \(r=8,m=1\). The compressed classification correctly uses only the rank-eight rootless fixed lattice; its generic regular vector belongs to the negative eigenspace, so the negative of the involution preserves the chamber. It then forces exchange of the two \(E_8\) factors, as in the independently reviewed detailed classification.

The new coset modular derivation also passes with the stated normalization. In weight four on \(\Gamma_0(4)\), the basis is \(C^2,CB,B^2\). An anisotropic coset has only odd powers and hence is a multiple of \(CB\); a nonzero singular coset has only even powers and zero constant term, hence is a multiple of \(B^2\). The rank-eight opposite-cusp constant is \(2^{-8}\). Since the transformed constants of \(C\) and \(B\) are \(2^{-3}\) and \(2^{-6}\), those of \(CB\) and \(B^2\) are exactly \(2^{-9}\) and \(2^{-12}\). Thus the multiples are \(2CB\) and \(16B^2\), and the norm-six coefficient is \(2(4+24)=56\), as written. The zero coset starts with nonconstant degree four.

The neighbor construction and all complement counts agree with the reviewed complete derivation. The final residue has the required modulus sixteen, its factor three comes from the established ordinary lattice divisor, and the cited canonical-tower criterion yields the stated twelve-divisibility. No further mathematical correction is required. Only this new formal file was reviewed in this final pass; the frozen prerequisite checks were not rerun.
