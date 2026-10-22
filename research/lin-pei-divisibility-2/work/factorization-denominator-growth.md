# Factorization and denominator growth

Research date: 2026-10-23. Status: separating factorization propagates a nonintegral coefficient of one target VOA into coefficients with linearly growing denominator valuations as the genus increases. Applied to accepted evidence from the preceding unit, this excludes a uniform or sublinear all-genus denominator bound for the full target class. It does not obstruct the new integral module propagator or the selected Lin–Pei trace.

The [entry](../ENTRY.md) was reread in full. This note proves a general factorization statement and applies it to an already established target. It does not construct or check another VOA family, revisit the inherited proof, or commission an independent review.

## Actual factorization input

Write \(F_{V,g}\) for the normalized Hodge section of a holomorphic VOA of central charge \(c\). The normalization and separating-clutching identity are

\[
F_{V,g}\in H^0(\overline{\mathcal M}_g,\lambda_g^{c/2}),
\qquad
\xi_{a,b}^*F_{V,a+b}
=F_{V,a}\boxtimes F_{V,b}.
\tag{1}
\]

The component sections are pulled back through the requisite forgetful maps to the pointed factors. Vacuum propagation makes them independent of the extra gluing marks. These are the normalized group-like identities of [Carpi–Codogni, Definition 7.2 and §10](https://arxiv.org/html/2605.26972v1#S10). The source is in characteristic zero; no integral global section theorem is inferred.

Repeated clutching along a tree of \(r\) components of genus \(h\) gives

\[
\xi_r^*F_{V,rh}=F_{V,h}^{\boxtimes r}.
\tag{2}
\]

The components and their local parameters are labelled. There is no averaging over permutations and no division by \(r!\). The Hodge determinant under separating clutching is the tensor product of the component Hodge determinants.

## A coefficient propagation theorem

Let \(R\) be a characteristic-zero DVR with fraction field \(K\) and valuation \(v\). Suppose a chosen normalized formal expansion of \(F_{V,h}\) has coefficients in \(K\), and let \(\ell\) extract one of its coefficients:

\[
\ell(F_{V,h})=a\in K.
\tag{3}
\]

The extraction may include a Laurent coefficient in the shape variables, provided it is defined on the chosen expansion ring and takes integral expansions to \(R\).

Use the same component expansion independently on each factor of (2), and take the tensor product of the extraction maps. Factorization gives the exact coefficient identity

\[
\boxed{
(\ell^{\otimes r})(\xi_r^*F_{V,rh})=a^r.
}
\tag{4}
\]

This is a coefficient on the separating boundary of the same VOA's genus-\(rh\) section. Equivalently, in any extension of this component chart to a plumbing family, first take the constant coefficient in each separating-node parameter and then the indicated component coefficients.

**Theorem.** If \(v(a)=-s<0\), any denominator exponent \(b_{rh}\) that clears all coefficients on these specified genus-\(rh\) boundary charts satisfies

\[
\boxed{b_{rh}\geq rs.}
\tag{5}
\]

**Proof.** Applying the integral coefficient extraction to \(\pi^{b_{rh}}F_{V,rh}\) gives \(\pi^{b_{rh}}a^r\). Its valuation is \(b_{rh}-rs\), which must be nonnegative. \(\square\)

No arithmetic descent of the entire analytic section is needed for (4). For a claim about integral global sections, one must additionally specify integral Hodge trivializations and formal chart maps. Whenever those data make coefficient extraction integral, (5) is also a necessary condition for a scalar to clear the corresponding global section.

In particular, a bound \(b_g=o(g)\) on a collection of charts closed under these clutchings would force every coefficient included in that collection to be integral. A uniform bound is a special case. This is a genuine implication from factorization; neither bound follows from it.

There is a stronger formulation when the least denominator exponent \(b_g\) exists for all the chosen expansions, their extraction maps detect primitivity, and the chart collection is closed under pairwise clutching. Then

\[
b_{a+b}\geq b_a+b_b.
\tag{6}
\]

Indeed, choose coefficients with valuations \(-b_a\) and \(-b_b\), or integral linear coefficient functionals detecting primitive reductions. Their product occurs on the separating boundary. Thus any positive \(b_h\) forces a positive asymptotic linear lower bound. The restricted theorem (5) does not need these extra attainment assumptions.

## A fixed target with growing denominators

The preceding unit already constructed a strongly rational holomorphic VOA \(V_8\) with central charge \(216\), current dimension \(N=36\), and normalized current contraction

\[
C=\frac92.
\tag{7}
\]

Its construction, admissibility and compatibility with Lin–Pei are accepted from [the inherited nonintegrality theorem](../../lin-pei-divisibility/work/genus-two-nonintegrality.md). The latter proves that this target satisfies the stronger critical divisor \(24\). No part of that construction is rechecked here.

Its normalized two-handle Schottky coefficient obeys the inherited universal identity

\[
[p_1p_2]\widehat F_V
=D^2+D(u^2+2u)+Cu,
\quad D=N-c,\quad u=x+x^{-1}-2.
\tag{8}
\]

Taking the Laurent coefficient of \(x\) gives

\[
[xp_1p_2]\widehat F_V=C-2D.
\tag{9}
\]

For the fixed target (7), \(D=-180\), so

\[
\boxed{[xp_1p_2]\widehat F_{V_8}=\frac{729}{2}.}
\tag{10}
\]

The extraction is integral on the ordinary Laurent expansion ring: \(x\) is inverted and the allowed coordinate differences can be expanded formally without introducing an inverse of two. Equation (10) is simply a coefficient of the already established formula (8), not an additional VOA verification.

Now glue \(r\) copies of this genus-two component curve along a tree, with independent variables \(x_i,p_{i,1},p_{i,2}\). The VOA is still \(V_8\); only the curve genus changes. In the product of the normalized component frames, at separating-node order zero, (2) gives

\[
\boxed{
\left[\prod_{i=1}^r x_i p_{i,1}p_{i,2}\right]
\xi_r^*F_{V_8,2r}
=\left(\frac{729}{2}\right)^r.
}
\tag{11}
\]

Thus, over \(\mathbb Z_{(2)}\), these boundary coefficients have exact denominator \(2^r\). Over a DVR above two with \(v(2)=e\), their valuations are \(-re\). Ramified scalar extension does not make them integral.

The inherited three-primary nonintegral coefficients propagate by the same theorem. No additional member of their family is needed to establish the general propagation mechanism.

## Consequence for the module and sewing route

The [new midpoint construction](self-dual-module-interpolation.md) provides a perfect graded module pairing and a coefficientwise integral module propagator after a uniform ramified extension. Equations (5) and (11) do not contradict it. A full vacuum partition function also contracts actual vertex products at the component vertices. Products of two new module labels need only land in the original dual lattice; they are not proved to land back in the interpolated lattice.

The distinction has an actual arithmetic consequence. A universal argument cannot promote the midpoint module propagator to an integral vacuum sewing theory covering all these normalized coefficients, nor can it repair the existing failure by a single scalar denominator independent of genus. A sublinear denominator estimate would be equally too strong.

The source's stable group-like structure does not secretly furnish such a bound. Finite dimensionality in fixed weight of the stable Teichmüller space, and stabilization of its finite-genus dimensions, are left as questions in [Carpi–Codogni, Questions 10.5(ii)–(iii)](https://arxiv.org/html/2605.26972v1#S10). In any case, finite dimensionality over the fraction field by itself does not place an inverse-limit family in an integral lattice with a common denominator.

The inherited target is not a counterexample to Lin–Pei. It shows why the next comparison must be selective: the corrected critical insertion and its norm or cyclic class need arithmetic control even when unrelated higher-genus coefficients acquire arbitrarily large denominators. The total-space smoothing construction and the native discriminant action remain available for that narrower operation.
