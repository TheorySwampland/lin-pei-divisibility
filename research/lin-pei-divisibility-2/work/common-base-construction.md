# Common-base construction

Research date: 2026-10-22. The [entry](../ENTRY.md) was reread in full before this batch and the current [status](status.md), [structural transfer](structural-transfer.md), and [conformal-base positivity theorem](nonunitary-extension.md) were inspected. This note tests actual constructions of a common conformal base for an arbitrary target, rather than adding more modular identities. It gives two exact construction analyses: tensor/diagonal constructions on VOAs, and canonical inclusions/generalized fixed points on conformal nets.

The strongest positive construction is an actual common Virasoro subnet for every pair of unitary targets at the same central charge. Its inclusions are proved to have infinite index and to fail the discrete-sector hypothesis. The finite constructions considered below retain the unknown VOA as a tensor factor, reproduce the swap orbifold, or become trivial on a holomorphic input. None supplies a universal finite common base connecting the target to controlled endpoint values.

## Tensor construction with a retained factor

Let \(V\) be strongly rational and holomorphic, let \(S\) be a CFT-type VOA, and let

\[
V\otimes\mathbf1\ \subseteq\ U\ \subseteq\ V\otimes S
\tag{1}
\]

be a vertex subalgebra with the full conformal vector \(\omega_V\otimes1+1\otimes\omega_S\). Define

\[
C=\{s\in S:1\otimes s\in U\}.
\]

Then, as actual embedded conformal VOAs,

\[
\boxed{U=V\otimes C.}
\tag{2}
\]

**Proof.** As a \(V\)-module, \(V\otimes S\) is an isotypic direct sum of copies of the unique simple module \(V\). Every submodule of this semisimple module has the form \(V\otimes C'\) for a multiplicity subspace \(C'\subseteq S\), because \(\operatorname{End}_V(V)=\mathbb C\). An embedding of a copy of \(V\) is determined by the image of its vacuum, which is \(1\otimes s\). Therefore \(C'=C\). The mode products of \(1\otimes C\) stay in \(1\otimes C\), so \(C\) is a vertex subalgebra of \(S\). Subtracting \(\omega_V\otimes1\) from the full conformal vector places \(1\otimes\omega_S\) in \(U\), so \(C\) has the full conformal vector of \(S\). ∎

The argument does not assume unitarity. If \(U\) is strongly rational, so is \(C\): \(C_2\)-cofiniteness and self-contragredience pass to a tensor factor, while any admissible \(C\)-module may be tensored with \(V\), and complete reducibility for \(U=V\otimes C\) then gives complete reducibility for \(C\).

There is a corresponding extension theorem. Let \(C\) be strongly rational and let \(W\) be a simple CFT-type conformal extension of \(V\otimes C\), of finite length over that base. Then

\[
\boxed{W\cong V\otimes D,\qquad D=\operatorname{Com}_W(V),}
\tag{3}
\]

over the embedded base, where \(D\supset C\) is a simple CFT-type finite-length extension. If \(W\) is holomorphic, so is \(D\).

Indeed, the irreducible \(V\otimes C\)-modules are \(V\otimes M_i\), so the underlying \(V\)-module of \(W\) is again isotypic. Its vacuum multiplicity space is exactly the commutant \(D\): on a copy of \(V\), the vectors killed by all nonnegative modes of all \(v\in V\) are the vacuum line. The commuting-subalgebra map

\[
V\otimes D\longrightarrow W,\qquad v\otimes d\longmapsto v_{(-1)}d
\tag{4}
\]

is a vertex-algebra homomorphism and the isotypic decomposition makes it a linear isomorphism. The conformal vector of \(D\) is \(\omega_W-\omega_V\), which is the already embedded \(\omega_C\). Its grading is the restriction of the nonnegative grading of \(W\), and \(D_0=\mathbb C1\). Simplicity follows from (3). It is strongly rational by the same finite-extension theorem used in the structural note; holomorphicity follows from the tensor-product module classification.

In the unitary net setting the same conclusion is immediate at the Q-system level. If \(A\) is holomorphic and \(B\) completely rational, then every irreducible finite-index local extension of \(A\otimes B\) is \(A\otimes E\), over the base, for an extension \(B\subset E\). Its algebra object has the form

\[
\Theta=1_A\boxtimes\Theta_E,
\]

and the unit and multiplication Hom spaces are exactly those for \(\Theta_E\) in \(\operatorname{Rep}(B)\). All Q-system identities descend to that category; uniqueness of the actual extension supplies the embedded-net isomorphism. The supplied [finite-index extension correspondence](../input/openai/unitary-voa-conformal-nets/08-exhaustion.tex) transports this statement to the VOAs in its scope.

Consequently every chain of seed tensoring, fixed-point steps acting only on the seed, and local extensions over bases that retain \(V\) leaves the unknown target as a tensor factor. The seed and its operations may depend on \(V\); the factorization still holds at every step. At central charges \(c(V)=24n\), \(c(D)=24s\),

\[
Z_{V\otimes D}=Z_VZ_D,\qquad
P_{V\otimes D}(0)=P_V(0)P_D(0).
\tag{5}
\]

In particular, applying the rectangular transfer theorem to \(V\otimes C\) gives \(P_V(0)\) times the same relation already valid for the seed extensions of \(C\). This cannot determine \(P_V(0)\). Equation (3) rules out the entire retained-factor construction, not just the two-endpoint scalar certificate considered earlier. A useful construction must actually replace \(V\) by a proper subalgebra somewhere in the chain.

## Diagonal and coset construction

A natural attempt to replace the entire factor is to embed \(V\) diagonally in \(V\otimes V\), then take its commutant. There is an exact description of what the canonical diagonal fields really generate.

Put

\[
\Delta(a)=a\otimes1+1\otimes a.
\]

This is not a unital VOA embedding: even if its vacuum image is corrected to \(1\), its conformal vector has the wrong central term. If \(c=c(V)>0\), then

\[
\Delta(\omega)_{(1)}\Delta(\omega)=2\Delta(\omega),
\qquad
\Delta(\omega)_{(3)}\Delta(\omega)=c\,1,
\tag{6}
\]

whereas an embedded copy of \(V\) requires central term \(c/2\). Scaling \(\Delta(\omega)\) by \(\alpha\) would require both \(\alpha^2=\alpha\) and \(2\alpha^2=1\).

Closing the diagonal fields under products has a definite outcome:

\[
\Delta(a)_{(-1)}\Delta(b)-\Delta(a_{(-1)}b)
=a\otimes b+b\otimes a.
\tag{7}
\]

Every generator is fixed by the swap, and symmetric pure tensors span its fixed space. Thus

\[
\boxed{\langle\Delta(V)\rangle=(V\otimes V)^{\langle(12)\rangle}.}
\tag{8}
\]

This is an actual strongly rational common-base construction, but precisely the permutation orbifold already analyzed in [universal orbifold](universal-orbifold.md). Its extension values still depend on the original character; (8) does not produce a known seed endpoint or an independent mirror pair. No new modular or positivity consequence is inferred from closing the diagonal fields.

Changing only the canonical conformal vectors does not yield a missing coset. In \(V\otimes S\), if \(e=\alpha\omega_V+\beta\omega_S\), the equation \(e_{(1)}e=2e\) gives

\[
\alpha^2=\alpha,\qquad \beta^2=\beta.
\tag{9}
\]

Thus this plane contains only \(0,\omega_V,\omega_S,\omega_V+\omega_S\) as possible Virasoro vectors. An average or difference cannot cancel central charge. This statement concerns this canonical plane, not all weight-two Virasoro vectors in the product.

For any CFT-type \(W\), a vertex subalgebra \(B\) containing \(\omega_W\) has

\[
\operatorname{Com}_W(B)=\mathbb C1:
\quad x\in\operatorname{Com}_W(B)
\Longrightarrow 0=(\omega_W)_{(1)}x=L_0x.
\tag{10}
\]

Both the diagonal Virasoro subalgebra and (8) contain the full conformal vector of \(V\otimes V\), so their cosets are trivial. The former has central charge \(2c\ge48\) and is not \(C_2\)-cofinite: [Arakawa, Proposition 3.4.1](https://arxiv.org/html/1004.1492v2#S3.SS4) characterizes \(C_2\)-cofinite simple Virasoro algebras by the minimal-series charges. Taking the commutant cannot repair this failure. Choosing one tensor-factor conformal vector instead merely recovers the other factor.

Even when an actual rational mirror pair \(B,C\subset V\) is already available, copying it does not yield controlled new endpoints. The extension \(V^{\otimes m}\) lies over \(B^{\otimes m}\otimes C^{\otimes m}\). Transporting its multiplication by a permutation of the \(C\)-factors gives each canonical crossed pairing, but its abstract VOA remains \(V^{\otimes m}\). The branch descriptions differ and the character does not. Independently chosen extension multiplication or a compatible realization in a different VOA would require additional actual data; it is not supplied by duplication.

## Canonical net inclusion

Let \(V\) now be unitary and \(A=A_V\). The supplied theorem makes \(A\) completely rational and holomorphic.

For two disjoint intervals, let \(E=I_1\cup I_2\) and \(\widehat A(E)=A(E')'\). [Kawahigashi–Longo–Müger, Theorem 33](https://arxiv.org/pdf/math/9903104#page=24) identifies the canonical inclusion \(A(E)\subset\widehat A(E)\) with the Longo–Rehren inclusion, with index and algebra object

\[
[\widehat A(E):A(E)]=\sum_i d(\rho_i)^2,
\qquad
\Theta=\bigoplus_i\rho_i\boxtimes\rho_i^{\mathrm{op}}.
\tag{11}
\]

There is only the vacuum sector for holomorphic \(A\). Hence the index is one, \(\Theta=1\), and \(\widehat A(E)=A(E)\). Their Lemma 42 and Theorem 43 give the same conclusion for every finite multi-interval inclusion. Direct irreducible finite-index local extensions of \(A\) are also trivial, since a haploid algebra in \(\operatorname{Rep}(A)=\mathrm{Vec}\) is the unit.

Therefore neither the canonical Longo–Rehren inclusion nor increasing the number of intervals constructs a nontrivial rational base below the target. Starting with an auxiliary nontrivial sector category gives the retained-factor situation (3), unless an actual entangled subnet is supplied first.

### The universal stress-energy base

There is nevertheless an actual common conformal subnet at every fixed central charge. Every diffeomorphism-covariant \(A\) contains

\[
\operatorname{Vir}_A(I)
=\{U(\gamma):\gamma\in\operatorname{Diff}^+(I)\}'',
\tag{12}
\]

which in its own vacuum representation is the standard \(\operatorname{Vir}_c\). Thus any two unitary targets of charge \(24n\) have this common embedded conformal base.

For \(c=24n\ge24\), its inclusion in \(A\) has infinite index. Indeed, \(\operatorname{Vir}_c\) is not completely rational, whereas finite-index conformal inclusions preserve complete rationality in both directions by [Longo, Theorem 24](https://arxiv.org/pdf/math/0102196#page=20). More strongly, [Carpi, Corollary 5.2](https://arxiv.org/pdf/math/0306425#page=26) proves that every compact-type local extension of \(\operatorname{Vir}_c\) for \(c\ge2\) has finite index. Hence

\[
[A:\operatorname{Vir}_c]=\infty,
\qquad \operatorname{Vir}_c\subset A
\text{ is not of compact type}.
\tag{13}
\]

Compact type here means a direct sum of irreducible sectors of finite statistical dimension. It is exactly the discreteness condition in [Bischoff–Del Vecchio–Giorgetti, Definition 3.2](https://arxiv.org/html/2204.14105#S3). Their Theorem 4.15 nonetheless constructs the universal fixed-point presentation

\[
A^{\operatorname{QuOp}(A)}=\operatorname{Vir}_A.
\tag{14}
\]

Thus allowing all quantum operations reaches the actual common base, but the finite-index or discrete-inclusion hypotheses for their hypergroup and Galois correspondences fail. This is stronger than merely lacking a finite automorphism group.

The obstruction appears at the relevant conformal scale. Carpi's Theorem 5.1 gives infinite statistical dimension for \(\operatorname{Vir}_c\)-sectors of lowest weight \(h\ge(c-1)/24\). At \(c=24n\), every integral \(h\ge n\) lies in that range. The already established [Virasoro decomposition](unitarity-reduction.md#virasoro-positivity), with primary multiplicities \(r_h\), gives

\[
\dim V_n=p(n)-p(n-1)+\sum_{h=1}^{n}r_h\,p(n-h),
\tag{15}
\]

where \(p\) is the partition function. In particular, any primary summand born at the critical weight \(n\) belongs to an infinite-statistical-dimension sector. This does not assert that \(r_n\) is always nonzero; it identifies the sector type of precisely that otherwise unconstrained contribution. A universal averaging argument over (14) would have to accommodate these sectors and preserve the graded trace. Replacing a finite sum by a countable sum of finite sectors is insufficient.

Finite generalized orbifolds do not avoid the construction issue. [Bischoff, Theorem 5.16 and the paragraph preceding it](https://arxiv.org/pdf/1608.00253#page=31) characterize proper hypergroup actions and the categories of their fixed nets; constructing the action without an already known subnet is explicitly a separate problem. The distinction is also visible directly: selecting a fusion category or a finite-index inclusion inside one local hyperfinite factor does not provide compatible vacuum-preserving maps on all intervals. The supplied extension equivalence acts after the actual conformal base has been found.

## Reflection and positive energy

A further tempting repair is to unfold \(V\otimes\overline V\) and use the reversed braiding as a positive-energy chiral mirror. The two operations needed for this have different effects.

For reflection \(r(z)=\bar z\), reflection alone gives

\[
A^r(I)=A(rI),\qquad U^r(g)=U(rgr),\qquad L_0^r=-L_0.
\tag{16}
\]

It reverses the energy spectrum. At the Lie-algebra level \(L_m\mapsto-L_{-m}\) changes the central charge to \(-c\). This is not a positive-energy chiral net.

Let \(C:\mathcal H\to\overline{\mathcal H}\) be the canonical antiunitary conjugation. Combining conjugation with reflection restores positive energy:

\[
A^{cr}(I)=CA(rI)C^{-1},\quad
U^{cr}(g)=CU(rgr)C^{-1},\quad
L_0^{cr}=CL_0C^{-1}.
\tag{17}
\]

However, PCT gives an antiunitary \(J\) with \(JA(I)J=A(rI)\) and \(JU(g)J=U(rgr)\); see [CKLW, §3.3, equations (30)–(32)](https://arxiv.org/html/1503.01260#S3.SS3). Therefore the linear unitary \(CJ\) identifies \(A\) and \(A^{cr}\) as orientation-preserving indexed conformal nets. Their DHR braidings agree under this isomorphism. Positivity has been restored by returning to an isomorphic chiral net, not by constructing a new reversed-category partner.

A full two-dimensional theory with left and right copies does have opposite braidings, but its grading uses both chiral Hamiltonians. Treating the right orientation as the same spatial chiral orientation produces \(L_0^L-L_0^R\), unbounded below. Using \(L_0^L+L_0^R\) follows time evolution instead, and spacelike locality of the full theory is not chiral locality along that time direction. No positive-energy chiral common base follows from this relabeling.

The genuine mirror construction requires an actual embedding. [Bischoff, Proposition 4.6](https://arxiv.org/pdf/1511.08931#page=8) identifies a positive-energy realization of \(\operatorname{Rep}(B)^{\mathrm{rev}}\) with a normal cofinite embedding of \(B\) into a holomorphic net; once that embedding is supplied, its coset gives the partner. It is not furnished by reflection alone.

### Negative central charge is not an algebraic repair

Dropping unitarity also cannot insert a rational negative-charge mirror factor into a target. By [conformal-base positivity](nonunitary-extension.md#tensor-and-mirror-consequence), every strongly rational tensor factor \(B\) of a full conformal base of a holomorphic target has nonnegative irreducible lowest weights and a positive vacuum \(S\)-column. These facts force \(c(B)\ge0\).

To prove this last assertion, suppose \(c(B)<0\). With characters \(f_i\) and \(h_i\ge0\), modularity gives

\[
f_0(it)=\sum_i S_{0i}f_i(i/t)\longrightarrow0
\qquad(t\downarrow0),
\tag{18}
\]

because every leading exponent \(h_i-c(B)/24\) is strictly positive and there are finitely many characters. But the vacuum term alone gives \(f_0(it)\ge e^{\pi c(B)t/12}\to1\), a contradiction. Hence a negative-charge rational tensor factor cannot occur in an eligible full conformal base, irrespective of its abstract reversed category. Increasing the charge of a positive auxiliary does not change that factorwise conclusion.

## Resulting construction target

The two candidate mechanisms are now specified exactly. Tensoring and extending over a base that retains \(V\) preserves it as a tensor factor. Canonical diagonal closure gives its swap orbifold, and the corresponding full conformal coset is trivial. Canonical sector doubling is trivial for holomorphic nets; reflection either violates positive energy or returns the same chiral net. The universal generalized fixed-point construction does produce \(\operatorname{Vir}_c\), but at infinite, non-discrete index.

A useful finite construction must therefore supply an actual proper rational conformal subalgebra that is entangled with the target, together with independently controlled holomorphic extensions. Complete unitarity and the supplied extension correspondence then construct and compare its endpoints; they do not locate that subalgebra. Alternatively one would need a new graded-trace transfer theorem for the non-discrete Virasoro inclusions (13), including the infinite-statistical-dimension sectors at (15). Neither requirement is fulfilled here. The universal Lin–Pei proposition remains unresolved.

The new deductions received author readback. No numerical family check or separate independent audit was commissioned.
