# Finite-characteristic route audit

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. Status: new elementary calculations and scope independently reviewed; local-model scope strengthened later in the same session; no universal proof or actual counterexample. This message file is separate from canonical research notes.

The resumption message, full entry, fixed problem, and the existing integral-refinement and geometry audits were read. This investigation does not redo the first-box obstruction or the universal Virasoro normalization certificates. The target remains

\[
12\mid n d_n,\qquad d_m=\dim_{\mathbb C}V_m,
\qquad c=24n,
\]

for every strongly rational holomorphic complex VOA in the specified class.

## Finding

An integral or finite-characteristic reformulation does not currently remove the missing arithmetic premise. A positive advance is stronger than the initial spreading lemma: **every VOA in the fixed class has, at each prescribed prime, a conformal model over a mixed-characteristic DVR with finite residue field, finite free graded pieces of the original ranks, an integral normalized invariant pairing, and integral divided Möbius operators.** The [local construction](geometry-local-conformal-model-2026-10-06.md) and [independent review](2026-10-06-triangle-local-conformal-model-review.md) prove this by quasiprimary generation, a p-adic valuation, and uniform weight rescaling with \(\omega\) fixed. Thus bare local-model existence at 2 and 3 is no longer an extra premise.

The remaining gap is stronger structure: perfectness where canonical contraction needs it, preservation of any representation-theoretic property invoked after reduction, and an arithmetic mechanism forcing the critical rank congruence. Ordinary reduction, Frobenius on coefficients, the canonical cyclic action on tensor powers, and the reduced Virasoro central term do not supply that mechanism. No number-field descent is needed for the newly constructed local models.

There are useful exact constraints on a proposed mechanism. The canonical tensor-power Tate construction retains the critical graded space as its diagonal Tate summand, instead of annihilating it. At order four, it additionally retains period-two summands. These statements are proved below without assuming a VOA realization theorem.

## Hypothesis separation

For a fixed prime \(p\), let \(R\) be a discrete valuation ring of mixed characteristic with residue field \(k\) of characteristic \(p\). The updated status of the distinct model properties is as follows.

* The reviewed construction provides \(V_R=\bigoplus_m M_m\), with every \(M_m\) finite free, the original complex base change, and all vertex products preserving the model. Its residue field can be finite. Reduction therefore retains every integer graded rank.
* The same model contains the original vacuum and conformal vector. The assumption \(c/2=12n\in\mathbb Z\) is used to keep \(\omega\) fixed in the rescaling. This is stronger than an arbitrary integral vertex algebra form, which need not contain the conformal vector.
* The same construction gives integral divided-power Möbius operators and an integral normalized invariant pairing. It does **not** prove a perfect pairing in the degrees needed for contractions or sewing.
* A comparison showing that a particular representation-theoretic property survives reduction remains unproved. Complex rationality or holomorphy cannot simply be transferred to the special fiber by terminology.
* A rank or trace theorem for that special fiber yielding \(3\mid n d_n\) and \(4\mid n d_n\) remains unproved.

The existing [integral-refinement audit](../work/geometric-integrality.md#exact-local-requirement-for-integral-sewing) already proves why an integral product lattice is weaker than a self-dual lattice for canonical sewing. Nothing below replaces that distinction. A model over a localization inverting 2 or 3 cannot address the corresponding local congruence. The new local construction supplies a different model at the selected prime; it is not a claim that a previously chosen localized or number-field model automatically has good reduction there.

The completed independent [integral-form source audit](2026-10-06-triangle-cc-integral-form-audit.md) gives the precise theorem scopes and source versions. Its spreading lemma has the following unconditional conclusion for the fixed VOA class. There are a finitely generated subring \(R\subset\mathbb C\), a product-closed conformal vertex \(R\)-algebra \(W_R\subset V\), and \(K=\operatorname{Frac}(R)\) such that each graded piece of \(W_R\) is finite and torsion-free, while

\[
W_R\otimes_R\mathbb C\cong V,
\qquad W_K\otimes_K\mathbb C\cong V.
\]

The proof uses the finitely many singular products of finite strong generators to define \(R\), then applies commutator and iterate identities to prove closure under every mode without introducing further denominators. The normalized invariant pairing is \(K\)-valued by its vacuum-coefficient formula. Inverting the Gram matrix of a complex basis chosen from strong words proves that their \(K\)-span is an actual field form; a mere spanning assertion would not have sufficed. The complete proof and its independent review are in the companion audit. Lacia also checked its weight induction, exceptional generator case, Gram-matrix argument, and number-field consequence while integrating this report.

If a number-field form is separately assumed, the same construction over \(\mathcal O_K[1/N]\) has finite projective graded pieces and preserves graded dimensions after reduction at its remaining primes. This conditional statement does not control whether \(2\) or \(3\) divides \(N\), or supply a perfect invariant pairing. The later local construction bypasses this limitation: one embeds the finitely generated \(K\) into a finite extension of \(\mathbb Q_p\), pulls back its valuation, and rescales finite quasiprimary generators. Universal algebraic-number descent remains a distinct unproved assertion, but is no longer needed to obtain the local model used here.

## What the primary literature supplies

Carnahan's current [*A Self-Dual Integral Form of the Moonshine Module*, arXiv:1710.00737v4](https://arxiv.org/html/1710.00737v4), Theorem 3.22, constructs a Monster-invariant self-dual integral form of the actual Moonshine VOA. Corollary 3.25 gives the corresponding modular moonshine result. Its Tate-cohomology vanishing statements use particular Monster elements and comparisons with lattice constructions; they are not a theorem for an arbitrary holomorphic VOA. This is a genuine example of the extra structure a successful modular argument can use. The older frozen note cites v3, where the title and theorem numbers differ; v4 is the current published version.

McRae's [*On integral forms for vertex algebras associated with affine Lie algebras and lattices*, arXiv:1401.2505](https://arxiv.org/html/1401.2505), distinguishes vertex algebra integral forms from forms containing the conformal vector. Proposition 5.7 supplies an integral form generated by the conformal vector for a Virasoro-generated VOA with a rational form and even integral central charge. Theorem 5.2 gives a separate criterion for adjoining a conformal-vector multiple to an existing form. These results do not assert that every strongly rational holomorphic complex VOA has a conformal integral form at 2 and 3.

Dong–Lam–Ren's [*Cliffold algebras, modular Virasoro vertex operator algebras and \(\mathbb Z[1/2]\)-forms*, arXiv:1709.04167v2](https://arxiv.org/pdf/1709.04167), Theorem 13.2, does construct such a localized form for every complex framed VOA. Its reduction theorem applies in characteristic three, and Theorem 8.6 gives rationality in its modular framed setting. Characteristic two is excluded by the base ring, and characteristic seven is excluded by the representation-theoretic theorem. Neither statement supplies whole-VOA self-duality of the resulting lattice. This is useful concrete input for the framed three-primary branch, with exactly that scope.

Li–Mu's [*Symmetric Invariant Bilinear Forms on Modular Vertex Algebras*, arXiv:1711.00986](https://arxiv.org/html/1711.00986), works with a divided-power Hopf algebra replacing the characteristic-zero Möbius action. It explicitly excludes characteristic two and states that a modular VOA need not automatically have the stronger Hopf-algebra action used for its contragredient theory. Thus neither its hypotheses nor its characteristic restriction should be silently removed in a two-adic argument.

The completed [algebra audit](2026-10-06-triangle-algebra-charp-audit.md) and [modular Virasoro source audit](2026-10-06-charp-virasoro-source.md) distinguish local truncation from a restricted p-map representation and prove that ordinary integral vacuum reduction does not kill the negative-mode p-center. Imposing the restricted quotient changes graded ranks. In characteristic three at charge zero, that quotient still has a one-dimensional weight-two space; its simple graded quotient is the vacuum algebra and loses that rank.

The current [Griffin preprint, arXiv:2607.05584v3](https://arxiv.org/html/2607.05584v3#S5.SS4), dated 29 September 2026, proves nonrationality and nonsimplicity of the restricted Virasoro VOA in Theorem 5.23 and Proposition 5.25. It leaves rationality and holomorphicity of the simple quotient open. The earlier small-prime holomorphicity claim has been removed; search snippets of an earlier abstract cannot support this route. The companion source audit includes an independent version and algebra check.

## Frobenius on the character is automatic

Let \(M=\bigoplus_{m\ge0}M_m\) be any graded free \(\mathbb Z_{(p)}\)-module with finite ranks \(d_m\), and fix any integer shift \(n\). Put

\[
Z(q)=\sum_{m\ge0}d_m q^{m-n}.
\]

The cyclic permutation \(g\) of the factors of \(M^{\otimes p}\) has ordinary graded trace

\[
\operatorname{Tr}_{M^{\otimes p}}(g q^{L_0-pn})=Z(q^p).
\tag{1}
\]

Indeed, a homogeneous tensor basis vector is fixed exactly when all its factors are the same basis vector. Every other basis orbit has length \(p\), and contributes zero to the permutation trace. The same orbit decomposition proves coefficientwise

\[
Z(q)^p-Z(q^p)\in p\mathbb Z[[q]][q^{-1}].
\tag{2}
\]

This is the Frobenius congruence for every integral Laurent series. Its constant coefficient says only

\[
\operatorname{CT}(Z(q)^p)\equiv d_n\pmod p.
\]

Frobenius in \(\mathbb F_p((q))\) also gives \(\operatorname{CT}(Z(q)^p)\equiv d_n^p\equiv d_n\pmod p\), so no divisibility of \(n d_n\) has been obtained. In particular, identifying the tensor-cycle trace with Frobenius supplies no additional character restriction. This calculation uses neither vertex products nor holomorphy; a VOA-specific further step is indispensable.

## The critical Tate summand survives

The preceding statement has a stronger module-level version. Write

\[
\widehat H^0(C_p,X)=X^{C_p}/N_gX,
\qquad
\widehat H^1(C_p,X)=\ker N_g/(g-1)X,
\qquad N_g=1+g+\cdots+g^{p-1}.
\]

For \(X=M^{\otimes p}\), use the homogeneous tensor basis. A length-\(p\) orbit is a regular permutation module and has zero Tate cohomology. A diagonal tensor gives a trivial copy of \(R=\mathbb Z_{(p)}\); its Tate groups are \(R/pR\) in degree zero and zero in degree one. Thus

\[
\widehat H^0(C_p,M^{\otimes p})_{pm}
\cong M_m/pM_m,
\qquad
\widehat H^0(C_p,M^{\otimes p})_s=0\quad(p\nmid s),
\qquad
\widehat H^1(C_p,M^{\otimes p})=0.
\tag{3}
\]

These Tate groups are computed on the torsion-free integral lattice before reduction. Computing Tate cohomology instead on \((M/pM)^{\otimes p}\) gives one copy of \(\mathbb F_p\) in each even and odd Tate degree for every diagonal summand; Tate cohomology and reduction are not being interchanged.

The identification is intrinsic at the residue-field level: the map \(v\mapsto[v^{\otimes p}]\) is additive modulo orbit norms and Frobenius-semilinear. Over \(\mathbb F_p\) it is linear; for an unramified coefficient extension with residue field \(k=R/pR\), one writes the appropriate Frobenius twist. For a ramified DVR, the integral Tate calculation instead produces \(R/pR\), which must be distinguished from its further residue-field quotient \(k\). No claim that this is an ordinary conformal VOA isomorphism is needed here.

At the critical grade of the tensor-power VOA, equation (3) reads

\[
\dim_{\mathbb F_p}\widehat H^0(C_p,M^{\otimes p})_{pn}=d_n.
\tag{4}
\]

Consequently, the most immediate Tate object contains the unknown critical rank without a forced factor of \(p\). The canonical permutation module is not projective when this diagonal summand is nonzero. A claim of projectivity or Tate vanishing would therefore require a new object, a quotient with a justified rank formula, or a differential removing this summand. It is not a consequence of the canonical tensor permutation.

At two, replacing the cycle by \(C_4\) introduces an additional obstruction. For a tensor-basis orbit of length \(s\mid4\), the norm is \(4/s\) times the orbit sum, so its degree-zero Tate group is \(R/(4/s)R\), where now \(R=\mathbb Z_{(2)}\). At total grade \(4n\), period-one tensors contribute \((R/4R)^{d_n}\), period-two tensors contribute

\[
(R/2R)^{b_n},
\qquad
b_n=\frac{\sum_{i+j=2n}d_i d_j-d_n}{2},
\]

and period-four orbits contribute zero. Hence, as \(R\)-modules after choosing the tensor basis,

\[
\widehat H^0(C_4,M^{\otimes4})_{4n}
\cong (R/4R)^{d_n}\oplus(R/2R)^{b_n}.
\tag{5}
\]

The integer \(b_n\) counts unordered distinct pairs of homogeneous basis vectors whose weights sum to \(2n\). Equation (5) does not force \(4\mid n d_n\); it identifies exactly why the naive order-four analogue of a Frobenius argument does not do so.

## What the reduced Virasoro relations retain

For \(c=24n\), the integral Virasoro commutator is

\[
[L_a,L_b]=(a-b)L_{a+b}
+12n\binom{a+1}{3}\delta_{a+b,0}.
\tag{6}
\]

This formula is valid for all integer \(a\), with the usual integer-valued binomial polynomial. It is the standard central term \(c(a^3-a)/12\), written without a denominator. Its central part vanishes both modulo three and modulo four. Equivalently, the conformal OPE coefficient \(\omega_3\omega=(c/2)\mathbf1=12n\mathbf1\) vanishes in both reductions.

This does not prove a no-go theorem for the whole reduced VOA. It says precisely that the central commutator alone does not retain the needed normalization as a nonzero scalar at these primes. Any successful proof must use the graded embedding, additional products, divided-power data, or further structure of the actual VOA; one cannot divide the vanished central term by 3 or 4 inside the special fiber.

The creation operators \(D^{(r)}v=v_{-r-1}\mathbf1\) satisfy the integral divided-power identity

\[
D^{(r)}D^{(s)}=\binom{r+s}{r}D^{(r+s)}.
\]

Thus the usual translation \(T=D^{(1)}\) satisfies \(T^p=p!D^{(p)}=0\) after reduction modulo \(p\). Nilpotence gives Jordan blocks of size at most \(p\); it does not imply that every block has size \(p\). Moreover, \(T\) changes conformal degree, so it is not an endomorphism of the individual critical space \(M_n/pM_n\). This avoids two possible invalid inferences from the characteristic-\(p\) translation relation.

There is also an actual check against claiming that central charge zero after reduction makes the character Frobenius-constant. Moonshine has a self-dual integral form, central charge 24, and normalized character \(J=q^{-1}+O(q)\). Modulo three, its central charge is zero, but \(q\,dJ/dq\) has leading coefficient \(-q^{-1}\ne0\), and \(J\notin\mathbb F_3((q^3))\). Thus a proposed horizontality or Frobenius-constancy statement for the vacuum character needs an extra hypothesis; it does not follow from these two facts about a genuine VOA.

For a control outside the target class, the universal Virasoro vacuum algebra at charge 48 has a conformal integral form generated by \(\omega\), by McRae's Proposition 5.7, and its degree-two rank is one. It therefore violates the numerical critical divisor six at parameter two. It is not rational and holomorphic as required in the fixed problem, so this is not a Lin–Pei counterexample. It demonstrates concretely that conformal integrality and Virasoro relations alone omit essential hypotheses.

## Remaining independent statement

The existing projectivity criterion in the integral-refinement note is a possible sufficient form of a modular theorem: construct an object of rank \(n d_n\) whose reductions are projective for \(C_3\) and \(C_4\), respectively. The computation above shows that the canonical tensor-cycle Tate object is not that object. A successful finite-characteristic route must explain a VOA-specific cancellation of its diagonal Tate summand, or provide a different rank-sensitive construction.

A weaker but still substantive target is a characteristic-three theorem for the newly available flat conformal model, with any additional special-fiber hypotheses explicitly proved, that forces \(\operatorname{Tr}_{M_n/\mathfrak m M_n}(n\,\mathrm{id})=0\), where \(\mathfrak m\) is the maximal ideal of the DVR. At two, ordinary field-valued traces only yield congruences modulo two; the required factor four for odd \(n\) needs an additional rank-multiple-four mechanism or a lift retaining the relevant 2-adic information. Neither assertion follows from the model theorem or the source results identified so far. For a ramified DVR, reduction modulo \(p\) and reduction modulo \(\mathfrak m\) must remain distinct.

The local model properties now follow from the fixed complex VOA hypotheses by the reviewed construction. The remaining perfectness, preservation, and arithmetic vanishing properties do not. The next useful step must exploit actual VOA structure beyond bare integral products and Möbius operators; another Frobenius identity for its integral character would repeat equation (2).

## Review

The [independent review](2026-10-06-triangle-finite-characteristic-review.md) passed equations (1)–(6), the raw grading and norm factors, and separation of the then-extra model premises from the fixed complex VOA hypotheses. A further reviewer separately passed the tensor-Tate count. The two clarifications about integral Tate cohomology before reduction and ramified coefficients have been incorporated above. The subsequent [local-model review](2026-10-06-triangle-local-conformal-model-review.md), [algebra check](2026-10-06-triangle-local-model-algebra-check.md), and [coefficient-field audit](2026-10-06-triangle-cc-local-conformal-audit.md) justify narrowing the earlier model premise gap. Source-status conclusions are supplemented by the companion source audits. No canonical file has been edited.
