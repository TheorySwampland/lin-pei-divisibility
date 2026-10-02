# Metacyclic character transfer

This note combines the known Gemünden–Keller character identity with the unit's cyclic lattice theorem. It adds a bounded nonabelian orbifold criterion and records an infinite family of actual current-free, nonframed examples. The seed arithmetic was already checked by Lin–Pei; no new construction or universal divisibility claim is made.

## Group and phase convention

Let \(\ell\) be prime, let \(p\) be coprime to \(\ell\), and choose \(\phi\ne1\) in \((\mathbb Z/\ell\mathbb Z)^\times\) with \(\phi^p=1\). Put \(r=\operatorname{ord}_{\ell}(\phi)\) and

\[
G=\langle a,A\mid a^\ell=A^p=1,\ AaA^{-1}=a^\phi\rangle.
\tag{1}
\]

For an actual faithful action on a strongly rational holomorphic VOA \(V\) of charge \(24n\), assume the anomaly is trivial and the canonical holomorphic \(G\)-orbifold \(W\) exists with positive nonvacuum sectors. Fix one trivialization of the anomaly on \(G\), and use its restrictions throughout. Set

\[
B=A^r,\qquad H_p=\langle A\rangle,\qquad
H_0=\langle B\rangle,\qquad H_1=\langle aB\rangle.
\tag{2}
\]

These are actual subgroups of the original action, of orders \(p,p/r,\ell p/r\). The last order follows because \(a\) and \(B\) commute and have coprime orders. Write \(V^{\operatorname{orb}(H)}\) for their canonical cyclic orbifolds, with existence and positivity included in the hypotheses.

The subgroup phases are not chosen separately. Trivializing the full anomaly gives compatible twisted traces \(T(g,h)\) for commuting pairs. Its restriction to \(H\) trivializes the restricted anomaly, so the cyclic action is type zero. The resulting average

\[
Z_H=\frac1{|H|}\sum_{g,h\in H}T(g,h)
\tag{3}
\]

is the canonical cyclic orbifold character. Indeed, changing a cyclic trivialization multiplies it by a two-cocycle \(\eta\), and changes the commuting-pair trace by \(\eta(g,h)/\eta(h,g)\). Since \(H^2(H,\mathbb C^\times)=0\), this is a coboundary, whose displayed ratio is one. Thus no discrete-torsion phase alters (3). The selected modules are the compatible zero-eigenlabel sectors, not all constituents of integral conformal weight. The full orbifold character uses the same traces in \(Z_W=|G|^{-1}\sum_{gh=hg}T(g,h)\).

## Character identity

[Gemünden–Keller, arXiv v1, Theorem 3.9, equation (43), pp. 8–9](https://arxiv.org/html/1909.09626v1#S3.SS3) gives

\[
\boxed{rZ_W=rZ_{H_p}+Z_{H_1}-Z_{H_0}.}
\tag{4}
\]

Here the source's \(q\) is our prime \(\ell\). Its prime hypothesis is retained.

For completeness, (4) also follows directly with the fixed phases. The commuting-pair set is the union of \(H_1^2\) and the squares of the \(\ell\) conjugates of \(H_p\). Their pairwise intersections are \(H_0^2\). This follows from the group relation: an element outside \(\langle a,B\rangle\) has one of those cyclic conjugates as its centralizer, whereas a noncentral element of \(\langle a,B\rangle\) has centralizer \(H_1\). Inclusion and exclusion therefore subtracts \(\ell\) copies of \(H_0^2\). Divide the resulting trace sum by \(|G|=\ell p\), use conjugation invariance, and apply (3). This proves (4) without rephasing any cyclic term.

## Divisibility criterion

Put \(d_H=\dim V^{\operatorname{orb}(H)}_n\) and \(d_W=\dim W_n\). For every integer \(m>0\),

\[
\boxed{
\gcd(m,r)=1,\quad m\mid d_{H_p},d_{H_0},d_{H_1}
\quad\Longrightarrow\quad m\mid d_W.
}
\tag{5}
\]

Take constant coefficients in (4), then invert \(r\) modulo \(m\). The conclusion holds prime by prime; divisibility of \(r\) by another prime is irrelevant. No conclusion for a prime dividing \(r\) follows merely from the three stated divisibilities.

For lattice input \(V=V_L\), the restricted cyclic orbifolds in (2) are actual type-zero lattice orbifolds. Their positivity is the one established in the [canonical cyclic factor audit](lattice-mixed-order.md#canonical-cyclic-factor): a nontrivial normal-form isometry has positive oscillator ground energy, while a nontrivial pure inner action has a nonzero momentum coset of positive minimum. The vacuum is the only weight-zero untwisted state. The full \(G\)-orbifold remains an explicit existence hypothesis; cyclic existence alone is not promoted to nonabelian existence.

Set \(D(n)=12/\gcd(12,n)\). Since all three subgroup orders divide \(\ell p\), the [cyclic lattice theorem](cyclic-elliptic-congruence.md#lattice-consequence) and (5) give the sufficient condition

\[
\boxed{
\begin{gathered}
\gcd(r,D(n))=1,\\
\bigl(v_2(\ell p)\le2\ \text{or}\ 4\mid n\bigr),\qquad
\bigl(v_3(\ell p)\le1\ \text{or}\ 3\mid n\bigr)
\end{gathered}
\quad\Longrightarrow\quad D(n)\mid d_W.
}
\tag{6}
\]

More refined subgroup results can replace the order bounds in (6), separately for each prime component. This is a consequence of a known character theorem and the unit's proved cyclic results, rather than an unrestricted nonabelian orbifold theorem.

## Known charge 72 example

Gemünden–Keller constructs a strongly rational holomorphic \(W\) from \(V_{\Gamma_{72}}\); see [Theorem 1.1 and the first row of §8.2 in arXiv v1](https://arxiv.org/html/1909.09626v1#S8.SS2), and [the published article, Theorem 1.1, p. 658](https://doi.org/10.1016/j.jalgebra.2021.06.023). Its data are

\[
G=C_7\rtimes_2 C_{78},\qquad r=3,\qquad
Z_W=q^{-3}+12q^{-1}+200+O(q).
\tag{7}
\]

Their term “tame” has exactly the five strong-rationality properties in the fixed problem; no extra unitarity hypothesis is needed. In this case \(H_p,H_0,H_1\) have orders \(78,26,182\), respectively. All have two-adic valuation one and three-adic valuation at most one, so each is covered by the cyclic theorem. Equation (4) reads

\[
3Z_W=3Z_{C_{78}}+Z_{C_{182}}-Z_{C_{26}},
\tag{8}
\]

and proves the required four-divisibility independently of reading the number 200. More generally, (6) covers every actual anomaly-free lattice action of this same group at charge \(72k\), for every \(k\ge1\).

The original [Lin–Pei source, §3.3](../input/arxiv/2112.10724v2/source/tmf.tex) already reports twelve-divisibility for the published charge-48 list and eight-divisibility for the charge-72 list. Thus \(4\mid200\) is established literature evidence, not a newly discovered arithmetic theorem.

## Tensor family

Let \(J=j-744=q^{-1}+196884q+21493760q^2+\cdots\). The principal part and constant in (7) determine the full character:

\[
Z_W=P(J),\qquad P(X)=X^3-590640X-64481080.
\tag{9}
\]

Indeed, the \(q^{-1}\) and constant terms of \(J^3\) are \(590652\) and \(64481280\). For every \(k\ge1\), the actual tensor power \(T_k=W^{\otimes k}\) satisfies all fixed hypotheses with charge \(72k\), hence parameter \(n=3k\). The [constant-coefficient congruence](modular-route.md) applies equally in the \(J\)-coordinate because \(744\) is divisible by 24. Since \(P(0)\equiv8\pmod{24}\),

\[
\boxed{
\dim(T_k)_{3k}\equiv8^k\equiv
\begin{cases}8&k\text{ odd},\\16&k\text{ even}\end{cases}
\pmod{24}.
}
\tag{10}
\]

Consequently every tensor power satisfies Lin–Pei, with eight-divisibility, and its critical dimension is never divisible by three. These examples are structurally useful:

* \((T_k)_1=0\) and \(\dim(T_k)_2=12k\).
* A conformal Ising frame at charge \(72k\) has \(144k\) independent weight-two vectors, so \(T_k\) is not framed.
* The [standard \(U_{3A}\) factor criterion](conformal-factor.md), whose quasiprimary hypothesis is automatic when weight one vanishes, would force twelve-divisibility. Equation (10) therefore excludes such a grading-preserving factor.
* An abelian group of lifted lattice automorphisms preserves the Heisenberg subalgebra; invariant quadratic states have dimension at least half the lattice rank. Thus any holomorphic extension of that fixed algebra at this charge has weight-two dimension at least \(36k\), excluding \(T_k\).

The last bound is [Gemünden–Keller, Lemma 8.1 and Corollary 8.2, arXiv v1 p. 19](https://arxiv.org/html/1909.09626v1#S8.SS3). The published Theorem 1.1 uses the shorter wording “abelian orbifold”; the explicit proof inspected here concerns lifted lattice actions preserving the Heisenberg algebra. The claim above retains that precise scope and does not assert simultaneous normal form for an arbitrary finite abelian subgroup of a rooted lattice VOA.

The non-three-divisibility in (10) does not violate Lin–Pei: \(3\mid n\) throughout this family.

## Review

The author checked the complete saved note, its primary-source scope, subgroup orders, character coefficients, and residue arithmetic. The supervising literature reviewer independently passed the whole saved note after reopening the prime-order hypothesis of Gemünden–Keller §3.3 and Theorem 3.9, the tame definition and trivialization setup in §2, the first row of §8.2, and the lifted-action bound in §8.3. That review also checked the commuting-pair coefficients, the exact cyclic-theorem specialization, the tensor polynomial and residues, and the stated conformal-factor dependency. The root reviewer subsequently passed the complete saved proof and primary-source audit. No correction was required in either independent review.
