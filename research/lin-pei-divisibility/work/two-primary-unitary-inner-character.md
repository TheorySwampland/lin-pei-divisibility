# Two-primary unitary inner character

Status: proved and frozen. Complete author readback and the sole independent whole-proof review passed without correction. All constituent comparison theorems have passed their complete reviews.

The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the universal objective. This theorem concerns a specified class of inner orbifolds and does not assert universal VOA coverage.

## Result

Put \(N=24n\), \(B=V_{D_N^+}\), and \(G=\operatorname{Spin}(2N)\). Write \(\omega\) for the positive volume element, so \(\bar G=G/\langle\omega\rangle\) is the compact inner group acting faithfully on \(B\). Let \(H\leq\bar G\) be a finite two-group with zero full anomaly, and let \(\pi:\widetilde H\to H\) be its full Spin inverse image. Suppose its real vector representation admits an invariant orthogonal complex structure compatible with the specified real orientation. Equivalently, after Spin conjugation,

\[
\widetilde H\leq\widetilde U(N)
=\{(g,z)\in U(N)\times U(1):z^2=\det g\}.
\tag{1}
\]

Let \(t\) be any coherent magnetic trivialization giving an actual strongly rational holomorphic magnetic orbifold \(W_t\). There is a matched String lift \(\ell(t)\) of the vector representation \(\rho:\widetilde H\to G\) such that, for \(R=L_{K(2)}\mathrm{TMF}_{(2)}\),

\[
x_t=\tau_{\widetilde H}e_\sigma(\rho,\ell(t))
\in\pi_{-48n}R,
\qquad
\boxed{\phi_2(x_t)=\Delta^{-2n}Z_{W_t}.}
\tag{2}
\]

The sigma Euler class before the finite-group trace belongs to \(R^{48n}(B\widetilde H)\). In particular,

\[
3\cdot2^{\max(0,2-v_2(n))}\mid\dim(W_t)_n,
\tag{3}
\]

which implies the required \(12/\gcd(12,n)\) divisor. The factor three in (3) holds even when three divides \(n\).

The theorem applies also to every actual strongly rational holomorphic conformal extension of \(B^P\), where \(P\leq\bar G\) is a finite two-group whose full Spin inverse image satisfies (1). The entire \(P\)-anomaly need not vanish for this extension statement.

## Finite envelope and ordinary descent

The projected image of \(\widetilde H\) in \(U(N)\) is a finite two-group. Its complex representation has an orthonormal monomial basis with all nonzero entries of two-power order. One way to see the precise finite-entry assertion is the maximal-torus normalizer theorem: [Broto–Levi–Oliver, Definition 9.1 and Proposition 9.3, pp.388–389](https://msp.org/gt/2007/11-1/gt-v11-n1-p06-p.pdf#page=74), put any finite two-subgroup of \(U(N)\) in a maximal two-toral subgroup. The normalizer is \(T\rtimes S_N\). Modulo \(T[2^\infty]\), its projected finite group is the graph of a cocycle on a two-group \(Q\) with values in \(T/T[2^\infty]\). Multiplication by \(|Q|\) is invertible on this module. Averaging that cocycle therefore makes it a coboundary, and conjugation by an element of \(T\) removes it. Finiteness bounds the remaining torsion phases by one exponent.

Thus, enlarging the exponent if needed, one finite ambient group is

\[
\Gamma=C_{2^a}\wr S_N\leq U(N),\quad a\geq1,
\qquad
E=\{(\gamma,z):z^2=\det\gamma\}\leq G,
\qquad \widetilde H\leq E.
\tag{4}
\]

In particular \(\omega\in E\). The ambient action on \(B\) can be ineffective; retain the actual group labels and pull back the effective twisted categories.

Use the phase band \(\mathscr A=U(1)\otimes_{\mathbb Z}\mathbb Z_{(2)}\). The [ordinary anomaly descent proof](three-primary-anomaly-descent.md) applies with two replacing three. Explicitly, every local two-subgroup is solvable and has its actual crossed category; the full-VOA intertwiner universal property gives the same restriction and conjugation tensorators, including inner-conjugation coherence. The Sylow-cover degree is odd, so its normalized cochain transfer is defined in \(\mathscr A\) and contracts the positive Čech direction. On a finite two-group the kernel of \(U(1)\to\mathscr A\) has vanishing positive cohomology; vacuum rigidification removes its remaining constant automorphisms. Every step of that proof therefore applies, including comparison and coherence degrees. Ineffective labels cause no new step: these categories and all their maps are the pullbacks along the effective-action homomorphisms.

The [compact-fusion anomaly theorem](compact-fusion-anomaly-class.md) gives \(\alpha(B,Q)=\lambda|_Q\) on every two-subgroup \(Q\leq E\). Restriction to a Sylow two-subgroup is injective for ordinary two-local cohomology. Consequently there is one based ambient gerbe comparison

\[
F:\mathcal A^{\mathrm{VOA}}_{E,(2)}
\xrightarrow{\ \simeq\ }\mathcal L_{\lambda,(2)}.
\tag{5}
\]

It is fixed before choosing \(t\) or \(\ell(t)\). This uses no twisted category for the possibly nonsolvable group \(E\). The [unitary-envelope detection theorem](two-primary-wreath-detection.md) also supplies an alternative class test using toral subgroups, but is not needed after compact fusion.

## One actual residual

The [loop-centralizer theorem](spin-loop-centralizer.md) supplies a single conjugation-equivariant comparison from the inverse-inertia lines of \(\lambda\) to actual full-\(B\) implementer lines. Denote it by \(J\). On a logarithm chart it is the basic loop-extension representation, with its multiplication, coherent chart changes, and marked rotation. For commuting toral logarithms \(v,w\), it sends the corner frame to

\[
C_v(w)=e^{-\pi i\langle v,w\rangle}K(w),
\qquad C_v(v)=e^{-2\pi iL_0^v}.
\tag{6}
\]

No centralizer-invariant logarithm is required. The global inverse-inertia equivalence and its operator representation, rather than separately chosen scalar sections, define \(J\).

The inverse-inertia transport of \(F^{-1}\) gives a second comparison with the same implementer lines. For every commuting pair of two-elements \(g,h\in E\), compare the two line maps to obtain \(\xi_g(h)\in\mathscr A\). This construction is independent of a scalar identification of the simple twisted module, since that scalar cancels on its implementer line.

If \(Q\leq C_E(g)\) is any two-subgroup, then \(\langle g\rangle Q\) is a two-group. Its actual category is included in the descent data. Both line maps preserve literal multiplication on \(Q\), the first by transgression of (5) and the second by the loop-centralizer theorem. Thus

\[
\xi_g(hk)=\xi_g(h)\xi_g(k)\quad(h,k\in Q),
\qquad
\xi_{xgx^{-1}}(xhx^{-1})=\xi_g(h)\quad(x\in E).
\tag{7}
\]

The second equality uses ambient naturality of both comparisons. This is a statement about nonzero one-dimensional operator lines, even if their graded traces vanish.

For \(A=\langle g,h\rangle\), simultaneous diagonalization in \(U(N)\) places its Spin lift in a maximal torus. The [toral carry theorem](toral-lattice-carry-comparison.md) supplies a monoidal comparison
\(E_A:\mathcal L_\lambda|_A\to\mathcal A^{\mathrm{VOA}}_A\)
whose commuting-line map is precisely \(J|_A\). The difference between \(E_A\) and \(F^{-1}|_A\) is a gerbe automorphism represented by a two-cocycle \(\gamma_A\). The crossed braiding identifies the implementer line with the ratio of the two fusion lines, giving

\[
\xi_g(h)=\frac{\gamma_A(h,g)}{\gamma_A(g,h)},
\qquad
\xi_g(g)=1,
\qquad
\xi_g(h)\xi_h(g)=1.
\tag{8}
\]

This also proves the identities on every zero-trace pair. The local \(E_A\) are used to establish (8); they are not assumed to glue into a global multiplicative comparison.

## Global phase normalization

Every value of \(\xi_g(h)\) has two-power order by (7). The [two-primary wreath transgression theorem](wreath-two-primary-transgression.md), including its actual determinant-cover case, applies to (7)–(8). It produces a global two-cocycle class \(\beta\in H^2(E;U(1))\), among the eight stated transgression families, whose localized commutator equals \(\xi\). Modify (5) by the gerbe automorphism whose inverse-inertia map multiplies the residual by \(\xi^{-1}\). All eight transgression families take sign values, so this is the same commutator family as that of \(\beta\). Denote the resulting comparison by \(F'\). Then

\[
\xi'_g(h)=1
\quad\text{for every commuting pair of two-elements in }E.
\tag{9}
\]

The based localization equivalence lifts \(F'|_{\widetilde H}\), with its coherences, back to the actual \(U(1)\)-banded gerbes. Its residual on a finite two-centralizer is an actual character with two-power image. Localization is injective on such roots of unity, so (9) holds literally there. This is a single global adjustment made before selecting a magnetic trivialization; no independent correction is made at each pair.

Now start with the supplied \(t\), inflate it to \(\widetilde H\), and transport it through \(F'\). The resulting nullhomotopy of \(\lambda|_{B\widetilde H}\) is the String lift \(\ell(t)\). With the fixed real sigma convention,

\[
\ell(t+b)=\ell(t)-\pi^*b,
\qquad b\in H^2(H;U(1))\cong H^3(BH;\mathbb Z).
\tag{10}
\]

Positive-degree real cohomology of a finite group vanishes, so the specified topological lift has the relevant unique flat differential refinement. Neither (5) alone nor equality of anomaly classes would have determined the normalization in (9).

## Quotient-descent compatibility

Fix a commuting pair \(g,h\in\widetilde H\), and put

\[
A=\langle g,h,\omega\rangle,
\qquad \bar A=A/\langle\omega\rangle\leq H.
\tag{11}
\]

A maximal Spin torus containing \(g,h\) contains the whole center, hence also \(\omega\); therefore \(A\) is toral. It is the full preimage of \(\bar A\) within that torus.

Use on \(A\) the explicit comparison \(E_A\) defined by one integral polarization of \(L=D_N^+\). The [four-lift theorem](semispin-four-lift-comparison.md) proves that this comparison is the literal restriction from the \(L\)-carry quotient model to the \(D_N\)-carry Spin model. It includes the actual right lattice translations and all ineffective labels. Thus it transports \(t|_{\bar A}\) through precisely the quotient descent used in that theorem.

Compare \((F')^{-1}|_A\) with \(E_A\). Their difference is a two-cocycle \(c_A\). Equation (9) gives its trivial commutator on every pair of \(A\). For a finite abelian group and a divisible phase band,

\[
H^2(A;U(1))\cong\operatorname{Hom}(\Lambda^2A,U(1)),
\qquad
\frac{c_A(h,g)}{c_A(g,h)}=1
\ \Longrightarrow\ c_A=\delta r_A.
\tag{12}
\]

The same statement first holds in \(\mathscr A\), then in \(U(1)\) by the positive-degree localization isomorphism. The one-cochain \(r_A\) supplies a monoidal natural isomorphism between the two comparisons. Transporting the inflated \(t|_{\bar A}\) therefore gives the same String-lift class and the same trivialized commuting-line evaluation. Indeed \(\delta r_A(h,g)=\delta r_A(g,h)\) when \(gh=hg\), so the scalar change cancels on that line.

It is unnecessary for \(r_A\) to descend to \(\bar A\) or to equal one on \(\omega\). Even such a component cancels between the two commuting orders. Hence no kernel-row character or additional bicharacter is left in the four lift choices. This proves exactly the global compatibility hypothesis of the four-lift theorem for the single String lift \(\ell(t)\).

## Character and divisor

Apply the [integral Spin sigma comparison](unitary-spin-sigma-comparison.md) and the [four-lift identity](semispin-four-lift-comparison.md) with this matched lift. Every liftable commuting pair downstairs has four commuting lifts upstairs, and their sum is twice its actual bosonic trace times \(\eta^{-2N}\). Every nonliftable pair has zero actual bosonic trace by the [Semispin vanishing theorem](semispin-omitted-holonomy.md). Since \(\widetilde H\) is a two-group, its height-two character formula sees all commuting pairs. Therefore

\[
\begin{aligned}
\phi_2\!\left(\tau_{\widetilde H}e_\sigma(\rho,\ell(t))\right)
&=\frac1{2|H|}\sum_{[g,h]=1}E_{\ell(t)}(g,h)\\
&=\frac{\eta^{-2N}}{|H|}
\sum_{\bar g\bar h=\bar h\bar g}T_t(\bar g,\bar h)
=\Delta^{-2n}Z_{W_t}.
\end{aligned}
\tag{13}
\]

The denominator is in the character formula for an integral finite-group trace. No integral homotopy class is divided by two. The spectral-to-algebraic comparison retains the actual Thom lines at zeros, so zero terms in (13) introduce no missing phase condition.

The [exact height-two edge image](tmf-k2-character-obstruction.md) in this degree is

\[
\Delta^{-2n}\left(A_n\mathbb Z_2+j\mathbb Z_2[[j]]\right),
\qquad A_n=2^{\max(0,2-v_2(n))}.
\tag{14}
\]

Write \(Z_{W_t}=\sum b_sj^s\in\mathbb Z[j]\). The [constant normalization](tmf-character-normalization.md#exact-image-criterion) gives \(b_0\equiv\dim(W_t)_n\pmod{24}\). Equations (13)–(14) imply \(A_n\mid\dim(W_t)_n\).

Independently, the [finite-group elliptic congruence](finite-group-elliptic-congruence.md) gives

\[
|H|\dim(W_t)_n\equiv\dim B_n\pmod3.
\tag{15}
\]

The lattice Cartan theorem gives \(24\mid\dim B_n\), and \(|H|\) is a unit modulo three. Thus \(3\mid\dim(W_t)_n\) for every \(n\), proving (3).

Finally let \(P\) be as in the extension statement. Solvable fixed-point regularity makes \(B^P\) strongly rational. The reviewed [actual extension classification](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#residual-magnetic-normalization) identifies any supplied holomorphic conformal extension with a coherent magnetic orbifold by a subgroup \(H\leq P\), with trivial restricted anomaly. Its full Spin inverse image is a subgroup of that of \(P\), so inherits (1). The result just proved therefore applies to this actual extension.

## Scope and review

The theorem requires the global complex structure only to obtain one unitary monomial envelope with the proved phase-normalization theorem. The compact anomaly identity, loop-centralizer construction, commuting-pair sigma comparison, and four-lift calculation individually have wider scope. An arbitrary finite two-subgroup of Spin need not have that complex structure; neither a local toral description nor the existence of a String lift supplies it. No arbitrary lattice action or arbitrary holomorphic VOA is claimed to be covered.

Complete author readback passed the entire saved argument and all fifteen numbered displays, including the finite-envelope construction, two-local descent with ineffective labels, the actual noncommuting centralizer law, global cocycle adjustment, quotient descent, normalization, coefficient image, and extension scope. The sole independent reviewer read the entire saved file and all fifteen displays, checked each of these steps and the primary finite-envelope source, and returned **PASS** without correction. The proof is frozen. The new assembly point is (12): a vanishing global residual identifies the specified toral quotient descent up to a monoidal natural isomorphism, including the central kernel. Every constituent theorem is reused with its frozen scope.
