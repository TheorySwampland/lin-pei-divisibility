# Integral-form and reduction audit

**Scope update, 2026-10-06.** The subsequently reviewed [local conformal model audit](2026-10-06-triangle-cc-local-conformal-audit.md) resolves existence of a finite free conformal product model with integral normalized pairing over a mixed-characteristic DVR at every prescribed prime, including \(2\) and \(3\); its residue field can be chosen finite. Thus the local-model and finite-field existence gaps discussed below are no longer open at this product-model level. Universal number-field descent, perfectness of the pairing, and preservation of the required representation theory after reduction remain separate unresolved requirements. The original derivations and historical literature scope below are preserved.

Author: Lacia, geometry/triangle_review/cc_bridge. Date: 2026-10-06. This is an owned research message, not a canonical update. The full resumption instruction, entry, and fixed problem were read first; AGENTS2.md was not read. The existing [integral refinement audit](../work/geometric-integrality.md) was used to preserve its distinction between product integrality, perfect pairings, and arithmetic normalization. No first-box or Virasoro membership certificate was reopened.

## Conclusion

The audited primary literature does not supply a theorem that every strongly rational holomorphic complex VOA has a rational, number-field, or self-dual integral form at \(2\) and \(3\). This is a scoped literature-search conclusion, not a proof that no such theorem exists.

There is nevertheless a useful unconditional algebraic statement: **finite strong generation and a nondegenerate normalized invariant pairing give a form over a finitely generated field over \(\mathbb Q\), and a full product-closed model over a finitely generated \(\mathbb Z\)-subalgebra with finite graded modules.** A proof is given below and was independently checked. The field may contain transcendental elements, and the model need not have projective graded pieces. If a number-field form is separately available, the same argument supplies a genuine VOA model over \(\mathcal O_K[1/N]\) for some \(N\), with all graded pieces projective. It gives no control excluding \(2\) or \(3\) from \(N\).

The most relevant positive example-class theorem is stronger than the earlier tentative framed discussion: Dong–Lam–Ren construct a \(\mathbb Z[1/2]\)-form for **every** complex framed VOA. Their reduction theorem applies in characteristic \(3\), but not characteristic \(2\). Lattice and Moonshine have stronger self-dual forms over \(\mathbb Z\). These are distinct levels of arithmetic input.

## Terminology

Here an \(R\)-form of the complex VOA means that extension of scalars to \(\mathbb C\) recovers the actual VOA, including its vacuum, conformal vector, grading, and all vertex products. This is much stronger than choosing a lattice independently in every finite-dimensional graded piece. It is also unrelated to the word “rational” in “strongly rational,” where rationality describes representation theory.

The following implications must not be reversed without proof:

1. A number-field form concerns the field containing the structure coefficients after a compatible change of basis.
2. A model over \(\mathcal O_K[1/N]\) also bounds the primes in denominators of vertex products, in a compatible choice of graded lattices.
3. An integral normalized invariant pairing requires that this particular pairing take values in the base ring.
4. A perfect pairing requires unimodularity in every relevant grade; this is the condition used by canonical coevaluation in sewing.
5. Good reduction of the product, preservation of graded dimension, preservation of simplicity or rationality, and preservation of perfect pairings are separate assertions.
6. Arithmetic compatibility of a globally normalized higher-genus partition section is additional to every state-space assertion above.

The existing coevaluation lemma in [geometric integrality](../work/geometric-integrality.md#exact-local-requirement-for-integral-sewing) already explains item 4. Its actual-VOA normalization limitations and the subsequent Fourier-denominator examples should remain in force.

## Primary source

### Lattice and Moonshine

[Carnahan, *A Self-Dual Integral Form of the Moonshine Module*, SIGMA 15 (2019), 030](https://sigma-journal.com/2019/030/sigma19-030.pdf), Lemma 2.43, gives the standard self-dual Möbius VOA form of an even positive-definite unimodular lattice over every commutative ring. Theorem 3.22 constructs a self-dual \(\mathbb Z\)-form of \(V^\natural\) with Monster symmetry; its uniqueness is relative to the specified local identifications. Thus these examples include both critical primes without localization. Definition 2.18 requires finite projective graded pieces. Propositions 2.23 and 2.28 establish effective descent when the required descent data, and respectively compatible self-dual Möbius data, have been supplied. Proposition 2.48 is a conditional orbifold construction from compatible self-dual forms of the relevant input algebras, not an automatic integral form for arbitrary cyclic orbifolds. This report uses the published numbering, replacing the older arXiv-v3 numbering in the earlier audit.

### Affine algebra

[McRae, *On integral forms for vertex algebras associated with affine Lie algebras and lattices*](https://arxiv.org/pdf/1401.2505), Theorems 3.2 and 3.5 and Corollary 3.6, construct compatible integral vertex-algebra forms for integral-level affine vacuum algebras, their simple quotients, and appropriate modules. The standard conformal vector requires separate attention: equation (3.9) is the Sugawara formula with denominator \(2(\ell+h^\vee)\), and Proposition 5.1 gives the necessary condition \(k^2c\in2\mathbb Z\) when \(k\omega\) belongs to an integral form. Theorem 5.2 gives a sufficient extension result under a lowest-weight-generation hypothesis. These results neither assert integral self-duality for every affine VOA nor automatically extend a form of an affine subVOA to a holomorphic extension. In our problem \(c=24n\) satisfies the numerical necessary condition, but that does not prove the desired form exists.

### Framed algebra

[Dong–Lam–Ren, *Cliffold algebras, modular Virasoro vertex operator algebras and \(\mathbb Z[1/2]\)-forms*, arXiv:1709.04167v2](https://arxiv.org/pdf/1709.04167), Theorem 13.2, constructs a \(D=\mathbb Z[1/2]\)-form of every complex framed VOA and proves its base change is a framed VOA over an algebraically closed field of characteristic different from \(2,7\). Theorem 8.6 proves rationality in that modular framed setting. In particular, the results provide a product-compatible, dimension-preserving reduction in characteristic \(3\). They do not provide reduction at \(2\), because \(2\) is inverted. Theorem 13.2 does not state perfectness of the normalized invariant pairing on its resulting whole-VOA form; the self-dual code-module building blocks in Section 11 should not be silently substituted for that stronger conclusion. The characteristic-\(7\) qualification matters: existence of a model and preservation of the desired representation theory are different statements.

[McRae, *Integral forms for tensor powers of the Virasoro vertex operator algebra \(L(1/2,0)\) and their modules*](https://arxiv.org/pdf/1410.5676), especially Section 8, gives an earlier conditional approach through module forms and integral intertwining operators. It explicitly encounters the possibility that products land in larger dual lattices. It should not be cited as the final general framed existence theorem; Dong–Lam–Ren is the relevant later result.

### Earlier invariant-form result

[Dong–Griess, *Integral forms in vertex operator algebras which are invariant under finite groups*](https://arxiv.org/pdf/1201.3411), Definition 2.3, allows a multiple of \(\omega\) and requires only rational values of the invariant bilinear form. Their constructions therefore should not automatically be read as self-dual conformal \(\mathbb Z\)-models. Theorem 2.5 starts with an existing integral form and makes it group-invariant under additional hypotheses. Remarks 6.4–6.5 do not solve arithmetic descent: rescaling the bilinear form grade by grade can destroy VOA invariance.

### Categorical rigidity

[Etingof–Nikshych–Ostrik, *On fusion categories*, Theorems 2.28–2.30 and the paragraph following Theorem 2.30](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p01.pdf), prove categorical rigidity and deduce that a fusion category is definable over an algebraic number field. The object being descended is the fusion category. This does not descend the graded state space and state-field map of a realizing VOA.

For the fixed holomorphic class, the gap is particularly visible: its representation category is already equivalent to \(\mathrm{Vec}_{\mathbb C}\). A number-field form of that category supplies no reconstruction of the individual spaces \(V_m\), their multiplication tensors, or their normalized pairings. Passing from categorical rigidity to VOA arithmetic requires a new argument retaining those data.

### VOA deformation and descent

[Linshaw–Qi, *Deformation rigidity of some simple affine VOAs*, arXiv:2601.12017v2, 20 August 2026](https://arxiv.org/html/2601.12017v2), still presents deformation rigidity of rational VOAs as a conjecture in the introduction. Its positive results concern first-order rigidity of simple affine VOAs at positive integer levels and \(L_{-4/3}(\mathfrak{sl}_2)\). Thus a general established VOA-rigidity theorem cannot be inserted as a missing arithmetic step.

[Mader–Gannon–Pianzola, *Descent Theory for Vertex Algebras*, arXiv:2511.02251v1](https://arxiv.org/html/2511.02251v1), Theorem 3.7, represents an automorphism functor under specified generation and freeness assumptions. Theorem 4.1 describes forms of an already specified vertex algebra over a base ring. These results do not construct a number-field model of every strongly rational complex VOA, nor a finite-type moduli scheme of all such VOAs.

## Spreading lemma

The following is a derivation in this audit, not a claimed quotation of a general arithmetic theorem.

**Lemma.** Let \(V\) be a complex VOA of CFT type with finite-dimensional graded pieces, a nondegenerate normalized invariant bilinear form, and finitely many homogeneous positive-weight strong generators. Then there are a finitely generated subring \(R\subset\mathbb C\), containing \(\mathbb Z\), and a graded conformal vertex \(R\)-subalgebra \(W_R\subset V\) such that:

* \((W_R)_m\) is a finite torsion-free \(R\)-module for every \(m\), and \((W_R)_0=R\mathbf1\).
* Writing \(K=\operatorname{Frac}(R)\), the algebra \(W_K=K W_R\) is a genuine \(K\)-form of \(V\).
* The natural maps \(W_K\otimes_K\mathbb C\to V\) and \(W_R\otimes_R\mathbb C\to V\) are isomorphisms.

In particular, \(K/\mathbb Q\) is finitely generated. This does not assert that it is algebraic.

**Construction.** Choose finite homogeneous strong generators \(S\), include \(\omega\), and omit the vacuum from \(S\). A strong word is

\[
s^1_{-r_1}\cdots s^k_{-r_k}\mathbf1,
\qquad s^i\in S,\quad r_i\geq1.
\tag{1}
\]

For every \(s,t\in S\) and \(j\geq0\), choose an expression for \(s_jt\) as a finite complex linear combination of homogeneous words (1). There are only finitely many nonzero such products, since their weights are \(\operatorname{wt}(s)+\operatorname{wt}(t)-j-1\). Let \(R\) be generated over \(\mathbb Z\) by all coefficients in those expressions. Define \(W_R\) as the \(R\)-span of all words (1), including the empty word.

**Closure under every mode.** Induct on \(N=\operatorname{wt}(u)+\operatorname{wt}(v)\), for homogeneous words \(u,v\). Vacuum cases are immediate. First take \(u=s\in S\). Negative modes preserve the word span by definition. For \(m\geq0\) and \(v=t_{-r}v'\), the commutator formula gives

\[
s_m(t_{-r}v')
=t_{-r}(s_mv')
+\sum_{i\geq0}\binom mi(s_it)_{m-r-i}v'.
\tag{2}
\]

The first inner pair has smaller total weight. After inserting the chosen word expression for \(s_it\), every pair in the sum has total source weight \(N-r-i<N\). Thus (2) belongs to \(W_R\).

For a general word \(u=s_{-r}u'\), the iterate formula gives

\[
u_mv
=\sum_{i\geq0}(-1)^i\binom{-r}{i}
\left(s_{-r-i}(u'_{m+i}v)-(-1)^r u'_{m-r-i}(s_iv)\right).
\tag{3}
\]

The inner pair in the first term has smaller weight. Computing \(s_iv\) in the second term also uses smaller weight except when \(u'=\mathbf1,r=1\), which is precisely the generator case already treated. The subsequent pair \(u',s_iv\) has total source weight \(N-r-i<N\). All binomial coefficients in (2)–(3) are integers, and the sums are finite after application to the fixed vectors. This proves mode closure without introducing infinitely many new denominators.

Every weight admits only finitely many words: all generators have positive weight, and each \(r_i-1\) contributes nonnegative weight. Consequently every \((W_R)_m\) is finite over \(R\). It is torsion-free because it lies inside a complex vector space and \(R\) is a domain. The original identities, conformal vector, and grading restrict to \(W_R\).

**Why extension of scalars is injective.** Merely taking a word span need not prove a field form; this step uses the invariant pairing. Let \(\varepsilon:(W_K)_0=K\mathbf1\to K\) be the vacuum coefficient. For homogeneous \(u,v\in(W_K)_a\), invariance yields

\[
\langle u,v\rangle
=(-1)^a\sum_{j\geq0}\frac1{j!}
\varepsilon\!\left((L_1^ju)_{2a-j-1}v\right)\in K.
\tag{4}
\]

The sum is finite, \(L_1\) is a mode of \(\omega\in W_K\), and every factorial is invertible in the characteristic-zero field \(K\). Different weights are orthogonal. Select in each \(V_a\) a complex basis \(e_1,\ldots,e_d\) consisting of strong words. Its Gram matrix \(G\) is invertible by nondegeneracy and has entries in \(K\). For any \(w\in(W_K)_a\), the vector of pairings \((\langle e_i,w\rangle)_i\) belongs to \(K^d\). Multiplication by \(G^{-1}\) shows that the coordinates of \(w\) in this basis belong to \(K\). Hence \(\dim_K(W_K)_a=\dim_{\mathbb C}V_a\), proving field descent. Localizing \(W_R\) gives \(W_K\), so the asserted complex base change follows as well. \(\square\)

For the fixed VOA class, finite strong generation follows from the standard \(C_2\)-cofinite spanning theorem; see [Gaberdiel–Neitzke, *Rationality, quasirationality and finite W-algebras*](https://arxiv.org/abs/hep-th/0009235). The nondegenerate normalized pairing follows from simplicity, self-contragredience, and CFT type. Thus the lemma applies to every VOA in the problem. Representation-theoretic rationality and holomorphicity are not needed for this particular lemma.

## Number-field consequence

**Conditional consequence.** Suppose the VOA additionally has a form over a number field, or over \(\overline{\mathbb Q}\). Choose its finite strong generators and the finitely many expressions used above over that algebraic field. Then the resulting coefficient field \(K\) is a number field. Choose a positive integer \(N\) such that all its finitely many generating coefficients lie in \(A=\mathcal O_K[1/N]\).

Define \(W_A\) directly as the \(A\)-span of the same words inside \(V\); do not assume without proof that \(R\to A\) is flat. The same closure proof applies. Each graded piece is finite torsion-free over the Dedekind ring \(A\), hence projective, of rank \(\dim_{\mathbb C}V_m\). This is a VOA over \(A\) with its original conformal vector and a dimension-preserving reduction at every prime ideal of \(A\).

If the input form is over \(\overline{\mathbb Q}\), finite strong generators can be chosen there: take bases of the finitely many generating weight spaces and use faithful extension to \(\mathbb C\) to verify strong spanning weight by weight. Their finitely many singular-product expressions then involve only finitely many algebraic numbers. Thus, in the present class, a \(\overline{\mathbb Q}\)-form would already give a number-field form by this argument.

This consequence is stronger than saying that each finite truncation has finitely many coefficients, but weaker than good self-dual reduction at specified primes. It constructs all products simultaneously; it does not prove that every special fiber is simple, rational, \(C_2\)-cofinite, or holomorphic, or that its normalized bilinear form is perfect.

## Bad-prime obstruction

The algebraic arguments leave three precise obstacles.

* **Transcendence:** \(K\) in the lemma is only finitely generated over \(\mathbb Q\). Neither the generator calculation nor the Gram-matrix argument makes its generators algebraic. General categorical rigidity does not repair this missing statement.
* **Flatness over a general coefficient ring:** finite torsion-free modules over the finite-type ring \(R\) need not be projective. Generic freeness can repair a fixed finite collection of grades after localization, but the argument alone supplies no single localization making infinitely many graded pieces projective. The number-field case avoids this particular problem because its localized ring of integers is Dedekind.
* **The specified prime and pairing:** even when \(K\) is a number field, clearing finitely many denominators can require inverting \(2\) or \(3\). No step bounds the prime support of \(N\). Moreover, (4) only establishes \(K\)-valued pairing, not an \(A\)-valued perfect pairing. In a chosen grade, further denominators and a Gram determinant can be inverted, but this removes precisely the primes one may need to study and gives no all-grade unimodularity theorem.

These are limitations of the inference, not assertions that bad reduction must occur for every VOA. Special constructions can remove bad primes: the lattice and Moonshine results do so. Conversely, the framed theorem deliberately works over \(\mathbb Z[1/2]\), illustrating why an existence theorem outside a finite set of primes need not address the two-primary part of Lin–Pei.

There is also no rank-divisibility conclusion from a finite free reduction alone: a module of any rank can be reduced modulo \(p\). The missing arithmetic mechanism must impose additional structure on the critical grade or on an auxiliary object whose rank recovers the required integer. The existing [integral refinement audit](../work/geometric-integrality.md#integral-action-does-not-mean-divisible-rank) records a precise projectivity criterion for such a mechanism; no such structure has been constructed here.

## Research implication

For a universal route, “spread out the strongly rational VOA and reduce at \(2,3\)” is not yet a complete argument. The full model over a finite-type coefficient ring is available by the lemma, so that portion need not be left as an unspecified finite-presentation conjecture. The unsupported transitions are algebraic-number descent, preservation of the needed structures at the two selected primes, and the final coefficient-sensitive arithmetic consequence.

Within framed VOAs, the characteristic-\(3\) model is a concrete extra input that could support a separate three-primary mechanism. It does not solve the two-primary critical-evenness issue assigned to the framed team. Neither the new spreading lemma nor any cited example theorem restores universal Siegel Fourier integrality, which the frozen work already disproves for actual VOAs.

## Review

The source audit was cross-checked by the independent arithmetic_rigidity agent. That review independently located the ENO, Linshaw–Qi, Mader–Gannon–Pianzola, Carnahan, and Gaberdiel–Neitzke scope restrictions. The agent separately checked (2), (3), the generator exception in the induction, (4), the Gram-matrix descent, and the Dedekind-ring argument, and returned PASS. Its requested clarification—defining \(W_A\) directly instead of assuming flatness of \(R\to A\)—is included. The new lemma is recorded as a derived result with proof, not as a literature theorem. No universal number-field existence or good-reduction assertion is promoted to a proved fact.
