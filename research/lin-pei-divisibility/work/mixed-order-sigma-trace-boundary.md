# Mixed-order sigma trace boundary

Status: bounded exact-character obstruction; whole-file author readback PASS and the research lead's sole independent whole-proof review PASS. Proof frozen. The conclusion concerns the direct pushforward already used in [two-primary-inner-character.md](two-primary-inner-character.md). It asserts no failure of Lin–Pei divisibility and excludes no different spectral construction.

## Formula

Put \(N=24n\), \(B=V_{D_N^+}\), and \(\bar G=\operatorname{Spin}(2N)/\langle\omega\rangle\), where \(\omega\) is the positive Clifford volume. Let \(H\leq\bar G\) be finite. Assume \(B^H\) is strongly rational and that a supplied coherent magnetic trivialization \(t\) gives an actual strongly rational holomorphic extension \(W_t\). Write \(\widetilde H\) for the full Spin inverse image.

Grant a two-local String lift matched to \(t\) on every finite two-subgroup, and form the same integral sigma class and height-two pushforward as in the two-group theorem. The point here is independent of any difficulty constructing that lift. The generalized-character formula computes

\[
\phi_2\!\left(\tau_{\widetilde H}e_\sigma\right)
=\Delta^{-2n}Z^{(2)}_{H,t},
\qquad
Z^{(2)}_{H,t}
=\frac1{|H|}
\sum_{\substack{gh=hg\\g,h\text{ of two-power order}}}T_t(g,h).
\tag{1}
\]

Indeed the height-two character labels are \(\operatorname{Hom}(\mathbb Z_2^2,\widetilde H)\), and the augmentation is the sum over these labels divided by \(|\widetilde H|\); see [Ganter, §6.3–6.4, Proposition 7.9, and Corollaries 7.10–7.11](https://arxiv.org/pdf/math/0407021v2#page=23). Thus only commuting two-elements occur, while the denominator remains the order of the whole group. The four-lift identity and vanishing on nonliftable pairs give (1) exactly as in the frozen theorem. The Spin inverse image of a two-subgroup is still a two-group, so this application remains within those operator comparisons' proved scope.

The actual magnetic character instead satisfies the full projection formula

\[
Z_{W_t}=\frac1{|H|}\sum_{gh=hg}T_t(g,h).
\tag{2}
\]

This is the raw commuting-pair identity in [finite-group-elliptic-congruence.md](finite-group-elliptic-congruence.md#integral-trace-and-exact-covariance), using the specified coherent trivialization. Consequently the omitted term is precisely

\[
D_{H,t}:=Z_{W_t}-Z^{(2)}_{H,t}
=\frac1{|H|}\sum_{\substack{gh=hg\\\text{at least one of }g,h\text{ is not a two-element}}}T_t(g,h).
\tag{3}
\]

A two-local anomaly comparison changes neither the indexing set nor the denominator in (1).

## Odd-order obstruction

Suppose \(|H|=m>1\) is odd. The only two-element downstairs is the identity; upstairs every two-element lies in \(\{1,\omega\}\). Thus the four kernel terms give

\[
Z^{(2)}_{H,t}=Z_B/m,
\qquad
\phi_2\!\left(\tau_{\widetilde H}e_\sigma\right)
=\Delta^{-2n}Z_B/m.
\tag{4}
\]

The actual extension and the seed both have a one-dimensional vacuum. Their normalized characters therefore have leading coefficient one at \(q^{-n}\), whereas the character in (4), before the common \(\Delta\)-factor, has leading coefficient \(1/m\). Hence the direct pushforward cannot equal \(\Delta^{-2n}Z_{W_t}\).

This difference survives supersingular elliptic completion. Write \(Z_{W_t}=P_W(j)\) and \(Z_B=P_B(j)\). These are integral monic polynomials of degree \(n\), as established in the finite-group elliptic note. Thus

\[
D_{H,t}=P_W(j)-\frac1mP_B(j),
\qquad
[j^n]D_{H,t}=1-\frac1m\ne0.
\tag{5}
\]

The inclusion \(\mathbb Q_2[j]\hookrightarrow\mathbb Q_2[[j]]\) is injective, and \(\Delta\) is inverted in the periodic character target. Therefore neither the completion nor multiplication by \(\Delta^{-2n}\) removes the discrepancy. The missing contribution is an actual nonzero character term, not merely an unproved normalization.

## Actual order-three example

This obstruction occurs for actual actions and actual magnetic extensions of the stated seed. Let \(L=D_N^+\) and take

\[
v=(\underbrace{1/3,\ldots,1/3}_{6},0,\ldots,0),
\qquad g=\exp(2\pi i v_0),
\qquad H=\langle g\rangle\cong C_3.
\tag{6}
\]

Since \(3v=(1^6,0^{N-6})\in D_N\) and \(v\notin L\), the automorphism has exact order three. Li's inner-twist realization has momentum cosets \(L+v\) and \(L+2v\). On the integer branch the minimum squared norm in \(L+v\) is \(6/9=2/3\), attained at \(v\). On the half-integer branch it is bounded below by

\[
6(1/6)^2+(N-6)(1/2)^2
=N/4-4/3>2/3.
\tag{7}
\]

Also \(2v\equiv-v\pmod L\). Both nontrivial twisted modules therefore have lowest conformal weight \(1/3\). The cyclic type is \(3^2(1/3)=3\equiv0\pmod3\), so the full cyclic anomaly vanishes. All nonvacuum modules of the fixed-point algebra have positive lowest weight: nontrivial twisted sectors have weight at least \(1/3\), and the nontrivial eigenspaces in the untwisted sector have no weight-zero vector. Cyclic fixed-point regularity and [van Ekeren–Möller–Scheithauer, Theorem 5.16](https://arxiv.org/pdf/1507.08142v3#page=20) therefore give an actual strongly rational holomorphic magnetic extension \(W_t\). This verifies the existence hypotheses used in (2).

There is no String-existence loophole in this example. The order-three Spin lift with logarithm \(v\) and the central element \(\omega\) generate

\[
\widetilde H=\langle\omega\rangle\times\langle\widetilde g\rangle
\cong C_2\times C_3\cong C_6.
\tag{8}
\]

For a cyclic torus subgroup of order \(r\) with logarithm \(w\), the class \(\lambda=p_1/2\) restricts as \(\|rw\|^2/2\) modulo \(r\); this is the toral normalization in [toral-lattice-carry-comparison.md](toral-lattice-carry-comparison.md). For the order-three factor its value is \(\|3v\|^2/2=3\equiv0\pmod3\). The volume element has logarithm \((1/2)^N\), so the order-two factor gives \(N/2=12n\equiv0\pmod2\). Restrictions to the two coprime cyclic factors detect \(H^4(BC_6;\mathbb Z)\); hence \(\lambda|_{\widetilde H}=0\) integrally, in particular two-locally. Moreover \(H^3(BC_6;\mathbb Z)=0\), so its String-lift class has no further choice. Nevertheless (4) gives \(\Delta^{-2n}Z_B/3\), not \(\Delta^{-2n}Z_{W_t}\).

## Scope

The same direct sigma pushforward therefore does not supply the complete magnetic character for arbitrary finite groups, even when its String lift exists integrally. This is not an arithmetic counterexample. For odd-order \(H\), the two-primary divisibility still transfers by the proved finite-group elliptic congruence; the prime-three transfer has its separate coprimality condition. A construction including the omitted odd and mixed-order holonomies would be a different input, and is not asserted here.

## Review

Whole-file author readback and the research lead's sole independent whole-proof review both passed all eight numbered displays without correction. The review checked the primary generalized-character formula, the four kernel lifts, nonvanishing after completion, both twisted coset minima and cyclic type in the actual example, and the integral Spin-anomaly and String-lift calculations. The proof is frozen. Only this bounded note is new; no canonical result or repository index is modified.
