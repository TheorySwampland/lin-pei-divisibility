# Net topology and loss of the arithmetic obstruction

Research date: 2026-10-28. The supplied unitary VOA–net theorem is adopted at commit `1581d4c` under its original hypotheses. The universal Lin–Pei assertion remains unresolved. The useful deduction here is an exact calculus showing when tensor stabilization preserves, weakens, or completely erases its arithmetic obstruction. The existing net-theoretic barriers are inherited rather than presented as new results.

## Arithmetic obstruction

For a target VOA of central charge \(24n\), write

\[
Z_V=P_V(j),\qquad a(V)=P_V(0),\qquad
\epsilon(V)=\frac{n a(V)}{12}\pmod{\mathbb Z}\in\mathbb Q/\mathbb Z.
\tag{1}
\]

The inherited character reduction gives \(a(V)\equiv\dim V_n\pmod{24}\), so Lin–Pei is exactly \(\epsilon(V)=0\). Its possible values form the cyclic subgroup of order

\[
d_n=\frac{12}{\gcd(12,n)}.
\tag{2}
\]

The target modular form is \(\Delta^{-2n}P_V(j)\), of weight \(-24n\). The TMF image calculation gives

\[
\frac{\Delta^{-2n}\mathbb Z[j]}
{\Phi(\pi_{-48n}\mathrm{TMF})}
\simeq\mathbb Z/d_n.
\tag{3}
\]

Equations (1)–(3), including the negative degree and the normalization, are inherited from the old unit's [relative index class](../../lin-pei-divisibility-2/work/relative-index-class.md). The primary calculation is also [Lin–Pei, v2, equations (2.3)–(2.9)](https://arxiv.org/html/2112.10724v2#S2). They supply an exact arithmetic test; they do not supply a map from every VOA to TMF.

## Tensor stabilization theorem

**Proposition.** Let \(V,W\) have central charges \(24n,24m\), respectively, and put \(a=a(V)\), \(b=a(W)\). Then

\[
a(V\otimes W)=ab,\qquad
\epsilon(V\otimes W)=b\epsilon(V)+a\epsilon(W).
\tag{4}
\]

**Proof.** Tensor-product characters multiply, so \(P_{V\otimes W}=P_VP_W\). Evaluation at \(j=0\) gives the first equality. The second is the elementary identity

\[
\frac{(n+m)ab}{12}
=b\frac{na}{12}+a\frac{mb}{12}
\]

reduced modulo \(\mathbb Z\). No unitarity or integral VOA model is used. ∎

Thus the obstruction is a degree-weighted derivation relative to the character augmentation \(P\mapsto P(0)\). It is not multiplicative as a scalar invariant.

Suppose a family of auxiliary VOAs \(W_i\) is already known to satisfy Lin–Pei. Write \(b_i=a(W_i)\). If Lin–Pei has also been established for every \(V\otimes W_i\), then the exact information obtained from these statements is

\[
b_i\epsilon(V)=0\quad\text{for every }i.
\tag{5}
\]

Inside the cyclic group of order \(d_n\), the common kernel has order

\[
g=\gcd(d_n,b_1,b_2,\ldots).
\tag{6}
\]

For finitely many auxiliaries this is Bézout's identity, and an arbitrary set generates the same ideal as a finite subset. Therefore these stabilized divisibility statements force the original divisibility for every possible residue precisely when \(g=1\). If \(g>1\), the arithmetic statements leave a residual subgroup of order \(g\); this does not assert that a VOA realizes a nonzero element of that subgroup.

There is a particularly severe loss for a common net stabilization. Let

\[
E=V_{E_8^{\oplus3}},\qquad Z_E=j.
\]

Then \(a(E)=0\), so

\[
\epsilon(V\otimes E^{\otimes r})=0
\qquad(r\ge1)
\tag{7}
\]

for every eligible \(V\), without using \(\epsilon(V)=0\). Indeed, its character polynomial is \(P_V(j)j^r\), which has zero constant coefficient. Consequently a construction that produces a TMF lift only after adjoining a positive number of these lattice factors supplies no information about the original target. The loss is exact, rather than a possible denominator problem.

More generally, an auxiliary lattice VOA whose rank is a positive multiple of 24 has \(a(W)\in24\mathbb Z\) by the lattice result recalled in the same Lin–Pei source. Equation (4) again annihilates the whole possible obstruction group. This is a structural use of an already established theorem, not a new scan of lattice families.

## Exact defect invisible to higher tensor powers

Repeated application of (4) gives

\[
\epsilon(V^{\otimes k})
=k a(V)^{k-1}\epsilon(V)
=\frac{kn a(V)^k}{12}\pmod{\mathbb Z}.
\tag{8}
\]

**Proposition.** For integers \(n\ge1\) and \(a\), the divisibility statements

\[
12\mid kna^k\qquad\text{for every }k\ge2
\tag{9}
\]

hold precisely when the instances \(k=2,3\) hold. If they hold but \(12\nmid na\), then necessarily and sufficiently

\[
n\text{ is odd},\qquad a\equiv2\pmod4,
\qquad3\mid na.
\tag{10}
\]

**Proof.** The \(k=2\) condition modulo three is \(3\mid na\), which then proves every instance modulo three. For the two-primary condition, let \(s=v_2(n)\) and \(t=v_2(a)\), with \(a=0\) treated separately as immediate. The square and cube require

\[
1+s+2t\ge2,\qquad s+3t\ge2.
\]

If \(s\ge2\), every instance holds. If \(s=1\), the cube requires \(t\ge1\), and the original two-primary target holds. If \(s=0\), the square requires \(t\ge1\), sufficient for every power \(k\ge2\); the original target requires \(t\ge2\). Thus the only undetected failure is \(s=0,t=1\), exactly (10). ∎

The formal residue \(n=1,a=6\) illustrates (10): all higher powers meet their corresponding numerical condition, while the original one fails. It is an arithmetic witness against a tensor-power inference, not a VOA counterexample. Recovering the missing factor two requires information beyond the divisibility of ordinary higher tensor powers, such as an actual integral symmetric-power operation that retains the relevant diagonal term.

## Scope of the current topological construction

The old unit already establishes the precise [net bridge](../../lin-pei-divisibility-2/work/net-bridge.md), the [Morita-unit obstruction](../../lin-pei-divisibility-2/work/morita-character-boundary.md), and the [relative spin/string test](../../lin-pei-divisibility-2/work/relative-index-class.md). These include the distinction between a fully dualizable net and a character-carrying boundary condition. The present arithmetic calculation shows why adding a standard holomorphic lattice factor cannot repair that distinction by cancellation.

The current primary sources inspected here do not supply the missing universal construction:

* [Bartels–Douglas–Henriques, *Conformal Nets V*, arXiv:1905.03393v1, Theorem B](https://arxiv.org/pdf/1905.03393v1), supplies full dualizability for a finite-index conformal net. Its stated cobordism-hypothesis application is a framed three-dimensional topological theory.
* [Douglas–Henriques, arXiv:1103.4187v1, §§6–7](https://arxiv.org/pdf/1103.4187v1), constructs the stable \(\nu\)-invariant of invertible nets and detects a primitive 24th root on a free fermion. This invariant has no stated coefficient-extraction map for \(\dim V_n\).
* [Tachikawa–Yamashita, arXiv:2305.06196v3, Conjecture A.8](https://arxiv.org/html/2305.06196v3#A1.SS2), still labels the relevant character-compatible VOSA-to-TMF assignment as a conjecture and assumes a unitary self-dual VOSA.
* The author’s primary description of the newer Berwick-Evans–Johnson-Freyd–Yamashita project, [Johnson-Freyd, 2025 talk “Does equivariant elliptic cohomology extend to the cusp?”](https://categorified.net/talks.html), proposes representation-twisted values of equivariant \(\mathrm{Tmf}\) subject to a faithfulness condition. Its stated topic is equivariance at the cusp, with a separate obstruction to genuine equivariant string orientation. The description does not assert a character-compatible TMF lift for every holomorphic VOA. An automated secondary summary that suggests such a universal theorem therefore cannot be used as that input.

The viable net/topology target remains a character-sensitive boundary or index construction before stabilization, with a comparison that preserves the cyclic obstruction (3). Even a successful construction for all unitary VOAs would retain a separate gap for the full nonunitary class in the question. No new independent-review task, family verification, or numerical experiment was used in this route.

## Frobenius–Schur rotation and the selected cubic trace

The [critical-order calculation](critical-order.md#a-scalar-substitute-with-the-exact-arithmetic-strength) supplies an order-independent scalar with the full arithmetic strength of the conjecture. Put \(H=V_n\), \(D=\dim H\), and let

\[
K=o(\tau_n)|_H=\lambda I_H,\qquad
\tau_n=\frac D{12}\omega,\qquad
\lambda=\frac{nD}{12}.
\]

Its selected trace is

\[
\mathcal T_3=\operatorname{Tr}_H(K^2)
=\lambda^2D=\frac{n^2D^3}{144},
\qquad
\mathcal T_3\in\mathbb Z\Longleftrightarrow12\mid nD.
\tag{11}
\]

There is an exact permutation realization of (11), but the inserted operator destroys precisely the finite-order identity that makes Frobenius–Schur indicators cyclotomic integers.

**Proposition.** Let \(C_r\) be cyclic permutation on \(H^{\otimes r}\), for \(r\ge2\), and set

\[
T_r=(K\otimes K\otimes I^{\otimes(r-2)})C_r.
\]

Then

\[
\boxed{
\operatorname{Tr}_{H^{\otimes r}}T_r=\mathcal T_3,\qquad
T_r^r=(K^2)^{\otimes r}=\lambda^{2r}I.
}
\tag{12}
\]

**Proof.** The usual cycle contraction gives
\(\operatorname{Tr}((A_1\otimes\cdots\otimes A_r)C_r)
=\operatorname{Tr}(A_r\cdots A_1)\), with the product order depending only on the chosen cyclic orientation. It follows directly by writing the trace in a tensor-product basis. For the second identity, multiply the \(r\) conjugates of the diagonal tensor operator under \(C_r\). Every tensor factor receives exactly two copies of \(K\). In the present application \(K\) is scalar, so \(T_r=\lambda^2 C_r\). ∎

[Ng–Schauenburg, arXiv:math/0503167v2, Theorem 5.1](https://arxiv.org/pdf/math/0503167v2), obtains cyclotomic integrality from the identity \((E_H^{(r)})^r=I\) for the genuine pivotal rotation on \(\operatorname{Hom}(\mathbf1,H^{\otimes r})\). In ordinary vector spaces this rotation is \(C_r\), and its trace is \(D\). Equation (12) exhibits the exact failure of that premise for the selected contraction: when \(D>0\), the decorated rotation has finite order only if \(\lambda^2\) is a root of unity. Since \(\lambda\) is nonnegative rational, this requires \(\lambda=1\); \(K=0\) is a separate zero-trace case. Cyclotomic integrality of a genuine indicator therefore does not imply integrality of the decorated trace.

This failure is not removed by replacing the duality pairing. If evaluation is multiplied by a nonzero scalar \(s\), coevaluation must be multiplied by \(s^{-1}\) to preserve the snake identities. These factors cancel in the genuine rotation. Keeping the original coevaluation instead would insert a scalar endomorphism into a snake, which recreates the failure in (12). Thus normalization of a pivotal duality cannot absorb both Casimir factors while retaining their scalar.

There is also a direct finite-group version. If \(H\) carries a representation of a finite group \(G\), the invariant subspace \((H^{\otimes r})^G\) is preserved by cyclic permutation. On that subspace the decorated rotation remains \(\lambda^2 C_r\), so its trace is \(\lambda^2\nu_r(H)\), rather than a new genuine indicator. For \(G\) trivial this is exactly (11). Passing to an invariant subspace alone supplies no cancellation of \(\lambda^2\).

The numerical data \(n=1,D=6\) make the distinction concrete without asserting a VOA realization: the ordinary cyclic indicator is \(6\), while the decorated trace is \(3/2\). The vector space, its perfect complex duality, and every permutation action exist normally. Consequently an identity using only finite-dimensional vector spaces, duality, and permutations cannot establish integrality of (11) for all such data. A successful indicator construction must use an additional relation from the actual VOA products and descendants.

Finally, these finite vector spaces must not be conflated with full sectors. For a holomorphic VOA the vacuum is the simple tensor unit of its module category, whose indicators are \(1\). Replacing it by the multiplicity object \(H\otimes V\) gives indicator \(D\), reproducing the ordinary-vector-space calculation. A finite conformal-energy projection is not a module intertwiner; the existing net obstruction cited above still applies. A permutation orbifold might supply an additional object with a useful indicator, but an equality between that genuine indicator and the complete contraction (11) is the missing mathematical statement, not a consequence of categorical cyclotomicity.
