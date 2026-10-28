# Residue transfer for a single cyclic orbifold

## Result

Let \(W\) be a strongly rational holomorphic complex VOA of central charge \(24n\), and let \(g\) have prime order \(p=2\) or \(3\), type zero, and the usual cyclic-orbifold positivity hypotheses. Let \(W'\) be its actual holomorphic cyclic orbifold. Put

\[
D=\dim W_n,\qquad D'=\dim W'_n,
\]

and let \(u\) be the dimension of a nontrivial \(g\)-eigenspace in \(W_n\). For order three, the two such dimensions agree by the invariant bilinear pairing. Then

\[
\boxed{D'\equiv pD-(p^2-1)u\pmod{24}.}
\tag{1}
\]

This controls an actual orbifold step at unchanged central charge. It eliminates the twisted critical multiplicity from the residue calculation while retaining the actual twisted modules in the construction and proof.

Combining (1) with the [finite integral current identity](ternary-fusion-integrality.md#a-finite-integral-current-operation) gives a new preservation theorem:

\[
\boxed{
\begin{gathered}
g=\exp(2\pi i h_0/p),\quad h\in W_1,
\quad h_0\text{ semisimple with integral spectrum},\\
p\in\{2,3\},\quad g\text{ of type zero},\quad
12\mid nD
\end{gathered}
\quad\Longrightarrow\quad12\mid nD'.
}
\tag{2}
\]

No unitarity is used. In particular, Lin–Pei is invariant along actual inner two-neighbor and inner three-neighbor edges, where both directions have this current realization. Additional finite-group conditions below prove preservation for some outer symmetries as well.

These are author derivations awaiting independent review. They exclude broad actual construction mechanisms from creating a first counterexample; the universal target remains unresolved.

## Fixed-center character formula

The cyclic orbifold used here is the genuine extension supplied by van Ekeren–Möller–Scheithauer, [arXiv:1507.08142v3, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3). All twisted modules and their integral-weight projections are those of that construction. Positivity may be checked directly for a proposed action or supplied by the accepted fixed-base results. The [holomorphic-completion theorem](../../lin-pei-divisibility-2/work/holomorphic-completion-cft.md) is retained in its stated scope.

For order two, write

\[
a=\dim W_n^{g=1},\qquad u=\dim W_n^{g=-1},
\qquad t=\dim W(g)_n.
\]

Then \(D=a+u\) and \(D'=a+t\). The [integral two-cusp lemma](residual-mirror-realization.md#integral-two-cusp-congruence), applied to the actual twining character and its \(S\)-transformed twisted character, gives

\[
t\equiv a-u=D-2u\pmod{24}.
\]

Thus

\[
\boxed{D'\equiv2D-3u\pmod{24}.}
\tag{3}
\]

For order three, let \(a\) be the fixed critical dimension and \(u\) the dimension of either nontrivial eigenspace. The two twisted modules are contragredient and have equal critical dimension \(t\). Hence

\[
D=a+2u,
\qquad D'=a+2t.
\]

The [order-three derivation](order-three-residue-transfer.md) uses

\[
t_3(\tau)=\left(\frac{\eta(\tau)}{\eta(3\tau)}\right)^{12},
\qquad t_3(-1/\tau)=\frac{3^6}{t_3(\tau/3)}.
\]

Integral expansions at both cusps give \(t\equiv a-u=D-3u\pmod{12}\). Multiplying this congruence by two in the actual orbifold sum yields

\[
\boxed{D'\equiv3D-8u\pmod{24}.}
\tag{4}
\]

The order-three twining character has integral coefficients because the invariant bilinear form pairs the \(\zeta_3\) and \(\zeta_3^2\) eigenspaces in every grade. The companion note supplies the full cusp argument and normalization. Neither formula treats a modular invariant as a VOA.

Assume the old endpoint satisfies Lin–Pei. Formula (3) shows that its ternary component transfers automatically and that its remaining dyadic component is exactly

\[
2^{\max(0,2-v_2(n))}\mid u.
\tag{5}
\]

Formula (4) transfers the dyadic component automatically; if \(3\nmid n\), the remaining condition is exactly

\[
3\mid u.
\tag{6}
\]

Thus the same-prime question is a finite representation-theoretic question in the original critical space.

Without assuming the old target, the exact endpoint criteria are

\[
p=2:\quad
12\mid nD'\ \Longleftrightarrow\
3\mid nD\ \text{ and }\ 4\mid n(2D+u),
\]

\[
p=3:\quad
12\mid nD'\ \Longleftrightarrow\
4\mid nD\ \text{ and }\ 3\mid nu.
\]

## Inner current preservation

Suppose \(h\in W_1\) has semisimple integral zero-mode spectrum, and write its operational current norm as

\[
\kappa(h,h)\mathbf1=h_1h,
\qquad \kappa(h,h)=2M.
\]

Krauel–Mason, [arXiv:1103.0994v1, Theorem 2 and Proposition 2.1](https://arxiv.org/html/1103.0994v1), gives \(M\in\mathbb Z\) under these hypotheses. Put

\[
T=\operatorname{Tr}_{W_n}\binom{h_0}{2},
\qquad
\Sigma_n=\sum_{s=1}^{n}\sigma_1(s)\dim W_{n-s}.
\]

The current branch proves the complete identity

\[
\boxed{T+2M\Sigma_n=\frac{MD}{12}\in\mathbb Z.}
\tag{7}
\]

It uses the actual integer-spectrum operator \(\binom{h_0}{2}\) and the full lower-grade current contact. This note uses that result without changing its normalization or re-auditing its proof.

Let \(a_\ell\) be the multiplicity of the integer charge \(\ell\) in \(W_n\). The zero mode \(h_0\) is skew-adjoint for the normalized invariant bilinear form, so \(a_\ell=a_{-\ell}\). Consequently

\[
T=\sum_{\ell>0}\ell^2a_\ell.
\tag{8}
\]

Li's actual shifted module, in the notation of Krauel–Mason's conformal-field formula and Theorem 3, has energy

\[
L_0^{(g)}=L_0\pm\frac{h_0}{p}+\frac{M}{p^2}.
\tag{9}
\]

The sign depends on whether one chooses \(g\) or \(g^{-1}\), and does not affect the argument. Since every old energy and charge is integral, the cyclic type is

\[
p^2\rho_g\equiv M\pmod p.
\tag{10}
\]

Here the construction is used in its actual ordinary twisted-module scope; one is not declaring a weak shifted module ordinary by fiat. In particular, type zero gives \(p\mid M\).

For \(p=2\),

\[
u=2\sum_{\ell>0,\ \ell\ \mathrm{odd}}a_\ell,
\qquad
\frac u2\equiv T\pmod2.
\tag{11}
\]

If \(n\) is odd, the old Lin–Pei condition gives \(4\mid D\), while type zero gives \(2\mid M\). Thus the integer \(MD/12\) is even. Equation (7) gives \(T\equiv0\pmod2\), so \(4\mid u\), exactly (5). If \(n\equiv2\pmod4\), the pairing in (11) already gives the required evenness. If \(4\mid n\), no dyadic condition remains. The ternary component transfers by (3).

For \(p=3\), each pair of charges \(\ell,-\ell\), with \(3\nmid\ell\), contributes one vector to either nontrivial eigenspace. Hence

\[
u=\sum_{\ell>0,\ 3\nmid\ell}a_\ell,
\qquad u\equiv T\pmod3.
\tag{12}
\]

If \(3\nmid n\), the old target gives \(3\mid D\), and type zero gives \(3\mid M\). The integer \(MD/12\) is then divisible by three. Equation (7) implies \(3\mid T\), hence \(3\mid u\), proving (6). If \(3\mid n\), this component is vacuous. Formula (4) transfers the dyadic component. This proves (2).

There is also an unconditional ternary refinement. Write \(M=3s\). Multiplying (7) by four gives

\[
4T=sD-24s\Sigma_n.
\]

Together with (12) and (4), this yields

\[
\boxed{u\equiv sD\pmod3,
\qquad D'\equiv sD\pmod3.}
\tag{15}
\]

This does not assume the old endpoint satisfies Lin–Pei. It retains the same actual ordinary-module and type-zero extension hypotheses.

### Exact neighbor scope

Möller–Rayhaun, [arXiv:2410.18166v2, Proposition 8.6 and Section 8.3](https://arxiv.org/html/2410.18166v2), identifies the two automorphisms of an actual inner prime-neighbor pair with current exponentials on both endpoints. After multiplying the logarithm by \(p\), the zero-mode charges are integral. Therefore (2) applies in both directions for \(p=2,3\), giving Lin–Pei invariance along those edges and any finite chain of them.

The same source distinguishes these current exponentials from a claim that every abstract element of \(\operatorname{Inn}(W)\) can always be conjugated into a torus without further hypotheses. No such extra statement, factorization of an arbitrary composite orbifold, or connectivity of all holomorphic VOAs is assumed here.

### Two-way norm consequence

Assume an actual type-zero order-\(p\) cyclic neighbor \(W'\) is eligible, and that both its forward action on \(W\) and its inverse dual action on \(W'\) have the current presentations used above. In particular, both applications of the residue formula retain the actual ordinary twisted modules and the required extension hypotheses. Write their norm indices as

\[
M=\frac{\kappa(h,h)}2,
\qquad M'=\frac{\kappa(h',h')}2.
\]

No Lin–Pei assumption on either endpoint is made in this subsection.

For \(p=3\), put \(M=3s\), \(M'=3s'\). Applying (15) in both directions gives

\[
D'\equiv sD\pmod3,
\qquad D\equiv s'D'\pmod3.
\]

Consequently

\[
\boxed{9\mid M\quad\Longrightarrow\quad3\mid D\text{ and }3\mid D'.}
\tag{16}
\]

The first implication gives \(D'\equiv0\); the actual inverse gives \(D\equiv0\). This holds for every \(n\), and is stronger than the ternary target when \(3\mid n\).

For \(p=2\), charge pairing makes \(u\) even. Formula (3) therefore makes \(D'\) even, and the inverse action makes \(D\) even. There is also a precise refinement. Put \(M=2t\). Multiplying (7) by six gives

\[
6T=tD-24t\Sigma_n.
\]

Since \(u\equiv2T\pmod4\), this proves

\[
u\equiv tD\pmod4,
\qquad
\boxed{D'\equiv(2+t)D\pmod4.}
\tag{17}
\]

Here \(tD\) is even, so \((2+t)D\equiv(2-t)D\pmod4\) as well. If \(4\mid M\), then \(t\) and \(D\) are even, so (17) gives \(4\mid D'\). The inverse version of (17) then gives \(4\mid D\). Thus

\[
\boxed{
2\mid D,D'\text{ for every such two-way order-two neighbor},
\qquad
4\mid M\quad\Longrightarrow\quad4\mid D,D'.
}
\tag{18}
\]

These conclusions require an actual inverse current action. A forward type-zero action alone supplies \(D'\equiv0\pmod3\) under \(9\mid M\), or evenness of \(D'\) in the involution case; it does not by itself justify the corresponding conclusion for \(D\).

### Lattice isotropy and the missing realization

Let \(\mathfrak h\) be a toral current space, and suppose its full integral-charge group

\[
\Lambda=\{h\in\mathfrak h:h_0\text{ has integral spectrum on }W\}
\]

is a free lattice of rank at least three. Put \(q(h)=\kappa(h,h)/2\in\mathbb Z\). Using the full group is essential: for \(h\in\Lambda\),

\[
\exp(2\pi i h_0/p)=1
\quad\Longleftrightarrow\quad h\in p\Lambda.
\tag{19}
\]

An arbitrary smaller lattice must instead be assumed saturated at \(p\) in the full integral-charge group before primitivity modulo \(p\) has this consequence.

If \(q(\Lambda)\subset3\mathbb Z\), then \(Q=q/3\) is an integral quadratic form. Its reduction on \(\Lambda/3\Lambda\) has a nonzero isotropic vector in rank at least three. To see this without a nondegeneracy assumption, diagonalize over \(\mathbb F_3\). A zero diagonal coefficient supplies such a vector. Otherwise the coefficients are \(1\) and \(-1\): opposite signs give a two-coordinate zero, while three equal signs give a three-coordinate zero. A lift therefore satisfies

\[
h\notin3\Lambda,
\qquad q(h)\in9\mathbb Z.
\tag{20}
\]

Similarly, if \(q(\Lambda)\subset2\mathbb Z\), reduce the integral quadratic form \(Q=q/2\) modulo two. Any quadratic form in at least three variables over \(\mathbb F_2\) has a nonzero zero. For a direct proof, take three independent vectors. If one has \(Q=0\), the claim is proved. If all have \(Q=1\), a pair sum with \(Q=0\) proves it; otherwise all three pairwise polar values are one, and the sum of the three vectors has \(Q=0\). Thus there is a lift with

\[
h\notin2\Lambda,
\qquad q(h)\in4\mathbb Z.
\tag{21}
\]

Equations (19)–(21) provide a nontrivial current automorphism of the required prime order and the norm divisibility needed for (16) or (18). In the ordinary twisted-module setting above, the action has type zero. They do **not** by themselves provide an eligible two-way neighbor.

The exact remaining VOA hypothesis is that at least one resulting action admits an eligible strongly rational holomorphic CFT-type cyclic orbifold whose inverse dual action has an integral current-exponential presentation. Strict positivity of the actual nontrivial twisted sectors, together with the applicable inner-neighbor identification, is a sufficient way to supply this hypothesis. Neither positivity nor eligible neighbor existence follows from the finite-field isotropy calculation. The accepted completion theorem remains available under its own paired-endpoint hypotheses; no additional zero-weight-support premise is introduced here.

Consequently, rank at least three plus \(q(\Lambda)\subset3\mathbb Z\) conditionally forces \(3\mid D\) once such a neighbor for (20) is supplied. Rank at least three plus \(q(\Lambda)\subset2\mathbb Z\) conditionally forces \(4\mid D\) once such a neighbor for (21) is supplied. Without that realization input, these are arithmetic candidate actions and conditional divisibility statements, not a general Lin–Pei theorem.

## Finite symmetry without a current

The residue formulas also give preservation criteria for actual finite symmetries not supplied by a weight-one current.

### Critical spin obstruction

Suppose the old target holds and \(n\) is odd. The order-two transfer condition is \(4\mid u\), which has an exact interpretation for the actual orthogonal representation on \(W_n\): the involution must admit an order-dividing-two lift to the complex spin group.

Indeed, its determinant is \((-1)^u\). If \(u\) is even, a lift is the Clifford product of an orthonormal basis for its negative eigenspace, and its square is

\[
(-1)^{u(u-1)/2}=(-1)^{u/2}.
\]

Both lifts have this square. Thus an order-dividing-two lift exists exactly when \(4\mid u\). When \(n\equiv2\pmod4\), the weaker transfer condition is just determinant one. This identifies the relevant obstruction in an actual finite-dimensional representation; it does not assert that the vanishing of the original cyclic \(H^3\)-anomaly automatically supplies this spin lift.

### Central commutator

For an involution, suppose \(g\) belongs to the derived subgroup of an actual subgroup \(K\le C_{\operatorname{Aut}(W)}(g)\). The determinant of \(K\) on \(W_n^{-}\) is a one-dimensional character, so it is trivial on \(g\). Since \(g\) acts there as \(-I\),

\[
(-1)^u=1.
\]

Thus \(u\) is even. This supplies the complete dyadic condition when \(n\) is even, but supplies only half the required information when \(n\) is odd.

For order three, the analogous determinant on the \(\zeta_3\)-eigenspace gives \(\zeta_3^u=1\), hence \(3\mid u\). The [companion note](order-three-residue-transfer.md) proves the resulting full preservation theorem, including central extraspecial-three-group applications. No unitary representation is required.

### Quaternion subgroup

For an involution, assume there are actual VOA automorphisms \(a,b\) satisfying

\[
a^2=b^2=g,
\qquad ab=gba.
\tag{13}
\]

Thus \(g\) is the central involution of a quaternion subgroup. Then \(4\mid u\) in every grade.

Here is a direct proof using the original symmetric invariant form. Its restriction to \(E=W_n^{-}\) is nondegenerate and preserved by \(a,b\). On \(E\), the two operators obey \(a^2=b^2=-I\) and anticommute. The \(i\) and \(-i\) eigenspaces of \(a\) are paired nondegenerately by the symmetric form, so each has dimension \(u/2\). The operator \(b\) exchanges them. On the \(i\)-eigenspace define

\[
\beta(x,y)=B(x,by).
\]

Since \(b\) is orthogonal and \(b^{-1}=-b\), this is a nondegenerate alternating form. Its dimension \(u/2\) is even. Therefore \(4\mid u\), as claimed. By (3), type-zero orbifolding at such an involution preserves Lin–Pei whenever the original endpoint satisfies it, for every \(n\).

The ordinary determinant argument alone cannot replace this step: the standard two-dimensional orthogonal representation of the dihedral group of order eight has its central commutator acting as \(-I\). It has \(u=2\). This is only a representation-theoretic countermodel to a shortcut, not a VOA counterexample.

### Normalizer orbit

Let an elementary abelian group \(A\cong(C_2)^r\) act on \(W\), and suppose \(g\in A\setminus\{1\}\). The normalizer acts on \(A^*\) and preserves the multiplicities of its character eigenspaces in each conformal grade. If every normalizer orbit \(\mathcal O\subset A^*\) satisfies

\[
\#\{\chi\in\mathcal O:\chi(g)=-1\}\equiv0\pmod4,
\tag{14}
\]

then \(4\mid u\). In particular, if the normalizer is transitive on the nontrivial characters and \(r\ge3\), then

\[
u=2^{r-1}a_n\in4\mathbb Z
\]

for the common actual multiplicity \(a_n\). This again proves preservation for type-zero involution orbifolds. Rank two supplies evenness only, which is sufficient when \(n\) is even.

The order-three analogue, with \((C_3)^r\) and \(r\ge2\), is proved in the companion note. These are conditions on actual automorphism actions, not choices of a hypothetical critical representation.

## Remaining class

The single-step residue is now controlled by an actual untwisted critical eigenspace. The current theorem rules out current-defined inner order-two and order-three constructions as a source of a first counterexample. Quaternion and normalizer conditions eliminate further outer-symmetry mechanisms, and the determinant criterion eliminates the order-three centralizer-commutator mechanism.

For a type-zero involution at odd \(n\), the remaining issue is \(u\bmod4\); determinant information alone sees only \(u\bmod2\). For order three with \(3\nmid n\), it is \(u\bmod3\) outside the stated current or group-action hypotheses. A current-free VOA has no nontrivial current-defined inner action, so that branch remains substantial.

No actual automorphism and eligible orbifold with a violating residue have been constructed. All fixed-point and twisted multiplicities in this note are inherited from the actual cyclic extension. The preceding doubled-involution construction is not reused as a counterexample mechanism.
