# Actual inner orbifolds and the inverse-current obstruction

## Result

The rank-three norm-isotropy construction does not supply the bilateral inner neighbors contemplated at the end of the [previous batch](undoubled-residue-transfer.md#lattice-isotropy-and-the-missing-realization). Its conditional theorem remains valid, but its proposed use in the residual norm-divisible class is blocked by the actual sector structure.

Let \(L\) be the full integral-charge lattice of a strongly rational holomorphic complex VOA \(W\), let \(p=2\) or \(3\), and choose

\[
h\in L\setminus pL,
\qquad q(h)=\frac{(h,h)}2\in p^2\mathbb Z,
\qquad \delta=h/p.
\]

The [toral positivity result](inner-twist-positivity.md) supplies an eligible strongly rational holomorphic CFT-type cyclic orbifold \(X=W^{\operatorname{orb}(\exp(2\pi i\delta_0))}\). Its inverse quantum symmetry is a current exponential if and only if \(\delta\notin L^*\). If \(q(L)\subset p\mathbb Z\), polarization instead forces \(\delta\in L^*\) for every candidate, and the inverse cannot be current-defined.

This also proves a redundancy statement. Outside that obstruction, \((h,L)\not\subset p\mathbb Z\), so \(q(L)\not\subset p\mathbb Z\). An original integral current already has norm index prime to \(p\); the [current theorem](ternary-fusion-integrality.md#a-finite-integral-current-operation) then gives \(3\mid\dim W_n\) for \(p=3\), or \(4\mid\dim W_n\) for \(p=2\). Thus the bilateral norm-\(p^2\) criterion adds no new same-prime arithmetic: it is unavailable precisely where the old current criterion leaves a residue.

The actual forward orbifold is still useful structural data. In the obstructed case it simultaneously extends the lattice and its commutant. The seed residue survives in a specific off-diagonal branching coefficient, although it disappears from the total orbifold character. That coefficient is derived below using the actual twisted modules.

This note uses the eighth-batch results as inputs. Its new derivations await independent review. Endpoint eligibility and inverse innerness are separate issues throughout; the companion [inverse-current note](inner-neighbor-inverse-current.md) gives the exact source and current calculation.

## Lattice and commutant input

Choose a Cartan current space \(\mathfrak h\subset W_1\), of rank \(r\). The maximal lattice and Heisenberg-commutant results give a positive-definite even lattice \(L\), a strongly rational VOA \(C\) with \(C_1=0\), and the actual decomposition

\[
W=\bigoplus_{a\in A} C_a\otimes V_{a+L},
\qquad A=L^*/L.
\tag{1}
\]

Here all summands occur, \(C_a=C^{\tau(a)}\), and \(\tau\) is a ribbon-reversing equivalence from the lattice module category to \(\operatorname{Rep}(C)\). In particular, every \(C_a\) is a simple current and

\[
h(C_a)\equiv-q(a)\pmod{\mathbb Z}.
\tag{2}
\]

The lattice/coset regularity in this specific setting is unconditional; it is not the general coset rationality conjecture. The source chain is Mason, [arXiv:1110.0544v1, Theorem 1](https://arxiv.org/abs/1110.0544); Creutzig–Kanade–Linshaw–Ridout, [arXiv:1611.00305v1, Section 4.3](https://arxiv.org/abs/1611.00305); and Höhn–Möller, [arXiv:2303.17190v2, Propositions 4.3 and 5.1](https://arxiv.org/abs/2303.17190). The companion note records the precise intermediate hypotheses. No Hermitian unitarity enters this package.

Every momentum in \(L^*\) occurs in (1). Consequently the full group of inherited currents with integral zero-mode spectrum is

\[
\{x\in\mathfrak h:(x,L^*)\subset\mathbb Z\}=L.
\tag{3}
\]

This identifies the full lattice used in the norm-isotropy proposition, rather than merely an arbitrary sublattice of integral currents.

## Actual shifted sector

Put \(g=\exp(2\pi i\delta_0)\), with \(h,p,\delta\) as above, and write \(R=q(\delta)\in\mathbb Z\). The order of \(g\) is exactly \(p\). Li's actual inner-twisted module construction gives

\[
W(g^i)=\bigoplus_{a\in A}C_a\otimes V_{a+i\delta+L}.
\tag{4}
\]

The energy shift is \(L_0\mapsto L_0+i\delta_0+i^2R\), so the action has type zero. In (4), a momentum \(\lambda\in a+L\) contributes a change in weight congruent to

\[
i(\delta,\lambda)+i^2R\pmod{\mathbb Z}.
\tag{5}
\]

The ordinary twisted modules and their integer-weight projections are the actual objects in the cyclic extension. See Möller–Rayhaun, [arXiv:2410.18166v2, Sections 8.3–8.4](https://arxiv.org/html/2410.18166v2), for (4) and the projection formula.

The separate [toral positivity derivation](inner-twist-positivity.md#strict-positivity-of-every-nontrivial-toral-twist) proves that every nonvacuum \(C_a\) in (1) has strictly positive lowest weight. Its exact shifted minimum is

\[
\rho_{i\delta}=\min_{a\in A}
\left(h(C_a)+\min_{\lambda\in a+L}q(\lambda+i\delta)\right)>0
\qquad(0<i<p).
\tag{5a}
\]

For the vacuum class the lattice minimum is positive because \(i\delta\notin L\); all other classes have positive commutant weight. The cited derivation supplies these inputs without assuming unitarity. The usual type-zero cyclic extension theorem therefore makes \(X\) strongly rational, holomorphic and of CFT type. This resolves forward eligibility; it does not assert inverse innerness.

Denote the actual integer-weight sector by \(\mathcal X_i\), with \(\mathcal X_0=W^g\), so that

\[
X=\bigoplus_{i\bmod p}\mathcal X_i.
\]

The inverse quantum symmetry \(g^*\) acts on \(\mathcal X_i\) as \(\zeta_p^i\).

## Exact inverse-current criterion

If \(\delta\notin L^*\), there exists \(u\in L\) with \((u,h)\equiv1\pmod p\). On a state of inherited momentum \(\lambda+i\delta\), the current \(k=pu\) has charge

\[
(k,\lambda+i\delta)=p(u,\lambda)+i(u,h)\in\mathbb Z.
\]

Thus

\[
\exp(2\pi i k_0/p)|_{\mathcal X_i}=\zeta_p^i,
\tag{6}
\]

which realizes the actual inverse. This argument checks integrality on every selected twisted sector, not just invariance of the current in \(W^g\).

Now suppose \(\delta\in L^*\setminus L\). In the \(i\)-th nontrivial twisted sector choose the old class \(a=-i\delta+L\) and momentum \(-i\delta\). Equation (4) then contains the nonzero zero-Heisenberg-charge space

\[
C_{-i\delta+L}\otimes F_0.
\tag{7}
\]

Its weights are integral by (2) and \(q(\delta)\in\mathbb Z\), so it survives in \(\mathcal X_i\). Every inherited Cartan exponential acts trivially on (7), whereas \(g^*\) acts as \(\zeta_p^i\).

This rules out every semisimple current presentation of \(g^*\), including one proposed outside the inherited Cartan. Indeed, if \(g^*=\exp(2\pi i k_0/p)\), then \(k_0k=0\), so \(k\) is fixed and belongs to \((W^g)_1\). Its semisimple zero mode makes it a semisimple element of this reductive Lie algebra. Conjugate \(k\) into its inherited Cartan using exponentials of \((W^g)_1\) zero modes. Those conjugations commute with \(g^*\), so the same automorphism would have an inherited Cartan presentation, contradicting (7).

This proof does not assume that the endpoint has the same weight-one rank. Möller–Rayhaun explicitly identify this situation as case IIb immediately after Proposition 8.11: it permits a current-generated forward action but excludes an inner inverse. A bilateral inner-neighbor pair is a strictly stronger condition.

If \(q(L)\subset p\mathbb Z\), then

\[
(L,L)\subset p\mathbb Z
\quad\Longrightarrow\quad h/p\in L^*
\]

for every \(h\in L\). This proves the obstruction for all norm-isotropy candidates in the residual class, independently of rank. Conversely, the existence of (6) makes \((h,L)\not\subset p\mathbb Z\); polarization gives \(q(L)\not\subset p\mathbb Z\), proving the redundancy statement in the result paragraph.

## Actual commutant extension

Assume from now on the obstructed case \(\delta\in L^*\setminus L\), and write

\[
J=\langle\delta+L\rangle\subset A.
\]

It is an isotropic subgroup of order \(p\). Since \((\delta,L)\subset\mathbb Z\), the phase in (5) depends only on \(a\). For \(i\ne0\), its integral-weight condition is precisely \(a\in J^\perp\). The untwisted fixed-point condition is the same. In the canonical type-zero normalization, the \(g\)-phase on the \(i\)-twisted component is

\[
\exp\bigl(2\pi i((\delta,a)+iR)\bigr)
=\exp\bigl(2\pi i(\delta,a)\bigr).
\]

Thus the literal sector decomposition is

\[
\boxed{
\mathcal X_i=\bigoplus_{a\in J^\perp}
C_a\otimes V_{a+i\delta+L}.
}
\tag{8}
\]

There is no freely chosen multiplicity or fixed-point resolution: the simple-current action on the group \(A\) is free, and each displayed summand occurs once.

Set

\[
L_J=L+\mathbb Z\delta,
\qquad C_J=\bigoplus_{j\in J}C_j.
\tag{9}
\]

Equation (8) realizes both extensions inside \(X\), and they form a commuting conformal pair. Their actual simple-current branches are indexed by \(J^\perp/J\). For \(f_a=Z_{C_a}\), \(g_a=Z_{V_{a+L}}\), the original and new characters are

\[
Z_W=\sum_{a\in A}f_ag_a,
\]

\[
\boxed{
Z_X=\sum_{\bar a\in J^\perp/J}
\left(\sum_{j\in J}f_{a+j}\right)
\left(\sum_{j\in J}g_{a+j}\right).
}
\tag{10}
\]

This is an actual simultaneous extension of the two members of the conformal pair. Each factor in (10) is the corresponding induced module character, rather than a hypothetical modular invariant.

The inherited Heisenberg commutant is exactly \(C_J\). It may acquire new weight-one currents:

\[
(C_J)_1=\bigoplus_{j\in J}(C_j)_1.
\tag{11}
\]

Since the centralizer of the inherited Cartan in \(X_1\) is its direct sum with \((C_J)_1\),

\[
\operatorname{rank}X_1=r+\operatorname{rank}(C_J)_1.
\tag{12}
\]

Consequently \(L_J\) need not be the maximal associated lattice of \(X\). It is nevertheless the exact lattice of integral currents within the inherited Cartan: the momentum set there is \(L_J^*\), since every such momentum already occurs in \(\mathcal X_0\), and adding \(i\delta\) preserves this set.

## The surviving critical residue

Let \(c_W=c_X=24n\), \(D=\dim W_n\), and \(D_X=\dim X_n\). The critical dimension of the first nontrivial sector is the actual coefficient

\[
t=\dim(\mathcal X_1)_n
=\operatorname{CT}\sum_{a\in J^\perp}f_a g_{a+\delta}.
\tag{13}
\]

For \(p=3\), the other nontrivial sector has the same critical dimension by contragredience. Apply the already established cyclic residue formula to the actual outer inverse \(g^*\). It gives

\[
p=3:\qquad D\equiv3D_X-8t\equiv t\pmod3.
\tag{14}
\]

For \(p=2\), the forward current action gives even \(D_X\), so the inverse formula gives

\[
p=2:\qquad D\equiv2D_X-3t\equiv t\pmod4.
\tag{15}
\]

Thus the same-prime seed residue is retained exactly in the off-diagonal term (13). The total character (10) combines sectors in a way that loses this information. In particular, the ternary Lin–Pei component becomes \(3\mid nt\), while its dyadic component becomes \(4\mid nt\). This is a concrete branching-coefficient target for the actual commutant extension, not an inverse-current theorem.

### The actual outer grading and its elliptic phase

The inverse restriction to the conformal pair in (9) is explicit. Give \(C_{j\delta+L}\subset C_J\) and \(V_{k\delta+L}\subset V_{L_J}\) their natural degree \(j\) and \(k\) in \(\mathbb Z/p\mathbb Z\). On their tensor product, \(g^*\) acts as \(\zeta_p^{k-j}\). Thus

\[
g^*|_{C_J\otimes V_{L_J}}
=\sigma_C^{-1}\otimes\sigma_L,
\tag{15a}
\]

where the two displayed automorphisms are the actual extension gradings. This asserts the restriction of the existing inverse; it does not assume that either factor grading separately extends to all of \(X\).

For the inherited integral current \(\delta\), refine the lattice characters by \(y^{\delta_0}\), and write

\[
\Phi_b(\tau,z)
=\operatorname{Tr}_X\!\left((g^*)^bq^{L_0-n}y^{\delta_0}\right).
\]

The literal branching gives

\[
\Phi_b
=\sum_{\bar a\in J^\perp/J}
\left(\sum_{j\bmod p}\zeta_p^{-bj}f_{a+j\delta}\right)
\left(\sum_{k\bmod p}\zeta_p^{bk}g_{a+k\delta}(\tau,z)\right).
\tag{15b}
\]

Changing the orbit representative multiplies the two factors by inverse phases, so the product is well-defined. Completing the square after shifting a lattice momentum by \(\delta\) proves

\[
\boxed{
\Phi_b(\tau,z+1)=\Phi_b(\tau,z),\qquad
\Phi_b(\tau,z+\tau)=
\zeta_p^{-b}q^{-R}y^{-2R}\Phi_b(\tau,z).
}
\tag{15c}
\]

The extra root of unity records the actual change of quantum sector under this lattice shift. It must be retained in a Jacobi argument for the inverse action. In particular, replacing (15c) by the untwined scalar elliptic law discards precisely the grading needed to recover (13).

There is an elementary information loss even before imposing modularity. On each \(J\)-orbit, the extension branching map is the row vector \(b=(1,\ldots,1)\), so the ordinary product in (10) uses \(b^{\mathsf T}b\). The cross-term (13) uses a cyclic permutation matrix. The former has rank one, while the latter has rank \(p\), also after reduction modulo \(p\). Thus the separate ungraded extension characters do not determine the cross-term as a bilinear expression: the augmentation kernel of \(b\) remains relevant. This is a statement about the actual branching map, not a claim that arbitrary vectors in its kernel are realizable VOA characters. A further arithmetic theorem would need the graded characters (15b), their mixed elliptic law (15c), or additional genuine VOA structure.

### What the new integral current detects

The new inherited current \(\delta\in L_J\) has norm index \(R=q(h)/p^2\). However, applying its ordinary current divisor to the total critical dimension does not recover the lost seed residue. The exact forward formulas give

\[
p=3:\qquad D_X\equiv\frac{q(h)}3D=3RD\equiv0\pmod3,
\tag{16}
\]

\[
p=2:\qquad D_X\equiv\left(2+\frac{q(h)}2\right)D
=2(1+R)D\pmod4.
\tag{17}
\]

For \(p=3\), any prime-to-three current in the endpoint merely repeats (16). For \(p=2\), if \(R\) is odd then (17) already gives \(4\mid D_X\), with no constraint on \(D\).

The same limitation holds for all newly integral currents in the inherited Cartan. In the residual dyadic class \(q(L)\subset2\mathbb Z\), either some old current has norm index \(2\pmod4\), already forcing even \(D\), or \(q(L)\subset4\mathbb Z\). In the first case (17) already gives \(4\mid D_X\). In the second case \((L,L)\subset4\mathbb Z\), and for \(u\in L\), \(j\in\mathbb Z\),

\[
q(u+j\delta)=q(u)+j(u,h)/2+j^2R\equiv jR\pmod2.
\]

If \(R\) is even, all those new current indices remain even, so their dyadic divisor requires at most the already known evenness of \(D_X\). If \(R\) is odd, (17) already supplies its full dyadic divisor. Hence inherited-current divisibility on the new endpoint adds no seed condition beyond the old current theorem.

A new odd-index current in \((C_J)_1\), when \(R\) is even, would give the narrower extra implication \(2\mid D\) from (17). Such a current is not guaranteed by the extension, and this implication still cannot detect the residual case \(D\equiv2\pmod4\). Any stronger argument must control (13), or additional actual branching data, rather than only the total endpoint dimension.

## Research boundary

The actual inverse-current condition is now decided for the norm-\(p^2\) candidates. Forward eligibility is supplied by the separate toral positivity result; it cannot turn a case-IIb inverse into a current action. The rank-three finite-field argument therefore supplies actual eligible forward orbifolds, but it does not provide new bilateral inner-neighbor arithmetic in the residual norm-divisible class.

The remaining construction information is the real commutant extension \(C\subset C_J\), its possible new weight-one space, and the explicit off-diagonal coefficient (13). The pointed-character branch is investigating that coefficient. No general vanishing of its required residue and no eligible counterexample is established here.
