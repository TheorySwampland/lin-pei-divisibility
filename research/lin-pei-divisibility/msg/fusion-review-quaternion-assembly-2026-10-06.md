# Review of the quaternion comparison assembly

**Verdict: PASS.** The complete updated [quaternion assembly](modular-quaternion-comparison-assembly-2026-10-06.md), including its divisibility consequence, was read. The supplied global datum, actual quotient action, omitted-holonomy treatment, two trace averages, and weight-one algebra agree with independent derivations. No correction is required.

The [actual-extension proof](modular-quaternion-actual-extension-source-gate-2026-10-06.md) and its [independent primary-source readback](modular-quaternion-source-review-2026-10-06.md) were also read in full. Their existence argument supplies the actual VOA needed by the trace and arithmetic conclusions; the character average is not being used as an existence proof.

## Global datum and quotient

The canonical $Q_8\subset SU(2)$ action repeated $12n$ times lifts to Spin and sends central parity to positive volume. Its actual action on $V_{D_{24n}^+}$ kills that volume element and gives the faithful quotient $C_2^2$. In the diagonal chart, changing the $12n$ negative complex planes is orientation preserving and changes the special-unitary correction by $(-1)^{6n}=1$. Thus all three cyclic restrictions are the frozen quartic theorem's $s_0$ branch. Their cyclic type is $n\pmod2$, so all are type zero for positive even $n$.

The sphere-bundle Gysin derivation independently gives $H^4(BQ_8;\mathbb Z)=\mathbb Z/8$ with defining $c_2$ a generator, $H^3(BQ_8;\mathbb Z)=0$, and canonical obstruction $-12n c_2$. The global condition is therefore exactly even $n$. The four-Spin statement is also justified globally: central multiplication has no mixed degree-four term, and the central $C_2$ restriction of $\lambda$ vanishes. Each nontrivial Spin character changes exactly two cyclic restrictions, giving the two anomalous quotient involutions stated in the assembly.

For the quotient group, the restriction detector $(a,b,c)\mapsto(a,c,a+b+c)$ is injective. Hence the full bosonic anomaly vanishes from the three actual cyclic types, with no inference from inflation to $Q_8$. The source gate then uses fixed-point regularity, the natural untwisted-double category, and positivity before constructing the maximal-isotropic extension. This order avoids using the desired extension to establish its own integral grading.

## Actual omitted-pair trace

The independent [physical proof](fusion-quaternion-action-and-zero-trace-2026-10-06.md) establishes an actual centralizer intertwiner by twisted-module uniqueness and Heisenberg covariance. In the assembly's minus-Li chart it sends

\[
p=x-v\longmapsto\sigma p,
\qquad x\longmapsto\sigma x+2v.
\]

The translation belongs to the full $D_{24n}^+$ lattice and exchanges its integral and spinor old-label cosets. A fixed momentum would require a coordinate difference $1/2$ in either coset, which is impossible. Each conformal-weight space is finite-dimensional and decomposes into momentum blocks, so its entire matrix trace is zero. Oscillator actions and lattice phases do not change that block argument.

The [explicit cocycle construction](fusion-review-quaternion-centralizer-trace-2026-10-06.md) strengthens the same check: in its equivalent plus-Li chart the actual operator contains the coefficient $\eta_J(\lambda)\epsilon(\sigma\lambda,-2v)$ and translation $-2v$, with scalar square $\eta_J(-2v)\epsilon(2v,-2v)$. None of those coefficients is assumed to equal one. Every scalar normalization has zero trace. Thus the globally coherent centralizer action obtained from the extension source gate has the required zero automatically.

Conjugation of quaternion axes gives all six independent ordered quotient pairs. A nontrivial discrete-torsion class of $C_2^2$ changes only their signs, so the two coherent choices have identical orbifold characters. No isomorphism between their extension algebras is inferred.

## Trace normalization

In the physical quotient, the union of the three cyclic squares has ten pairs: each square has four, and their common intersection is the identity pair. The six complementary pairs vanish. Since a cyclic quotient character has normalization $1/2$, the full quotient average is exactly

\[
Z_{\mathcal W}
=\frac14\left(2\sum_{i=1}^3 Z_4-2Z_0\right)
=\frac{3Z_4-Z_0}{2}.
\]

The restriction of the one coherent quotient trivialization gives the standard type-zero cyclic traces: $H^2(C_2;\mathbb C^\times)=0$, so no cyclic discrete-torsion modification remains. This uses the actual supplied coherent system, not three independently adjusted physical traces.

On the spectral side, there are $40$ commuting pairs in $Q_8$. They form the union of three order-four subgroup squares, whose common intersection is the four central-parity pairs. The displayed normalizations therefore give

\[
\frac18\sum_{\mathcal C(Q_8)}E
=\frac12\left(\sum_i\frac14\sum_{(C_4^{(i)})^2}E
-\frac12\sum_{C_2^2}E\right).
\]

This is exactly the assembly's spectral inclusion-exclusion formula. The one global Spin/String class restricts naturally to the three cyclic classes; all pairs are visible at height two because the group is a two-group. Applying the frozen quartic and parity comparisons yields the same physical average with factor $\eta^{-2N}=\Delta^{-2n}$. The nontrivial Spin alternatives give $(Z_0-Z_4)/2$ by the same arithmetic, as stated, and have no anomaly-free quotient construction asserted.

## Weight-one algebra and level

For positive even $n$, every nontrivial twisted module has lowest conformal weight at least $3n/4\ge3/2$, while the untwisted spinor summand starts at $3n$. Consequently the new holomorphic extension has exactly the fixed current algebra.

As a complex orthogonal representation, the real quaternionic vector space complexifies to $\mathbb C^2\otimes\mathbb C^{2d}$ with $d=12n$, and the symmetric form is the tensor product of alternating forms. The defining $Q_8$ module $\mathbb C^2$ is irreducible, so its commuting algebra acts on the multiplicity space. Preservation of the alternating multiplicity form gives precisely $\mathfrak{sp}(d)$, with no additional central torus.

The level calculation is exact. The basic form on $\mathfrak{so}(4d)$ is $\frac12\operatorname{Tr}_{\mathrm{vector}}$. Its vector representation restricts to two copies of the defining $2d$-dimensional symplectic module, so the restricted form is $\operatorname{Tr}_{\mathbb C^{2d}}$. This is the basic form of $\mathfrak{sp}(d)$: on its diagonal Cartan it is $2\sum t_it_i'$, giving long roots squared length two. The embedding index is therefore one, and the inherited current level is one.

At $n=2$, the result is $C_{24,1}$ with dimension $1176$. The separate character count agrees: $(3\cdot2304-4560)/2=1176$. This is a consistency check of the actual algebra computation, not its substitute. The assembly correctly makes no framing claim.

## Divisibility consequence

The added deduction uses the established coefficient-image theorem exactly in its stated degree: the now-identified class has edge $\Delta^{-2n}Z_{\mathcal W}$, so it gives

\[
2^{\max(0,2-v_2(n))}\mid\dim\mathcal W_n.
\]

All hypotheses of the finite-group elliptic congruence are supplied: the acting bosonic group is $A$ of order four, its full anomaly is trivialized, its fixed algebra is strongly rational, and an actual holomorphic magnetic extension has been constructed. Therefore $4\dim\mathcal W_n\equiv\dim V_n\pmod3$. The established lattice divisor $24$ implies $3\mid\dim V_n$, and hence $3\mid\dim\mathcal W_n$.

Combining the coprime factors gives the displayed divisor $3\cdot2^{\max(0,2-v_2(n))}$, which implies $12\mid n\dim\mathcal W_n$. This application does not assume that the output is framed. The frozen coefficient-image and congruence arguments were used as completed inputs; they were not reopened.

The two assigned physical reviewers also passed the complete saved physical proof and independently confirmed the current algebra and level. Its only TeX delimiter correction has been applied. This completes the physical review of the present assembly; a later canonical saved file still requires its assembly-preservation check.

## Canonical saved-file verdict

**PASS; no correction required.** The entire saved [quaternion fermion sigma comparison](../work/quaternion-fermion-sigma-comparison.md) was subsequently read, including its explicit parity normalization, Li convention, actual intertwiner existence, old-label translation, extension construction, both discrete-torsion choices, alternate Spin lifts, and final arithmetic statement. It preserves the hypotheses and exact phases verified above.

The final version correctly states the inclusion-exclusion equation at the level of normalized spectral character sums. Thus its factor $1/2$ is not being asserted as an unqualified division operation in integral height-two homotopy. Applying the character comparison to the actual globally constructed class gives the displayed edge identity.

The strengthened uniform divisor also passes. Both lattice inputs have the same central charge $24n$, so their coefficients of $q^0$ are precisely their dimensions in weight $n$. Writing these as $d_0=24a$ and $d_4=24b$, the exact character relation gives

\[
\dim\mathcal W_n=\frac{3d_4-d_0}{2}=12(3b-a).
\]

This proves $12\mid\dim\mathcal W_n$ for every positive even $n$ in the family, independently of a framing assertion. It is stronger than the earlier two-primary-plus-three consequence and follows from the same already verified actual character identity. The final theorem keeps the framing question and isomorphism of the two discrete-torsion extensions open.

The physical canonical-file gate is complete. The quaternion lane and its descendants are frozen pending a new assignment; no next group or framing investigation was started.
