# Full quaternion comparison review

**PASS for even $n\ge2$.** The entire [quaternion assembly](modular-quaternion-comparison-assembly-2026-10-06.md) and [actual-extension source gate](modular-quaternion-actual-extension-source-gate-2026-10-06.md) were read, including the added divisibility consequence. The primary fixed-point, orbifold-category, twisted-module, and simple-current-extension statements were independently reopened. The actual extension argument and its use in the full comparison have the required hypotheses and logical order. The completed cyclic-four theorem was reused without re-audit.

The resulting character identity also proves the stronger uniform divisor $12$ for this family, as recorded below. When promoting the assembly, its opening should state the even-$n$ scope explicitly rather than introduce it through the later String-obstruction calculation.

## Fixed-point regularity and full module inventory

The input $V=V_{D_{24n}^+}$ is an actual positive definite even unimodular lattice VOA. The group to which the fixed-point theorem is applied is its actual quotient automorphism group $A=C_2^2$. It is finite and solvable. [Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) supplies simplicity, regularity, nonnegative grading, and self-contragredience for $U=V^A$. Their Lemma 3.5 supplies cofiniteness from regularity. The unique vacuum line of $V$ is fixed and remains the entire weight-zero space of $U$. Thus every stated strong-rationality hypothesis on $U$ is met.

[Gannon–Riesen, Theorem 3.1 and its following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) apply once this fixed-point rationality has been proved. The full anomaly trivialization identifies the braided category with $\mathcal Z(\operatorname{Vec}_A)$. The sixteen simples are $(g,\chi)\in A\times\widehat A$, all invertible. Every simple occurs in the actual $g$-twisted module with its indicated centralizer label; the multiplicity is one because the ordinary irreducible characters of $A$ are one-dimensional. Thus the later positivity check omits no fixed-point module.

This uses the established solvable fixed-point result and the actual module restriction theorem. It does not assume an unresolved orbifold-rationality statement for an arbitrary finite group.

## Positivity before extension

For nontrivial $g$, the quaternion generator can be diagonalized with shift coordinates $\pm1/4$, allowing integral changes of the representative. [Lam–Shimakura, Proposition 3.1 and equation (3.2)](https://arxiv.org/html/1501.05094#S3.SS1) give an actual irreducible twisted module and its shifted conformal operator. On the lattice Fock decomposition, its energy is

\[
N_{\rm osc}+\frac{\|\alpha+\beta\|^2}{2},
\qquad N_{\rm osc}\ge0.
\]

Every coordinate of $\alpha\in D_{24n}^+$ is integral or every coordinate is half-integral. After the quarter shift, each absolute coordinate is at least $1/4$, independently of the integral representative. Thus all nontrivial twisted modules have conformal weight at least $24n/32=3n/4>0$.

Each nontrivial untwisted character summand lies in $V$ and does not contain the vacuum, so its conformal weight is at least one. Together with the complete restriction inventory, this proves strictly positive weight for every irreducible $U$-module other than $U$ itself. No magnetic extension has been used to obtain that positivity.

## Braiding determines the needed conformal grading

A braided equivalence alone would leave a ribbon-normalization question. The source gate resolves it correctly before constructing the desired extension.

The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) uses positivity to identify the categorical dimensions of the simple currents with one. Its displayed trace identity then identifies the scalar self-braiding with the VOA twist. This is precisely the conclusion needed here; it is stronger than transporting an unspecified ribbon structure through the braided equivalence.

In the untwisted double, the self-braiding of $(g,\chi)$ is $\chi(g)$. Therefore the actual VOA conformal weight satisfies

\[
e^{2\pi i\rho(M_{(g,\chi)})}=\chi(g).
\]

The magnetic subgroup $H=A\times\{1\}$ consequently has integral conformal weights. Its monodromy with $(g,\chi)$ is trivial exactly when $\chi$ is trivial, so $H^\perp=H$. Theorem 4.2 then gives the actual simple, rational, cofinite, self-contragredient, CFT-type extension, and its holomorphicity. All hypotheses of that theorem were established before invoking it.

In particular,

\[
\mathcal W\big|_U=\bigoplus_{g\in A}M_{(g,1)}
\]

is now an actual VOA decomposition, not an existence claim inferred from a character average. The chosen coherent anomaly trivialization determines these labels. Nothing in the argument identifies the two possible discrete-torsion extension algebras with each other.

## Combination with the physical and spectral gate

The global group data and spectral restrictions are those already independently derived in [the topological audit](modular-quaternion-topological-audit-2026-10-06.md). In particular, the canonical lift is parity-normalized, its integral String obstruction vanishes exactly for even $n$, and all three cyclic-four restrictions are the same good lift for $m=3n$. Restriction of one global class supplies the local classes used in the trace identity.

The assembly's omitted-pair argument is compatible with the actual modules in the source theorem. If the other quotient generator acts on the Cartan by $\sigma$, covariance of the actual twisted zero modes sends the physical momentum $p$ to $\sigma p$. For $p=x-v$, $\sigma v=-v$, so the old label changes by

\[
x\longmapsto\sigma x+2v.
\]

The translation lies in $D_N^+$ because $2v=(1/2,-1/2)^d$ differs from $(1/2)^N$ by an integral vector with even coordinate sum. Fixed momentum would force the difference of two coordinates of $x$ to be $1/2$. That cannot occur in either lattice coset. Therefore each finite energy space has zero trace, regardless of the centralizer scalar on the intertwiner. This applies to the coherent operators supplied by the module decomposition, not only to a convenient arbitrary linearization.

All six independent quotient-pair traces vanish. The two discrete-torsion systems differ only on these pairs, so their resulting characters coincide. On cyclic pairs, the restricted coherent normalization is the type-zero one; the cyclic discrete-torsion group vanishes. Hence the physical average gives

\[
Z_{\mathcal W}=\frac{3Z_4-Z_0}{2}.
\]

The forty commuting quaternion pairs give the independently checked spectral identity

\[
\tau_{Q_8}e=\frac12\left(\sum_{i=1}^3\tau_{C_4^{(i)}}e-\tau_{C_2}e\right).
\]

The frozen cyclic-four and direct parity comparisons therefore yield the same expression with the common factor $\eta^{-48n}=\Delta^{-2n}$. This proves the assembled spectral/physical character equality. The optional three alternative-Spin edges are also justified by the global central-character invariance of $\lambda$ already proved in the topological audit; their nonzero quotient anomalies remain explicitly distinguished from the constructed physical orbifold.

## Weight-one consistency

For the present scope, $3n/4\ge3/2$, so the added magnetic summands contribute no weight-one vectors. The spinor coset in the input has conformal weight $3n\ge6$. Thus only the quaternion-fixed part of the level-one $\mathfrak{so}(4d)$ current algebra remains.

The defining complex orthogonal space is the tensor product of the irreducible quaternionic two-dimensional representation and a $2d$-dimensional symplectic multiplicity space. Schur's lemma leaves $\mathfrak{sp}(d)$. The normalized form of $\mathfrak{so}(4d)$ is half the vector trace; its restriction is half of twice the multiplicity-space trace, which is the normalized form of $\mathfrak{sp}(d)$. The level is therefore one.

At $n=2$, this gives $C_{24,1}$ of dimension $1176$. The character identity independently gives $(3\cdot2304-4560)/2=1176$. These calculations have also been checked by a reused independent reader. No conclusion about an Ising frame is required or asserted.

## Divisibility consequence

The assembly's new divisibility argument is valid on the hypotheses already proved. Its edge is an actual class in the completed height-two coefficient image, so the established coefficient theorem supplies $2^{\max(0,2-v_2(n))}\mid\dim\mathcal W_n$. The actual magnetic extension meets exactly the hypotheses in the stated result of [the finite-group elliptic congruence](../work/finite-group-elliptic-congruence.md#result). Taking its group to be $A$ of order four gives

\[
4\dim\mathcal W_n\equiv\dim V_n\pmod3.
\]

The established lattice divisor supplies the factor three on the right. Thus the displayed Lin–Pei consequence follows without a framing assumption. Only the statements and applicability of those completed results were checked; their proofs were not reopened.

There is a stronger immediate consequence of the character identity itself. Both $Z_0$ and $Z_4$ are characters of actual positive definite even unimodular lattices of rank $24n$, so their critical coefficients are $24b$ and $24a$ for integers $a,b$. Therefore

\[
\boxed{\dim\mathcal W_n
=\frac{3\cdot24a-24b}{2}
=12(3a-b),\qquad
12\mid\dim\mathcal W_n.}
\]

This uniform divisor holds throughout the even-$n$ family, including $n=2$, and is stronger than the target divisor there. It applies to either coherent discrete-torsion choice because their characters agree. A separate reader independently confirmed this arithmetic and the absence of a small-rank exception.

## Final verdict

The full chain now reaches actual strongly rational holomorphic VOAs, their coherent physical character, and the stated spectral class without a circular use of an assumed extension or an assumed ribbon normalization. The stronger divisor $12$ follows as well. The topological, primary-source, positivity, character-normalization, and combined-scope checks have passed; no new numerical test was needed for these exact arguments. The result is ready to freeze for the explicitly bounded quaternion family with even $n\ge2$.

## Saved-file readback

**PASS.** The entire promoted [quaternion fermion sigma comparison](../work/quaternion-fermion-sigma-comparison.md) was read in its saved form. Its opening now states positive even $n$, and the proof explicitly fixes even $n\ge2$, resolving the scope qualification above. The normalized-parity calculation, global String obstruction, all four Spin lifts, full quotient anomaly, actual-extension source chain, complete twisted trace, weight-one algebra and level, and direct uniform divisor $12$ agree with this audit.

The promoted note uses the inverse-shift convention $L-v$ explicitly supported by [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5), whose twisted-module convention and irreducibility statement were independently read. Covariance therefore gives precisely $x\mapsto\sigma x+2v$ as stated. Equation (3) is explicitly an identity of normalized spectral character sums, so its factor $1/2$ does not assert division within an integral homotopy coefficient group. The actual global class supplies integrality separately. The final arithmetic derives $12\mid\dim\mathcal W_n$ directly from the two established lattice coefficients.

No mathematical correction is required. The complete saved theorem passes this final review and may be frozen. The completed cyclic-four and framed proofs were not reopened.

## Level-one consequence readback

**PASS.** The revised opening and divisibility paragraph were checked against the scope and proposition of the frozen [affine-level criterion](../work/voa-route.md#affine-level-criterion). That result applies to an actual strongly rational holomorphic VOA of central charge $24n$ and states $24\mid k\dim V_n$ whenever its weight-one Lie algebra has a simple factor of positive integral affine level $k$.

The constructed $\mathcal W$ has exactly those hypotheses, and the previously audited equality $\mathcal W_1=C_{12n}$ with level one supplies $k=1$. Thus $24\mid\dim\mathcal W_n$ follows for every positive even $n$, for either discrete-torsion choice. The revised text correctly preserves the independent divisor twelve from the character average and attributes the stronger divisor twenty-four to the already proved current theorem. This bounded application introduces no new proof or test obligation; the full comparison and the earlier frozen results remain unchanged.
