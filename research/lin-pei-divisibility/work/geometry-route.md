# Higher genus geometry route

Status: a precise reduction and several obstructions, not a proof of the divisibility conjecture. Sources and calculations checked on 2026-09-29.

## Scope

For the VOA class in [the problem](../input/problem.md), put

\[
Z_V(q)=\sum_{m\geq 0}(\dim V_m)q^{m-n},\qquad c=24n.
\]

The desired conclusion is equivalently \(12\mid n\operatorname{CT}Z_V\). This note investigates whether the geometry of partition functions on moduli of curves supplies the missing arithmetic without assuming an assignment to TMF.

## Established geometric input

Carpi and Codogni, [*Vertex operator algebras, partition functions and Teichmüller modular forms*, arXiv:2605.26972v1](https://arxiv.org/html/2605.26972v1), Theorem 1.1 and Section 7, construct for every holomorphic VOA of central charge \(c\) normalized sections

\[
F_{V,g}\in H^0(\overline{\mathcal M}_g,\lambda_g^{\otimes c/2}).
\]

For \(g=1\), the pointed genus-one stack is meant. Their Section 2.2 defines holomorphic to include strong rationality; its use of regularity is equivalent to rationality plus \(C_2\)-cofiniteness in this setting. Thus the input covers the exact class in this research problem; unitarity is not an assumption of the partition-function construction.

Definitions 7.1–7.2 fix the otherwise scalar-ambiguous identification of the covacuum line with the Hodge power by requiring value 1 at the maximally nonseparating boundary. The universal Heisenberg factor in Proposition 7.6 then gives, in the usual genus-one coordinate,

\[
F_{V,1}=\eta^{24n}Z_V=\Delta^n Z_V.
\]

Section 10 obtains both kinds of boundary compatibility. With pullbacks by the gluing and forgetful maps suppressed, these read

\[
\sigma_g(F_{V,g})=F_{V,g-1},\qquad
\sigma_{g,h}(F_{V,g})=F_{V,h}\otimes F_{V,g-h}.
\]

Consequently the normalized partition function is a group-like stable Teichmüller modular form. This is substantially more information than genus-one modularity.

The theorem and its sewing construction are over \(\mathbb C\). They do not state that the normalized sections descend to integral sections over \(\mathbb Z\), have integral expansion in every sewing coordinate, or have an associated integral index. Full Siegel Fourier integrality is now known to be false in general: the subsequent [actual nonintegrality theorem](genus-two-nonintegrality.md) constructs normalized genus-two coefficients with unbounded denominators at two and three. Weaker arithmetic of selected coefficient combinations remains a separate possible input.

## Genus-one stack obstruction

The genus-one section is already integral in the ordinary modular-form sense: \(\Delta^n Z_V\) has integral Fourier coefficients. This alone gives no Lin–Pei congruence. For every integer \(r\), the form

\[
F_r=E_4^{3n}+r\Delta^n
\]

is an integral modular form of weight \(12n\), with leading Fourier coefficient 1, and

\[
F_r/\Delta^n=j^n+r.
\]

Its character constant coefficient varies by 1 as \(r\) varies by 1. For sufficiently large nonnegative \(r\), all coefficients are nonnegative integers: the usual expansion of \(j\) has positive coefficients, so the same is true of \(j^n\), and only the constant changes. This is a counterexample to an implication from these modular properties, not an actual VOA counterexample.

Stack stabilizers do not remove the freedom. At the two elliptic points the Hodge fiber has characters of orders 4 and 6, while the generic stabilizer has order 2. The exponent \(12n\) makes all these characters trivial. Therefore the elementary requirement that a section be invariant at an elliptic point imposes no additional vanishing there. The local stabilizer argument cannot detect \(n\operatorname{CT}Z_V\bmod12\).

An ordinary Euler characteristic of the line bundle likewise depends on \(\lambda^{12n}\), not on the choice of its section: the weight-\(12n\) holomorphic modular-form space has dimension \(n+1\). Varying the section by \(r\Delta^n\) leaves that geometric input unchanged. A successful index argument must construct an object that retains the section or VOA, and must prove the claimed integer-valued index formula; the factor \(1/24\) occurring in stack degree calculations is not itself such a formula.

## Explicit genus-two obstruction

There is a stronger finite-genus obstruction already at \(n=1\). Write \(d=\dim V_1\), so a possible genus-one character is

\[
Z_d=j+d-744,
\qquad
F_{d,1}=E_4^3+(d-744)\Delta.
\]

Let \(\psi_4,\psi_6\) be the normalized degree-two Siegel Eisenstein series. Put

\[
\psi_{12}=\frac{\psi_4^3-\psi_6^2}{1728},
\]

and normalize the degree-two cusp form \(\chi_{12}\) so that its restriction to the separating diagonal is \(\Delta\otimes\Delta\). Then

\[
F_{d,2}=\psi_4^3+(d-744)\psi_{12}
 +(d-744)(d+984)\chi_{12}
\tag{1}
\]

is a holomorphic degree-two Siegel modular form for every \(d\in\mathbb C\), with the required genus-one boundary restrictions. This is the formula in Gaberdiel–Volpato, [arXiv:0903.4107v1](https://arxiv.org/abs/0903.4107v1), Section 4.2.2, equations (4.37)–(4.40), also reproduced in Gaberdiel–Keller–Volpato, [arXiv:1002.3371v2](https://arxiv.org/abs/1002.3371v2), equation (3.24).

Here is a direct check of the separating condition. Let \(X=E_4^3\) and \(a=d-744\). The diagonal restrictions are

\[
\psi_4^3\mapsto X\otimes X,\quad
\psi_{12}\mapsto X\otimes\Delta+\Delta\otimes X-1728\Delta\otimes\Delta,
\quad
\chi_{12}\mapsto\Delta\otimes\Delta.
\]

The last coefficient in (1) is \(a(a+1728)\), so restriction yields

\[
X\otimes X+a(X\otimes\Delta+\Delta\otimes X)
 +a^2\Delta\otimes\Delta
=F_{d,1}\otimes F_{d,1}.
\]

Under the nonseparating Siegel operator, \(\psi_4^3\), \(\psi_{12}\), and \(\chi_{12}\) map to \(X\), \(\Delta\), and 0, respectively; hence \(\Phi(F_{d,2})=F_{d,1}\).

Taking \(d=1\) supplies a formal character and genus-two section with the relevant modularity, holomorphy, normalization, and boundary factorization but with \(12\nmid d\). It supplies no VOA. Therefore these properties alone cannot prove even the \(n=1\) instance.

The published construction extends the same freedom further: arXiv:0903.4107 equation (4.42) gives a degree-three form for arbitrary \(d\); its Section 4.3 constructs degree-four boundary-compatible forms polynomial in \(d\). ArXiv:1002.3371 Section 5.1 explicitly distinguishes genus-1 through genus-4 vacuum amplitudes with correct modular and factorization behavior for arbitrary current number from amplitudes realizable by an actual chiral algebra. No impossibility statement for *all* genera follows from this finite-genus example.

## Arithmetic gap in sewing

A higher genus sewing coefficient is generally a contracted correlation function. In a homogeneous basis it uses the inverse Gram matrix of the invariant bilinear form, together with VOA structure constants. A priori this is a complex number or a rational function of insertion positions. Unlike a genus-one character coefficient, it is not the dimension of a graded piece.

The \(c=24\) example makes this distinction explicit. In arXiv:1002.3371 equations (3.27)–(3.30), the contracted current invariant is

\[
I_d=\sum_a\operatorname{Tr}_{V_1}(J_0^aJ_0^a)
=\frac{d^2}{12}-2d
\tag{2}
\]

in an orthonormal basis with the paper's convention for the currents. Equation (2) is an identity of contractions of the structure constants. Calling it a trace does not make it an integer: the endomorphism being traced has no supplied integral lattice or integer eigenvalues.

Even imposing the extra condition \(I_d\in\mathbb Z\) would only give

\[
12\mid d^2\quad\Longleftrightarrow\quad6\mid d,
\]

not \(12\mid d\). For example, \(d=6\) makes (2) an integer. This calculation does not assert that \(d=6\) is realizable by a VOA or by an integral genus-two theory; it shows the exact weakness of that single proposed arithmetic input.

A prospective integral sewing theorem would need a precise model of the VOA and its invariant pairing, a specified integral coordinate/trivialization, and control at both primes 2 and 3. Inverting these primes would discard exactly the information required here. None of those additions is part of the strongly rational complex VOA hypothesis or the cited all-genus complex-analytic construction.

## Stable Siegel obstruction

One cannot replace the stable Teichmüller form by a stable Siegel form in order to apply the classification by lattice theta series. For nonlattice **unitary** holomorphic VOAs, Carpi–Codogni Section 10 establishes that their partition functions lie outside the stable Siegel image; the same argument excludes any fixed positive power from being a Siegel pullback in sufficiently large genus. Theorem 10.1 supplies linear independence, while Example 13.8 and Theorem 13.9 distinguish their full partition functions from lattice partition functions.

There is a source-scope caveat: Proposition 10.4 is written without a unitarity hypothesis, but its proof invokes Example 13.8, which explicitly assumes the competing VOA is simple unitary. Proposition 10.3 also explicitly states where unitarity is needed. The argument has therefore only been used here for the unitary subclass. No unconditional assertion that *every* nonlattice VOA lies outside the Siegel image is needed or claimed.

This matters because a theta-series or lattice proof, if available, would otherwise look like a proof for arbitrary VOAs after appealing to higher genus. The nonlattice unitary examples already show that the required extension from moduli of curves to all principally polarized abelian varieties is false for the complete VOA class in the problem.

## Exact remaining geometric question

Define \(\mathscr G_n\) to consist of normalized weight-\(12n\) stable Teichmüller modular forms \(F=(F_g)\) satisfying both boundary conditions above and such that

\[
F_1/\Delta^n\in q^{-n}\mathbb Z_{\geq0}[[q]],\qquad
[q^{-n}](F_1/\Delta^n)=1.
\]

The notation for nonnegative Laurent series means nonnegative integer coefficients with no terms below \(q^{-n}\). Every VOA in the problem gives an element of \(\mathscr G_n\). Thus the statement

\[
F\in\mathscr G_n\quad\Longrightarrow\quad
12\mid n\operatorname{CT}(F_1/\Delta^n)
\tag{3}
\]

would be a sufficient geometric theorem. It is not proved here or by the cited partition-function theorem. The assertion is potentially stronger than the original VOA conjecture because not every group-like form has been shown to be a VOA partition function; the reconstruction direction is part of Carpi–Codogni Conjecture 10.6.

The remaining promising question is therefore arithmetic about selected combinations of coefficients of *all-genus group-like sections*, or a direct restriction on the realizability of their contracted coefficients by a VOA. Full Fourier integrality cannot serve as a universal premise: the [actual charge-216 construction](genus-two-nonintegrality.md) has coefficient \(2169/2\), and its nonintegral genus-two boundary also rules out an integral genus-three lift. Ordinary integral genus-one modularity, elliptic-point invariance, and complex modularity/factorization through genus four have the other explicit limitations recorded above. The [integral-refinement audit](geometric-integrality.md) proves that canonical local sewing needs unimodular invariant pairings, and that even the actual Moonshine character has no nonnegative Jacobi lift at index one. It also isolates the information lost by ordinary categorical and line-bundle indices. No actual VOA counterexample to Lin–Pei and no unconditional all-VOA proof were obtained on this route.

## Review

An independent review on 2026-09-29 checked the two genus-two boundary restrictions against the original formulas, the genus-four scope, the contracted trace formula, and the sufficient all-genus reduction. It identified the unitarity dependency in the proof of Proposition 10.4; the stable Siegel discussion above was narrowed accordingly. The original PDF pages containing equations (3.24) and (3.27)–(3.30) were also visually checked to avoid text-extraction errors.
