# Controlled degeneration of the local model

The [local conformal model](local-conformal-model.md) can be chosen with stronger product, pairing, and nilpotence properties. The original complex VOA and every graded rank are preserved. These results use the hypotheses of the [fixed problem](../input/problem.md); they do not assume rationality, simplicity, or a perfect pairing after reduction.

## Result

Fix the coefficient field \(K\), a DVR \(A\subset K\) over the rational prime \(p\), its finite residue field \(k\), and the finite positive-weight quasiprimary strong generating set \(S\) in the local-model proof. For every prescribed \(M\ge1\), choose a sufficiently large integer \(N\), keep \(\omega\) unchanged, and replace the other generators by

\[
\widetilde s=p^{N\operatorname{wt}(s)}s.
\tag{1}
\]

The resulting model \(V_A\) retains finite free grades of the original dimensions, the normalized integral invariant pairing, and all divided Möbius operators. It can simultaneously satisfy

\[
\widetilde s_j\widetilde t\in p^M V_A
\quad(s,t\ne\omega,\ j\ge0),
\qquad
\omega_j\widetilde s\in p^M V_A
\quad(s\ne\omega,\ j\ge2).
\tag{2}
\]

There are fixed integers \(q_s\ge1\), one for each nonconformal generator, such that the same choice can ensure

\[
\widetilde s_{-1}^{\,q_s}\mathbf1
\in p^M\mathcal C_2(V_A),
\qquad
\mathcal C_2(W)=\operatorname{span}\{u_{-r}v:r\ge2\}.
\tag{3}
\]

The span is over the coefficient ring of \(W\). Thus these normal-power states themselves vanish modulo \(p^M\). In characteristic \(p\), the full span over **all** \(r\ge2\) is essential; it is not replaced here by only the \((-2)\)-mode span.

For \(\overline V=V_A\otimes_Ak\), the commutative graded algebra

\[
R=\overline V/\mathcal C_2(\overline V)
\]

is finite over \(k[\overline\omega]\), and

\[
\boxed{R_{\mathrm{red}}\cong k
\quad\text{or}\quad k[t],\qquad \deg t=2.}
\tag{4}
\]

In the second alternative, \(t\) is the conformal class. The Krull dimension is at most one, and \(R\) is finite dimensional over \(k\) exactly when \(\overline\omega\) is nilpotent in \(R\). This nilpotence is not proved.

If a prescribed \(a\ge1\) satisfies \(p^a\mid12n\), the same model can also have

\[
B((V_A)_{>0},V_A)\subset p^a A.
\tag{5}
\]

The pairing radical on \(V_A/p^aV_A\) is then exactly its positive-degree part, with vacuum quotient \(A/p^aA\). At both critical primes \(2,3\), the reduced pairing can therefore have radical \(\overline V_{>0}\), and the simple graded quotient is \(k\). The quotient by the pairing radical is distinct from the full \(\mathcal C_2\) quotient in (4).

## Positive weight gap

For an original strong word \(w\), let \(e(w)\) be the sum of the weights of its nonconformal generator occurrences. Then

\[
\widetilde w=p^{Ne(w)}w,
\qquad e(w)\le\operatorname{wt}(w).
\tag{6}
\]

In a chosen word expression of \(s_jt\), with \(s,t\ne\omega\), each rescaled coefficient gains at least \(N(j+1)\) powers of \(p\). In an expression of \(\omega_js\), \(j\ge3\), it gains at least \(N(j-1)\). There are finitely many coefficients, and each gain is positive. Increasing \(N\) therefore puts every coefficient in \(p^M A\). The case \(j=2\) vanishes exactly because the generators are quasiprimary; the low products remain \(\omega_0\widetilde s=T\widetilde s\) and \(\omega_1\widetilde s=\operatorname{wt}(s)\widetilde s\).

These are inequalities for the valuation of the rational prime itself. They work for ramified \(A\), and prove (2) over the possibly nonreduced ring \(A/p^M A\). The original mode-closure, finite free rank, and divided Möbius arguments still apply for the larger \(N\).

## Full modular quotient

The full span \(\mathcal C_2(W)\) gives a commutative associative quotient with product induced by \(u_{-1}v\), without division. Write \(D^{(j)}=T^j/j!\) for the already integral divided translation. The integral mode identities give

\[
\begin{aligned}
a_{-1}(u_{-r}v)
&=u_{-r}(a_{-1}v)
+\sum_{i\ge0}\binom{-1}{i}(a_i u)_{-1-r-i}v,\\
a_{-1}b-b_{-1}a
&=\sum_{j\ge1}(-1)^jD^{(j)}(b_{j-1}a),\\
(a_{-1}b)_{-1}c-a_{-1}(b_{-1}c)
&=\sum_{i\ge0}\left(a_{-2-i}(b_i c)+b_{-2-i}(a_i c)\right).
\end{aligned}
\tag{7}
\]

For \(r\ge2\), the first identity proves left ideal closure. In the second, every divided translation satisfies \(D^{(j)}w=w_{-j-1}\mathbf1\in\mathcal C_2(W)\); it proves commutativity and hence right ideal closure. The third proves associativity. Strong generation then makes the quotient generated as an algebra by the generator classes. Its degree-zero part is the coefficient ring.

Over \(K\), the full span agrees with usual \(C_2\), since

\[
(T^{r-2}u)_{-2}v=(r-1)!\,u_{-r}v.
\]

This equality is used only in characteristic zero. Scalar extension of the full span commutes with extension from \(K\) to \(\mathbb C\), as can be checked in each finite-dimensional grade. Thus the original VOA's \(C_2\)-cofiniteness descends to \(V_K\), and every positive-weight generator class there is nilpotent.

Fix a nonconformal generator \(s\) of weight \(h\), and choose a homogeneous relation

\[
s_{-1}^{\,q_s}\mathbf1
=\sum_\ell b_\ell (u^\ell)_{-r_\ell}v^\ell,
\qquad b_\ell\in K,\quad r_\ell\ge2,
\tag{8}
\]

where the inputs are original strong words. Their weights satisfy \(\operatorname{wt}(u^\ell)+\operatorname{wt}(v^\ell)+r_\ell-1=q_sh\). After rescaling, the coefficient on the right becomes

\[
b_\ell p^{N(q_sh-e(u^\ell)-e(v^\ell))},
\qquad
q_sh-e(u^\ell)-e(v^\ell)\ge r_\ell-1\ge1.
\tag{9}
\]

A single larger \(N\) puts all coefficients in this finite collection of relations into \(p^M A\), proving (3). This is the step that uses generic \(C_2\)-cofiniteness beyond finite strong generation.

In \(R\), let \(x_s\) be the nonconformal generator classes. The bounded monomials with exponents less than \(q_s\) span \(R\) over \(k[\overline\omega]\). The ideal \(J=(x_s)\) is nilpotent, since a monomial of total exponent greater than \(\sum_s(q_s-1)\) vanishes. Consequently

\[
R_{\mathrm{red}}\cong(R/J)_{\mathrm{red}}.
\]

The graded algebra \(R/J\) is generated by the degree-two conformal class alone. It is \(k[t]/I\) for a proper homogeneous ideal \(I\), hence \(I=0\) or \(I=(t^b)\), \(b\ge1\). This proves (4). Bounded monomials also prove the stated finite-dimensionality criterion.

## Pairing radical

For a nonconformal generator of weight \(h\), pair it with every original strong word of weight \(h\). There are finitely many such pairs, and

\[
B(\widetilde s,\widetilde w)
=p^{N(h+e(w))}B(s,w).
\tag{10}
\]

Every exponent is positive, so these values can simultaneously be put in \(p^a A\). For \(\omega\), the only weight-two word with no nonconformal occurrence is \(\omega\) itself, whose norm is \(c/2=12n\in p^a A\). All other weight-two word pairings gain a positive power under scaling. Cross-grade orthogonality is inherited from the characteristic-zero pairing. Thus every strong generator lies in the reduced pairing radical.

Over \(A/p^a A\), that radical is a vertex ideal. The invariant adjoint formula uses the already integral \(L_1^j/j!\), giving stability under all left modes. The identity

\[
B(D^{(j)}u,v)=B\left(u,\frac{L_1^j}{j!}v\right)
\]

gives stability under every divided translation, and skew symmetry gives right-mode stability. Hence all positive-degree strong words belong to the radical. Conversely, pairing with \(\mathbf1\) recovers the vacuum coefficient, because \(B(\mathbf1,\mathbf1)=1\). The radical is therefore exactly the positive-degree part, proving (5). Over \(k\), it is the unique maximal proper graded ideal.

## Central-state consequence and limitation

Modulo \(pA\), (2) makes all nonconformal generator modes commute with one another and makes those generators Virasoro primary. For each such generator, normal ordering gives

\[
Y(\widetilde s_{-1}^{\,p}\mathbf1,z)
=\sum_{r\in\mathbb Z}\widetilde s_r^p z^{-p(r+1)}.
\]

Primary covariance implies \((\operatorname{ad}\widetilde s_r)^2L_m=0\), so \(\widetilde s_r^p\) commutes with every generator mode. For \(r\ge0\), it kills the vacuum and therefore all strong words. These power states are central over \(A/pA\); the [full Frobenius audit](../msg/nodal-general-frobenius-source-2026-10-06.md) gives the proof and the precise failure of raw-power centrality in arbitrary models. At \(p=2,3\), the [Virasoro central-state audit](../msg/2026-10-06-triangle-central-state-multiplication.md) also supplies the corrected conformal power states. Their zero modes give only grading identities. The [divided-trace countertest](divided-virasoro-trace.md) treats the natural mixed-characteristic lift separately.

These are existence statements for selected models. They preserve the generic VOA and all graded ranks, while allowing substantial degeneration after reduction. The argument does not control a nilpotence relation for the deliberately unscaled conformal vector: its left side gains no positive power in (9). Special-fibre full-\(C_2\) cofiniteness therefore remains unresolved. The construction supplies neither a perfect model nor preservation of rationality, and it proves no critical rank congruence. No assertion is made that every integral model has these degeneration properties.

## Review

The detailed [degeneration proof](../msg/geometry-local-model-degeneration-2026-10-06.md) and [full quotient proof](../msg/duality-local-c2-conformal-axis-review-2026-10-06.md) passed their independent whole-file reviews and the [research lead's review](../msg/root-local-degeneration-review-2026-10-06.md). The complete saved assembly then passed its [author read](../msg/geometry-local-degeneration-author-review-2026-10-06.md) and [independent final review](../msg/nodal-local-model-degeneration-final-review-2026-10-06.md). Only this review-status paragraph changed after that final mathematical gate.
