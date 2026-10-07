# Two-primary inner character

Status: proved and frozen. Complete author readback and the sole independent whole-proof review passed without mathematical correction. The compact comparison and all constituent operator, quotient, and spectral theorems have passed their complete reviews. This note removes the invariant-complex-structure hypothesis from the [unitary-inner theorem](two-primary-unitary-inner-character.md).

The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) specify the universal objective. The theorem below concerns inner actions on a particular lattice seed and a proved frame-preserving reduction; it supplies no presentation of an arbitrary holomorphic VOA.

## Result

Put \(N=24n\), \(B=V_{D_N^+}\), and \(G=\operatorname{Spin}(2N)\). Let \(\omega\) be the positive Clifford volume, so \(\bar G=G/\langle\omega\rangle\) is the faithful compact inner group of \(B\). Let \(H\leq\bar G\) be any finite two-group with trivial full anomaly, and let \(t\) be a coherent magnetic trivialization giving an actual strongly rational holomorphic magnetic orbifold \(W_t\). Write \(\pi:\widetilde H\to H\) for the full Spin inverse image, and \(\rho:\widetilde H\to G\) for its vector representation.

There is a matched String lift \(\ell(t)\) for which, with \(R=L_{K(2)}\mathrm{TMF}_{(2)}\),

\[
x_t=\tau_{\widetilde H}e_\sigma(\rho,\ell(t))
\in\pi_{-48n}R,
\qquad
\boxed{\phi_2(x_t)=\Delta^{-2n}Z_{W_t}.}
\tag{1}
\]

No invariant complex structure on \(\rho\) is required. Consequently

\[
\boxed{3\cdot2^{\max(0,2-v_2(n))}\mid\dim(W_t)_n.}
\tag{2}
\]

This implies the fixed Lin–Pei divisor, and retains the factor three even when \(3\mid n\). The conclusion applies to every actual strongly rational holomorphic conformal extension of \(B^P\), for any finite two-group \(P\leq\bar G\), without assuming that the whole \(P\)-anomaly vanishes.

It also applies to every actual strongly rational holomorphic conformal extension of \(V^K\), where \(V\) is any strongly rational holomorphic framed VOA of central charge \(24n\), and \(K\) is any finite two-group preserving its frame as a set. Such an endpoint need not itself be framed.

## Compact comparison and actual residual

The [compact anomaly-class theorem](compact-fusion-anomaly-class.md) proves \(\alpha(B,Q)=\lambda|_Q\) for every finite two-subgroup \(Q\leq G\), including the ineffective labels of the Spin action. The stronger [compact comparison theorem](compact-fusion-anomaly-comparison.md) constructs one comparison

\[
F:\mathcal A^{\mathrm{VOA}}_{(2)}\simeq\mathcal L_{\lambda,(2)}
\tag{3}
\]

on the compact two-local model. Its restrictions to the actual finite-subgroup gerbes are coherent under subgroup restriction and the selected linking morphisms, and their commuting-line maps are natural under every actual conjugation in \(G\). This is the precise naturality used here. The proof does not require a full higher coherent comparison for the discrete group \(G^\delta\). Its coefficient band is \(\mathscr A=U(1)\otimes\mathbb Z_{(2)}\), with vacuum rigidification. Fix (3) before choosing \(H\), \(t\), or a String lift.

The [loop-centralizer theorem](spin-loop-centralizer.md) independently gives a single conjugation-equivariant comparison \(J\) from inverse-inertia lines of the basic Spin gerbe to the actual full-\(B\) implementer lines. It preserves literal multiplication, logarithm-chart transitions, and marked rotation. On a toral logarithm chart its operator is

\[
C_v(w)=e^{-\pi i\langle v,w\rangle}K(w),
\qquad C_v(v)=e^{-2\pi iL_0^v}.
\tag{4}
\]

Compare \(J\) with the inverse-inertia transport of \(F^{-1}\). This gives a scalar \(\xi_g(h)\in\mathscr A\) for every commuting pair of two-elements \(g,h\in G\). Scalar choices identifying a simple twisted object with its Li realization cancel in its implementer line. Restriction coherence makes this one family on all finite two-subgroups.

If \(Q\leq C_G(g)\) is a finite two-group, then \(\langle g\rangle Q\) is a finite two-group. Both comparisons preserve its actual implementer multiplication. Hence the residual is a character on \(Q\). The conjugation naturality of (3) and of \(J\) gives

\[
\xi_g(hk)=\xi_g(h)\xi_g(k)\quad(h,k\in Q),
\qquad
\xi_{xgx^{-1}}(xhx^{-1})=\xi_g(h)\quad(x\in G).
\tag{5}
\]

These are equalities of nonzero operator-line maps, including when their graded traces vanish.

Any commuting pair in simply connected compact \(G\) is contained in a maximal torus, since each element has connected centralizer. For \(A=\langle g,h\rangle\), choose such a torus and use the actual monoidal comparison \(E_A\) of the [toral carry theorem](toral-lattice-carry-comparison.md). Its commuting-line map is \(J|_A\). The difference between \(E_A\) and \(F^{-1}|_A\) is an ordinary gerbe automorphism with a two-cocycle \(\gamma_A\). Crossed braiding identifies the implementer line with the ratio of the fusion lines, so

\[
\xi_g(h)=\frac{\gamma_A(h,g)}{\gamma_A(g,h)},
\qquad \xi_g(g)=1,
\qquad \xi_g(h)\xi_h(g)=1.
\tag{6}
\]

The local toral comparisons are used only to establish these line identities. A global polarization, or a gluing of the \(E_A\), is not assumed.

## Removal of the residual

Equations (5)–(6) verify all hypotheses of the residual argument in the compact comparison theorem. To exhibit its exact finite use, let \(\operatorname{ord}(h)=2^k\), choose a maximal torus containing \(g,h\), and take a two-power-torsion root \(g'\) in it with \((g')^{2^k}=g\). The subgroup \(\langle g',h\rangle\) is finite abelian. Its single comparison restricts to that already used on \(\langle g,h\rangle\). Character multiplication and alternation give

\[
\xi_g(h)
=\xi_{g'}(h)^{2^k}
=\xi_{g'}(h^{2^k})=1.
\tag{7}
\]

Thus no cocycle adjustment on a finite monomial envelope is needed. The availability of the same compact comparison on the finite enlargement is essential; (7) would not follow from separately chosen comparisons at different torus levels.

On \(\widetilde H\), the based localization equivalence lifts (3), including its comparison coherences, to actual \(U(1)\)-banded gerbes. The resulting residual is an actual character on each finite two-centralizer, so takes two-power-root values. Localization is injective on those roots, and (7) consequently holds literally before localization as well.

Inflate the supplied \(t\) to \(\widetilde H\) and transport it through this comparison. Its nullhomotopy of \(\lambda\) defines \(\ell(t)\). In the fixed real sigma convention its change under a coherent magnetic change is

\[
\ell(t+b)=\ell(t)-\pi^*b,
\qquad b\in H^2(H;U(1))\cong H^3(BH;\mathbb Z).
\tag{8}
\]

Positive-degree real cohomology of a finite group vanishes, giving the relevant flat differential refinement for this topological trivialization. This construction retains the specified magnetic choice; it does not select an unrelated String structure merely from \(\lambda|_{\widetilde H}=0\).

## Quotient descent

For a commuting pair \(g,h\in\widetilde H\), put \(A=\langle g,h,\omega\rangle\) and \(\bar A=A/\langle\omega\rangle\leq H\). The center of \(G\) lies in every maximal torus, so a torus containing \(g,h\) also contains \(A\). It provides an oriented complex polarization on this particular subgroup.

Use the comparison \(E_A\) defined with a single integral polarization of \(L=D_N^+\). The [four-lift theorem](semispin-four-lift-comparison.md) identifies it with the literal restriction of the quotient \(L\)-carry model to the Spin \(D_N\)-carry model, retaining the right lattice translations and ineffective labels. Compare it with \(F^{-1}|_A\). Their difference \(c_A\) is a two-cocycle, and (7) says that its commutator is trivial on every pair of \(A\). Since \(A\) is finite abelian and the phase band is divisible,

\[
H^2(A;U(1))\cong\operatorname{Hom}(\Lambda^2 A,U(1)),
\qquad c_A=\delta r_A.
\tag{9}
\]

The statement first holds in \(\mathscr A\) and returns to \(U(1)\) by the same positive-degree localization equivalence. The monoidal natural isomorphism supplied by \(r_A\) identifies the transported inflated \(t|_{\bar A}\), its String-lift class, and its trivialized commuting-line values with those in the four-lift theorem. Indeed a coboundary has equal values on \((g,h)\) and \((h,g)\). The one-cochain need not descend to \(\bar A\) or take value one on \(\omega\); its contribution cancels in either order. This proves the quotient-compatibility premise for the single \(\ell(t)\), including the kernel rows and zero-trace cases.

## Integral character and arithmetic

The [integral real Spin sigma comparison](unitary-spin-sigma-comparison.md) applies to the representation with its specified String lift, without a global complex structure. Its toral descriptions compute the same real Thom section, including its values at zeros. For each liftable commuting pair in \(H\), the four-lift theorem now sums the four upstairs Euler-character terms to twice the actual normalized bosonic trace, with the common factor \(\eta^{-2N}\). For a nonliftable pair the actual trace is identically zero by the [Semispin vanishing theorem](semispin-omitted-holonomy.md).

All elements of \(\widetilde H\) have two-power order. Its height-two finite-group trace therefore sums over all commuting pairs, giving

\[
\begin{aligned}
\phi_2\!\left(\tau_{\widetilde H}e_\sigma(\rho,\ell(t))\right)
&=\frac{1}{2|H|}\sum_{[g,h]=1}E_{\ell(t)}(g,h)\\
&=\frac{\eta^{-2N}}{|H|}
  \sum_{\bar g\bar h=\bar h\bar g}T_t(\bar g,\bar h)\\
&=\Delta^{-2n}Z_{W_t}.
\end{aligned}
\tag{10}
\]

The trace acts on the integral class \(e_\sigma\in R^{48n}(B\widetilde H)\). The denominator in its character formula does not divide an integral homotopy class by two. Equation (10) proves (1).

The [exact coefficient image](tmf-k2-character-obstruction.md) in this degree is

\[
\Delta^{-2n}\left(A_n\mathbb Z_2+j\mathbb Z_2[[j]]\right),
\qquad A_n=2^{\max(0,2-v_2(n))}.
\tag{11}
\]

Writing \(Z_{W_t}=\sum_s b_sj^s\in\mathbb Z[j]\), the [constant-coefficient normalization](tmf-character-normalization.md#exact-image-criterion) gives \(b_0\equiv\dim(W_t)_n\pmod{24}\). Thus (10)–(11) prove \(A_n\mid\dim(W_t)_n\). Independently, the [finite-group elliptic congruence](finite-group-elliptic-congruence.md) gives

\[
|H|\dim(W_t)_n\equiv\dim B_n\pmod3.
\tag{12}
\]

The lattice Cartan theorem gives \(24\mid\dim B_n\), and \(|H|\) is prime to three. This proves the additional factor three for every \(n\), and hence (2).

For the extension statement, solvable fixed-point regularity makes \(B^P\) strongly rational. The reviewed [actual extension classification](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#residual-magnetic-normalization) identifies every supplied holomorphic conformal extension with an actual coherent magnetic orbifold by a subgroup \(H\leq P\) whose restricted anomaly vanishes. The preceding argument applies with no further representation hypothesis.

Finally, the [frame-normalizer common-base theorem](frame-normalizer-lift.md#common-base-corollary) gives exactly such a presentation for every extension of \(V^K\) in the stated frame-preserving two-group range. It constructs the actual common algebra \(B^G=V_C^K\) for a finite inner two-group \(G\), then uses the extension algebra to identify the supplied endpoint as a coherent magnetic \(H\)-orbifold. It assumes neither trivial anomaly for all of \(G\) nor preservation of a frame by the endpoint. Applying (2) proves the framed-input corollary.

## Scope and review

This proof removes the global polarization boundary for finite two-group inner actions on \(B\). It also closes the arithmetic step of the supplied frame-normalizer reduction, including unframed endpoints. General lattice actions, arbitrary finite groups, and arbitrary holomorphic input VOAs remain outside the theorem. The explicit [polarization obstruction](inner-polarization-boundary.md) remains valid as a statement about invariant complex structures and the specified tensor comparisons.

Complete author readback passed the entire saved proof and all twelve numbered displays, including the compact comparison scope, actual noncommuting centralizer law, toral fusion alternation, finite-root enlargement, return to physical phases, specified String change, quotient and kernel compatibility, integral averaging, coefficient image, and both actual extension corollaries. The sole independent reviewer read the complete saved proof and all twelve displays and passed each of these steps without mathematical correction, including the actual frame-normalizer corollary and the precise restricted coherence needed for (7). The proof is frozen. Frozen constituent results are used with their stated scopes; the new step is the use of one compact comparison on every finite root enlargement, followed by the actual quotient-descent argument.
