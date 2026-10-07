# Permutation duality gate

Status: bounded source and mathematical assessment, 2026-10-07. The proposed alternating-form mechanism is absent for the cyclic, dihedral, and symmetric permutation fixed bases considered here. This conclusion concerns actual strongly rational holomorphic VOAs, and the separate formal model below explains why adding the resulting symmetry-of-form data does not remove the existing formal obstruction. No universal divisibility theorem or new seed construction is claimed.

## Actual category

Let \(V\) be strongly rational and holomorphic with central charge \(24n\), \(n>0\). Put \(A=V^{\otimes k}\), with \(k=2,3,4\), and let \(G\leq S_k\) be one of the cyclic groups \(C_k\), the reversal extension \(D_{2k}=C_k\rtimes C_2\) for \(k=3,4\), or \(S_k\). Here \(D_{2k}\) has order \(2k\); for \(k=2\), the faithful permutation group is just \(S_2=C_2\).

[Evans–Gannon, Theorem 4(a)](https://arxiv.org/pdf/1804.11145#page=20) applies to these actual permutation actions: all the groups are solvable, and the seed central charge is divisible by 24. It gives the untwisted double category

\[
\operatorname{Rep}(A^G)\simeq\operatorname{Rep}D(G).
\tag{1}
\]

In particular, the anomaly class is trivial for every integer \(n\), rather than retaining an \(n\)-dependent sign. This is the VOA statement in that theorem, without assuming a VOA-to-conformal-net correspondence. The paper defines its completely rational VOA hypothesis as regular, \(C_2\)-cofinite, simple, self-dual, and of CFT type.

The canonical positive categorical structure is the relevant one in (1). Positivity also follows directly here: any nonidentity permutation has a cycle of length greater than one and hence a strictly positive twisted vacuum weight, while a nontrivial untwisted group constituent contains no vacuum. Thus the standard positive structure on the double agrees with the VOA structure. There is no change of pivotal convention available to manufacture a negative indicator.

[Guralnick–Montgomery, Theorem 1.1](https://arxiv.org/pdf/math/0703681#page=2) proves that every simple module of the untwisted double of a finite real reflection group has Frobenius–Schur indicator \(+1\). Both \(S_k\) and \(D_{2k}\) are finite real reflection groups. Consequently every irreducible \(A^G\)-module for the specified symmetric or dihedral bases is self-contragredient with

\[
\nu_2(M)=+1.
\tag{2}
\]

[Möller, Proposition 3.3.7, printed page 91](https://d-nb.info/1226935397/34#page=92) identifies this categorical indicator with the symmetry sign of the actual invariant bilinear form on a self-contragredient irreducible VOA module. Hence these invariant forms are symmetric. Since \(L_0\) is self-adjoint for the invariant form, different weight spaces are orthogonal and its restriction to each weight space is nondegenerate. This imposes no evenness condition on a weight-space dimension.

For the cyclic bases, \(D(C_k)\) has one-dimensional simple objects indexed by \((a,\chi)\in C_k\times\widehat{C_k}\). An object is self-dual exactly when \(a^2=1\) and \(\chi^2=1\); every such object has indicator \(+1\). The other objects have indicator zero. Thus passing to the cyclic base also supplies no alternating constituent.

## Critical grade

For a full cycle \(g=(1\,2\,\cdots\,k)\), the actual permutation twisted module has underlying graded vector space \(V\), with

\[
L_0^{(g)}=\frac{L_0}{k}+n\left(k-\frac1k\right),
\qquad
L_0^{(g)}-kn=\frac{L_0-n}{k}.
\tag{3}
\]

This is [Barron–Dong–Mason, Theorem 3.9, proof of part (3)](https://arxiv.org/html/math/9803118#S3), also used in [the general permutation record](../work/permutation-general.md). Therefore its weight-\(kn\) space is exactly \(V_n\). Normalize the cyclic centralizer generator by

\[
\phi_g(g)=\exp\left(2\pi i(L_0^{(g)}-kn)\right).
\tag{4}
\]

It has order dividing \(k\) and acts trivially on this critical space. Choosing the opposite cycle convention replaces this generator by its inverse and leaves that conclusion unchanged. Other scalar normalizations merely relabel the centralizer character and cannot change (2).

The cyclic type calculation is consistent with the full anomaly theorem: the twisted vacuum weight is \(\rho_g=n(k-k^{-1})\), so

\[
k^2\rho_g=nk(k^2-1)\equiv0\pmod{k}.
\tag{5}
\]

For \(k=2\), the full-cycle critical constituent is already a self-dual bosonic simple current of the cyclic fixed base and has indicator \(+1\). For \(k=3,4\), the full-cycle flux is not self-dual in the cyclic double; reversal identifies the inverse flux over the larger fixed base, but the resulting self-dual constituent still has indicator \(+1\).

One can see this last sign without invoking all of Theorem 1.1. The standard double formula, [Schauenburg, Lemma 4.1](https://arxiv.org/pdf/1604.02378#page=9), specializes to

\[
\nu_2(g,\chi)=\frac1{|C_G(g)|}
\sum_{xgx^{-1}=g^{-1}}\chi(x^2).
\tag{6}
\]

For a full \(k\)-cycle in \(S_k\), or in \(D_{2k}\), with \(k=3,4\), the centralizer is \(\langle g\rangle\). Choose a reversal \(r\) with \(r^2=1\) and \(rgr=g^{-1}\). The inverting elements are exactly \(g^a r\), and all have square one. Each centralizer character is one-dimensional, so (6) equals \(k/k=1\), including for every possible scalar normalization of (4). At \(k=2\), both centralizer elements square to one, giving the same answer. There is therefore no residual sign depending on \(n\), on the critical conformal weight, or on a choice of reversal lift that changes the intrinsic indicator.

## Formal form model

The [frozen graded permutation construction](../work/permutation-general.md) allows arbitrary nonnegative graded dimensions \(c(e)=\dim W_e\), with a cycle rotation acting by \(\zeta_k^e\). Equip every \(W_e\) with an arbitrary nondegenerate symmetric complex bilinear form \(b_e\). Such a form exists in every dimension.

For the pair of oriented full-cycle sectors, let the fixed rotation act by \(\zeta_k^e\) on \(W_e^+\) and \(\zeta_k^{-e}\) on \(W_e^-\), and let reversal exchange the two copies. The pairing

\[
B_e\bigl((u,v),(u',v')\bigr)
=b_e(u,v')+b_e(v,u')
\tag{7}
\]

is symmetric, nondegenerate, invariant under both rotation and reversal, and pairs the inverse fluxes. This is a genuine dihedral linear representation, with reversal squaring to one. At \(e=0\), the multiplicity space identified with the seed critical grade is simply \(W_0\), whose dimension remains arbitrary.

More generally, the formal centralizer construction at each finite grade can be induced over conjugacy classes to a module of the ordinary double. For the specified dihedral and symmetric groups, every simple double factor admits a symmetric invariant form by (2). Tensor each such form with an arbitrary symmetric form on its graded multiplicity space and take the orthogonal direct sum. This equips the entire grade with the required indicator signs without restricting any multiplicity. In particular, for \(12\nmid n\), the formal violating seed \(j^n+1\), whose constant coefficient is \(1\bmod24\), admits this extra form data as well.

These are graded group-compatible forms, not a construction of vertex operators or their invariant pairings. The actual-VOA conclusion is instead supplied by (1), (2), and Möller's identification: in the categories under assessment the genuine invariant forms have precisely the symmetric sign already compatible with the formal model. Further locality or sewing information could impose restrictions, but an alternating canonical contragredient form in these small permutation fixed bases is not such information.

## Review

The author checked the source hypotheses and theorem statements, all seven displayed calculations, and the separation between actual VOA statements and the formal form model. No group sweep, seed reconstruction, or canonical-output edit was performed. This closes only the specified Frobenius–Schur and contragredient-form gate.

Root independently read the complete saved argument and checked the full-cycle conformal shift, critical centralizer label, inversion formula, cyclic self-duality cases, and symmetric formal multiplicity construction. The bounded conclusion passes: it excludes this alternating-form mechanism in the stated categories, without excluding further locality constraints.
