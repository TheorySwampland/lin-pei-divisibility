# Finite presentation and coordinate reduction

Research date: 2026-10-27, after batch 41. The [entry](../ENTRY.md), pinned input and current next step were read in full. A finite ordinary presentation over the coordinate binomial algebra cannot give the desired finite special fiber: every finite set of actual relation vectors leaves an entire clopen coordinate neighborhood of the vacuum alive. This remains true after closing those relations under a supplied finite mixed state-product table, and after finite ramification.

This is an obstruction to replacing the missing uniform coordinate witness by finitely many static equations. It is not an obstruction to finite presentation as a vertex algebra, where varying modes can create infinitely many new coordinate relations, or to the [uniform mixed-field certificate](mixed-field-coordinate-certificate.md). No universal good integral model is constructed or excluded.

## Actual source and vacuum

Use an actual selected fully coordinate-stable order \(A\) over a characteristic-zero DVR \(R\), with uniformizer \(\pi\), residue field \(k\) of characteristic \(p\), and the fixed original vacuum and conformal vector. Set

\[
Q=A/O^{\mathrm{pres}}_0(A),
\qquad
B_R=\bigoplus_{m\ge0}R\binom Xm.
\tag{1}
\]

The [coordinate stabilizer theorem](coordinate-stabilizer-zhu.md) supplies the actual \(B_R\)-action at both two and three, including its compatibility with the descended state product. No associativity of the entire presentation is assumed. The [finite binomial span](coordinate-binomial-zhu.md#finite-binomial-spanning-for-the-actual-target) gives actual representatives

\[
u_0=\mathbf1,u_1,\ldots,u_{s-1},
\qquad
\Phi:F_R=\bigoplus_{i=0}^{s-1}B_R e_i\twoheadrightarrow Q,
\qquad e_i\longmapsto[u_i].
\tag{2}
\]

Take the nonvacuum representatives to have zero physical vacuum augmentation, subtracting an integral multiple of \(u_0\) if needed. The augmentation is compatible with the coordinate action:

\[
\varepsilon:Q\longrightarrow R,
\qquad
\varepsilon(f[u_i])=f(0)\delta_{i0},
\qquad
\varepsilon(x*y)=\varepsilon(x)\varepsilon(y).
\tag{3}
\]

For completeness, every generalized circle has strictly positive physical weight in each nonzero term: for homogeneous \(a\in A_h,b\in A_d\), the term \(a_{i-2-t}b\), \(0\le i\le h\), has weight at least \(d+t+1>0\). The divided-translation relation has no vacuum component either. The same weight check in the star product proves the multiplicativity in (3). Coordinate states \(q_m\), \(m>0\), have positive weight and hence augment to zero, as does \(\binom Xm\) at \(X=0\).

Reduce (2) modulo \(\pi\), and write

\[
B=B_R/\pi B_R,
\qquad F=B^s,
\qquad \overline Q=Q/\pi Q.
\tag{4}
\]

The accepted [binomial function calculation](coordinate-native-spectrum.md#binomial-functions-modulo-a-prime-power) identifies

\[
\boxed{
B=\operatorname{LC}(\mathbb Z_p,k)
=\mathop{\mathrm{colim}}_{L\ge0}B_L,
\qquad
B_L=\operatorname{Fun}(\mathbb Z/p^L\mathbb Z,k)
\cong k^{p^L}.}
\tag{5}
\]

Only the coordinate source algebra is used in (5); its actual image in \(\overline Q\) can be a proper quotient. In particular, the argument has no residue-two native-associativity restriction.

## A finite relation leaves a whole vacuum neighborhood

**Theorem.** Choose finitely many actual relation vectors

\[
r^{(1)},\ldots,r^{(a)}\in\ker(F\longrightarrow\overline Q),
\qquad
N=\sum_{j=1}^{a}B r^{(j)}.
\tag{6}
\]

Then, for some \(L\ge0\), the quotient \(F/N\) has the \(B\)-module \(\operatorname{LC}(p^L\mathbb Z_p,k)\) as a direct summand. Its projection is explicitly induced by the coefficient of \(e_0\), restricted to \(p^L\mathbb Z_p\). Consequently \(F/N\) is infinite-dimensional over \(k\).

**Proof.** Every entry of the finite list in (6) lies in one \(B_L\). By (3), the vacuum coefficient satisfies

\[
r^{(j)}_0(0)=0.
\tag{7}
\]

It is constant on residue classes modulo \(p^L\), so it vanishes everywhere on the clopen set \(C_L=p^L\mathbb Z_p\). Let \(e_L\in B\) be its characteristic function. The map

\[
\psi_L:F\longrightarrow e_LB,
\qquad
(f_0,\ldots,f_{s-1})\longmapsto e_L f_0
\tag{8}
\]

kills every relation in (6). It is surjective. Its section is \(f\mapsto f e_0\bmod N\), for \(f\in e_LB\). Thus \(e_LB\) is a direct summand of \(F/N\). The set \(C_L\) has arbitrarily fine finite clopen partitions, so \(e_LB\cong\operatorname{LC}(C_L,k)\) is infinite-dimensional. \(\square\)

The value of \(L\) is explicit from the input. If every coefficient of every relation is expressed using \(\binom Xj\) with \(0\le j\le J\), any \(L\) with \(p^L>J\) works, by Lucas reduction. Products of these coefficients still depend on only these first \(L\) digits.

Each relation in (6) may come with a complete finite witness using arbitrary mixed states and the full circle module. The proof does not discard those inputs or their cancellations. Their finiteness still gives a finite list of binomial coefficients. More witness inputs may increase \(L\), but cannot make \(C_L\) a finite set.

## Finite mixed multiplication does not remove the neighborhood

Suppose a finite actual state-product table is also supplied:

\[
[u_i]*[u_j]=\sum_{v=0}^{s-1}c_{ij}^{v}[u_v],
\qquad c_{ij}^{v}\in B,
\tag{9}
\]

with finite full-circle witnesses. Define the corresponding \(B\)-bilinear product on \(F\), retaining any fixed bracketings. The table with \(u_0=\mathbf1\) can be chosen to have the literal unit identities. Increase \(L\) until all entries of (9) lie in \(B_L\), as well as the entries in (6).

Applying the actual vacuum augmentation to (9) gives

\[
c_{ij}^{0}(0)=\delta_{i0}\delta_{j0}.
\tag{10}
\]

These equalities hold throughout \(C_L\), because those coefficients lie in \(B_L\). Therefore (8) is a homomorphism from this possibly nonassociative algebra onto \(e_LB\), whose unit is \(e_L\). Its kernel contains the two-sided ideal generated by all the relations in (6). Thus

\[
\boxed{
F/\langle r^{(1)},\ldots,r^{(a)}\rangle_{\text{finite table}}
\twoheadrightarrow \operatorname{LC}(p^L\mathbb Z_p,k).}
\tag{11}
\]

Closing the chosen relations under arbitrary repetitions and bracketings of this finite table cannot give finite coordinate spectrum. Adding finitely many associator or other ordinary algebra relations does not change the argument when they are actual relations: their vacuum augmentation is still zero, and their coefficients still have finite digit support.

This is compatible with the [finite mixed-envelope theorem](finite-mixed-zhu-envelope.md). That theorem supplies finite modules closed under products of any fixed finite list of actual labels. It does not claim a finite presentation over the *entire source* \(B_R\) that incorporates all coordinate coefficients.

## Finite module and algebra presentation

There is a version independent of the chosen actual source presentation.

**Proposition.** Every nonzero finitely presented \(B\)-module is infinite-dimensional over \(k\).

Choose a finite presentation matrix and \(L\) containing all its coefficients. If \(M_L\) is its cokernel over \(B_L\), then

\[
M\cong M_L\otimes_{B_L}B
\cong
\bigoplus_{a\in\mathbb Z/p^L\mathbb Z}
M_{L,a}\otimes_k\operatorname{LC}(a+p^L\mathbb Z_p,k),
\tag{12}
\]

where every \(M_{L,a}\) is a finite-dimensional \(k\)-space. At least one is nonzero, giving an infinite-dimensional summand. This proves the proposition without a grading assumption.

In particular, if the actual \(\overline Q\) is finite-dimensional, then

\[
\boxed{
\ker(B^s\twoheadrightarrow\overline Q)
\text{ is not finitely generated over }B.}
\tag{13}
\]

The integral kernel in (2) cannot be finitely generated over \(B_R\) either: finite presentation over \(B_R\) would base change to finite presentation over \(B\), contrary to (12) and the surviving vacuum.

Every nonzero unital algebra finitely presented over \(B\), with central structure map from \(B\), is likewise infinite-dimensional over \(k\). A finite ordinary algebra presentation descends to some \(B_L\). A nonzero fiber over one factor \(k\subset B_L\) then tensors with the entire locally constant function algebra on that cylinder, just as in (12). In the actual vacuum situation there is the stronger explicit algebra quotient (11). This statement concerns ordinary algebra presentations; vertex ideals generated by a finite list but closed under arbitrarily varying modes are not ordinary finite presentations over \(B\).

## Flatness gives no substitute

For a single coordinate point \(\lambda\in\mathbb Z_p\), write \(\lambda_r\in\mathbb F_p\) for its \(r\)-th digit, and put

\[
d_r=\binom X{p^r}\bmod\pi,
\qquad
J_L=(d_0-\lambda_0,\ldots,d_{L-1}-\lambda_{L-1})\subseteq B.
\tag{14}
\]

The ideal \(J_L\) is generated by the idempotent \(1-e_{\lambda,L}\), where

\[
e_{\lambda,L}
=\prod_{r=0}^{L-1}\bigl(1-(d_r-\lambda_r)^{p-1}\bigr)
=\mathbf1_{\lambda+p^L\mathbb Z_p}.
\tag{15}
\]

Consequently

\[
B/J_L\cong\operatorname{LC}(\lambda+p^L\mathbb Z_p,k),
\qquad
\mathop{\mathrm{colim}}_L B/J_L\cong k_\lambda.
\tag{16}
\]

Every finite stage is projective as a \(B\)-module, while the limit is flat and one-dimensional over \(k\), but not finitely presented. The relation ideal \(I_\lambda=\bigcup_LJ_L\) is not finitely generated and satisfies \(I_\lambda^2=I_\lambda\). More generally, every finitely generated ideal of \(B\) is generated by the indicator of the union of its generators' supports. Thus \(B\) is von Neumann regular and all its modules are flat. Flatness or the vanishing of ordinary \(\operatorname{Tor}_1^B\) does not detect the missing coordinate relation family.

For a finite nonempty actual coordinate spectrum \(S\), replace the cylinder in (15) by the union of the cylinders meeting \(S\). The ideal of functions vanishing on \(S\) is again the increasing union of these idempotent ideals, and never stabilizes. This is the binomial counterpart of the [divided-power relation-height obstruction](coordinate-relation-height.md). There the missing relations are visible in first Tor groups; here the source is absolutely flat, so the infinite relation requirement has a different homological form.

## Ramification and the finite scheme distinction

For a finite extension of coefficient DVRs \(R\subseteq S\), the binomial basis gives

\[
B_R\otimes_RS=B_S,
\qquad
B_S/\pi_SB_S=\operatorname{LC}(\mathbb Z_p,k_S).
\tag{17}
\]

The full circle and Hasse relation modules also commute with this flat base change, since their generators are values of integral linear and bilinear operations. The preceding finite-presentation obstruction therefore persists after every finite ramified extension. Scalar extension preserves an already infinite special fiber: the new special quotient is \(\overline Q\otimes_k k_S\). For a finite static relation system it also preserves the surviving clopen neighborhood. Replacing the model after extension is a separate operation and is not excluded.

A relevant recent result is [Gannon–Mader–Pianzola, *Representability of the automorphism group of finitely generated vertex algebras*, arXiv:2605.15605v1, Theorem 5 and §4](https://arxiv.org/html/2605.15605v1). It makes the automorphism group an affine group scheme of finite type when the coefficient ring is noetherian, the algebra is locally free, and a finite generating summand is supplied. Its polynomial equations express preservation of the relations of an already supplied algebra. The theorem does not give finite presentation of that relation module, construct a new integral form, or establish properness of a good-model moduli problem. These distinctions are essential here: its noetherian base is \(R\), whereas the coordinate source \(B_R\) in (1) is not being replaced by a finite-type coefficient algebra.

The [primitive witness rescaling test](primitive-witness-rescaling.md) already handles the exact finite valuation problem for chosen OPE expressions and nilpotence witnesses, including negative scaling exponents, fixed \(\omega\), and finite ramification. The new obstruction above identifies why imposing finitely many additional static coordinate relations cannot complete that test. A successful finite presentation mechanism must supply a uniform *vertex* operation that generates relations with unbounded binomial digit support.

The [mixed-field certificate](mixed-field-coordinate-certificate.md) has precisely the right format to escape the obstruction. Its finite formula is an equality of whole series with uniform full-circle witnesses. Its infinitely many coefficient relations need not form a finitely generated \(B_R\)-submodule. The resulting finite matrix is built over a rational parameter ring after those whole-series relations are supplied; it is not a finite presentation over the entire binomial source.

## Scope

The proved result is an explicit surviving vacuum cylinder for every finite list of actual static relations and finite mixed multiplication tables, the consequent failure of finite presentation for a nonzero finite special coordinate quotient, and persistence of that obstruction under ramification. The proof uses the actual physical augmentation and actual binomial action. It does not infer a counterexample VOA, disprove existence of good models, or replace full-circle witnesses by generic strong generation.

No new divisibility-family scan or unchanged proof audit was performed. The remaining constructive task is an actual all-height vertex rewriting rule, such as the unit-normalized mixed-field realization, rather than a larger finite static presentation. The universal Lin–Pei proposition remains unresolved.
