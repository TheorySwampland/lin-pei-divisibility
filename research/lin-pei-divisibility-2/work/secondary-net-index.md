# Secondary index and the critical coefficient

Research date: 2026-10-22. The supplied VOA–net theorem is adopted at commit `1581d4c` under its original unitarity hypothesis. The new result here is an exact computation in a secondary elliptic quotient: the full obstruction class has order \(24/\gcd(24,\dim V_n)\), and its annihilation by \(2n\) is equivalent to the requested divisibility. The computation is unconditional. Its interpretation as a deformation invariant of every associated conformal net requires additional field-theory structure; that realization and the annihilation theorem are not established here.

## Algebraic secondary class

Let \(V\) be a strongly rational holomorphic VOA of central charge \(24n\), and write

\[
Z_V=P(j)=\sum_{p=0}^{n}b_pj^p,
\qquad D_n=[q^0]Z_V,
\qquad W_V=\Delta^{-2n}Z_V.
\tag{1}
\]

No unitarity is needed in this section. The modular function \(Z_V\) has integral Laurent coefficients and no pole in the upper half-plane, so \(P\in\mathbb Z[j]\). The normalization \(W_V\) is the one in the [net bridge](net-bridge.md).

Let \(\mathrm{MF}^{!}_k\) denote the complex vector space of weakly holomorphic modular forms of weight \(k\) for \(\mathrm{SL}_2(\mathbb Z)\). Define

\[
\mathcal A_n
=\frac{\mathbb C((q))}
{\mathrm{MF}^{!}_{2-24n}+2\mathbb Z((q))},
\qquad
s(V)=\left[-\frac{W_V}{12}\right]\in\mathcal A_n.
\tag{2}
\]

The quotient is an additive group. Addition of a modular form and addition of an even integral Laurent series are the two specified ambiguities.

**Proposition.** The class (2) satisfies

\[
\operatorname{ord}s(V)=\frac{24}{\gcd(24,D_n)}.
\tag{3}
\]

In particular,

\[
2n\,s(V)=0
\quad\Longleftrightarrow\quad
12\mid nD_n
\quad\Longleftrightarrow\quad
\frac{24}{\gcd(24,2n)}\mid D_n.
\tag{4}
\]

**Proof.** Since \(\Delta^{2n}\) and \(\Delta^{-2n}\) both have integral Laurent expansions, multiplication gives an additive-group isomorphism

\[
T_n:\mathcal A_n\longrightarrow\mathcal A_0,
\qquad [f]\longmapsto[\Delta^{2n}f].
\tag{5}
\]

It takes the modular ambiguity onto \(\mathrm{MF}^{!}_2\). This is an algebraic identification of quotients; it does not require a physical theory whose Witten genus is \(\Delta^{2n}\).

For \(p\ge1\), put

\[
H_p=E_4^{3p-1}E_6\Delta^{-p}
=j^p\frac{E_6}{E_4}
=-\frac1p\,q\frac{d}{dq}j^p.
\tag{6}
\]

The first expression shows that \(H_p\in\mathrm{MF}^{!}_2\), including at zeros of \(E_4\). The last expression shows that \([q^0]H_p=0\). Since \(E_4\equiv E_6\equiv1\pmod{24}\) and \(E_4^{-1}\in\mathbb Z[[q]]\),

\[
j^p-H_p
=j^p\frac{E_4-E_6}{E_4}
\in24\mathbb Z((q)).
\tag{7}
\]

Consequently \([j^p/12]=0\) in \(\mathcal A_0\), and \([q^0]j^p\in24\mathbb Z\). Thus

\[
T_ns(V)=\left[-\frac{P(j)}{12}\right]
=\left[-\frac{b_0}{12}\right]
=\left[-\frac{D_n}{12}\right].
\tag{8}
\]

Every weakly holomorphic modular form of weight two has zero constant term: its differential \(f(\tau)d\tau\) descends to the compact modular curve and has no possible residue except at the cusp, where the residue theorem forces it to vanish. Hence constants inject into \(\mathcal A_0\) modulo \(2\mathbb Z\). The constant class in (8) has the order in (3), proving (4). ∎

Equivalently, the functional

\[
\vartheta_n:\mathcal A_n\longrightarrow\mathbb C/\mathbb Z,
\qquad
\vartheta_n([f])=\frac12[q^0](\Delta^{2n}f)
\tag{9}
\]

is well defined and satisfies

\[
\vartheta_n(s(V))=-\frac{D_n}{24},
\qquad
\vartheta_n(2ns(V))=-\frac{nD_n}{12}
\pmod{\mathbb Z}.
\tag{10}
\]

Unlike a bare central-charge anomaly, this class retains exactly the critical coefficient modulo 24. The nonconstant powers of \(j\) disappear for the explicit reason (7).

## Physical candidate

[Gaiotto–Johnson-Freyd, arXiv:1904.05788v1](https://arxiv.org/html/1904.05788v1), §§2.1, 2.3–2.4 and §4.1, equations (6), (8)–(11), and (33)–(35), propose a secondary invariant with the quotient used above. Their three right-moving free fermions have supercurrent \(\bar G=i\bar\psi_1\bar\psi_2\bar\psi_3\), and their mock-modular primitive has holomorphic part \(2F_1\), where \(F_1=-1/24+\mathbb Z[[q]]\). Negative anomaly degree is treated through relative QFTs in §2.1, footnote 10.

Consider the candidate tensor theory

\[
\mathcal B_V=V\otimes\overline{\mathrm{Fer}}(3).
\tag{11}
\]

Its anomaly degree is \(3-48n\), and the secondary quotient has bulk degree \(4-48n\equiv4\pmod8\), giving the even integral ambiguity in (2). Tensor factorization gives the mock primitive \(2W_VF_1\). The Ramond minimum of the three fermions is \(3/16\), whereas \(c_R/24=1/16\); thus \(\bar G_0^2\ge1/8\). There are no right-moving supersymmetric Ramond ground states, so the ground-state correction vanishes. The resulting proposed secondary class is exactly

\[
[2W_VF_1]=[-W_V/12]=s(V).
\tag{12}
\]

The accepted supplied theorem gives a holomorphic completely rational net \(A_V\), its actual graded vacuum Hilbert space, and the original trace \(Z_V\). It thereby supplies the left factor and its analytic trace in (11). It does not by itself construct the relative supersymmetric field theory, its deformations, or its sewing on every bordism needed for the Gaiotto–Johnson-Freyd invariance argument. Equation (12) is therefore a factorization computation conditional on that physical realization, while (2)–(10) are established algebra independently.

## Annihilation target

If (12) is realized as the secondary invariant of \(\mathcal B_V\), the exact additional theorem required is

\[
2n\,\operatorname{Sec}(\mathcal B_V)=0.
\tag{13}
\]

A supersymmetric nullhomotopy of the direct sum of \(2n\) copies of \(\mathcal B_V\) would suffice. Such a nullhomotopy is stronger than the vanishing of this particular invariant.

[Gaiotto–Johnson-Freyd–Witten, arXiv:1902.10249v1, §3.3](https://arxiv.org/html/1902.10249v1#S3.SS3), equations (3.21)–(3.23), construct the sphere nullhomotopy with multiplier 24. Tensoring that construction with \(V\) supplies only \(24\operatorname{Sec}(\mathcal B_V)=0\), which already follows algebraically from (2). It gives the required multiplier \(2n\) only in the tautological range \(12\mid n\).

This distinction prevents interpreting existence of a coefficient-sensitive secondary invariant as a proof that it vanishes. Even a full realization of (12) would still leave (13) to establish.

## Evaluation-defect obstruction

A tempting shorter argument applies the stable homotopy operation \(\nu\in\pi_3\mathbb S\cong\mathbb Z/24\) to the invertible net and then restricts its evaluation diagram to \(V_n\). The restriction is not an operation in the conformal-net 3-category.

Let \(P_n\) be the finite-rank spectral projection of the vacuum representation onto \(V_n\). If \(D_n>0\), then \(P_n\) is nonzero and proper. If it were a vacuum-sector intertwiner, it would commute with every local algebra \(A_V(I)\). Irreducibility of the vacuum representation would then force \(P_n\) to be scalar, a contradiction. If \(D_n=0\), the desired divisibility is already automatic.

Therefore the identities satisfied by evaluation and coevaluation cannot simply be projected onto \(V_n\). Annulus evolution remembers \(L_0\), but its geometric covariance is additional to being a sector intertwiner. A trace-compatible extension must handle that covariance; inserting an arbitrary spectral projection into a topological defect diagram does not do so.

[Douglas–Henriques, arXiv:1103.4187v1, §§6–7](https://arxiv.org/html/1103.4187v1#S7), construct the \(\nu\)-invariant of invertible nets in a Picard 3-groupoid and compute a primitive 24th root on one free fermion. That result does not identify its scalar with (12), nor supply the projection or deformation needed for (13).

## Relative-index test

There is another precise route that requires less than a map from all VOAs to TMF. [Johnson-Freyd–Yamashita, arXiv:2404.06333v1](https://arxiv.org/html/2404.06333v1), Assumptions 3.1 and 3.11 and Proposition 3.85, obtain an integral relative spin/string pairing for a spectrum of theories with compatible string orientation, \(KO((q))\) character, rational modular character, and a specified anomaly-vanishing input. No comparison map to TMF is assumed. The paper does not construct such a spectrum from arbitrary conformal nets.

For an element \(x_V\) of degree \(-48n\) with character \(W_V\), their formula would give

\[
\langle x_V,y\rangle
=\frac12[q^0]\bigl(\Delta W_V\,\operatorname{Wit}_{\rm rel}(y)\bigr)
\in\mathbb Z,
\qquad
y\in\pi_{48n-20}(M\mathrm{Spin}/M\mathrm{String}).
\tag{14}
\]

A particularly targeted sufficient test would be a relative bordism class satisfying

\[
\operatorname{Wit}_{\rm rel}(y_n)
\equiv\frac n6 E_2\Delta^{2n-1}
\pmod{\mathrm{MF}^{!}_{24n-10}}.
\tag{15}
\]

The weight and dimension in (15) match: \(12(2n-1)+2=24n-10\). The modular ambiguity contributes a weight-two modular form to (14), hence has zero constant term. Since \(E_2\equiv1\pmod{24}\), the fractional part of the pairing would be

\[
\frac n{12}[q^0](E_2Z_V)
\equiv\frac{nD_n}{12}\pmod{\mathbb Z}.
\tag{16}
\]

The subsequent [relative-class construction](relative-index-class.md) realizes this test in every degree modulo modular forms and even integral Laurent series. That extra ambiguity changes (14) by an integer, so it is sufficient for the arithmetic implication. Literal equality modulo modular forms alone remains a stronger assertion. The net-theoretic integral pairing (14) is still unconstructed.

The obvious product construction does not provide the missing factor at 2. Let \(u=[D^4,S^3_{\rm Lie}]\); the cited paper's Lemmas 3.37 and 3.43 give \(\operatorname{Wit}_{\rm rel}(u)=E_2/12\) and the product formula. If a string manifold \(M\) has Witten genus \(a\Delta^{2n-1}\), then \(u\times M\) gives the fractional pairing

\[
\frac a{24}[q^0](E_2Z_V)
\equiv\frac{aD_n}{24}\pmod{\mathbb Z}.
\tag{17}
\]

The string-genus image in Fact 3.95 forces

\[
\frac{24}{\gcd(24,2n-1)}\mid a.
\tag{18}
\]

Since \(2n-1\) is odd, its gcd with 24 is either 1 or 3. Hence this product mechanism can detect at most a factor of three and cannot supply any 2-primary divisibility. The source's Toda-bracket construction is designed to go beyond this product limitation; applying it to all the coefficients needed here would still require both the appropriate relative class and the net-theoretic pairing.

## Research consequence

The supplied theorem makes an analytic net available, but ordinary topological evaluation cannot be restricted to the critical eigenspace. The new useful reduction is that a specific secondary elliptic quotient already detects exactly the Lin–Pei defect, and all its other character dependence cancels by (7). The geometric relative tests now exist by the linked construction. A productive continuation must establish the degree-dependent annihilation (13), or build their integral relative pairing detecting (16), with genuine compatibility between annulus traces and the relevant deformation or bordism. Constructing another genus-one invariant without that compatibility does not advance the remaining arithmetic step.
