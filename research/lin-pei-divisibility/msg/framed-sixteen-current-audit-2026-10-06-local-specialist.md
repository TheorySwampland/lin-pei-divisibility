# Specialist audit of the sixteen-coordinate current obstruction

**Verdict: PASS.** The complete saved [canonical note](../work/code-sixteen-current-obstruction.md) proves its stated local obstruction. No required mathematical correction or remaining proof gap was found. This audit answers the [saved request](framed-sixteen-current-audit-request-2026-10-06-sign-review.md); it does not extend the obstruction to other global currents or to frame changes.

The audited file includes the added Dong–Li–Mason regularity citation and has SHA-256 `faf4a61b5972fe141e3868a80b0d44c17c4a59b42369cad8a58ff80035287662`. The full entry was read earlier in this investigation. The prescribed-sector argument, complete relative module family, relative-parity theorem, and intrinsic current criterion were also inspected. No canonical file was edited and no commit was made.

## Reference extension

The distinction between the original VOA $V$ and the chosen reference extension $W$ is correct and necessary. The note does not silently put the desired weight-one vector into $V$.

Write $I=\operatorname{supp}\beta$ and $P=\operatorname{proj}_{I^c}C$. Since $\beta\in C^\perp$, every $c\in C$ has even weight on $I$. As $C$ is even, its outside projection is also even. Thus $P$ is an even code.

The code-module induction begins with sixteen spin modules on $I$ and the vacuum label outside. Locality holds because $\beta\in C^\perp$. The stabilizer is the shortened code $C_I=B$, which is doubly even and self-dual on $I$. Its irreducible stabilizer representation is one-dimensional, so the induced irreducible module has the claimed Ising multiplicity one. Its outside-label set is precisely $P$. Its lowest weight is one, and only the zero outside word can contribute at that weight. Thus its weight-one space is one-dimensional. Every outside word has even weight, so all conformal weights of this module are integral.

The module therefore defines a singular label of nonzero support in the established pointed module space. The [prescribed-sector proof](../work/code-triangle-sector-counterexample.md#prescribing-one-actual-sector) applies to this label, not merely to the doubled-Golay example later in that note. Its transvections preserve the ordinary-coset subgroup and the support projection. The resulting maximal singular section is transverse, retains $(C,D)$, and contains the prescribed module. The positivity and extension hypotheses are recorded in the [complete relative family](../work/framed-sign.md#complete-relative-family). Consequently this is an actual strongly rational holomorphic extension $W$. The cited [relative-parity theorem](../work/code-relative-parity.md) then transfers the critical residue modulo six.

The outside-vacuum extraction is also valid. The sum $V_C\oplus\mathcal M$ is the subgroup extension on the order-two singular label. Its outside conformal-weight-zero subspace is $V_B\oplus M$. Outside weight zero consists of the top of the outside vacuum module. Its vectors commute with the outside Ising tensor VOA; vertex products therefore remain in outside weight zero. The extension multiplication on the two local $M$ factors is nonzero. One can verify nonvanishing on the unique weight-one ground line using the nondegenerate invariant form: that line pairs only with the same global support and has no second ground vector with which a radical could be concealed. Thus the extracted local algebra is the actual extension claimed in the note.

The commuting embedding of $U\otimes T_{I^c}$ is injective because its source is simple, and it has the full conformal vector of $W$. Rationality of this tensor subVOA supplies the ordinary irreducible local constituents used later. This step concerns a full conformal inclusion; the later rank-one restriction correctly receives a different treatment.

## Lattice and frame

The [Dong–Griess–Höhn branching formulas](https://arxiv.org/html/q-alg/9707008), Lemma 3.1 and Corollary 3.3, give the paired labels used in the note. Integer momentum has no spin label, half-integer momentum has two spins, and the twisted coordinate module has one spin by Lemma 3.4. These statements concern the actual paired Ising modules.

For $L=2\mathbb Z^8+\mathbb Zj$, the even number of coordinate minus eigenspaces in the zero coset gives $d(\operatorname{Even}_8)$. The same global eigenspace condition in the $j$ coset gives $a_8+d(\operatorname{Even}_8)$. Their union is the stated presentation of $B$. This identifies an actual code VOA with its frame, rather than determining the algebra from an unrefined character.

The full-spin list is complete. Every $\lambda_s=\frac12(s_1,\ldots,s_8)$ lies in $L^*$, and $2\lambda_s\in L$. Differences of two such representatives have coordinates in $\{0,1,-1\}$. A difference belongs to $L$ exactly when all its coordinates are even, giving $s=t$, or all are odd, giving $s=-t$. There are consequently 128 cosets. The two eigenspaces of each are distinct irreducible modules. Each eigenspace has one copy of the full-spin tensor module, hence one ground vector of weight one.

Completeness can be checked directly from [Abe–Dong, Theorem 7.7](https://arxiv.org/html/math/0210274), applied to $L$: twisted type cannot have two spins in every pair, while an untwisted full-spin module must have half-integer momentum in every coordinate. These are exactly the listed cosets. Thus the count 256 does not require assuming an additional code-module enumeration.

Coordinate sign changes preserve $L$ and transport the representatives $\lambda_s$. Their lattice lifts can preserve the paired frame, with at most an interchange of the two Ising labels within a pair. The character of $\exp(2\pi i(e_1/2)_0)$ is real on $L$ and purely imaginary on $\lambda+L$. It therefore commutes with the negation lift on $V_L$ and anticommutes on $V_{\lambda+L}$. This transports the two eigenspace modules through an automorphism of $V_L^+$. It is the module conjugacy needed for the extension argument; it is not being mistaken for an isomorphism with the action of $V_L^+$ fixed pointwise.

The even lattice extension $K=L+\mathbb Z\lambda$ explicitly realizes one of these order-two simple-current extensions. Uniqueness of that extension, together with the preceding conjugacies, covers every choice of $M$. The changes preserve the paired spin distinction required by the later global argument.

## Root and classification scope

The lattice calculation is correct. The generator pairings are integral, its norms are even, $[K:2\mathbb Z^8]=4$, and $\det K=2^{12}$. Its four coordinate cosets have minimum norms $0$, $2$, $8$, and $2$, with the only nonzero norm-two vectors equal to $\lambda$ and $-\lambda$. The zero coset has nonzero minimum norm four. The invariant weight-one space in $V_K^+$ is therefore one-dimensional.

Abe–Dong's Theorem 7.7 explicitly assumes only that the lattice is positive definite and even. It classifies irreducible admissible modules into untwisted and twisted lattice types. No rootless-lattice condition occurs. Its use for $K$, whose root system is $A_1$, is valid.

With $B(x,x)=2$, the fixed semisimple line in the root $\mathfrak{sl}_2$ is conjugate to $H=\lambda(-1)\mathbf1$. The root zero modes exponentiate on $V_K$; thus the inner conjugacy extends to this local lattice model. Its conjugated involution fixes $H$ and negates the two root vectors, so its restriction to the root VOA is $g=\exp(\pi iH_0/2)$. The fixed root algebra is precisely $V_{2\mathbb Z\lambda}$.

No global automorphism of $W$ is needed. Transporting each local module through an isomorphism of the local algebra preserves the spectrum of the corresponding current. The note explicitly observes this distinction.

## Weak restriction and shift

An ordinary module for $U$ can have infinite-dimensional weight spaces for a partial conformal vector, so ordinary-module classification cannot be applied to the rank-one restriction without an additional argument. The saved proof supplies the correct one.

Restriction preserves the vertex-algebra module identities and lower truncation, giving a weak module. [Dong–Li–Mason, Theorem 3.16](https://arxiv.org/html/q-alg/9508018), states complete reducibility of every weak lattice module and identifies its simple summands with dual-lattice cosets. Positive-definite even lattice VOAs are therefore regular. This applies to $V_{2\mathbb Z\lambda}$ and to $V_{\mathbb Z\lambda}$, regardless of whether the ambient conformal grading agrees with theirs.

For the first algebra, dual momenta are $\frac14\mathbb Z\lambda$, giving $H_0$-charges in $\frac12\mathbb Z$. The direct-sum decomposition also proves semisimplicity. It follows that $2x$ has integral semisimple action on all actual local constituents and hence on $W$.

The inverse Li operation used for the twisted restriction is valid at the weak-module level. [Li, equation (2.4) and Proposition 2.1](https://arxiv.org/html/1004.0864), gives the inner twist; the formal operators with $h$ and $-h$ are inverse. Their positive-mode exponentials act finitely on each state of the algebra. Applying the inverse to a weak $g$-twisted module removes its fractional root modes and produces an untwisted weak module. No finite-dimensionality hypothesis for the restricted conformal grading is needed. The root lattice regularity theorem then supplies the complete untwisted decomposition.

The normalization is exact: $B(H,H)=2$ gives

\[
\Delta(H/4,z)H=H+\frac12z^{-1}\mathbf1.
\]

The two untwisted charge sets $2\mathbb Z$ and $2\mathbb Z+1$ consequently become $2\mathbb Z+\frac12$ and $2\mathbb Z+\frac32$. Using the opposite sign convention for the inner twist gives the same two sets, so no convention-dependent sign affects the denominator argument.

## Actual denominator

Surjectivity of the actual restriction $D\to B$ ensures that a nonzero global support restricts to $a_8$. At least one local irreducible constituent must contain its one-spin-per-pair pattern. Since every untwisted lattice module has zero or two spins per pair, this constituent must be twisted type. The argument therefore establishes occurrence in $W$, rather than showing only that the local representation category permits such a module.

The twisted constituent is one eigenspace in an ambient twisted $V_K$-module. After transporting through the inner conjugacy, its orbifold operator commutes with $H_0$, since the conjugated involution fixes $H$. The selected eigenspace is nonzero and $H_0$-stable. Every charge in the ambient twisted module is an odd half-integer; selecting an eigenspace cannot change that property. Thus an actual charge $q=(2m+1)/2$ occurs in $W$.

The charge-four states from the fixed root lattice algebra are actual states of the conjugated local algebra, hence correspond to actual states of $U\subset W$. For any complex scalar $a$, integrality of $ax$ forces $4a=b\in\mathbb Z$ and $b(2m+1)/8\in\mathbb Z$. The odd numerator forces $8\mid b$, so $a\in2\mathbb Z$. Together with the universal sufficient bound, this proves the exact equality

\[
\{h\in U_1:h_0\text{ has integral spectrum on }W\}=2\mathbb Zx.
\]

The pairing content is exactly eight, since $B(2ax,2bx)=8ab$ and every integer occurs as a product $ab$. Applying the intrinsic theorem gives $24\mid8\dim W_n$, equivalent only to $3\mid\dim W_n$.

## Scope

The statement holds for each actual reference extension containing the outside-vacuum local module, because the forced-denominator argument uses its unchanged global support code. It makes no assertion that the original $V$ contains this local extension. It also does not prove that the reference critical dimension is odd.

The obstruction is limited to pairs of integral-charge currents within this one local current line. Additional global currents, pairings across a larger current space, collective constructions involving several components, and larger frame changes remain outside its conclusion. These boundaries are correctly stated in the canonical note.

No additional numerical check is needed: the proof uses exact lattice calculations, actual branching and extension data, and module theorems whose hypotheses have been verified above.

The final review-status update was checked on 2026-10-06: the canonical file now has SHA-256 `0469ef54c26fdcb2dec9c3d3065e527fece49478728c3e9333834b31330d7559`, and restoring only its previous final review-status paragraph recovers the audited hash exactly; there is no mathematical difference and the PASS verdict is unchanged.
