# Local conformal model review

Author: Lacia, geometry/triangle_review. Date: 2026-10-06. Reviewed proposal: [the local model argument](geometry-local-conformal-model-2026-10-06.md). Scope: an independent algebraic audit of quasiprimary generators, the rescaling argument with the original conformal vector fixed, integral divided translation, closure, and the normalized pairing. The parent assigned the separate valuation and DVR audit to nodal_gluing. No canonical file is edited.

## Verdict

The proposal passes, with two strengthenings. It gives the requested four-part conclusion: the original conformal vector belongs to the model; each grade is finite free with the original complex rank; the normalized invariant bilinear pairing is integral; perfectness is not asserted. The [independent algebra check](2026-10-06-triangle-local-model-algebra-check.md) passed both the proposal and this full review, and its separate algebra checker agreed. The [companion local-model audit](2026-10-06-triangle-cc-local-conformal-audit.md) independently checked the quasiprimary and field arguments, including the strengthened finite-residue statement below.

The same model is stable under every divided positive Möbius operator \(L_1^a/a!\), as independently checked below. The DVR can also be chosen to have finite residue field. Thus neither bare local conformal-model existence nor finite-residue-field existence remains an additional premise for this route.

## Quasiprimary generator

Write \(T=L_{-1}\), \(E=L_1\), and \(H=L_0\). They satisfy

\[
[E,T]=2H,\qquad [H,T]=T,\qquad [H,E]=-E.
\]

The normalized nondegenerate invariant pairing gives \(EV_1=0\): for \(v\in V_1\),

\[
B(Ev,\mathbf1)=B(v,T\mathbf1)=0,
\]

and \(V_0=\mathbb C\mathbf1\), \(B(\mathbf1,\mathbf1)=1\). Hence \(E^mV_m=0\) for every \(m\ge1\).

For \(m\ge2\), define operators on \(V_m\) by

\[
P_m=\sum_{j=0}^{m-1}a_jT^jE^j,
\qquad a_0=1,
\qquad a_j=-\frac{a_{j-1}}{j(2m-j-1)}.
\tag{1}
\]

Every denominator in (1) is nonzero over the characteristic-zero coefficient field. The commutator calculation

\[
E T^jE^jv
=T^jE^{j+1}v+j(2m-j-1)T^{j-1}E^jv
\]

shows that consecutive summands in \(EP_mv\) cancel. The final term vanishes because \(E^mv=0\). Therefore \(P_mv\in\ker E\), while \(v-P_mv\in TV_{m-1}\). Together with \(EV_1=0\), this proves

\[
V_m=\ker(E|_{V_m})+TV_{m-1}\qquad(m\ge1).
\tag{2}
\]

Suppose the original finite strong generators have weights at most \(M\). Choose bases of the quasiprimary subspaces in grades \(1,\ldots,M\), and include \(\omega\), enlarging the finite set if necessary. Iterating (2) expresses each original generator as a finite complex linear combination of \(T^jq\) with \(q\) in that set. Since

\[
T^jq=j!q_{-j-1}\mathbf1,
\]

these derivatives are strong words. Consequently the new finite quasiprimary set still strongly generates. The replacement is performed before choosing the finitely generated coefficient field, so the rational denominators in (1) impose no claim of integrality at \(p\).

## Uniform rescaling

Assume the spreading lemma has supplied a field form over \(K\), and let \(v\) be the chosen discrete valuation of residue characteristic \(p\). Keep \(\omega\) fixed and scale every other homogeneous quasiprimary generator \(s\) by \(p^{N h_s}\), where \(h_s=\operatorname{wt}(s)>0\).

For every strong word \(w\), let \(e(w)\) be the sum of the weights of its generator occurrences other than \(\omega\). Then

\[
e(w)\le\operatorname{wt}(w),
\qquad \widetilde w=p^{Ne(w)}w.
\]

If \(s,t\ne\omega\), the coefficient \(a_w\) of a word \(w\) in the chosen expression for \(s_jt\), \(j\ge0\), becomes

\[
a_wp^{N\delta_w},
\qquad \delta_w=h_s+h_t-e(w)\ge j+1>0.
\tag{3}
\]

There are finitely many such coefficients. A sufficiently large integer \(N\) makes \(v(a_w)+N\delta_w v(p)\ge0\) simultaneously, including for ramified \(v\).

For \(\omega_j s=L_{j-1}s\), the first three cases are the exact identities

\[
\omega_0\widetilde s=T\widetilde s,
\qquad \omega_1\widetilde s=h_s\widetilde s,
\qquad \omega_2\widetilde s=0.
\]

They require no clearing of denominators. For \(j\ge3\), each output word has weight \(h_s+1-j\), so the scaling exponent is at least \(j-1>0\). Enlarging the same \(N\) handles these finitely many coefficients as well. Empty words are included, with exponent zero and weight zero.

The only unscaled input pair is \(\omega,\omega\). Its singular products are \(T\omega,2\omega,0,(c/2)\mathbf1\), and zero thereafter. Here \(c/2=12n\) is integral at every prime. This is an essential use of the fixed central charge; the argument would not prove a conformal model at a prime where \(c/2\) has negative valuation.

## Divided translation and reversed product

The divided translation identities can be checked directly on strong words, without first assuming mode closure. For any \(r\ge1\),

\[
(D^{(b)}s)_{-r}
=(-1)^b\binom{-r}{b}s_{-r-b}
=\binom{r+b-1}{b}s_{-r-b}.
\]

Consequently

\[
D^{(a)}\bigl(s^1_{-r_1}\cdots s^k_{-r_k}\mathbf1\bigr)
=\sum_{a_1+\cdots+a_k=a}
\left(\prod_{i=1}^k\binom{r_i+a_i-1}{a_i}\right)
s^1_{-r_1-a_1}\cdots s^k_{-r_k-a_k}\mathbf1.
\tag{4}
\]

Every coefficient is an integer and every mode displayed remains negative. Thus the strong-word span is stable under all \(D^{(a)}\) without using any unknown integral positive products. This removes a possible circularity from the reverse-product step.

Skew symmetry now gives

\[
\widetilde s_j\omega
=\sum_{a\ge0}(-1)^{j+a+1}
D^{(a)}\bigl(\omega_{j+a}\widetilde s\bigr)
\qquad(j\ge0).
\tag{5}
\]

The sum is finite by truncation. Each term belongs to the same strong-word span by the mixed-product calculation and (4). No factorial has been inverted in (4) or (5).

All ordered singular generator products are therefore integral strong-word combinations. The earlier reviewed integer-binomial commutator/iterate induction applies and proves closure under every mode. Its weight induction is unaffected by the rescaling or by the special treatment of \(\omega\).

## Normalized pairing

For a quasiprimary state \(s\) of integral weight \(h\), the invariant bilinear pairing has adjoint formula

\[
(s_m)^*=(-1)^h s_{2h-m-2}.
\tag{6}
\]

This follows from the usual invariant-pairing identity with \(e^{zL_1}s=s\); no factorial denominator remains. Multiplying \(s\) by a scalar in \(K\) preserves (6), since the pairing is bilinear rather than sesquilinear.

Pair two strong words and move the outer generator mode of the first word across the pairing using (6). Mode closure keeps the new second vector in \(W_A\). Repeating this process ends with \(B(\mathbf1,w)\) for some \(w\in W_A\). Distinct conformal weights are orthogonal, and \((W_A)_0=A\mathbf1\), so that value belongs to \(A\). Bilinearity proves integrality on all of \(W_A\).

The argument proves no lower bound on the valuation of Gram determinants. Increasing the scaling exponent can increase divisibility of pairings; no perfectness or special-fiber nondegeneracy follows.

## Divided positive Möbius operator

The same hypotheses prove an additional integral action. For a quasiprimary generator \(s\) of weight \(h\),

\[
[E,s_m]=(2h-m-2)s_{m+1},
\qquad
\frac{(\operatorname{ad}E)^b}{b!}(s_m)
=\binom{2h-m-2}{b}s_{m+b}.
\tag{7}
\]

The binomial coefficient is integral for every integer \(m\). With \(E^{(a)}=E^a/a!\), the operator-product identity gives

\[
E^{(a)}(s_mw)
=\sum_{b=0}^a
\binom{2h-m-2}{b}s_{m+b}E^{(a-b)}w.
\tag{8}
\]

Since \(E^{(a)}\mathbf1=0\) for \(a>0\), induction on strong-word length proves \(E^{(a)}W_A\subset W_A\). Unlike (4), this induction uses the already established closure under every mode when \(m+b\) becomes nonnegative. The Cartan binomial operators, including those formed from \(2H\), are integral on every integer-weight space. Together with (4), this supplies the action of the integral divided-power form of the Möbius Lie algebra and its reduction. Both companion audits independently confirmed (7)–(8). An algebraic \(SL_2\) group action on the uncompleted VOA is not asserted.

## Finite residue field

The [companion audit](2026-10-06-triangle-cc-local-conformal-audit.md#valuation) strengthens the original Gauss-valuation construction. Choose a transcendence basis of the finitely generated field \(K/\mathbb Q\), and send it to algebraically independent elements of \(\mathbb Q_p\). Such a finite tuple exists by uncountability of \(\mathbb Q_p\) and countability of the algebraic closure of each finitely generated intermediate field. The finite algebraic extension defining \(K\) then embeds in a finite extension \(L/\mathbb Q_p\), by choosing a root of a transported primitive-element polynomial.

Pull back the valuation ring of \(L\) along this embedding. Its value group on \(K\) is a nonzero subgroup of \(e^{-1}\mathbb Z\) containing \(\mathbb Z\), so it is discrete. The resulting valuation ring \(A\subset K\subset\mathbb C\) is a DVR, and its residue field embeds in the finite residue field of \(L\). Therefore its residue field is finite. The auxiliary p-adic embedding supplies a valuation on the original complex coefficient field; no compatibility with the complex absolute value is required. The proof was independently checked in the companion branch, and Lacia checked it again here.

The original Gauss construction also works, but its potentially transcendental residue field is unnecessary. Neither construction asserts that \(K\) is a number field.

## Model boundary

With the independently audited valuation construction, finite generation and torsion-freeness over the DVR give finite free grades. Their fraction-field spans agree with the original field form because all rescaling factors are nonzero elements of \(K\). Thus complex base change recovers the original VOA with the given vacuum and conformal vector.

The result removes the need to assume a flat conformal product model with integral normalized pairing, divided Möbius action, and finite residue field at a selected prime. It does not remove the need for perfectness where contractions use it, preservation of the particular special-fiber representation-theoretic property used in a subsequent argument, or the final rank-divisibility mechanism. The previous route report has been narrowed accordingly; the tensor-Tate and reduced-Virasoro calculations themselves are unchanged.
