# A finite differential carrier for the selected evaluation

The actual logarithmic Ward operator completes a useful consequence of the model finite over \(R[\omega]\). **The full primal coinvariant is finitely presented over a logarithmic differential-operator algebra, and its entire primal torsion kernel has one uniform \(R\)-conductor. Neither conclusion requires finite \(C_2\) over \(R\).**

There is also a finite selected carrier at two and three. The fixed monic polynomial

\[
G(\Theta)=\Theta(\Theta-1)(\Theta-2)(\Theta-3)
\]

annihilates every series modulo twelve. Taking the corresponding derived differential quotient gives a finite \(R[[q]]\)-module carrying the actual bounded dual evaluation, with a state-weight generator bound independent of the jet order. Its marked value remains \(nD\bmod12\); these polynomial relations do not prove that value zero.

This is a seventh-batch continuation on the newly constructed Ward lift. All conclusions below are author derivations awaiting independent review. Previous state, node, and evaluator constructions are used in their stated scope.

## The exact differential source

Put

\[
A=R[[q]],\qquad \Theta=q\partial_q,\qquad
\mathscr D_A=A[\delta;\Theta],
\quad \delta a-a\delta=\Theta(a).
\tag{1}
\]

This is the ordinary Ore algebra; it does not include divided powers of the smoothing derivative.

The [integral Ward construction](cofinite-selected-evaluation.md#an-integral-logarithmic-ward-operator) supplies

\[
\nabla_{\rm raw}=\Theta_{\rm coeff}+\mathcal A(q),
\]

where

\[
\mathcal A(q)
=L_{-2}+2L_{-1}+L_0
-\sum_{j\geq0}\kappa_j(q)L_{j-1},
\tag{2}
\]

\[
\kappa_j(q)=
\sum_{r\geq1}
\left(\binom{r+1}{j}-\binom{1-r}{j}\right)
\frac{q^r}{1-q^r}\in R[[q]].
\tag{3}
\]

The sum is finite on each state, and \(\kappa_0=0\). The highest state-weight term is exactly \(L_{-2}\), raising weight by two; every other term raises it by at most one.

The input is the complete Ward-chain theorem, not just its trace identity. Its global logarithmic vector field descends on the algebraic Tate family, preserves the opposite node sheaf, induces a derivation of the full Hasse current algebra, and acts on a genuine Ore resolution. Therefore the derived primal current source \(\mathsf C_A(S)\) is a complex of \(\mathscr D_A\)-modules, with \(\delta\) acting as (2). The maps in the selected module triangle are natural for this action.

The raw evaluator satisfies

\[
\mathsf Z_A\nabla_{\rm raw}=\Theta\mathsf Z_A.
\tag{4}
\]

The scalar phase is fixed: \(\nabla_{\rm raw}\mathbf1=\omega\). The character phase is \(\nabla_{\rm raw}-n\), and the normalized evaluator \(\pi_A=\mathsf Z_A/P\) uses \(\nabla_{\rm raw}-(\Theta P)/P\). These gauges have the same leading state-weight term but different marked scalar terms.

## From the conformal parameter to differential finiteness

Choose the [constructed model](cofinite-integral-model.md#construction-with-all-nonconformal-classes-nilpotent) with

\[
Q(S)=S/C_2^{\mathrm{full}}(S)
\quad\text{finite over }R[z],\qquad z=[\omega].
\]

Let \(b_1,\ldots,b_s\) be its explicit monomial spanning list over \(R[z]\), with

\[
s\leq\prod_iN_i,\qquad
\operatorname{wt}(b_j)\leq B_0=\sum_i(N_i-1)h_i.
\tag{5}
\]

Write \(M_A=H_0\mathsf C_A(S)\), with the filtration induced by actual state weight.

The integral leading-current lift is available independently of full cofiniteness. For any fixed state \(u\) and \(r\geq2\), the finite filtered current bundle with pole bound \(r\) has vanishing \(H^1\) after the positive twist. Thus \(u\,t^{-r}dt\) lifts to an actual global current with that leading term and lower state-weight action. This is the [finite-pole construction](cofinite-module-coherence.md#integral-pole-lifting-on-the-actual-nodal-family); its geometric lifting step precedes any use of a finite \(C_2\) spanning list.

Consequently all leading symbols \(u_{-r}v\), \(r\geq2\), vanish in \(\operatorname{gr}M_A\), giving a surjection

\[
Q(S)\otimes_RA\twoheadrightarrow\operatorname{gr}M_A.
\tag{6}
\]

The symbol of \(\nabla_{\rm raw}\) is \(L_{-2}=\omega_{-1}\). Since the actual operator preserves Ward relations, (6) is \(A[z]\)-linear when \(z\) acts by that symbol.

Lifting the generators (5) now gives

\[
\boxed{M_A\text{ is generated over }\mathscr D_A
\text{ by }[b_1],\ldots,[b_s].}
\tag{7}
\]

To prove (7), express the leading symbol of a state class as an \(A[z]\)-combination of the \(b_j\), replace \(z^r b_j\) by \(\nabla_{\rm raw}^r b_j\), and subtract. The remaining class has lower weight, so induction terminates. Every such subtraction uses the actual operator and actual global current relations.

The order filtration of \(\mathscr D_A\) has associated graded ring \(A[\xi]\). Hence \(\mathscr D_A\) is left Noetherian, and (7) gives a finite presentation over \(\mathscr D_A\). Its relation columns have finite differential order and actual finite current witnesses. No effective universal bound on all relation witnesses is claimed.

This does not prove that \(M_A\) is finite over \(A\).

## The algebraic generic comparison

The uniform-conductor conclusion requires the algebraic source over

\[
B=A[1/\pi],
\tag{8}
\]

not merely a comparison over \(K[[q]]\). Here is the source identification used.

The projective Tate Weierstrass curve is constructed over \(\operatorname{Spec}A\), with smooth fibers away from \(q=0\) and the actual nodal chart \(xy=q\) at the boundary. Its finite current bundles \(\mathscr W_{\leq h}(kP)\), \(k\geq1\), have \(H^1=0\) on every smooth and nodal geometric fiber. Their global sections are finite projective and commute with arbitrary base change. Their finite-state-support filtered union is the raw global current source. The action on the finite-support insertion module and its cokernel therefore commute with the flat map \(A\to B\).

Over \(B\), every positive integer is invertible. The coordinate bundles and node frames become the usual characteristic-zero state sheaf, and the full Hasse relation agrees with the ordinary connection relation. Thus \(M_A[1/\pi]\) is the canonical coinvariant of the entire algebraic Tate family over \(B\).

After the faithfully flat extension \(B\to B\otimes_K\mathbb C\), that family pulls back the characteristic-zero holomorphic coinvariant line on the compactified elliptic stack. The vector-bundle and factorization theorem makes it locally free of rank one. Descent gives the same conclusion over \(B\). These steps and their precise source references are recorded in [the algebraic comparison](cofinite-module-coherence.md#generic-comparison-on-operatornamespecb); none of the geometric base-change steps assumes integral \(C_2\)-cofiniteness.

The raw evaluator is a split surjection on this line: its vacuum value is \(P(q)\in A^\times\). Hence

\[
\boxed{
\mathsf Z_A:M_A[1/\pi]\xrightarrow{\sim}B.
}
\tag{9}
\]

This argument uses the full generic holomorphic current quotient. A finite collection of vacuum-grade observations would not establish (9).

## Uniform primal torsion conductor

Let

\[
K_A=\ker(\mathsf Z_A:M_A\to A).
\]

Equation (4) makes it a \(\mathscr D_A\)-submodule. By Noetherianity and (7), it has finitely many differential-module generators. Equation (9) makes each such generator \(R\)-torsion. Since \(\pi\) is central in \(\mathscr D_A\), a common power killing those generators kills their entire differential span:

\[
\boxed{\exists b\geq0\qquad \pi^bK_A=0.}
\tag{10}
\]

The normalized primal map gives the \(A\)-linear splitting

\[
M_A=A[\mathbf1]\oplus K_A.
\tag{11}
\]

The actual raw-current base change gives

\[
M_A/q^{N+1}M_A\simeq H_0\mathsf C_N(S).
\]

Thus its finite-jet torsion kernels satisfy

\[
T_N=K_A/q^{N+1}K_A,\qquad
\pi^bT_N=0\quad\text{for every }N.
\tag{12}
\]

This removes the finite-\(R\)-\(C_2\) hypothesis from the earlier uniform-conductor argument. The kernel can still be infinite as an \(A\)-module; no \(A\)-coherence or selected saturation follows from (10).

## A finite quotient for an entire jet

Put

\[
A_N=R[q]/(q^{N+1}),\qquad
\mathscr D_N=A_N[\delta;\Theta],\qquad
F_N(t)=\prod_{m=0}^{N}(t-m).
\tag{13}
\]

On the raw target \(A_N\), \(F_N(\Theta)=0\) coefficientwise. Let \(J_N\) be the **two-sided** ideal generated by \(F_N(\delta)\), and set

\[
\overline{\mathscr D}_N=\mathscr D_N/J_N.
\]

Monicity reduces every power of \(\delta\) to degree at most \(N\). Therefore \(\overline{\mathscr D}_N\) is generated by \(1,\delta,\ldots,\delta^N\) over \(A_N\), hence by at most \((N+1)^2\) elements over \(R\).

Use the actual derived quotient

\[
\mathsf Q_N=
\overline{\mathscr D}_N
\otimes^{\mathbf L}_{\mathscr D_N}\mathsf C_N(S).
\tag{14}
\]

The source is homologically connective, so

\[
H_0\mathsf Q_N
=H_0\mathsf C_N(S)/J_NH_0\mathsf C_N(S).
\]

It is finite over \(A_N\), generated by

\[
\nabla_{\rm raw}^{\,i}b_j,\qquad
0\leq i\leq N,\quad1\leq j\leq s.
\tag{15}
\]

The generator states have weight at most \(B_0+2N\). The raw evaluator factors through (14). Higher derived terms remain part of the construction.

The extra polynomial rows are explicit **evaluation relations**. They are not asserted to be global Ward boundaries, and (14) is not asserted to be quasi-isomorphic to the original current complex. In the holomorphic generic fiber they already act by zero, but they can alter arithmetic torsion.

## A uniform carrier for the bounded dual value

For the selected comparison modulo twelve, the jet-dependent polynomial is unnecessary. The fixed monic polynomial

\[
G(t)=t(t-1)(t-2)(t-3)
\tag{16}
\]

takes values divisible by \(24\) on every integer. Consequently

\[
G(\Theta)=0\quad\text{on }A/12A.
\tag{17}
\]

Let

\[
\mathscr D_{12}=
\mathscr D_A/\langle12,G(\delta)\rangle_{\mathrm{two\text{-}sided}},
\qquad
\mathsf Q_{12}=
\mathscr D_{12}\otimes^{\mathbf L}_{\mathscr D_A}\mathsf C_A(S).
\tag{18}
\]

Its zeroth homology is finite over \(A/12A\), with at most \(4s\) generators

\[
b_j,\ \nabla_{\rm raw}b_j,\
\nabla_{\rm raw}^{\,2}b_j,\
\nabla_{\rm raw}^{\,3}b_j,
\tag{19}
\]

of state weight at most \(B_0+6\). This bound is independent of \(N\).

The actual selected module map

\[
\vartheta:E_e\hookrightarrow S/12S,\qquad
\bar v\mapsto12v\bmod12S
\]

is natural for the Ward operator. Hence there is a derived composite

\[
\mathsf C_A(E_e)
\longrightarrow\mathsf C_A(S/12S)
\longrightarrow\mathsf Q_{12}
\xrightarrow{\overline{\mathsf Z}}A/12A.
\tag{20}
\]

The last map exists by (17) and is exactly the raw relative evaluator. The identification with the original normalized relative evaluator includes multiplication by \(P(q)\).

The marked class \(\bar e\) maps to the actual column \(\omega=\nabla_{\rm raw}\mathbf1\). Therefore

\[
\boxed{
[q^n]\,\overline{\mathsf Z}(\omega)
=[q^n]\Theta P(q)
=nD\pmod{12R}.
}
\tag{21}
\]

This gives one finite presented \(A\)-module carrying the selected map at both primes, even if the full insertion coinvariant \(H_0\mathsf C_A(E_e)\) is not coherent at two. The complete source remains in the map (20); its possibly infinite kernel is not declared zero.

Finite presentation follows from Noetherianity of \(A\). Every relation in a chosen finite presentation can be lifted to a finite combination of original current rows and the explicit rows \(12\) and \(G(\nabla_{\rm raw})\). These latter rows are kept distinct from Ward relations.

## Resonance and normalization

The [integral Ore calculation](logarithmic-resonance.md) shows why the two-sided closure matters. The set \(F_N(\nabla)M\) need not be an \(A_N\)-submodule. It also computes the extra torsion in the universal quotient:

\[
\overline{\mathscr D}_N
\cong
R^{(N+1)(N+2)/2}
\oplus
\bigoplus_{j=1}^{N}
\left(R/c_jR\right)^{N-j+1},
\qquad
c_j=\frac{(N+1)!}{(N+1-j)!},
\tag{22}
\]

as an \(R\)-module. This torsion is the kernel of its action on the actual scalar jet \(A_N\). Replacing the universal quotient by its matrix image therefore removes explicit torsion data and is an additional step.

The integral polynomial projector onto the single coefficient \(q^m\) has the familiar exact cost

\[
m!(N-m)!.
\tag{23}
\]

It exists in the actual polynomial-\(\Theta\) action precisely when this scalar is a unit. At two and three, collisions of integer eigenvalues prevent automatic integral spectral separation. The external coefficient map \([q^n]\) in (21) is still an integral \(R\)-linear operation, but it is not thereby an integral polynomial in the Ward operator.

There is a related coherence boundary modulo \(p\). In characteristic \(p\), the element

\[
\psi=\delta^p-\delta
\tag{24}
\]

is central in the logarithmic Ore algebra because \(\Theta^p=\Theta\) on \(k[[q]]\). The scalar trace target has \(\psi=0\). The actual primal torsion kernel need not. If \(\psi\) were nilpotent on \(K_A/\pi K_A\), then (7), (10), and the monic relation in \(\delta\) would make \(K_A\) finite over \(A\): first modulo \(\pi\), then through the finitely many \(\pi\)-layers. No Hasse action in the smoothing parameter has been constructed which would force this nilpotence.

Finally, the raw phase must be retained. Using \(\pi=\mathsf Z/P\) changes the source operator by \(-\Theta P/P\); using the character changes it by \(-n\). These are legitimate integral gauge changes only when the corresponding evaluator and selected coefficient functional are transported together. A commutator calculation alone does not fix their scalar phase.

## Remaining arithmetic value

The finite carrier (18) is available without solving the primitive conformal \(C_2\)-nilpotence problem. The uniform conductor (10) controls the full primal torsion. Neither result proves that the marked row in (21) vanishes.

The selected Bockstein is still the actual extension

\[
12z=nD\,u,
\]

with the scalar coefficient-pushout generator \(u\) distinguished from the original vacuum. A new source-compatible saturation or quadratic relation must annihilate that marked value. Differential finiteness, an evaluation-annihilating polynomial, or removal of unmarked torsion does not supply such a relation.
