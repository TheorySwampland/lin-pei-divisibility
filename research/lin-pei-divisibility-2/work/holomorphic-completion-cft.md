# CFT type of the holomorphic completion

Research date: 2026-10-24. This note combines the actual current constructed in [socle bosonization](socle-bosonization.md) with the previously established [holomorphic spectral-flow obstruction](background-current-spectral-flow.md). It closes the weight-zero gap in the [completion theorem](adjoint-core-sewing.md). The argument is an author result, with its complete new field calculation in the first linked note; it has not received an independent proof review. The universal Lin–Pei proposition remains unresolved.

## The completion theorem

Let \(U\subset V\) be a strongly rational CFT-type conformal subalgebra of a strongly rational holomorphic complex VOA. Let \(A\) be a connected étale algebra in \(\operatorname{Rep}(U)\). Use the native ribbon structure and the actual conformal extension reconstructed from \(A\).

**Theorem.** The extension \(A\) is of CFT type. It embeds in a strongly rational holomorphic CFT-type extension \(H\) over the same base:

\[
U\subset A\subset H,\qquad A_0=H_0=\mathbb C1.
\tag{1}
\]

No unitary structure, low-weight generation hypothesis, condition on the shape of the ground algebra, or group-theoretic restriction on the fusion support is assumed.

The existing conformal-base theorem gives nonnegative lowest weights and pseudounitarity of the native category. The existing target supplies its Lagrangian algebra. The completion construction enlarges \(A\) to a Lagrangian algebra and reconstructs a simple, rational, self-contragredient, \(C_2\)-cofinite, nonnegatively integrally graded VOA \(H\) with one irreducible ordinary module. Those are precisely the properties proved before the weight-zero gap. The invariant form makes \(B=H_0\) Frobenius, and simplicity makes this finite commutative algebra local, as recorded in [the ground-space comparison](top-weight-zero-comparison.md).

Suppose \(B\ne\mathbb C\). Normalize its socle generator \(b\) by

\[
\lambda(b)=1,\qquad bx=\varepsilon(x)b,\qquad b^2=0.
\tag{2}
\]

Simplicity implies that \(Y(b,z)b\) is nonzero. Its first nonzero coefficient has order \(N>0\), necessarily even. The complete null-product calculation in [socle bosonization](socle-bosonization.md#the-first-socle-self-product) constructs an actual \(h\in H_1\) with

\[
h_{-1}b=Tb,\qquad h_0b=Nb.
\tag{3}
\]

This uses the full first self-product, rather than its projection to a base vacuum channel. It imposes no bound on \(N\).

The jet recurrence from (3) proves that \(D=h_0\) is semisimple with positive integral spectrum on \(\operatorname{rad}B\). A correction \(J=h+Tf\), with \(f\in\operatorname{rad}B\), then gives

\[
J_0=D,\qquad J_1J=N1,\qquad J_{-1}b=Tb.
\tag{4}
\]

The dressed field of \(b\) obeys \(z\partial_z\mathcal A(z)=\mathcal A(z)D\) and is injective on fixed input states. Comparing its Laurent coefficients proves semisimplicity and integral spectrum of \(D\) on **every** conformal grade. This is the new step that closes the previous higher-detector and current-lifting gap. It uses finite positive-mode words on each input, not a formal injectivity assertion for arbitrary variable-dependent inputs.

Finally the finite conformal correction

\[
\widetilde\omega=\omega+T^2c,\qquad c\in\operatorname{rad}B,
\tag{5}
\]

preserves \(T,L_0\), central charge, regularity and holomorphicity and gives

\[
\widetilde L_1J=-N1.
\tag{6}
\]

The [conformal-deformation formula](holomorphic-vacuum-regularity.md#a-genuine-conformal-deformation) also retains self-contragredience: the ground Frobenius functional is multiplied by the unit \(e^{-2c}\). The deformation need not preserve the original embedded base \(U\). This is harmless because the contradiction below uses only the deformed completion, whose grading is unchanged.

## The holomorphic contradiction

The nonprimary Li pseudoautomorphism for the scalar-level current \(J\) gives, for rational \(t\), a twisted module with

\[
L_0^{(t)}=L_0+tD+\frac N2(t^2-t)\,\operatorname{id}.
\tag{7}
\]

The automorphism \(\exp(-2\pi itD)\) has finite order because \(D\) has integral semisimple spectrum. The difference-one \(C_2\)-spanning bound proves that its charges grow at most as a constant times the square root of the old grade. Thus (7) is an ordinary irreducible twisted module, with finite-dimensional eigenspaces and weights bounded below; this passage from a weak to an ordinary module is part of the [spectral-flow proof](background-current-spectral-flow.md#charge-bound-and-ordinary-grading).

Choose \(0<t<1\) rational. The original vacuum is a nonzero vector in this module of weight

\[
\frac N2(t^2-t)<0.
\tag{8}
\]

Möller's twisted-weight bound, in its explicitly non-CFT scope, says that every finite-order twisted module of this holomorphic \(C_2\)-cofinite VOA has lowest weight at least its untwisted lowest weight, here zero. The exact statement and Li hypotheses are recorded in [the modular contradiction](background-current-spectral-flow.md#modular-contradiction). Equation (8) contradicts that bound. Consequently \(B=\mathbb C1\), and \(A_0\subset H_0\) proves (1).

The subsequent [ordinary-module translation](socle-charge-translation.md) makes this final step more explicit. The dressed field is an isomorphism \(M_{E,\lambda}\cong M_{E+\lambda,\lambda+N}\) on every irreducible ordinary module, and gives \(|\lambda-N/2|^2\le2N(E-h)+N^2/4\). Thus it supplies the charge-growth estimate directly. Choosing \(t=1/2\) already gives an automorphism of order at most two and vacuum weight \(-N/8\); the general spanning-set bound and arbitrarily small parameters are unnecessary for this particular current.


Equivalently, the argument proves CFT type for any simple self-contragredient nonnegative holomorphic \(C_2\)-cofinite rational VOA with finite-dimensional grades and local Frobenius ground algebra. The completion above is the application needed here; no unitary reconstruction theorem enters this last step. A separate [positive modular-row theorem](positive-vacuum-row-obstruction.md) proves an untwisted negative ordinary weight in the nonholomorphic setting under its stated sign premise. Positivity of the actual ordinary-trace row is required there and is not replaced by abstract categorical positivity.


## What the result changes

Every nonvacuum simple \(U\)-module that occurs in one of these actual connected étale extensions has strictly positive lowest weight. Indeed, nonnegative weights were already known, and a zero-weight constituent would enlarge \(A_0\). In particular all canonical Lagrangian pairing endpoints over an already supplied eligible base have CFT type, including nonpointed and arbitrary adjoint-core support. Their construction no longer requires a separate zero-weight-support condition.

The theorem does not show that every nonvacuum simple \(U\)-module has positive weight. Its proof starts from an algebra \(A\); it does not embed an arbitrary simple object into such an algebra. Universal vanishing of the ground-state defects \(D_X\) and \(K_{X,Y}\), or general strict positivity of all base modules, is therefore not an automatic corollary. The earlier monodromy hypotheses giving those stronger conclusions retain their separate scope.

The [ground-channel constraints](extension-ground-obstruction.md), [separable-base obstructions](separable-base-descent.md), and [finite density estimates](physical-density-weight.md) remain valid results in their stated settings. Their hypothetical non-CFT holomorphic completion is now excluded by the present argument, so solving their alternative lifting problems is no longer needed to prove (1). The [moment-filtration construction](current-moment-filtration.md) gives a second route to the state equation (3), feeding the same global bosonization argument.

## The remaining arithmetic problem

The CFT-type conclusion establishes eligibility of endpoints over a given actual base. It supplies neither a useful common base for an arbitrary target nor controlled values for other endpoints. It also leaves intact the relevant-prime limitation of the existing transfer:

* At two, an odd index transfers the modulo-four component. This prime matters when \(v_2(n)<2\).
* At three, an index prime to three transfers the modulo-three component. This prime matters when \(3\nmid n\).

Inside one pointed base, the exact minimum \(p\)-cost remains \(v_p([I:I\cap J])\). A prime-to-\(p\) path exists exactly when \(I_p=J_p\); common tensor stabilization does not change that obstruction. The resulting [nonunitary rectangular relation](nonunitary-rectangular-transfer.md) still needs its actual paired base, integral modular lattice, and sufficient control of the other endpoint values. See [the structural route](holomorphic-structural-route.md).

Thus the new theorem closes the general completion-vacuum gap. It does not prove \(12\mid n\dim V_n\), and no counterexample satisfying the full problem has been obtained.
