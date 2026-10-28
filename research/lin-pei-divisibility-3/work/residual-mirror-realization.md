# Residual arithmetic in doubled involution completion

## Result

This batch studies an actual mirror construction for which the previous global energy divisors are trivial. Let \(W\) be a strongly rational holomorphic complex VOA of central charge \(24m\), \(m\ge1\), and let \(g\) be an involution. Put \(U=W^g\). Both chiral factors in \(U\otimes U\) have central charge \(24m\), so \(\operatorname{den}(Nc_U/24)=1\) for every integer \(N\). The joint central-charge vector is integral as well. Thus the global cleared-energy test does not control this construction.

Nevertheless, **all** holomorphic conformal extensions of \(U\otimes U\) can be classified and their relevant critical congruences computed.

* In cyclic type zero, let \(W'\) be the other holomorphic extension of \(U\), and put \(D=\dim W_m\), \(E=\dim W'_m\). There are six extension classes of \(U\otimes U\). Every one satisfies Lin–Pei at central charge \(48m\) if and only if
    \[
    \frac6{\gcd(6,m)}\mid D,E.
    \tag{1}
    \]
* In cyclic type one, \(W\) is the unique holomorphic extension of \(U\), and \(U\otimes U\) has two holomorphic extension classes. Both satisfy Lin–Pei if and only if
    \[
    \frac6{\gcd(6,m)}\mid D.
    \tag{2}
    \]

In particular, this genuine mirror construction cannot create a counterexample from elementary neighbors already satisfying Lin–Pei. More sharply, if \(m\) is odd and an elementary neighbor has the residual value \(D\equiv2\pmod4\), while the required ternary condition holds, **every doubled completion can still satisfy the target**. Allowing all Lagrangian extensions of the doubled base does not recover that missing dyadic bit.

The proof uses an integral two-cusp congruence, actual pointed extension theory and the previously derived opposite-prime mirror transfer. It is an author derivation awaiting independent review. No counterexample is produced.

## Actual fixed base and reverse realization

The cyclic fixed-point results give a strongly rational \(U\) with four simple-current modules. Its native quadratic form, with labels \((i,j)\in\mathbb Z_2^2\), is

\[
q_t(i,j)=\frac{ij}{2}+\frac{i^2t}{4}\pmod1,
\qquad t\in\{0,1\}.
\tag{3}
\]

These are the two cases of van Ekeren–Möller–Scheithauer, [arXiv:1507.08142v3, Theorems 5.1, 5.13 and 5.16](https://arxiv.org/html/1507.08142v3). The actual holomorphic host \(W\) supplies minimum zero and positive vacuum \(S\)-column by the [effective-central-charge result](extension-effective-charge.md). The [simple-current positivity result](minimum-zero-realization.md) then gives strict positivity for non-vacuum \(U\)-modules. The standard isotropic extension theorem therefore applies. The accepted [completion theorem](../../lin-pei-divisibility-2/work/holomorphic-completion-cft.md) also supplies CFT type for these actual algebraic endpoints; no old completion gap is assumed.

Write \(0,e\) for the two untwisted modules, with \(W=U_0\oplus U_e\).

* For \(t=0\), the other labels are \(b,f\), with \(q(0)=q(e)=q(b)=0\) and \(q(f)=1/2\). This is the toric-code quadratic form. Both the identity and the permutation exchanging \(e,b\) are reverse isometries, because \(-q=q\).
* For \(t=1\), write the other labels as \(s,\bar s\), with \(q(s)=1/4\), \(q(\bar s)=3/4\). The unique reverse isometry fixes \(0,e\) and exchanges \(s,\bar s\).

The graphs of these reverse isometries are actual Lagrangian subgroups in the product category. Their sums of simple modules therefore reconstruct holomorphic VOAs. Unlike an abstract reversal conjecture, this construction already has the reverse VOA: it is the same \(U\), with the displayed reverse equivalence on its pointed module category.

## Integral two-cusp congruence

The following arithmetic lemma is the additional input beyond the global energy spectrum.

**Lemma.** Let \(F\) be a \(\Gamma_0(2)\)-invariant function holomorphic on the upper half-plane and meromorphic at the two cusps. Suppose its expansion at infinity is integral in \(q\), and \(F(-1/\tau)\) has integral coefficients in \(q^{1/2}\). Then

\[
\operatorname{CT}F(\tau)
\equiv\operatorname{CT}F(-1/\tau)\pmod{24}.
\tag{4}
\]

**Proof.** Set

\[
t(\tau)=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24}
=q^{-1}\prod_{r\ge1}(1+q^r)^{-24}.
\]

This is a coordinate on \(X_0(2)\): it has a simple pole at infinity, a simple zero at the other cusp, and no upper-half-plane zero or pole. The eta transformation gives

\[
t(-1/\tau)=\frac{2^{12}}{t(\tau/2)}.
\]

Thus \(F\) is a finite Laurent polynomial in \(t\). Reading its polar coefficients successively at infinity and then at the other cusp gives

\[
F=a_0+\sum_{k\ge1}a_k t^k
+\sum_{k\ge1}b_k\left(\frac{2^{12}}t\right)^k,
\qquad a_0,a_k,b_k\in\mathbb Z.
\tag{5}
\]

The sums are finite. This step uses both integral cusp expansions; integral coefficients at only one cusp would not justify the divisibility of the negative Laurent coefficients by \(2^{12k}\).

For \(k\ge1\), write

\[
\prod_{r\ge1}(1+q^r)^{-24k}=\sum_{a\ge0}A_aq^a.
\]

Logarithmic differentiation and comparison at degree \(k\) give

\[
A_k=-24\sum_{r=1}^k
\left(\sum_{d\mid r}d(-1)^{r/d-1}\right)A_{k-r}.
\]

Hence \(\operatorname{CT}t^k=A_k\in24\mathbb Z\). Positive powers of \(2^{12}/t\) have zero constant coefficient at infinity. In the transformed expression, the two sums in (5) exchange their roles, with \(t\) evaluated at \(\tau/2\), which does not change its constant coefficient. Both constants are therefore congruent to \(a_0\) modulo 24. ∎

For a type-zero involution, the actual twining character

\[
F(\tau)=\operatorname{Tr}_W\!left(gq^{L_0-m}\right)
\]

is \(\Gamma_0(2)\)-invariant, and its \(S\)-transform is the ordinary character of the unique \(g\)-twisted module. Explicitly, the type-zero \(S\)-matrix sends \(x_0-x_e\) to \(x_b+x_f\), while \(T\) fixes \(x_0-x_e\) and \(T^2\) fixes \(x_b+x_f\). This gives invariance under the generators \(T\) and \(ST^2S\) of \(\Gamma_0(2)\), with no scalar ambiguity. Type zero gives half-integral twisted exponents. These are the modular formulas of the cited cyclic-orbifold theorem, also realized explicitly in [simple-current mirror residue](simple-current-mirror-residue.md). Both cusp expansions are integral because they are traces of the actual involution and dimensions of the actual twisted module. Thus (4) applies.

Write \(x_a=\operatorname{ch}U_a\), and put

\[
u=\operatorname{CT}x_0,
\qquad v=\operatorname{CT}x_e,
\qquad w=\operatorname{CT}x_b.
\]

The fermionic character \(x_f\) has half-integral exponents and no constant term. Since

\[
F=x_0-x_e,
\qquad F|S=x_b+x_f,
\]

the lemma gives

\[
u-v-w\in24\mathbb Z.
\]

For the two actual neighbors \(D=u+v\) and \(E=u+w\), this is

\[
\boxed{3u\equiv D+E\pmod{24}.}
\tag{6}
\]

In particular, \(u\equiv D+E\pmod2\) and \(E\equiv-D\pmod3\).

## Exhausting the Lagrangian choices

Every connected étale algebra in this pointed product category has multiplicity-free support on an isotropic subgroup. Holomorphicity requires that subgroup to have order four. The extension structure on each support is unique up to isomorphism over the base, by the simple-current uniqueness theorem. Thus the finite quadratic forms classify all the eligible extensions here, not just selected candidate characters.

For type zero, an order-four Lagrangian with nonzero intersection with a coordinate factor is a product of a bosonic line in each copy. There are four such choices. If both coordinate intersections are zero, the projections are isomorphisms and the subgroup is a graph of a reverse isometry; the two reverse isometries listed above give the remaining two choices.

For type one, each coordinate has just one bosonic line, giving one product. The unique reverse isometry gives one graph. There are no others by the same projection argument. Existence and holomorphicity are the isotropic-extension theorem cited above; the accepted completion theorem retains the required CFT-type scope.

## Critical congruence table

Let \(D_X=\dim X_{2m}\) for an endpoint \(X\) of central charge \(48m\). Products of two holomorphic charge-\(24m\) characters satisfy

\[
D_{X\otimes Y}\equiv D_X^{\mathrm{seed}}D_Y^{\mathrm{seed}}\pmod{24}
\]

by the established augmentation congruence. In the following table, duplicate product characters still represent distinct extensions over the ordered base.

| Type-zero endpoint character | \(D_X\pmod2\) | \(D_X\pmod3\) |
| --- | --- | --- |
| \((x_0+x_e)^2\) | \(D\) | \(D^2\) |
| \((x_0+x_e)(x_0+x_b)\), in either order | \(DE\) | \(DE\) |
| \((x_0+x_b)^2\) | \(E\) | \(E^2\) |
| \(x_0^2+x_e^2+x_b^2+x_f^2\) | \(0\) | \(2D^2\) |
| \(x_0^2+2x_ex_b+x_f^2\) | \(D+E\) | \(2DE\) |

Here is the parity calculation for the graph rows. For an integral Laurent series \(x\), \(\operatorname{CT}x^2\equiv\operatorname{CT}x\pmod2\). For a half-integral Laurent series, the constant coefficient of its square is even, since contributing terms pair with distinct partners. The identity graph therefore has parity

\[
u+v+w=D+E-u\equiv0\pmod2
\]

by (6); the exchanged graph has parity \(u\equiv D+E\pmod2\).

For the ternary column, extend the first \(U\) by its bosonic line \(\{0,e\}\). In the identity graph its mirror is the same line, producing \(W\otimes W\); in the exchanged graph it is \(\{0,b\}\), producing \(W\otimes W'\). These are actual order-two mirror replacements. The accepted [opposite-prime transfer](simple-current-mirror-residue.md) gives \(2D_{\mathrm{new}}\equiv D_{\mathrm{old}}\pmod3\), yielding exactly the two stated graph entries.

For type one, the two endpoint characters and congruences are

| Type-one endpoint character | \(D_X\pmod2\) | \(D_X\pmod3\) |
| --- | --- | --- |
| \((x_0+x_e)^2\) | \(D\) | \(D^2\) |
| \(x_0^2+x_e^2+2x_sx_{\bar s}\) | \(D\) | \(2D^2\) |

The cross term is twice an integral Laurent series, while \(x_0,x_e\) have integral exponents. The ternary graph entry follows from the actual mirror extension to \(W\otimes W\). No type-zero cusp formula is assumed in this type-one argument.

At central charge \(48m\), the target divisor is \(6/\gcd(6,m)\). If \(m\) is odd, its dyadic part asks only for evenness. The product squares in the table show that all endpoints are even exactly when the elementary neighbor dimensions are even; the graph rows then add no new condition. If \(3\nmid m\), the product squares force ternary divisibility of the neighbor dimensions, and all other rows then satisfy it. This proves (1) and (2).

For \(m=1\), the elementary charge-24 divisibility theorem is part of the supplied baseline. Thus the result is unconditional for every charge-48 holomorphic extension admitting this doubled involution-fixed-base embedding. It does not use a list of individual charge-48 VOAs.

## Exact residual scope

This construction genuinely changes the holomorphic coupling matrix, realizes a reverse VOA, and escapes the global cleared-energy divisors. It still cannot distinguish an odd-\(m\) neighbor dimension divisible by two but not four from one divisible by four. The complete Lagrangian list proves that this limitation persists after allowing every holomorphic completion of the doubled base.

A different residual class lies outside the paired architecture altogether. If an eligible VOA has \(\dim V_2=1\), it cannot contain a full conformal tensor pair of two nontrivial strongly rational factors. The two factor conformal vectors would be linearly independent elements of \(V_2\). Moreover, strong CFT type gives \(L_1Tv=2v\) for \(v\in V_1\), so \(\dim V_2=1\) also forces \(V_1=0\). This is a construction boundary, not a claim that the \(c=48\) extremal character is realized.

The [framed branch](framed-critical-residue.md) gives a separate precise boundary for a natural embedding condition. It proves the ternary part from the Ising energy trace and reduces the dyadic part to actual low-multiplicity structure-code sectors. Global frame-energy integrality cannot give that part: the all-\(\sigma\) sector forces its linear energy denominators to divide three. That sector starts above the critical grade, so the critical-support refinement remains available.

The same note exhibits nonnegative integral invariant decomposition polynomials evaluating to \(j^n+1\) and \(j^n+3\), then proves that their coefficients violate necessary structure-code multiplicities. The second formal character also passes the Ising ternary condition while retaining the dyadic obstruction when \(4\nmid n\). These are obstructions to an invariant-polynomial shortcut, explicitly not framed VOAs. No general framed divisibility theorem is claimed, and no actual Lin–Pei counterexample has been constructed.
