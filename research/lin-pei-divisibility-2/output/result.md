# Lin–Pei divisibility: research result

Checkpoint: 2026-10-22, after the eighth research batch. **The specified universal proposition remains unresolved.** An explicit integral OPE state now realizes every pairing rank-one operator in the critical state-zero-mode kernel, at both relevant primes. Its pairing suborder has a completely calculated augmentation resolution and cocenter. Actual genus-zero Ward reduction preserves the single critical trace, but the critical energy operator does not descend to the vacuum line. The global genus-one frame correction is now fixed, and recent derived nodal sewing supplies a specific higher algebra on which to seek the missing arithmetic relation. Quadratic OPE comparisons are also constructed, with their exact descent defects. None yet supplies the required cancellation, and no counterexample satisfying the complete VOA hypotheses has been constructed. The new derivations have not received an independent proof review.

## Exact target

For every strongly rational holomorphic complex VOA \(V\) of central charge \(24n\), \(n\geq1\), the [problem](../input/01-lin-pei-divisibility.md) asks for

\[
\boxed{12\mid n\dim V_n.}
\]

The class includes VOAs for which no unitary structure is supplied. The September 25, 2026 [unitary VOA–net paper](../input/openai/unitary-voa-conformal-nets/main.tex), pinned at commit `1581d4c`, is used directly under its stated hypotheses. It does not remove that distinction.

The [previous unit](../../lin-pei-divisibility/output/result.md) already records the full central-charge-24 case, substantial proper subclasses, and the exact character reduction

\[
Z_V=P_V(j),\qquad P_V\in\mathbb Z[j],\qquad
\dim V_n\equiv P_V(0)\pmod{24}.
\]

The present batch uses those results and concentrates on general mechanisms.

## Net transfer

The [net-gauging theorem](../work/net-gauging-transfer.md) starts with a unitary target \(V\), a finite group \(G\) preserving its unitary structure, and a coherent trivialization of its full net orbifold anomaly. Let \(\mathcal B\) be the resulting magnetic holomorphic net extension of \(A_V^G\). Its vacuum energy spaces are finite-dimensional; put

\[
d_V=\dim V_n,\qquad d_{\mathcal B}=\dim\mathcal H_{\mathcal B}[n].
\]

The transfer is

\[
\begin{aligned}
|G|\text{ odd}&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod4,\\
3\nmid|G|&\quad\Longrightarrow\quad |G|d_{\mathcal B}\equiv d_V\pmod3.
\end{aligned}
\]

Thus Lin–Pei transfers in both directions when \(\gcd(|G|,6)=1\); each prime component transfers under its respective condition. If the endpoint is itself the associated net of a unitary target VOA, this is a transfer between the actual VOA coefficients.

The advance is that **strong rationality of the full fixed-point VOA \(V^G\) is unnecessary for this trace theorem**. Every commuting pair generates a finite abelian subgroup \(H\), for which \(V^H\) is strongly rational. The supplied correspondence compares the actual magnetic extension over that base. Restricting the same global solitons and their product intertwiners gives compatible trace normalization for all these subgroups. The old elliptic-point argument then applies to the resulting full commuting-pair sum.

This does not prove strong rationality of \(V^G\), construct a TMF class, or connect every target to an already divisible seed. It also retains the unitary hypothesis and the stated anomaly datum. These are material limits on its use for the universal problem. The [bridge analysis](../work/net-bridge.md) separates these limits from what the supplied theorem actually establishes.

There is also a version for an arbitrary irreducible finite-index holomorphic local extension of \(A_V^G\). Its Q-system determines a subgroup \(K\leq G\) on which the anomaly is trivial, and the extension factors through the corresponding magnetic \(K\)-gauging. The congruences then use \(|K|\). In particular, \(\gcd(|G|,6)=1\) ensures full transfer for every such extension, even when the full \(G\)-anomaly is nonzero.

## Transfer among several extensions

The [structural transfer theorem](../work/structural-transfer.md) supplies a different mechanism, including cases where a scalar comparison of two endpoints is impossible. Suppose an actual unitary strongly rational base \(U\), of central charge \(24n\), has specified category

\[
\operatorname{Rep}(U)\simeq\mathcal C^{\boxtimes m}\boxtimes(\mathcal C^{\mathrm{rev}})^{\boxtimes m}.
\]

The supplied extension correspondence constructs every holomorphic permutation-pairing extension \(V_\pi\), \(\pi\in S_m\). Assume the character representation is integral at a specified prime above three, in the compatible paired lattice. Write its single-factor order-three elliptic operator as

\[
H=J_1^a\oplus J_2^b\oplus J_3^c
\]

over the residue field. For \(d=(a+1)(b+1)\) and \(m\geq d\), the raw Young symmetrizer of the \((a+1)\)-by-\((b+1)\) rectangle gives integer coefficients \(c_\pi\in\{0,1,-1\}\), with \(c_{\mathrm{id}}=1\), such that

\[
\boxed{\sum_{\pi\in S_d}c_\pi\dim(V_\pi)_n\equiv0\pmod3.}
\]

The proof sends a super vector space of dimension \(a|b\) into the stable representation category of \(C_3\). The rectangular operator vanishes there; a norm calculation turns this into an elliptic character relation. A certificate at one prime above three suffices for the resulting rational-integer congruence, including ramified primes.

This constructs all the endpoints over an existing base. It does not construct that base for an arbitrary target or control the other endpoint values. The same note proves that, when the elliptic representation has at least two nonprojective blocks, tensoring a two-endpoint scalar certificate with a cancellable auxiliary factor cannot repair it. The new relation uses several endpoints instead of relying on that failed scalar comparison.

The [construction analysis](../work/common-base-construction.md) resolves two universal candidates for finding the base. Every conformal subalgebra and finite extension retaining a full holomorphic tensor factor keeps that factor in all endpoints. The canonical diagonal fields generate exactly the swap fixed-point VOA, while the canonical Longo–Rehren and multi-interval inclusions of a holomorphic net have index one. A universal common Virasoro subnet does exist, but its inclusions have infinite, non-discrete index. These constructions do not provide the required finite base or controlled endpoint values.

## Constraint on a conformal base

There is also a result covering the full nonunitary scope. If \(A\hookrightarrow V\) is a strongly rational conformal subalgebra of a strongly rational holomorphic VOA, then

\[
\min_i h_i(A)=0,\qquad S_{i0}>0\quad\text{for every irreducible }A\text{-module}.
\]

Thus its canonical categorical dimensions are positive Frobenius–Perron dimensions. The [proof](../work/nonunitary-extension.md) combines the rank-one extension modular invariant with the unique positive minimal column of the modular matrix; it allows a degenerate lowest conformal weight and does not assume unitarity.

Consequently, a full rational tensor base cannot contain a factor with a negative-weight irreducible module or a nonpseudounitary category. Abstract mirror categories and their canonical Lagrangian algebra do not supply an eligible holomorphic CFT-type extension in that situation. This constrains a general counterexample strategy, but does not promote categorical positivity to a positive Hermitian structure on the VOA. Nonvacuum modules of weight zero outside the extension are not excluded.

## Universal obstruction

The following results sharpen the search for a general proof.

* **Permutation data are insufficient even after resolution.** The formal violating characters \(j^n+1\) support positive integral characters for every centralizer sector, the untwisted quantum-double modular data and quantum dimensions, and every subgroup/discrete-torsion permutation sum, including finite towers. These data do not include actual vertex products. The [proof](../work/universal-orbifold.md) therefore obstructs arguments using only those data; it is not a VOA counterexample.
* **Automatic supersymmetrization fails in two general constructions.** The swap fermionic neighbour of \(V\otimes V\) has no odd weight-\(3/2\) state for \(n\geq2\), and its Ramond supertrace has a pole. More generally, a compatible supercurrent in a standard tensor product \(V\otimes B\) with nonnegative-energy \(B\) would require \(\omega_V\) to belong to the vertex subalgebra generated by \(V_1\). See the [swap argument](../work/universal-orbifold.md#universal-swap-fermionization) and [tensor argument](../work/net-bridge.md#supersymmetry-boundary). Neither obstructs Lin–Pei's trivial right-moving supersymmetry.
* **Virasoro positivity does not close the unitary gap.** Every target already has a positive Hermitian form for its Virasoro action, but compatibility of its conjugation with all vertex products is unproved. Every target has infinite length over its Virasoro subalgebra, so that subalgebra cannot serve as the finite unitary rational base required by the extension theorem. Scalar conjugation preserves the character, and allowed conformal-vector changes preserve VOA isomorphism. The [unitarity analysis](../work/unitarity-reduction.md) also shows that canonical conjugate doubling has an indefinite pairing.

The second batch adds a restriction on the actual common state-to-mode map. Let \(\mathcal Z(V)\) be the algebra of finite noncommutative polynomials in ordinary zero modes. Then

\[
\mathcal Z(V)\cap\operatorname{FinRank}(V)=0,
\qquad L(-1)L(1)\notin\mathcal Z(V).
\]

The [intrinsic proof](../work/intrinsic-ope.md) constructs a polynomial translation representation and identifies the vacuum character in its specialization at formal energy zero. It also gives an explicit integral, locally finite completion that does produce every grade projector. Its critical trace is the constant \(\dim V_n\), already modular for any value of that integer. The missing step is compatibility with a local insertion or sewing operation; operator integrality and scalar modularity alone do not force the divisor.

The subsequent [finite-trace theorem](../work/finite-trace-support.md) closes a stronger possibility: if a finite zero-mode polynomial has zero trace on every sufficiently high grade, then its trace is zero on every grade. Thus finite trace cancellation cannot replace the critical projector. The proof also gives a character \(\beta\) of the actual zero-mode algebra with \(\beta(L_0)=n\), determined by bracket-vacuum projection. It corrects omitted integration constants in the cited recursion's coefficient homogeneity formula. Finite projector approximations all have weight-zero trace component \(Z_V\), although their limit has constant trace \(\dim V_n\); this explicitly locates a discontinuity in passing to the completion.

The [arithmetic calculation](../work/zero-mode-arithmetic.md) now identifies a canonical element of that actual algebra:

\[
K=5\bigl(o(L_{-2}^2\mathbf1)-L_0(L_0+2)\bigr)
=10\sum_{m\ge1}L_{-m}L_m,
\qquad \beta(K)=-\frac n{12}.
\]

Its matrices preserve a Virasoro integral lattice on every grade, and \(\operatorname{Tr}_{V_s}K\in20\mathbb Z\). Nevertheless,

\[
\beta(\mathbb Z[K])=\mathbb Z[1/\delta_n],
\qquad \delta_n=12/\gcd(12,n).
\]

Thus no nonzero finite multiple of \(\beta\) is integral on the whole operator ring when \(\delta_n>1\). The same operator proves that \(\beta\) never factors through any finite higher Zhu algebra: its value on \(K\) is negative, while \(K\) is nonnegative on every physical grade under the already available Virasoro Hermitian form. The critical central fiber has independent physical and bracket-vacuum cyclic traces.

There is a selected first-moment formulation. For the standard cylinder KdV charge \(I_3\),

\[
5I_3|_{V_n}=K|_{V_n}+\frac n{12}I,
\qquad
\operatorname{Tr}_{V_n}(5I_3)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\]

This trace integrality is equivalent to the target. At the relevant primes the operator itself cannot preserve any full integral lattice, even when its trace is integral. A proof must therefore establish this particular trace or relative pairing; requiring an integral operator or an integral character on all moments is demonstrably too strong.

## Selected OPE primitive

The [circle transgression](../work/selected-kdv-cycle.md) now uses products outside the vacuum Virasoro subalgebra. Holomorphy gives a finite field-level relation

\[
\omega=\sum_i\lambda_i a_i\circ b_i
\]

in the ordinary Zhu presentation. If \(A_s=a_{h-1-s}\) raises energy by \(s\), and similarly for \(B_s\), the exact operator identity is

\[
o(a\circ b)=\sum_{s\ge1}s(A_sB_{-s}-B_sA_{-s}).
\]

On \(V_n\) only \(1\le s\le n\) contribute. Expanding the inputs into descendants of quasiprimary states converts the trace to

\[
n\dim V_n=\sum_{i,s}\lambda_i Q_i(s)
\operatorname{Tr}_{V_n}(U_{i,s}V_{i,-s}),
\]

where the explicit integer polynomial \(Q_i\) has a factor \(2s^2\) for equal weight parity and \(2s\) for opposite parity. In an existing mode-closed DVR model, the mixed traces are integral. Thus the finitely many conditions \(\lambda_iQ_i(s)/12\in R\) give a sufficient certificate at that prime, permitting fractional primitive coefficients.

The [secondary-trace calculation](../work/zhu-secondary-trace.md) proves that this coefficientwise certificate cannot cover the full target class. The same coefficients would force \(12\mid m\dim V_m\) for every \(m\le n-2\). In particular it would require \(6\mid\dim V_2\) when \(n\ge4\), contradicted by the inherited actual target with \(n=2^{10414}\) and \(\dim V_2=1\). That target itself satisfies Lin–Pei. The exact OPE formulas survive; a universal argument must use the selected grade's mixed-trace cancellation or another refinement.

This is an actual OPE primitive, but not automatically a physical cyclic boundary. Universally,

\[
\operatorname{Tr}_{V_2}o((L_{-1}\omega)\circ\omega)
=4\dim V_1+4c\ne0.
\]

Consequently ordinary Zhu boundaries cannot simply be discarded when taking traces on higher physical grades.

This also obstructs the naive secondary trace of a torsion Zhu relation. If \(dc=Dv\) and \(t_m(v)=\operatorname{Tr}_{V_m}o(v)\), changing the lift to \(c+Db\) changes \(t_m(v)/12\) by \(t_m(db)/12\). With boundary trace ideal \(J_m=t_m(dC_1)\), the canonical ambiguity quotient is exactly \(R/(12R+J_m)\). Accepted target examples make \(J_m=R\) at each relevant prime, destroying its entire component. A correction cochain is required. For current-free targets, the same note also fixes a conformal projection of every Zhu primitive to \(1/(12n)\); clearing a torsion presentation does not remove this normalization.

The [selected Ward construction](../work/selected-trace-correction.md) now supplies an explicit integral elliptic deformation \(d_q\) of that circle map. Its kernel is

\[
\mathcal P(x,q)=\frac{x}{(x-1)^2}
+\sum_{s\ge1}\frac{s q^s}{1-q^s}(x^s+x^{-s}),
\]

and every coefficient is a finite sum of actual singular OPE products. The graded trace annihilates \(d_q\). At a selected grade, its correction is exactly \(W_m=-t_m d\), so adding \(W_m(c)/(12D)\) cancels the lift variation but also cancels the entire original value. Every linear correction preserving lift independence has the form \(W_m/12+f\), with \(f\) integral; the remaining task is to supply such an additional cochain with the required cycle periods and critical value.

The same note explains why finite compression and a local heat equation do not automatically supply it. The finite compression cocycle is already an integral cyclic coboundary. The cokernel of \(D_q-n\) retains off-critical pieces \(R/(m-n)\), of unbounded prime-power exponent in the full series. The local theta kernels also forget a scalar unit whose selected normalized heat defect can change by \(n/12\). Global modular and divisor normalization can fix a theta potential; this local ambiguity is not asserted to survive those conditions. Identifying the resulting normalization with an actual VOA determinant remains additional work.

The [higher Ward continuation](../work/higher-ward-descent.md) identifies the actual global frame using Carpi–Codogni's holomorphic covacua theorem, which does not assume unitarity. To separate character conventions, write \(\mathcal Z(q)=\operatorname{Tr}_Vq^{L_0}\), \(\chi=q^{-n}\mathcal Z\), and \(P=\prod_{m\ge1}(1-q^m)\). The vacuum section is

\[
F_V=P^{24n}\mathcal Z=\Delta^n\chi,
\qquad
\frac1{12}D_q\log P^{24n}
=-2n\sum_{m\ge1}\sigma_1(m)q^m\in\mathbb Z[[q]].
\]

Thus the universal unit is a twelfth power and its normalized logarithmic contribution is integral. The cusp monomial \(q^n\) still contributes \(n/12\). The covariant derivative satisfies \(P^{-24n}(D_q-nE_2)F_V=q^nD_q\chi\); its critical coefficient vanishes because the connection term removes the very contribution under study. The theorem is complex analytic and supplies no integral sewing comparison. The conformal-block functional is horizontal, while the actual vacuum insertion is additional data; replacing \(F_V\) by \(F_V+a\Delta^n\) preserves the line and all lower coefficients but changes the critical coefficient by \(a\). This is a perturbation of sections, not a VOA construction.

## Secondary obstruction

The [secondary-index calculation](../work/secondary-net-index.md) defines an algebraic class

\[
s(V)=\left[-\frac{\Delta^{-2n}Z_V}{12}\right]
\in\frac{\mathbb C((q))}{\mathrm{MF}^{!}_{2-24n}+2\mathbb Z((q))}
\]

and computes it completely:

\[
\operatorname{ord}s(V)=\frac{24}{\gcd(24,\dim V_n)},
\qquad
2n\,s(V)=0\ \Longleftrightarrow\ 12\mid n\dim V_n.
\]

This algebraic statement needs no unitarity. The proposed interpretation through three right-moving free fermions identifies a specific secondary-genus target, but constructing its field-theoretic realization for every net and proving the required \(2n\)-annihilation remain additional tasks. The known multiplier-24 nullhomotopy supplies only the tautological range. Projecting ordinary net evaluation diagrams onto \(V_n\) is not a valid sector-intertwiner operation. A direct multiplicative character assignment on invertible net Morita classes is also [excluded](../work/morita-character-boundary.md): such an assignment would make all these characters units, whereas an actual lattice character has a zero at a smooth elliptic point.

## Geometric relative test

The [relative-index image theorem](../work/relative-index-class.md) now constructs, for every \(n\geq1\), an actual class

\[
y_n\in\pi_{48n-20}(M\mathrm{Spin}/M\mathrm{String})
\]

with relative Witten genus

\[
\operatorname{Wit}_{\mathrm{rel}}(y_n)
=\frac n6E_2\Delta^{2n-1}+F_n+2H_n,
\quad F_n\in\mathrm{MF}^{!}_{24n-10,\mathbb Q},
\quad H_n\in\mathbb Z((q)).
\]

The image in the quotient by these two ambiguities is exactly cyclic of order \(24/\gcd(24,2n)\). The proof combines the periodic TMF cusp-cofiber duality with a spin-null string lift obtained from the string-orientation source spectrum and the spin-bordism splitting. A triangular constant-term pairing handles the full infinite-rank modular-form lattice. The [Toda construction](../work/relative-toda-generator.md) additionally gives literal representatives modulo modular forms alone in the first two degrees; those examples are not the basis of the all-degree proof.

For the character of an arbitrary target, the numerical expression obeys

\[
\frac12[q^0]\left(
\Delta\,\Delta^{-2n}Z_V\,
\operatorname{Wit}_{\mathrm{rel}}(y_n)\right)
\equiv\frac{n\dim V_n}{12}\pmod{\mathbb Z}.
\]

The geometric test is therefore available in every degree. The following finite analytic realization sharpens the remaining requirement.

## Finite boundary phase

The [finite eta construction](../work/net-relative-pairing.md) needs only an ordinary Dirac operator with a finite virtual real twist. Put \(d=48n-20\), \(B_V=\Delta^{1-2n}Z_V\), and write \(\Theta(T;q)=\sum_{r\ge0}\Theta_r(T)q^r\) for the symmetric-power Witten twist of the reduced real tangent bundle. Define

\[
E_V(T)=\sum_{r=0}^{3n-1}[q^{-r}]B_V\,\Theta_r(T).
\]

This is a finite bundle expression determined by the dimensions through grade \(3n-1\); it does not require a real form of \(V\). The half-index density factors as

\[
\frac12\bigl[\widehat A(T)\operatorname{ch}(E_V(T)_{\mathbb C})\bigr]_d
=\lambda(T)Q_V(T),\qquad \lambda=p_1/2.
\]

The factorization follows from the zero constant term of weight-two modular forms. For a geometric string refinement with \(dH=\lambda\), the reduced eta invariant therefore defines the flat bordism character

\[
\chi_V(M)=\frac12\xi(D_{M,E_V})-\int_M H\wedge Q_V
\pmod{\mathbb Z},
\qquad
\chi_V:\Omega^{\mathrm{String}}_{48n-21}\longrightarrow\mathbb R/\mathbb Z.
\]

The real twist and \(d\equiv4\pmod8\) make the complex APS index even, justifying the half-index normalization. Cylinder comparison proves independence of the differential choices refining a fixed topological string structure. On the boundary \(b_n=\partial y_n\),

\[
\boxed{\chi_V(b_n)=\frac{n\dim V_n}{12}
=\operatorname{Tr}_{V_n}(5I_3)\pmod{\mathbb Z}.}
\]

The last equality is a numerical comparison with the actual operator above; it is not an assertion that this operator is an integral index. On the subgroup of spin-nullbordant string classes, \(\chi_V\) has exact order

\[
\frac{\delta_n}{\gcd(\delta_n,\dim V_n)}.
\]

Thus the analytic phase exists and the remaining sufficient statement is its triviality on \(b_n\). Ordinary APS integrality retains this boundary correction and does not prove its cancellation.

The same note gives a stronger limitation on an annulus-only argument. For every \(n\), the violating function \(j^n+1\) is realized by a unitary positive-energy Virasoro representation with finite energy spaces, a unique invariant vacuum vector, trace-class round annuli, and a holomorphic bounded representation of the full centrally extended annulus semigroup. Every integral highest-weight summand is realized inside a lattice VOA, so their sum is an actual locally normal representation of \(\mathrm{Vir}_{24n}\). Its phase is \(n/12\), nonzero whenever \(\delta_n>1\).

This representation supplies no state-field multiplication creating its extra primaries from the vacuum, and is not a holomorphic VOA or a vacuum net extension. It shows that the missing cancellation must use additional local fields and their sewing, beyond the Virasoro representation, gravitational cocycle and annulus operations.

## OPE bundle and Pfaffian transport

The [next construction](../work/ope-boundary-trivialization.md) realizes the phase as an unsquared Pfaffian holonomy. String surgery and the twisted-double construction replace \(b_n\), in its exact integral string-bordism class, by a mapping torus of a closed, seven-connected, string-nullbordant fiber \(F^{48n-22}\). The corrected inverse Pfaffian line over the parameter circle has

\[
\operatorname{hol}(\gamma_n)
=\exp\left(2\pi i\frac{n\dim V_n}{12}\right).
\]

The real index parity of the fiber is zero because its twist extends over a filling. Thus neither a square nor a base-spin sign loses the two-primary information. The real Dai–Freed construction supplies a canonical nonzero filling state, parallel on families where that filling extends. The remaining condition is compatibility of this state with the closing monodromy. A nonzero section of the underlying topological line is insufficient; the corrected flat connection must be preserved.

There is also an actual fiberwise OPE realization. For \(N=3n-1\), the vertex-superalgebra bundle

\[
\underline V\otimes\mathcal H(TF_{\mathbb C})
\otimes\mathrm{SF}(1)
\]

has central charge \(24N\), and its critical weight \(N\) even-minus-odd bundle is \(E_V(TF)_{\mathbb C}\). Here \(\mathcal H\) is the Heisenberg bundle and \(\mathrm{SF}(1)\) has two odd weight-one symplectic fermions. This is a fiberwise bundle with the actual multiplication of \(V\), not a sheaf of chiral differential operators on the base. No real form compatible with all those products is assumed.

The first universal mixed candidate, \(\mathsf Q=o(:\!\psi T_V\!:)\), fails nilpotence. For every \(n\ge2\), no odd auxiliary correction of conformal weight three repairs it even on the critical bundle. The proof isolates a nonzero component proportional to \(L_{-N}\mathbf1\) in \(\mathsf Q^2\).

The [BRST and BV continuation](../work/pfaffian-ope-descent.md) now constructs a different nilpotent differential. A constant background-charge hyperbolic plane and ordinary ghosts give a finite global BRST complex with shifted Euler super-bundle \(E_V(TF)_{\mathbb C}\). Its parallel quartet contraction identifies its cohomology with the original critical bundle. A real Virasoro form suffices for its unsquared Pfaffian comparison, without assuming a real form of the full OPE. Thus this resolution preserves the full phase rather than cancelling it; its dependence on \(V\) is still through the stress tensor. The original critical super-space has strictly positive Euler rank, excluding an acyclic differential on that unchanged finite space.

Finite BV contraction independently gives determinant-line cohomology. Gaussian spectral-band elimination constructs the inverse Pfaffian transitions, with connection defect \(\tfrac12\operatorname{Tr}(D^{-1}\nabla D)\). The actual real family index over the parameter circle is already zero, so a smoothing taming exists; its eta connection can nevertheless retain the same nontrivial holonomy. These constructions leave a precise task: a distinguished residual volume compatible with the prescribed analytic and string-corrected connection across the closing monodromy. The fiber remains high-dimensional; ordinary worldsheet sewing does not automatically supply that operation.

The [mapping-class calculation](../work/mapping-torus-reduction.md) further locates the closing datum in the abelianized string mapping-class group modulo maps extending over the filling. Connected-circle monodromy has zero detector. When \(3\nmid n\), replacing the entire fiber by a connected sum of standard products \(S^{24n-11}\times S^{24n-11}\), with arbitrary monodromy, cannot retain its three-primary detector: those mapping tori come from framed bordism, whose tmf Hurewicz image vanishes in the required degree. The actual fiber's lower-degree topology cannot simply be removed in that range.

## Geometric target

There is now an exact finite-rank formulation of the desired congruence. On the smooth complex stack \(\mathcal M_{1,1}\), with Hodge line \(\lambda\),

\[
12\mid n\dim V_n
\quad\Longleftrightarrow\quad
\det(V_n\otimes\lambda^n)\simeq\mathcal O.
\]

This uses \(\operatorname{Pic}(\mathcal M_{1,1})\simeq\mathbb Z/12\), and is explicitly a reformulation. The [geometric analysis](../work/universal-geometry.md) shows that the recent modular-curve state-bundle construction sees the square of this line. Its missing order-two component is the sign line associated with permuting the three nonzero two-torsion points. A symmetric nondegenerate pairing does not supply its orientation. The linear bundle and connection also exist for the formal violating Virasoro modules.

An equivalent arithmetic formulation uses \(F_V=\Delta^nP_V(j)\). Its required divisibility by three or parity is exactly specified supersingular vanishing. For odd \(n\), the factor four needs a thicker arithmetic condition: on

\[
E_0:y^2+y=x^3,\qquad \omega_0=\frac{dx}{2y+1},
\]

one needs

\[
F_V(E_0,\omega_0)=(-27)^nP_V(0)\equiv0\pmod4.
\]

The [arithmetic note](../work/supersingular-obstruction.md) proves these equivalences and gives formal forms with identical characteristic-two data but different residues modulo four. Neither ordinary modularity nor reduction modulo two supplies the missing conclusion.

## Actual sewing and derived relation

The [sewing calculation](../work/sewing-critical-determinant.md) locates the critical coefficient in an actual genus-three OPE sewing sector. Put grade \(h\) around a triangle or square in the tetrahedral stable graph and vacuum on the complementary edges. Creation and pairing reduce the entire sector to

\[
\sum_{h\ge0}(\dim V_h)(t_1\cdots t_r)^h,
\qquad r=3,4.
\]

One sewing Euler derivative gives \(n\dim V_n\) at the critical coefficient. Every contributing diagonal label is fixed by the cyclic symmetry. Even with an additional perfect integral lattice, the corresponding tensor spaces have nonzero Tate classes. Hence free-orbit counting or projectivity of those raw tensor spaces cannot provide the divisor. A further OPE differential would have to cancel the fixed contribution. The note also identifies the limits of extracting an orientation from closed scalar contractions or ordinary curve duality.

The [chiral-homology analysis](../work/chiral-homology-boundary.md) identifies a relevant retained term. Applying Song–Zeng's June 2026 theorem, every nontrivial target VOA fails classical freeness. Therefore the translation Koszul group \(\operatorname{HK}_1(\operatorname{gr}^{\mathrm{Li}}V)\) is nonzero and surjects onto the first nodal chiral homology, while the ordinary Zhu algebra is \(\mathbb C\). The quotient may still vanish; no nonvanishing of smooth chiral homology is asserted. Classical-freeness collapse is unavailable for the entire target class, and ordinary admissible self-extensions split. An integral derived construction must retain the extra Li-filtration relations rather than replace them by the ordinary Zhu Hochschild complex.

There is now an [unavoidable integral defect](../work/integral-zhu-defect.md) at two for the current-free part of the target class. In every graded, mode-closed DVR model \(M\) with \(M_1=0\), finite free grades and \(\omega\in M\), the conformal line is saturated and

\[
\operatorname{pr}_2 O_R(M)\subseteq2M_2.
\]

It follows that the conformal class \([\omega]\) survives in the reduced **ordinary-circle quotient**. It is nevertheless torsion because the generic Zhu algebra is the vacuum field; every annihilator is divisible by two. This excludes a flat rank-one collapse for that explicitly defined quotient, even with an additional perfect pairing. It does not establish the same conclusion for a native integral Zhu algebra with additional relations.

The [higher-Zhu analysis](../work/higher-zhu-relative-trace.md) makes the enlarged integral relation module explicit: it includes every \(T^{(k)}a-\binom{-\mathrm{wt}(a)}k a\). In a current-free model at two, \(T^{(2)}\omega-3\omega\) has exact annihilator \(2R\) in the ordinary-circle quotient, but maps to zero in this enlarged presentation. These divided-translation relations have zero physical zero modes, so they leave the boundary-trace ambiguity unchanged. No conclusion that the enlarged quotient's conformal class vanishes is inferred.

The source's completed native-algebra theorem has a material scope qualification: despite its broad abstract, Griffin invokes invertibility of two in the ancillary Lie construction. This report uses that identification at three. At two, the enlarged presentation is retained as a module, without asserting its associativity or equality with that completed quotient. At both primes its physical zero-mode image is nevertheless a finite free associative order, and its kernel is exactly the presentation's torsion. Exact transition sequences retain the resulting torsion and congruence gluing.

The physical creation and annihilation calculation gives another concrete object at both primes. The annihilation lattice in \(M_N^*\) is exactly \(B(M_N,-)\), so the trace ideal of the corresponding transition algebra is \(B(M_N,M_N)\subseteq R\). A native cocenter contraction, in its stated source scope, retains the marked value \(N\dim V_N\); the physical contraction exists independently at both primes. Lifting the selected rational coevaluation to its integral cocenter requires \(N\dim V_N/12\) to lie in this pairing ideal, an unproved and potentially stronger condition. The full balanced-mode order contains the first divided-energy polynomials \(\binom H2,\binom H3\); identifying it with the state-zero-mode order at two is not silently assumed.

The [critical state construction](../work/critical-transition-state.md) now removes the state-realization gap for this particular rank-one ideal. For \(u,v\in M_N\), the finite integral state

\[
S_N(u,v)=\operatorname{Res}_z
\frac{(1+z)^{2N}}{z^{2N+1}}
Y(u,z)\bigl((-1)^N e^{L_1}v\bigr)
\]

has zero modes zero on every grade below \(N\), and \(o_N(S_N(u,v))=uB(v,-)\). It is a sum of two explicit relations of the level-\(N-1\) presentation. Therefore the pairing ideal \(T_N=M_N\otimes B(M_N,-)\) lies in the physical image of the presentation transition kernel at two as well as three, without assuming a native associative presentation at two. The remaining physical transition discrepancy is killed by the largest Gram elementary divisor. If the grade pairing is perfect, the full critical matrix block splits off integrally.

The [derived order calculation](../work/critical-order-descent.md) is exact for the actual suborder \(A=R\oplus T_N\). Put \(d=\operatorname{rank}M_N>0\), \(t=d^2\), and \(B(M_N,M_N)=gR\). Then

\[
\operatorname{Tor}_k^A(R,R)
\cong(R/gR)^{\,t^k-t^{k-1}+\cdots+(-1)^{k-1}t},
\qquad
HH_0(T_N)\cong R\oplus(R/gR)^{d^2-1}.
\]

A proper value ideal forces infinite projective dimension of the vacuum module. For a unit ideal there is an explicit resolution of length at most one, with \([A]-[R]=d[Ae]\). Its critical trace is exactly \(d\), without a new factor twelve. The free cocenter generator has physical trace \(g\), so its torsion does not change the selected coordinate \(Nd/(12g)\). Additional information must enter through the larger actual critical order or a specified secondary pairing. The same note locates possible energy gluing modulo four at two and modulo nine at three; those splittings alone impose no rank congruence.

There is also now a concrete higher sewing object. [Nafcha's derived nodal gluing](../work/higher-ward-descent.md#the-derived-gluing-object-now-exists) uses the derived nonunital chiral Zhu algebra \(\mathfrak Z^0\); self-gluing is Hochschild homology with the specified punctured-normalization bimodule. Holomorphy identifies \(H_0(\mathfrak Z^0)=\mathbb C\), but the source does not prove general higher-homology vanishing. These September 2026 theorems are in characteristic zero. An integral cyclic enhancement must also address the actual coefficient bimodule: a general bimodule does not automatically carry a Connes operator. If such an enhancement is constructed and \(bc=D\omega\), its first negative-cyclic lifting obstruction is the \(D\)-torsion class \([B\omega]\in H_1\). Ordinary Jacobi compatibility already holds for the fractional trace cochain and does not establish its integrality.

## Integral cyclic collision

The [cyclic collision map](../work/cyclic-collision-complex.md) retains the complete OPE at orders three and four. Triangle positions \((0,x,y)\) and parallelogram positions \((0,x,x+y,y)\), combined with divided translation, give exact cyclic actions and maps of the full two-periodic Tate complexes. The coefficient rings invert only pairwise coordinate differences, including \(x\pm y\) in the order-four case; they do not invert three or two. The divided Euler operators retain the original diagonal weight because

\[
\binom{3h}{3}\equiv h\pmod3,
\qquad
\binom{4h}{4}\equiv h\pmod4.
\]

The [OPE differential analysis](../work/tate-ope-differential.md) gives an exact contraction after adjoining a moving origin \(t\). The elements

\[
u_3=\frac{t^2}{xy},\qquad
u_4=-\frac{t^3}{xy(x+y)}
\]

have cyclic norm one, by polynomial interpolation on their respective orbits. They give an explicit contraction for every semilinear collision module, including its homogeneous parts. This is a genuine integral cancellation using an OPE-compatible cyclic action.

It does not yet prove Lin–Pei: those homogeneous spaces have infinite rank, and evaluation at \(t=0\) is not equivariant. No finite trace with value \(n\dim V_n\) has been transported through the contraction.

The retained obstruction is explicit. If \(\mathscr M_r\) is the fixed-origin target, the quotient \(\mathscr M_r[t]/\mathscr M_r\) has Tate cohomology equal to that of \(\mathscr M_r\), shifted by one. For an invariant OPE image \(m\), the relative norm cycle \(\overline{u_rm}\) maps back to \([m]\) under the connecting map. The [finite pushforward](../work/collision-residue-pushforward.md) now replaces the polynomial origin variable by \(H^1(\mathbb P^1,\mathcal O(-D_r))\), of rank \(r-1\) over the shape ring, preserving that Tate class exactly. The output weights and shape variables still require a finite comparison over the DVR.

The [next collision calculation](../work/collision-finite-trace.md) proves a stronger order-four limitation. On every ordinary open four-point configuration, the cross ratio satisfies \(q+gq=1\), hence \(N_4q=2\). An explicit natural chain homotopy therefore kills multiplication by two on the entire semilinear Tate complex, including all nonvacuum and relative-origin terms. Any additive derived pushforward that remains in this open theory has the same limitation. An independently proved parity statement or a nonlinear quadratic refinement is not excluded.

Retaining the collision divisor repairs this particular loss of arithmetic information. On the shape line with \(\lambda=y/x\), keep \(D=(\lambda^2-1)\), with \(g\lambda=-1/\lambda\). Its finite rank-two residue module has basis

\[
\alpha=\left[\frac{d\lambda}{1-\lambda^2}\right],
\qquad
\beta=\left[\frac{\lambda\,d\lambda}{1-\lambda^2}\right],
\qquad g\alpha=-\alpha,\quad g\beta=\beta.
\]

Its degree-zero \(C_4\)-Tate group is \(R/4R\), generated by \(\beta\), and the integral total residue sends \(\beta\) to \(-1\). Thus a concrete finite target retaining the full factor four exists.

The [nondegenerate trace construction](../work/nondegenerate-collision-trace.md) now supplies its exact coefficient from actual OPE data. Let \(M\) be an available integral model and \(N=M^\vee\) its invariant-form dual. The inherited corrected full-grade Casimir is \(\kappa_n=(\dim V_n/12)\omega\in N_2\), with \(B(\kappa_n,\omega)=n\dim V_n\). Translation acts trivially on the finite coefficient quotient \(C=N_2/TN_1\), and

\[
[\bar\kappa_n\otimes\beta]
\in\widehat H^0(C_4,C\otimes_RP)
\]

evaluates to \(n\dim V_n\bmod4R\). This is an integral external product of an actual corrected local OPE residue and the boundary generator. Its identification with a global sewing class, and its vanishing, remain unproved.

The [dual-module analysis](../work/nondegenerate-trace-dual.md) obtains one trace factor, rather than a squared dimension, through canonical \(M_h\otimes N_h\) coevaluation. It also isolates the crossing issue: the opposite same-color collisions involve both the Gram matrix and its inverse. The dual is an integral module, and is closed as a vertex algebra only when \(M=N\). The weighted coevaluation lifts to two ordinary state lattices exactly when \(h(N_h/M_h)=0\). Generic nondegeneracy and the integral scalar trace do not establish this tensor condition.

The global logarithmic extension is now explicit. With \(e=d\lambda/\lambda\), its invariant generator is \(\eta=e+2\beta\), its norm image is \(2R\eta\), and restriction sends \(\eta\) to \(2\beta\). Hence a scalar boundary \(m\beta\) has an invariant integral global lift exactly when \(2\mid m\); that lift is a norm exactly when \(4\mid m\). At three, the action \(\lambda\mapsto1/(1-\lambda)\) has a corresponding fixed-point divisor \(\lambda^2-\lambda+1=0\): an invariant logarithmic lift of its primitive residue exists exactly when \(3\mid m\), and can then be chosen to be a norm. This latter divisor lies inside the open configuration, rather than at an OPE collision.

The [global collision continuation](../work/global-collision-descent.md) supplies two actual global comparisons. First, an explicitly defined integral two-point regular-current Ward quotient with the canonical dual has balance-zero part exactly \(R\). Canonical coevaluation maps to \(d_n\) and its energy-weighted version to \(nd_n\); possible positive-weight torsion does not affect this normalization. Second, both boundary generators are genuine [graph–diagonal Lefschetz kernels](../work/lefschetz-boundary-kernel.md), whose residue is the vacuum trace \(1\). Their primitive Tate classes are nonzero. Thus the kernel's geometric origin is established, but equivariant rank-one blocks do not force the required extension or norm.

The missing insertion map is also explicit. For \(a\in M_n\) and \(\phi\in M_n^*\) with \(\phi(a)=1\), the single Ward relation \(a\otimes\phi-\mathbf1\otimes\varepsilon\) is zero in the two-point quotient. Applying \(L_0P_n\) to the first factor sends it to \(n\) times the free vacuum class. Consequently that critical energy operator does not induce an endomorphism of the vacuum line. Adding higher chain terms cannot fix a chain map whose degree-zero operator is kept unchanged. An actual smoothing or derived insertion must replace this operation while retaining the selected trace.

The [translation Cartier quotient](../work/translation-cartier.md) supplies another actual operation in characteristic \(p\): \(\ker T/T^{p-1}V\) is a vertex algebra after reindexing its modes by \(m\mapsto p(m+1)-1\). At two, singular OPE terms correct the naive normal square; for example \(\omega_{-1}\omega+D^{(2)}\omega\) is translation-closed. This retains information erased by a commutative \(C_2\)-quotient, but supplies neither a critical-rank identification nor the required vanishing.

## Quadratic four-leg refinement

The [quadratic construction](../work/quadratic-tate-refinement.md) supplies additional structure beyond the additive open Tate theory. For \(D=\operatorname{rank}M_n\), the endomorphism module \(E=\operatorname{End}_R(M_n)\) has its canonical perfect trace pairing regardless of whether the VOA pairing is perfect. The function

\[
q_n([X])=\frac n4\operatorname{Tr}(X^2)\pmod R,
\qquad [X]\in E/2E,
\]

is independent of lifts and basis, with polarization \(n\operatorname{Tr}(XY)/2\), and \(q_n([I])=nD/4\). A genuinely alternating four-leg carrier is induced from the swap action of \(C_2\) on \(E\otimes E\). Its \(C_4\)-Tate diagonal is canonically the endomorphism module of the Frobenius-twisted reduction of \(M_n\); the canonical coevaluations select its identity. The trace-square quadratic refinement therefore recovers the full quarter-phase on this finite class. The Euler factor weights the quadratic form: multiplying the Tate class first would instead give \(n^2D/4\), losing the needed value at even parameters. Naively dividing an invariant bilinear form on the original carrier fails on norms, so this correction is substantive.

Over \(\mathbb Z_2\), the trace quadratic form decomposes into \(D\) rank-one forms and hyperbolic off-diagonal pairs. The Gauss phase of \(2n\) copies is exactly \(\exp(2\pi i nD/4)\). Requiring the single form itself to be metabolic would impose a false stronger condition. Over the general supplied DVR, the intrinsic value in its fraction field modulo the ring is retained without assuming an unramified scalar-trace normalization. What is still missing is quadratic descent through the actual OPE sewing relations and a holomorphic reason for the distinguished value to vanish.

The [open refinement](../work/open-quadratic-trace.md) also gives a canonical version on the horizontal endomorphism target over the shape ring. If \(A=S^{C_4}\), its norm image is \(2A\), and \(n\operatorname{Tr}(X^2)/4\bmod A\) is a well-defined quadratic function on its Tate group. Constants \(R/4R\hookrightarrow A/4A\) inject, so the identity retains the exact divisibility obstruction without selecting a scalar functional on shapes. Such a functional is additional data for general nonconstant classes. The shape module is not finite over \(R\), and no map identifying an actual full OPE class with its marked identity has yet been constructed.

The [actual quadratic OPE comparison](../work/quadratic-ope-descent.md) now pulls this form back through the critical higher-Zhu action:

\[
Q_n([a])=\frac n4\operatorname{Tr}(o_n(a)^2)
=\frac n4t_n(a*_n a).
\]

It is well-defined on the enlarged presentation modulo two, even without its abstract associativity, because the physical zero modes satisfy the product identity. Its vacuum maps to the raw identity. Ordinary Zhu holomorphy does not kill this higher-grade action. For a boundary whose operator image is \(C\), the full defect is \(n\operatorname{Tr}(C^2)/4+n\operatorname{Tr}(XC)/2\). On the full matrix algebra, the quadratic form descends through the additive commutator quotient exactly when \(n\) is even. For odd \(n\), that quotient loses the \(D\equiv2\pmod4\) value. This full-matrix statement is not silently imposed on the smaller integral OPE image order.

There is a richer cyclic target available on the same actual operator image. The length-two Witt characteristic class \(\chi_2(X)=(\operatorname{Tr}X,-c_2(X))\bmod2\) maps to \(\operatorname{Tr}(X^2)\bmod4\) under the canonical map \((a,b)\mapsto\widetilde a^2+2\widetilde b\). It retains the second coordinate \(-\binom D2\) of the identity, recovering \(D\bmod4\), and respects direct sums and \(AB\leftrightarrow BA\). These formulas hold for the supplied ramified DVRs as well. This supplies a concrete characteristic class preserving the missing information, but no OPE relation forcing its selected value to vanish.

A translation-invariant half-adjoint map \(w\mapsto(o_n(w)+o_n(w)^\dagger)/2\) gives a different comparison on weight two. Its integral-operator, quarter-value, and mod-two descent obstructions are calculated separately. It cannot also kill the divided Zhu relation \(T^{(2)}\omega-3\omega\) while retaining the conformal identity image. The sign twist of the four-input coefficient degree is removable by an explicit quadratic Tate isometry; nevertheless reflection forces the identical-input diagonal OPE to have only odd shape powers, so it cannot represent the constant identity class by this map. Alternating dual labels and coherent coordinate homotopies remain possible. Their comparison must retain the discriminant and Frobenius base change; canonical evaluation duality does not supply a self-dual sewing lattice.

## An actual OPE limitation

The [square-zero construction](../work/square-zero-ope-model.md) strengthens the earlier analytic witness. For every \(n\), the positive Virasoro direct sum realizing \(j^n+1\) is the underlying graded space of an actual split conformal vertex algebra

\[
B=L(24n,0)\ltimes M,
\qquad Y(M,z)M=0.
\]

It has full vertex-algebra identities, finite nonnegative integer grades, a unique vacuum, algebraic vacuum cyclicity, and local mode-closed integral models with divided translations at two and three. Its character is \(j^n+1\), so its selected phase is \(n/12\bmod\mathbb Z\). The generic cyclic OPE and Cartier identities apply to it; their existence cannot by itself force that phase to vanish.

This is outside the target class: \(M\) is a nonzero proper ideal and lies in the radical of every invariant pairing; the Virasoro quotient prevents \(C_2\)-cofiniteness; a nonsplit regular-module sequence prevents rationality; and infinitely many quotient modules prevent holomorphy. Thus the construction does not disprove Lin–Pei. It identifies a necessary use of the target hypotheses in any proposed trace comparison, such as nondegenerate sewing and holomorphic finiteness. Quotienting the normalized invariant form's radical returns the Virasoro algebra and discards the modular character.

## Denominator boundary

The [Borcherds-product analysis](../work/borcherds-character-phase.md) gives another exact form of the same phase: Lin–Pei holds precisely when \(\Psi_{Z_V}^{2n}\) has trivial character on \(SL_2(\mathbb Z)\times SL_2(\mathbb Z)\). Existence of the automorphic product allows a nontrivial character.

A direct higher-pole Monster-Lie construction is impossible with the proposed full hyperbolic root multiplicities. For \(n>1\), the polar coefficient one forces positive-norm roots \((1,-n)\) and \((n,-1)\), whose coroot pairing is \(n+1/n\), not an integer. No symmetrizable Borcherds–Kac–Moody algebra has that full root assignment and standard hyperbolic form. The actual background-charge BRST construction avoids the central-charge mismatch but retains a critical sector with no opposite momentum sector; no fixed cohomology-class insertion repairs the centered grading. These are restrictions on proposed universal constructions, not counterexamples to the target.

## Continuation

The full objective remains active. The most concrete next construction is an integral derived sewing comparison that retains the critical insertion, the actual gluing bimodule, and the pairing discriminant. The new state transition makes the critical rank-one ideal available inside the actual zero-mode order at both primes; its finite torsion quotient in the larger order is another possible location for an additional OPE relation. A quadratic route must preserve the raw identity and its second characteristic information, while a selected linear route must supply the extra integral cochain left after the Ward correction. Rank-one reduction, the ordinary pairing resolution, and the global frame normalization now have explicit limits and should not be repeated as proposed cancellations. Geometrically, the required operation still has to identify the Pfaffian filling state across its closing monodromy with the prescribed connection. The [research status](../work/status.md) records the remaining constructions and source boundaries.
