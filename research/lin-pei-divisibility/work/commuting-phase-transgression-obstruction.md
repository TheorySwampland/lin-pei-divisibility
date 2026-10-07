# Commuting phase transgression obstruction

Status: proved; author readback and the sole independent whole-file review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown style skill is applied.

## Result

Equality of the full finite-group anomaly classes gives an equivalence of the associated pointed crossed categories. It does not, together with the genus-one conditions considered here, force a prescribed comparison of their graded trace realizations to be induced by one global anomaly trivialization. The missing finite condition is explicit: the residual commuting-pair phases must be the commutators of lifts in one central extension, or equivalently the conjugation phases of one associative system of multiplication lines.

There is a finite three-group of order \(3^6\) and a phase family which satisfies all of the following conditions but fails that condition:

* Each row is a character of the full centralizer.
* The family is invariant under simultaneous conjugation, alternating, and trivial on the diagonal and on pairs containing the identity.
* It obeys \(S,T\) covariance and the determinant law for every integer matrix acting on a commuting pair, including the maps on holonomies induced by torus covers and isogenies.
* On every abelian subgroup it is the commutator of a genuine two-cocycle. Those local cocycles agree under subgroup inclusion and conjugation.

The obstruction is a Hall–Witt relation involving three generators whose pairwise commutators are central. This is an algebraic counterexample to a proposed phase-reconstruction implication. It is not an actual VOA counterexample, a counterexample to a specified sigma-orientation formula, or a counterexample to Lin–Pei divisibility.

## Finite comparison

Let \(G\) be finite. For normalized cocycles \(\alpha,\beta\in Z^3(G,U(1))\), equality of their cohomology classes gives a two-cochain comparing the associators of \(\operatorname{Vec}_G^\alpha\) and \(\operatorname{Vec}_G^\beta\). This defines a grade-preserving and band-preserving monoidal equivalence. Comparisons up to monoidal natural isomorphism form an \(H^2(G,U(1))\)-torsor: two comparison cochains differ by a two-cocycle, and a change of object identifications contributes a two-coboundary.

This statement includes the crossed braided structure when the neutral category is \(\operatorname{Vec}\). [Etingof–Nikshych–Ostrik, Proposition 7.3 and Theorem 7.12](https://arxiv.org/pdf/0909.3140) identify the relevant classifying space with \(K(\mathbb C^\times,3)\) in this case. Thus the same \(H^3\) class classifies the faithful crossed braided extension. One can also use the canonical relative-center crossed structure of [Gelaki–Naidu–Nikshych, Theorems 3.3 and 3.5](https://arxiv.org/pdf/0905.3117). For odd \(G\), no additional choice of spherical structure remains: the ratio of two pivotal structures is a character of \(G\), and sphericality restricts that character to \(\{\pm1\}\). The usual crossed ribbon structures are consequently preserved when the spherical structure is included.

The graded Fock realization is additional data. Suppose two realizations identify the same irreducible twisted module \(M_g\), with the same conformal grading, and their centralizer operators implement the same VOA automorphisms. Choose an anomaly comparison cochain and transport one family along its transgression. Suppose, in the fixed operator gauges, that the resulting projective centralizer multipliers agree; any additional rephasing must be recorded as part of this comparison. Schur's lemma then gives a scalar comparison

\[
U'_g(h)=\xi_g(h)U_g(h),\qquad
\xi_g\in\operatorname{Hom}(C_G(g),U(1)).
\tag{1}
\]

Conjugation coherence makes this an isomorphism class of line bundles on the inertia groupoid, whose objects are elements of \(G\) and whose arrows are conjugations. In cohomological terms,

\[
[\xi]\in H^1(\Lambda BG,U(1))
\cong\prod_{[g]}\operatorname{Hom}(C_G(g),U(1)).
\tag{2}
\]

Here and below the displayed phases concern the actual operators. If some trace vanishes, its numerical value cannot determine that phase.

Changing a coherent comparison by \([\eta]\in H^2(G,U(1))\) changes its commuting-pair phase by

\[
(\tau\eta)_g(h)=\frac{\eta(g,h)}{\eta(h,g)},\qquad gh=hg.
\tag{3}
\]

This fixes the commutator orientation convention for this note; the opposite convention inverts every phase and does not change any existence assertion. In the fixed real \(\lambda\)-nullhomotopy convention, (3) is obtained by the String change \(-[\eta]\), as established in the [real String-change comparison](three-primary-gso-class.md#relative-string-change). [Willerton, Theorem 3 and Section 2.3.3](https://arxiv.org/html/math/0503266) give the cochain transgression and the character-as-section construction. Transgressing an anomaly comparison first identifies the projective inertia multipliers; a further transgression identifies the corresponding trace lines. An abstract crossed equivalence supplies natural isomorphisms between categorical action functors, but does not by itself identify these with preselected linear operators on the Fock spaces.

In particular, the [actual three-primary anomaly equality](odd-gso-anomaly-transfer.md#combined-three-primary-conclusion) closes the abstract finite categorical comparison. To conclude equality with a prescribed geometric character family, one must also establish the condition below for its residual operator phases.

## Multiplication line criterion

Let \(\xi_g(h)\) be a conjugation-invariant phase family on commuting pairs, with each \(\xi_g\) a character of \(C_G(g)\). The following assertions are equivalent:

1. \([\xi]\) lies in the image of \(\tau:H^2(G,U(1))\to H^1(\Lambda BG,U(1))\), with convention (3).
2. There is a central extension \(1\to U(1)\to E\to G\to1\) such that, for every commuting \(g,h\), the commutator \([\widetilde g,\widetilde h]\) of any lifts equals \(\xi_g(h)\).
3. There are Hermitian lines \(L_g\), a specified unit in \(L_1\), and unitary isomorphisms

\[
m_{g,h}:L_g\otimes L_h\longrightarrow L_{gh}
\quad\text{for all }g,h\in G,
\tag{4}
\]

which are unital and associative, and whose induced conjugation on \(L_h\), for commuting \(g,h\), is multiplication by \(\xi_g(h)\).

Here the commutator convention is \([x,y]=xyx^{-1}y^{-1}\). To prove the equivalence, choose unit vectors \(\ell_g\in L_g\), with the specified vector at the identity, and write \(m_{g,h}(\ell_g\otimes\ell_h)=\eta(g,h)\ell_{gh}\). Associativity is exactly the normalized two-cocycle equation. For commuting \(g,h\), comparing the two products gives (3). Conversely a normalized two-cocycle defines the lines and products, and the disjoint union of their unit-vector torsors is a central extension. A set-theoretic section of any central extension gives the same cocycle construction. Changes of section are two-coboundaries and do not change commuting-lift commutators.

This criterion is entirely finite. A comparison preserving these multiplication lines is sufficient; constructing a continuous family over all of Spin is unnecessary. If the prescribed Fock comparison already preserves the finite products and their induced conjugation, its remaining freedom is exactly the \(H^2\) freedom absorbed by a String trivialization. Merely verifying centralizer action laws, conformal twist normalization, and genus-one covariance does not establish (4).

## Three-group construction

Work over \(\mathbb F_3\). Let

\[
V=\mathbb F_3^3,\qquad W=\Lambda^2V,\qquad
G=V\oplus W,
\qquad
(v,z)(w,t)=(v+w,z+t+\tfrac12v\wedge w).
\tag{5}
\]

The fraction \(1/2\) denotes the inverse of \(2\) in \(\mathbb F_3\). Bilinearity of the wedge product proves associativity. The identity is \((0,0)\), the inverse of \((v,z)\) is \((-v,-z)\), and \((v,z)^a=(av,az)\) for every integer \(a\). Thus \(G\) has order \(3^6\) and exponent three. Direct calculation gives

\[
[(v,z),(w,t)]=(0,v\wedge w),\qquad
(u,s)(v,z)(u,s)^{-1}=(v,z+u\wedge v).
\tag{6}
\]

Its center and derived subgroup are both \(0\oplus W\), and its abelianization is \(V\). If \(v\ne0\), then

\[
C_G((v,z))=\mathbb F_3v\oplus W.
\tag{7}
\]

This centralizer is an abelian subgroup with its additive group law. If \(v=0\), the centralizer is all of \(G\).

Let \(e_1,e_2,e_3\) be the standard basis of \(V\). Define a bilinear form \(B:V\times W\to\mathbb F_3\) by

\[
B(e_1,e_2\wedge e_3)=1,
\qquad
B(e_i,e_j\wedge e_k)=0
\quad\text{for all other basis pairs with }j<k.
\tag{8}
\]

Put \(\zeta=e^{2\pi i/3}\). For commuting \(g=(v,z)\) and \(h=(w,t)\), define

\[
F_B(g,h)=B(v,t)-B(w,z),\qquad
\xi_g(h)=\zeta^{F_B(g,h)}.
\tag{9}
\]

Only the restriction of this formula to commuting pairs is used as a phase family.

## Genus-one verification

For \(v\ne0\), every element of the centralizer is \((av,t)\). Formula (9) becomes \(B(v,t)-aB(v,z)\), which is additive in \((a,t)\). It therefore defines a character of the whole centralizer (7). For a central element \((0,z)\), the formula is \(-B(w,z)\); this factors through the abelianization \(G\to V\), so it is again a character of the whole centralizer.

For simultaneous conjugation by \((u,s)\), the difference between the new and old exponents is

\[
B(v,u\wedge w)-B(w,u\wedge v).
\tag{10}
\]

When \(v,w\ne0\) commute, \(w=av\), so the two terms cancel. If either vector is zero, both terms vanish. Thus the phase family is invariant under simultaneous conjugation.

The expression in (9) is alternating. In particular,

\[
\xi_g(h)=\xi_h(g)^{-1},\qquad
\xi_g(g)=1,\qquad
\xi_1(h)=\xi_g(1)=1.
\tag{11}
\]

For any commuting pair, its generated subgroup has additive law in the coordinates (5). Bilinearity of (9) therefore gives, for every integer matrix,

\[
\xi_{g^a h^b}(g^c h^d)
=\xi_g(h)^{ad-bc},
\qquad
\begin{pmatrix}a&b\\c&d\end{pmatrix}\in M_2(\mathbb Z).
\tag{12}
\]

The entries and exponent can of course be reduced modulo three. Determinant one gives the usual \(S,T\) covariance. Arbitrary determinant gives the degree law for oriented torus covers and isogenies on holonomies, and includes power maps. This assertion concerns those explicit maps on commuting pairs; it is not a claim about every power operation of a TMF spectrum.

More strongly, let \(A\le G\) be abelian. Its image in \(V\) has dimension at most one, since the wedge of any two image vectors vanishes. Its group operation is consequently additive, and \(F_B|_{A\times A}\) is an alternating bilinear form. Hence

\[
\eta_A(g,h)=\zeta^{\frac12F_B(g,h)}
\quad(g,h\in A)
\tag{13}
\]

is a normalized two-cocycle and satisfies \(\eta_A(g,h)/\eta_A(h,g)=\xi_g(h)\). The formula is the same on every abelian subgroup. These cocycles agree under inclusions; (10) shows that they agree under conjugation as well. Thus every toral restriction admits a compatible local two-cocycle description of precisely the sort supplied by a local choice of trivialization. There is still no global two-cocycle, as the next argument proves.

## Hall–Witt obstruction

Suppose, for a contradiction, that a central extension \(E\) realizes (9) as its commuting-lift commutators. Since \(G\) has nilpotency class two, \(\gamma_3(E)\) lies in the central kernel, so \(\gamma_4(E)=1\). The group \(E\) therefore has nilpotency class at most three. The Hall–Witt identity in such a group simplifies to

\[
[X,[Y,Z]]\,[Y,[Z,X]]\,[Z,[X,Y]]=1.
\tag{14}
\]

All three factors are central. This is the ordinary Hall–Witt identity after dropping conjugations of triple commutators and using centrality to replace an inverse in an inner commutator by inversion of the corresponding triple commutator.

Take \(x_i=(e_i,0)\in G\) and any lifts \(X_i\in E\). By (6), \([X_j,X_k]\) is a lift of the central element \((0,e_j\wedge e_k)\). Replacing it by any other lift changes it by a central scalar and does not change its commutator with \(X_i\). Consequently the prescribed phase family forces

\[
[X_i,[X_j,X_k]]
=\xi_{x_i}((0,e_j\wedge e_k))
=\zeta^{B(e_i,e_j\wedge e_k)}.
\tag{15}
\]

Equations (14)–(15) require

\[
B(e_1,e_2\wedge e_3)
+B(e_2,e_3\wedge e_1)
+B(e_3,e_1\wedge e_2)=0
\quad\text{in }\mathbb F_3.
\tag{16}
\]

For (8), the left side is \(1\). Equivalently, the product in (14) is \(\zeta\ne1\), a contradiction. No central extension realizes the phases, and the multiplication line criterion proves

\[
[\xi]\notin\operatorname{im}
\bigl(H^2(G,U(1))\xrightarrow{\tau}H^1(\Lambda BG,U(1))\bigr).
\tag{17}
\]

In Schur-multiplier language, let \(M_0\) be the subgroup of \(H_2(G,\mathbb Z)\) generated by commuting-pair torus classes. Because \(U(1)\) is divisible, every homomorphism \(M_0\to U(1)\) extends to \(H_2(G,\mathbb Z)\), hence corresponds to an \(H^2(G,U(1))\) class. The failed step in reconstructing a class from genus-one data is earlier: the proposed values need not respect all relations in \(M_0\). Hall–Witt supplies one such relation between the three commuting pairs \((x_1,[x_2,x_3])\), \((x_2,[x_3,x_1])\), and \((x_3,[x_1,x_2])\). Character laws within centralizers and local alternating forms do not impose it.

## Scope

The full equality of actual anomaly classes remains a substantial positive result: it supplies a finite crossed categorical equivalence and transports abstract coherent trivializations. The counterexample here shows that a prescribed graded realization cannot be identified with that transport solely from the listed genus-one conditions, even with compatible local two-cocycles on all abelian subgroups. In particular, the counterexample leaves untwisted twining and untwined twisted characters unchanged by (11).

For the actual GSO and geometric sigma comparison, the sufficient remaining task is finite: identify the residual phase line with the conjugation line of a unital associative multiplication system (4), or directly verify that its values respect all commuting-torus relations in \(M_0\). Either certificate yields one global \(H^2\) correction and therefore one compatible String choice. This note does not show that the residual phase of the actual candidate is the obstructed family (9), and does not disprove that candidate. It shows why the categorical classification and genus-one checks alone cannot finish its absolute trace comparison.

## Review

The sole independent reviewer read the complete saved note and checked all seventeen displays, the categorical sources and odd-group ribbon qualification, the multiplication line criterion, every phase identity and local cocycle, the Hall–Witt signs, and the Schur-multiplier interpretation. The review required the conditional wording before (1): equality of anomaly classes identifies projective multiplier classes, so agreement of the prescribed literal operator multipliers must be verified, with any rephasing recorded. That clarification was applied and read back. The algebraic proof required no correction, and the qualified complete result passed review.
