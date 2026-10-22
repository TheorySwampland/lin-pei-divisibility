# Frobenius descent and the choice of model

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The [conformal radical quotient](primary-radical-filtration.md) is accepted, including its conformal vector, central charge \(8n\), and nondegenerate Hasse-Möbius invariant form. The scope remains the full strongly rational holomorphic class, without unitarity. No family calculation or independent review is performed.

The principal new result is a construction that changes the role of this quotient. Every target VOA admits an allowed coordinate model whose nondegenerate residue quotient is the pure Virasoro coordinate-vacuum quotient. All ordinary Virasoro modes vanish there, independently of \(D=\dim V_n\). When \(3\nmid n\), the previously constructed conformal algebra of charge \(8n\) therefore occurs for every target after this choice of model. Its existence cannot itself contradict generic strong rationality or holomorphicity.

There is also a concrete finite sufficient condition for divisibility: a single degree-nine state must lie in the span of actual \((-2)\)-mode products. Failure of divisibility instead gives a split \(R/3R\) in that finite cokernel, and in infinitely many further specified degrees. The models just constructed exhibit this torsion regardless of \(D\), so the condition must be proved for a specially controlled model. Finally, the full central coordinate scalar already has a coherent cubic root; its first jet cannot cancel the selected determinant obstruction.

Continuation: [the nonvacuum relation calculation](nonvacuum-relation-descent.md#the-conformal-line-branch-excludes-this-certificate) proves that the degree-nine condition fails in every admissible model on an already accepted nonempty conformal-line branch. Thus it remains a sufficient condition in its stated scope, but cannot be a universal model-selection target. The new conformal-channel construction instead retains the critical trace through actual rescaled pairing operators. The [quartic vacuum model](quartic-vacuum-model.md) also gives the analogous universal model degeneration at two.

## A model with a universal vacuum quotient

Fix an accepted coordinate hull \(M\) over a characteristic-zero DVR \(R\) at three. Let \(K\) be its fraction field, \(\pi\) a uniformizer, and \(k=R/\pi R\). Its generic complex fiber is the given VOA of central charge \(24n\), its grades are finite free of ranks \(\dim V_r\), and its normalized invariant form \(B\) is integral. The supplied coordinate coefficient operators, including the negative distributions, preserve \(M\).

Inside \(M\), let \(Z\) be the smallest vertex subalgebra containing the vacuum and stable under those coordinate operators. Equivalently, start with the vacuum and close under all state modes and coordinate distributions. The first negative-coordinate vacuum coefficient supplies \(\omega\). Every construction involved is a Virasoro operation on the vacuum, so

\[
Z_K=\langle\omega\rangle_{\mathrm{VA}}\subseteq V_K,
\qquad
(Z_K)_2=K\omega.
\tag{1}
\]

No finite generating set for \(Z\) is asserted. Nevertheless each \(Z_r\) is finite free: it is an \(R\)-submodule of the finite free module \(M_r\), and a DVR is Noetherian.

For any integer \(s\ge1\), define the actual new lattice

\[
\boxed{M[s]=Z+3^sM.}
\tag{2}
\]

This is an admissible coordinate model of the same generic VOA. Indeed, \(Z\) is mode closed, mixed products lie in \(3^sM\), and products of two elements of \(3^sM\) lie in \(3^{2s}M\subseteq3^sM\). Every coordinate coefficient operator is \(R\)-linear and preserves both summands. The vacuum and original conformal vector belong to \(Z\). Each grade is finite free inside \(M_r\), while

\[
3^sM\subseteq M[s]\subseteq M
\quad\Longrightarrow\quad
M[s]\otimes_RK=V_K.
\tag{3}
\]

The integral normalized form restricts. Thus the construction changes neither the generic VOA nor any generic graded dimension.

For any such lattice \(L\), write

\[
\mathcal Q(L)=
(L/\pi L)/\operatorname{rad}(\overline B_L).
\]

The inclusion \(Z\subseteq M[s]\) induces a canonical isomorphism

\[
\boxed{\mathcal Q(M[s])\cong\mathcal Q(Z).}
\tag{4}
\]

To prove this, write \(h=z+3^sx\). Since

\[
B(3^sM,M[s])\subseteq3^sR\subseteq\pi R,
\]

the class of \(h\) in the nondegenerate quotient is represented by \(z\). Conversely, a \(z\in Z\) pairs to zero modulo \(\pi\) with all of \(M[s]\) exactly when it pairs to zero with \(Z\): the remaining pairings with \(3^sM\) already vanish. This identifies the kernel and proves (4). The isomorphism respects the grading, vertex operations, coordinate distributions, and induced form.

The word “universal” here has a precise restricted meaning. All vacuum-coordinate words defining \(Z\), and all their pairings, are universal Virasoro expressions at the fixed integer charge \(24n\). One may use the free \(R\)-module on those formal words: its Gram entries are independent of the non-Virasoro states of \(V\), and every relation in its map to \(Z\) lies in the Gram radical. Quotienting by that radical after reduction therefore removes any dependence on such presentation relations. The accepted integral vacuum calibration supplies the same Gram entries in its integral auxiliary model. After the residue fields are identified or extended, (4) depends only on the fixed central charge and these universal coordinate operations.

### The ordinary Virasoro action vanishes

The weight-two lattice of \(Z\) can be determined without a norm estimate or an unramifiedness assumption. By (1), write \(Z_2=Ra\omega\) for some \(a\in K^\times\). Since \(\omega\in Z_2\), one has \(a^{-1}\in R\). Mode closure gives

\[
(a\omega)_1(a\omega)=2a(a\omega),
\]

so \(2a\in R\). Two is a unit at three, hence \(a\in R\), and consequently

\[
\boxed{Z_2=R\omega.}
\tag{5}
\]

Graded orthogonality and \(B(\omega,\omega)=12n\) now imply

\[
B(\omega,M[s])
 \subseteq12nR+3^sR
 \subseteq3R.
\tag{6}
\]

In particular,

\[
\frac{\omega}{3}\in M[s]^\vee.
\]

The actual opposite OPE of the pairing-dual module, used in the accepted primary calculation, therefore gives

\[
\boxed{L_mM[s]\subseteq M[s]\cap3M[s]^\vee
\qquad(m\in\mathbb Z).}
\tag{7}
\]

Equivalently, \(\omega\) lies in the residue form radical, which is a vertex ideal, and every ordinary Virasoro mode acts by zero on (4). This proof uses no condition on \(D\).

The accepted conformal-descent proof applies whenever the actual modes satisfy this vanishing and the coordinate state \(u=L_{-2}^3\mathbf1/3\) is present. Both hold here; \(u\in Z_6\). Thus

\[
\mathcal W_h=\mathcal Q(M[s])_{3h},
\qquad
\nu=-[u]\in\mathcal W_2
\tag{8}
\]

has the previously proved Hasse-Möbius conformal structure and nondegenerate invariant form. Its bracket and norm are

\[
[L'_a,L'_b]=(a-b)L'_{a+b}
 +n\binom{a+1}{3}\delta_{a+b,0}I,
\qquad
B(\nu,\nu)=n\in k.
\tag{9}
\]

When \(3\nmid n\), the norm is a unit and the new central charge is \(8n\) in \(k\). This is an actual construction for every target VOA with that \(n\), not an implication that assumes failure of divisibility.

Consequently one cannot exclude the existence of (8) from generic strong rationality, generic holomorphicity, or the permitted-model conditions alone. A successful model argument must choose and prove an additional property of a better model, or retain the radical and its extension data. In (2), the part \(3^sM\) still recovers the entire original VOA over \(K\), but its residue image lies in the form radical; (4) has discarded that information.

## A finite integral relation that would suffice

For an arbitrary accepted coordinate model \(L\), distinguish the literal fixed-mode span

\[
C^{(-2)}(L)=
\operatorname{span}_R\{a_{-2}b:a,b\in L\}.
\tag{10}
\]

Assume temporarily that \(3\nmid nD\). The holomorphic trace Casimir then gives \(TL\subseteq L\cap3L^\vee\), as in the accepted primary proof. Since

\[
a_{-2}b=(Ta)_{-1}b,
\]

integral adjoints, or the opposite OPE on \(L^\vee\), give the exact rational-prime inclusion

\[
\boxed{C^{(-2)}(L)\subseteq L\cap3L^\vee.}
\tag{11}
\]

No replacement of \(3R\) by its radical \(\pi R\) is made.

Put \(u=L_{-2}^3\mathbf1/3\), and for \(t\ge0\) set

\[
m=9t+3,\qquad
v_m=-T^{(3m-6)}u\in L_{3m}.
\tag{12}
\]

In the deflated conformal quotient, its image is

\[
[v_m]=L'_{-m}\mathbf1.
\]

The invariant form and (9) give

\[
B(v_m,v_m)
\equiv n\binom{m+1}{3}
=n\pmod\pi.
\tag{13}
\]

Hence this actual norm is a unit. On the other hand, \(m-2=9t+1\) is a unit in \(R\), and the Hasse translation identity gives

\[
a_m=-(m-2)^{-1}T^{(3m-7)}u\in L,
\qquad
(a_m)_{-2}\mathbf1=Ta_m=3v_m.
\tag{14}
\]

If \(rv_m\in C^{(-2)}(L)\), equations (11) and (13) imply
\(rB(v_m,v_m)\in3R\), hence \(r\in3R\). Combining this with (14) proves

\[
\boxed{\operatorname{Ann}_R[v_m]=3R
\quad\text{in }L/C^{(-2)}(L).}
\tag{15}
\]

This cyclic module is a direct summand: the functional

\[
x\longmapsto
\frac{B(x,v_m)}{B(v_m,v_m)}\pmod{3R}
\tag{16}
\]

annihilates \(C^{(-2)}(L)\) and sends \(v_m\) to one. The degrees \(3m=27t+9\) are distinct. Thus failure of divisibility forces a graded split inclusion

\[
\bigoplus_{t\ge0}(R/3R)[27t+9]
\ \longrightarrow\ L/C^{(-2)}(L).
\tag{17}
\]

Here the brackets record the degree. The factor three in (14) is optimal, including in ramified DVRs.

Only the first of these classes is needed for a finite criterion. Define the actual mode matrix

\[
D_9:
\bigoplus_{r=1}^{8}L_r\otimes_RL_{8-r}\longrightarrow L_9,
\qquad a\otimes b\longmapsto a_{-2}b.
\tag{18}
\]

The omitted \(r=0\) term would be zero because the vacuum has zero \((-2)\)-mode. Thus
\(\operatorname{im}D_9=C^{(-2)}(L)_9\).

**Finite sufficient condition.** If there is an admissible model for which

\[
\boxed{T^{(3)}u\in\operatorname{im}D_9,}
\tag{19}
\]

then \(3\mid nD\).

Indeed, under the contrary hypothesis, (15) gives a nonzero split \(R/3R\) generated by this state, up to sign. A stronger sufficient condition is that \(\operatorname{coker}D_9\) have no nonzero element annihilated by three. No finiteness or semisimplicity theorem for an entire reduction is required by (19).

The state in (19) belongs to the generic image already, since

\[
3T^{(3)}u=T(T^{(2)}u)\in\operatorname{im}D_9.
\tag{20}
\]

Thus generic rationality or generic \(C_2\)-cofiniteness does not supply the missing integral lift. It is the saturation of this particular finite OPE relation that needs additional input.

The constructed models \(M[s]\) satisfy (7) independently of \(D\). Therefore, whenever \(3\nmid n\), the proof of (11)–(17) applies to them independently of \(D\) as well. In particular, (19) fails for these allowed models. It cannot be asserted as an automatic consequence of the stated model conditions.

## Which finite-generation statement is relevant

There are two different \(C_2\) spans in positive characteristic. The modular convention used by [Jiao–Li–Mu, equation (2.22)](https://arxiv.org/html/1711.00985v1#S2) is

\[
C^{(\mathrm{all})}_2(L)
=\operatorname{span}_R\{a_{-r}b:r\ge2\}.
\tag{21}
\]

Their quotient is a commutative associative algebra, and their \(C_2\)-cofiniteness uses (21). Over characteristic zero it agrees with (10), but this equality uses integer divisions.

On the Frobenius quotient \(\mathcal Q\), every \((-2)\)-mode vanishes, so \(C^{(-2)}(\mathcal Q)=0\). In contrast, under the regrading (8), the nonzero modes in (21) have \(r=3j+1\), and become the modes \(a'_{-j-1}\) with \(j\ge1\). Therefore

\[
C^{(\mathrm{all})}_2(\mathcal Q)
\quad\text{regrades to}\quad
C^{(\mathrm{all})}_2(\mathcal W),
\tag{22}
\]

which need not vanish. In particular, \(T^{(3)}u=u_{-4}\mathbf1\) already lies in (21). Replacing (10) by the larger span erases the finite obstruction (19).

If \(L/C^{(-2)}(L)\) were finite over \(R\), its quotient \(\mathcal Q\) would be finite dimensional. This also contradicts (9) when \(3\nmid nD\): for arbitrarily large \(m=9t+3\), the vector \(L'_{-m}\mathbf1\) has norm \(n\ne0\). The stronger statement (17) identifies the precise infinite torsion that obstructs this finiteness.

There is some genuine finite strong-generation input available, but it does not close this gap. Choose a finite homogeneous quasiprimary strong generating set \(S\), containing \(\omega\), as in the accepted [local-model construction](../../lin-pei-divisibility/work/local-conformal-model.md#keep-the-conformal-vector-unscaled). Generic \(C_2\)-cofiniteness gives, for each \(s\ne\omega\), a finite homogeneous relation

\[
s_{-1}^{\,k_s}\mathbf1
=\sum_{a,b}c_{a,b}a_{-2}b,
\tag{23}
\]

where \(a,b\) are strong words over \(K\). The coefficient field may be enlarged by these finitely many coefficients before choosing the DVR.

Rescale each nonconformal generator by \(3^{N\operatorname{wt}(s)}\), leaving \(\omega\) fixed. For a strong word \(a\), let \(e(a)\) be the sum of the weights of its nonconformal generator occurrences. Every term in (23) has

\[
e(a)+e(b)\le\operatorname{wt}(a)+\operatorname{wt}(b)
=k_s\operatorname{wt}(s)-1.
\]

Its rescaled coefficient consequently gains at least \(3^N\). One common sufficiently large \(N\) makes all the finitely many relations (23) integral, alongside the already required mode relations. These are actual fixed-\((-2)\)-mode relations for the rescaled nonconformal generators.

They remain valid after taking the coordinate hull, but they do not generate all the needed relations there. The hull introduces divided coordinate states, including \(u\). In the residue algebra, the relation \(L_{-2}^3\mathbf1=3u\) imposes no relation on \([u]\). Nor is the literal span (10) known to be stable under all negative coordinate distributions. Thus (23) does not prove (19), finite dimensionality of \(\mathcal Q\), or finiteness of the full hull quotient by (10).

## The full central scalar has a cubic root

The accepted [genus-zero scalar calibration](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#universal-scalar-calibration) defines the coordinate correction \(\mu_c\) by an all-vacuum correlation and proves its dependence only on the central charge. Tensor-product factorization in that same calibration gives, coherently for every finite regluing family,

\[
\boxed{\mu_{24n}=\mu_8^{\,3n}=(\mu_{8n})^3}
\tag{24}
\]

as integral units. This reuses the accepted universal calibration; it is not a divisibility test on a family.

For example, use the universal configuration and parameter ring

\[
S_0=
\mathbb Z[z_i^{\pm1},(z_i-1)^{-1},(z_i-z_j)^{-1}]
[[a_\alpha]]
\]

at the finite nilpotent order in question. The scalar \(\mu_8\) has integer coefficients. After reduction modulo three and extension to any residue field, the map fixing the field and sending

\[
z_i\longmapsto z_i^3,\qquad a_\alpha\longmapsto a_\alpha^3
\]

therefore gives

\[
\overline\mu_{24n}
=F_{\mathrm{rel}}^*(\overline\mu_{8n}).
\tag{25}
\]

No inverse Frobenius or perfectness assumption is used. For coefficient-dependent specializations, one keeps the relative coefficient twist before specializing.

This proves compatibility of the entire central scalar with the charge-\(8n\) descent, including higher coordinate distributions. It gives no requirement that \(3\mid n\).

It also makes the selected first-jet calculation more precise. The doubled \(C_3\) fixed divisor used in [the primary sewing calculation](primary-sewing-relation.md#the-actual-determinant-on-the-doubled-fixed-divisor) lies inside the collision open, so the scalar in (24) is regular there. On its algebra \(k[z]/(z^2)\), every cube has zero \(z\)-linear coefficient. Thus the entire central correction contributes zero first jet and cannot cancel the actual single-line action

\[
1+nD z.
\tag{26}
\]

Any such cancellation must use the noncentral insertion, label, or pairing-layer data. This is a genus-zero statement; no integral higher-genus vacuum section or identification of two different central-extension models has been inferred.

## A noncentral extension of the layer relation

There is one further actual holomorphic relation on the layer data, beyond the scalar insertion. The insertion identities in this section do not assume \(3\nmid nD\). For \(d_r=\dim V_r\), put

\[
S_n=\sum_{r=1}^n\sigma_1(r)d_{n-r}.
\tag{27}
\]

For weight-one states \(a,b\), write \(\kappa(a,b)=a_1b=-B(a,b)\). Normal ordering and trace cycling between grades give

\[
\operatorname{Tr}_{M_n}o_n(a_{-1}b)
=\operatorname{Tr}_{M_n}(a_0b_0)+2S_n\kappa(a,b).
\]

The accepted holomorphic weight-two trace identity evaluates the left side as \((D/12)\kappa(a,b)\). Hence

\[
\operatorname{Tr}_{M_n}(a_0b_0)
=\left(\frac D{12}-2S_n\right)\kappa(a,b).
\tag{28}
\]

For \(w\in M_2\), the adjoints \(o(w)^\dagger=o(w)+o(L_1w)\) and \(a_0^\dagger=-a_0\) then imply

\[
\operatorname{Tr}_{M_n}(o(w)a_0)
=\frac12\left(\frac D{12}-2S_n\right)B(Ta,w).
\]

Thus the actual trace Casimir with a single current insertion is

\[
\boxed{\kappa_n(a_0)
=\frac12\left(\frac D{12}-2S_n\right)Ta
\in M_2^\vee\cap\pi^{-e}M_2,\qquad e=v_\pi(3).}
\tag{29}
\]

Its dual integrality follows from the integral trace functional; its displayed depth bound uses \(2\in R^\times\). Consequently the previously proved high-depth tail cancellation extends to every single current zero-mode insertion. Products of arbitrary current insertions are not covered, and \(M_1\) need not generate the target VOA.

One can state the remaining finite obstruction without pretending that such insertions exhaust the critical order. Let \(\mathcal C_n\subseteq\operatorname{End}_R(M_n)\) be the actual critical mode order and \(\mathcal T_n=M_n\otimes j(M_n)\) its pairing rank-one ideal, where \(j(y)(x)=B(y,x)\). For any \(A\in\mathcal C_n\), define \(\kappa_n(A)\in M_2^\vee\) by

\[
B(\kappa_n(A),w)=\operatorname{Tr}_{M_n}(Ao_n(w)).
\tag{30}
\]

Set \(F^b=M\cap\pi^bM^\vee\), and use the increasing dual filtration \(U_s\) from [the layer calculation](primary-radical-filtration.md#a-canonical-interlayer-casimir-identity). These filtration definitions do not require the hypothetical failure. For \(b>e\), equation (3) of that calculation and (29) kill the identity and current insertions in the following quotient. A pairing rank-one insertion has Casimir \(K_n(x,y)\in M_2\), so it is killed as well. Therefore (30) induces

\[
\delta_b:
\frac{\mathcal C_n}
 {RI+o_n(M_1)+\mathcal T_n+\pi\mathcal C_n}
\longrightarrow
\frac{M_2^\vee/\pi M_2^\vee}{U_{b-1}}.
\tag{31}
\]

This is a map of finite \(k\)-vector spaces; the source is a module quotient, not an asserted algebra quotient. Its vanishing is equivalent to

\[
\operatorname{Tr}_{M_n}\bigl(\mathcal C_n\,o_n(F^bM_2)\,
\mathcal C_n\bigr)\subseteq\pi R,
\tag{32}
\]

where the left side denotes the trace of the two-sided ideal generated by those operators. Indeed, \(U_{b-1}\) is the annihilator of the image of \(F^bM_2\) in \(M_2/\pi M_2\), and cyclicity moves an arbitrary two-sided product to a single insertion in (30). No vanishing of \(\delta_b\) has been proved.

The universal models (2) show why a quotient-only descent cannot settle the problem. A chosen-model finite relation such as (19), or a noncentral extension relation controlling (31) and the lower-depth conformal contribution, would retain information that (4) loses. Establishing such a relation for the full target class remains open; the three-primary divisibility is not proved.
