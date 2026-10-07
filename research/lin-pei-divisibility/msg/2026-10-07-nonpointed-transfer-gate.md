# Non-pointed extension transfer gate

Date: 2026-10-07. The [entry](../ENTRY.md), [fixed problem](../input/problem.md), and relevant local transfer records were read. The Markdown style skill is applied. This is a bounded new mechanism, with actual common-subalgebra and endpoint hypotheses; it establishes no universal VOA realization or orbifold connectivity statement.

**Finding.** A finite modular-matrix certificate gives a genuine non-pointed transfer at three. For the Fibonacci common category specified below and its two pairing extensions,

\[
2\dim W_n\equiv\dim V_n\pmod3,
\qquad 2\mid\dim V_n,\quad 2\mid\dim W_n.
\tag{1}
\]

Thus the three-primary Lin–Pei component transfers for every \(n\), and the full assertion transfers when \(n\) is even. This mechanism uses neither a group action nor a pointed intermediate. The presently exhibited actual realization has lattice endpoints and supplies no newly covered family. A precise obstruction below prevents this particular elliptic-row method from transferring the factor four with an odd multiplier.

## Prior route boundary

The [finite-group elliptic theorem](../work/finite-group-elliptic-congruence.md) already handles arbitrary finite, potentially nonabelian, groups under its explicit anomaly, fixed-point rationality, and actual magnetic-extension hypotheses. Replacing a cyclic group by a nonabelian group would repeat that result. The [pointed common-subalgebra theorem](../work/pointed-extension-prime-transfer.md) uses a controlled chain of actual prime cyclic orbifolds. Neither theorem assumes universal connectivity, and this note does not add it.

The new input is the integral row relation in (10), obtained directly from non-pointed modular data. It replaces the raw commuting-pair orbit count. The [common-subalgebra audit](common-subalgebra-coverage-2026-10-07.md) remains applicable: categorical dimension and the ordinary dimension of a fixed conformal grade are different quantities.

## Actual extension hypothesis

Let \(U\) be strongly rational of central charge \(24n\), \(n\ge1\). Assume an actual ribbon equivalence

\[
\operatorname{Rep}(U)\simeq
\mathcal F\boxtimes\mathcal F\boxtimes
\mathcal F^{\mathrm{rev}}\boxtimes\mathcal F^{\mathrm{rev}},
\tag{2}
\]

where \(\mathcal F\) is the positive-dimensional Fibonacci category with simples \(0,1\), fusion \(1\otimes1=0\oplus1\), dimension \(\varphi=(1+\sqrt5)/2\), and twist \(\theta_1=e^{4\pi i/5}\). Label the sixteen actual \(U\)-modules \(M_{ijkl}\), \(i,j,k,l\in\{0,1\}\), in the displayed factor order. Suppose \(V,W\) are actual strongly rational holomorphic conformal extensions with

\[
V|_U=\bigoplus_{i,j}M_{ijij},
\qquad
W|_U=\bigoplus_{i,j}M_{ijji}.
\tag{3}
\]

There is no hypothesis that \(U\) itself factors as a tensor product of four VOAs. The categorical factorization (2), the actual conformal inclusion, and the actual decompositions (3) are the premises. No reconstruction theorem is used to infer CFT type, positivity, rationality, or existence of either endpoint from a formal character sum.

The underlying objects in (3) are those of the diagonal and crossed products of Fibonacci diagonal algebras; no uniqueness of the extension multiplication is required. They each have categorical dimension \((\varphi+2)^2=5\varphi^2\). This is an algebraic integer that is a unit at two and three, not an integer orbifold order. The multiplier two in (1) comes from the modular row relation; it is not asserted to be a categorical index.

## Modular normalization

Put

\[
\zeta=e^{2\pi i/5},\quad
\varphi=1+\zeta+\zeta^{-1},\quad
\Delta=\varphi+2,\quad
B=\begin{pmatrix}1&\varphi\\ \varphi&-1\end{pmatrix},
\qquad R=\mathbb Z[\zeta,1/5].
\tag{4}
\]

The positive Fibonacci \(S\)-matrix is \(B/\sqrt\Delta\). The dimension and matrix calculation is in [Davydov–Booker, Proposition 15](https://arxiv.org/html/1103.3537v1#S3.SS5). Here twists are fixed explicitly by \(e^{2\pi ih}\): their §5.2 gives the \(G_{2,1}\) and \(F_{4,1}\) conformal weights \(2/5\) and \(3/5\), respectively. This avoids ambiguity from parametrizations that reverse the twist.

In lexicographic order \(0000,0001,\ldots,1111\), the normalized modular matrices for (2) are

\[
S=\frac{B^{\otimes4}}{\Delta^2},\qquad
T_{ijkl,ijkl}=\zeta^{2(i+j-k-l)}.
\tag{5}
\]

They are the actual character matrices. Indeed, \(c=24n\) makes the character \(T\)-matrix equal to the conformal twist. [Dong–Lin–Ng, Theorem 3.10](https://msp.org/ant/2015/9-9/ant-v9-n9-p03-s.pdf#page=23) identifies the character \(S\)-matrix with (5) up to sign. The standard data obey \(S^2=(ST)^3=I\); replacing \(S\) by \(-S\) violates the character modular relation \((ST)^3=S^2\). Thus the sign is positive. The same theorem gives finite modular image without any extra positivity assumption on nonvacuum module weights.

All entries lie in \(R\), since

\[
\Delta(3-\varphi)=5.
\tag{6}
\]

Inverses also have entries in \(R\), from \(S^{-1}=S\) and \(T^{-1}=T^4\). The finite image can alternatively be seen from \(S^2=(ST)^3=T^5=I\), which factors the representation through the finite triangle group of type \((2,3,5)\).

## Local elliptic integrality

Let \(f\) be the column of the sixteen module characters, with normalization \(q^{L_0-n}\). Each entry has integral coefficients in a fractional Laurent series with finitely many negative powers. Every modular translate of any entry is an \(R\)-linear combination of these entries, by (5)–(6). Finite image therefore gives a finite family of translates with coefficients in \(R\), permuted by the modular group.

Apply the [monic-polynomial argument](../work/cyclic-elliptic-congruence.md#a-monic-polynomial-lemma) to this family. Its elementary symmetric functions are full modular functions holomorphic on the upper half-plane, hence polynomials in \(j\). Successive subtraction of the leading Laurent coefficient times powers of \(j\) shows that these polynomials belong to \(R[j]\). Consequently every entry of \(f\) is integral over \(R[j]\). This argument works over the localization \(R\) and does not require the character basis to be linearly independent.

At the elliptic points

\[
\rho=(-1+\sqrt{-3})/2,\qquad i,
\qquad j(\rho)=0,\quad j(i)=1728,
\]

all entries of \(f(\rho)\) and \(f(i)\) are integral over \(R\). Let \(\overline R\) denote the integral closure of \(R\) in an algebraic closure of its fraction field. The entries belong to \(\overline R\), and

\[
\overline R\cap\mathbb Q=\mathbb Z[1/5],\qquad
\ell\overline R\cap\mathbb Z=\ell\mathbb Z
\quad(\ell=2,3).
\tag{7}
\]

For the first equality, transitivity of integrality reduces to the integrally closed ring \(\mathbb Z[1/5]\); the second follows by dividing a rational integer by \(\ell\). This is the denominator condition actually needed by the transfer.

More generally, take an actual common strongly rational conformal subalgebra and two actual holomorphic endpoints at charge \(24n\), with its finite character representation over \(\mathcal O_K[1/M]\). Its actual module-character vector retains integral Fourier coefficients, holomorphy on the upper half-plane, and only finitely many negative fractional powers. Let \(\ell\nmid M\) be prime, \(e\ge1\), and \(t\in\mathbb Z\). If the actual branching rows \(a,b\) satisfy

\[
t b-a=x\bigl(\sigma(\gamma)-I\bigr)+\ell^e y,
\qquad x,y\in\mathcal O_K[1/M]^r,
\tag{8}
\]

and \(\gamma\) fixes \(i\) or \(\rho\), evaluation gives the corresponding elliptic-value congruence modulo \(\ell^e\). When \(\ell^e\mid24\) and \(j(\tau_0)\equiv0\pmod{\ell^e}\), the polynomial constant-coefficient congruence transfers it to the desired ordinary character coefficients. The explicit row condition is essential; denominator coprimality alone does not supply it.

## Three-primary certificate

Write the two branching rows as

\[
a_{ijkl}=\delta_{ik}\delta_{jl},\qquad
b_{ijkl}=\delta_{il}\delta_{jk}.
\tag{9}
\]

Over \(R/3R=\mathbb F_3[\zeta]/(1+\zeta+\zeta^2+\zeta^3+\zeta^4)\), the following exact identity holds:

\[
2b-a=x(ST-I).
\tag{10}
\]

The nonzero entries of one certificate \(x\) are as follows; every omitted entry is zero.

| Label | Entry of \(x\) modulo three |
| --- | --- |
| 0000 | \(1+2\zeta+\zeta^2+\zeta^3\) |
| 0001 | \(1+2\zeta^3\) |
| 0010 | \(1+2\zeta^3\) |
| 0011 | \(1+\zeta^2+2\zeta^3\) |
| 0100 | \(2+\zeta^2\) |
| 0101 | \(\zeta^2+2\zeta^3\) |
| 0110 | \(2+\zeta+2\zeta^2+2\zeta^3\) |
| 0111 | \(2+2\zeta+\zeta^2+\zeta^3\) |
| 1000 | \(2+2\zeta+2\zeta^2+\zeta^3\) |
| 1001 | \(2+\zeta+\zeta^2\) |

This is a finite polynomial identity, checked by direct multiplication and reduction by the displayed cyclotomic polynomial. The [standalone certificate verifier](2026-10-07-nonpointed-transfer-check.py) implements precisely this calculation without external packages or numerical approximation. Since \(3\) has order four modulo five, the quotient is also the field \(\mathbb F_{81}\), although verification of (10) needs only its polynomial-ring description.

Lift \(x\) to \(R^{16}\). Equation (10) says that \(2b-a-x(ST-I)\in3R^{16}\). Since \(ST\) fixes \(\rho\),

\[
2Z_W(\rho)-Z_V(\rho)\in3\overline R.
\tag{11}
\]

For actual holomorphic endpoints, \(Z_V=P_V(j)\), \(Z_W=P_W(j)\), with \(P_V,P_W\in\mathbb Z[j]\). Thus the left side of (11) is a rational integer, and (7) makes it divisible by three. The frozen [constant-coefficient congruence](../work/modular-route.md), \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), proves the first claim in (1).

## Parity and the factor-four obstruction

Over \(R/2R\), there is a second exact row identity

\[
a=y(S-I),
\tag{12}
\]

where

\[
y_{0000}=y_{0101}=1,\qquad
y_{0010}=y_{0111}=1+\zeta^2+\zeta^3,
\]

and every other entry is zero. The same standalone verifier checks (12). At \(i\), this gives \(Z_V(i)\in2\overline R\), hence \(2\mid P_V(1728)\) by (7). Since \(1728\) is even and the constant-coefficient congruence applies, \(2\mid\dim V_n\). Swapping the last two categorical factors commutes with \(S\) and carries \(a\) to \(b\), proving the same assertion for \(W\).

The stronger modulus four cannot be obtained by simply replacing (12) with an odd-multiplier transfer certificate. Indeed, the exact characteristic-zero identities give

\[
Sa^{\mathsf t}=a^{\mathsf t},\qquad
aa^{\mathsf t}=4,\qquad ba^{\mathsf t}=2.
\tag{13}
\]

Every row in \(\operatorname{row}_R(S-I)+4R^{16}\) therefore pairs with \(a^{\mathsf t}\) to an element of \(4R\). But for odd \(t\),

\[
(t b-a)a^{\mathsf t}=2t-4\notin4R.
\tag{14}
\]

Thus no such row certificate exists. This is an obstruction to the stated elliptic-row method, not a VOA counterexample and not a proof that the factor-four divisibility or another transfer argument is impossible. For even \(n\), the parity already proved implies \(4\mid n\dim V_n\) and \(4\mid n\dim W_n\); combining it with the three-primary transfer gives full Lin–Pei equivalence in that range.

## Actual realization and remaining gate

The hypotheses are realized: take

\[
U=G_{2,1}^{\otimes2}\otimes F_{4,1}^{\otimes2}\otimes E_{8,1}
\quad(c=24).
\tag{15}
\]

The actual conformal embedding \(G_{2,1}\otimes F_{4,1}\subset E_{8,1}\), with opposite Fibonacci categories, is recorded in [Davydov–Booker, §5.2](https://arxiv.org/html/1103.3537v1#S5.SS2). Its vacuum branching is the diagonal sum \((0,0)\oplus(1,1)\). Pairing the two \(G_2\) factors with the two \(F_4\) factors in either order gives the two extensions in (3). Both abstract endpoint VOAs are \(E_{8,1}^{\otimes3}\); their \(U\)-branching rows differ. These endpoints are already lattices, so this example verifies actual applicability without enlarging known Lin–Pei coverage.

The common category (2) is not pointed: its only invertible simple is the vacuum. Its global dimension is

\[
\Delta^4=50+75\varphi\notin\mathbb Z.
\tag{16}
\]

Hence it also cannot be the twisted double of a finite group, whose global dimension is the integer \(|G|^2\). Accordingly the pointed theorem and the finite-group commuting-pair theorem do not apply to this supplied common base. This does not exclude a different pointed or group bridge for particular endpoints.

The next useful realization question is narrow: find an actual common \(U\) and both extensions (3) for which one endpoint is an established seed and the other is not already covered by lattice, frame, current, or prior orbifold arguments. No such example is supplied here. In particular, no theorem checked here produces (2)–(3) for an arbitrary current-free holomorphic VOA. The category-theoretic existence of the two diagonal algebra objects is not substituted for that missing actual realization.

## Verification

The saved verifier passed both exact polynomial identities. On 2026-10-07, independent reviewer `/root/nonpointed_transfer/fib_transfer_audit` checked modular normalization, finite image, local elliptic integrality, descent to ordinary integers, both row identities using independent arithmetic, the parity conclusion, and the restricted meaning of the factor-four obstruction. The same reviewer then read the complete saved note, reran the saved verifier, and reopened the actual conformal-embedding source. The reviewer requested two precision clarifications, now incorporated: the general lemma retains the actual character and integral Fourier hypotheses, and the algebra discussion claims only the specified underlying objects. Final review status: **PASS**. Author readback also passed. Root subsequently read the complete note and all sixteen numbered displays, accepted the conditional scope and method boundary, and froze this lane without claiming new actual coverage. No canonical result/status file is changed by this lane.
