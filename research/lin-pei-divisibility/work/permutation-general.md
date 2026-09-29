# General permutation transform

Status: the graded-vector-space construction below is a complete formal derivation, independently reviewed by the construction-route agent and a separate permutation-theory agent. The construction-route agent separately reviewed the signed extension. It makes no assertion that the resulting functions are VOA characters. Closure for satisfying seeds is now proved for every finite permutation group by the [integral Jacobi argument](permutation-closure.md). The stronger comparison congruence proposed below was separately [disproved at degree nine](permutation-congruence.md); its initial finite evidence is retained for provenance.

## Definition

Let \(H\leq S_N\) and let \(f(\tau)=\sum_{e\geq-m}c(e)q^e\) be a modular function for \(\mathrm{SL}_2(\mathbb Z)\), holomorphic on the upper half-plane, with \(c(e)\in\mathbb Z_{\geq0}\), \(m\geq1\), and \(c(-m)=1\). For commuting \(x,y\in H\), each orbit \(\xi\) of \(\langle x,y\rangle\) has \(x\)-cycle length \(\lambda_\xi\), number of \(x\)-cycles \(\mu_\xi\), and shift \(0\leq\kappa_\xi<\lambda_\xi\) determined by \(y^{\mu_\xi}=x^{\kappa_\xi}\) on that orbit. Define

\[
F_H(f)(\tau)=\frac1{|H|}\sum_{xy=yx}\prod_{\xi}f\left(\frac{\mu_\xi\tau+\kappa_\xi}{\lambda_\xi}\right).
\]

This is the genus-one permutation formula in P. Bantay, [Characters and modular properties of permutation orbifolds](https://arxiv.org/abs/hep-th/9708120), equations (4) and (7); the geometric covering interpretation is also given in [Orbifoldization, covering surfaces and uniformization theory](https://arxiv.org/abs/hep-th/9808023). Here the formula is treated as a formal operation on functions.

## Positivity and integrality theorem

For every such seed and every finite permutation group \(H\),

\[
F_H(f)\in\mathbb Z[j],\qquad
F_H(f)=q^{-mN}+\sum_{e>-mN}b(e)q^e,\qquad b(e)\geq0.
\]

In particular, these properties survive every finite iteration of arbitrary permutation transforms.

### Graded space

Choose a graded vector space \(W=\bigoplus_{e\geq-m}W_e\) with \(\dim W_e=c(e)\). For fixed \(x\in H\), form

\[
W_x=\bigotimes_{C\text{ an }x\text{-cycle}}W^{(C)},
\]

where a vector in \(W_e^{(C)}\) has degree \(e/|C|\). Every homogeneous component is finite-dimensional: there are finitely many cycles, each factor has a lower degree bound, and hence fixing the total degree gives only finitely many tuples of factor degrees.

The centralizer of \(x\) in \(S_N\) is a product of wreath products \(C_\lambda\wr S_{a_\lambda}\), with \(a_\lambda\) the number of cycles of length \(\lambda\). It acts on \(W_x\): permutations interchange factors of the same cycle length, and rotation by one step in a \(\lambda\)-cycle acts on \(W_e\) as

\[
\exp(2\pi i e/\lambda).
\]

This is a genuine cyclic action because \(e\) is an integer, including when \(e\) is negative. Choosing an origin in each cycle gives the displayed wreath-product description; changing origins conjugates the representation and does not affect its trace. Restrict this representation to \(C_H(x)\).

### Trace calculation

If \(y\in C_H(x)\) cyclically permutes \(\mu\) factors of length \(\lambda\), with total internal rotation \(\kappa\), a basis tensor contributes to its trace precisely when the same basis vector occurs in all \(\mu\) factors. If that vector has original degree \(e\), its total degree is \(\mu e/\lambda\) and its eigenvalue is \(\exp(2\pi i\kappa e/\lambda)\). Thus this orbit contributes

\[
\sum_e c(e)q^{\mu e/\lambda}\exp(2\pi i\kappa e/\lambda)
=f\left(\frac{\mu\tau+\kappa}{\lambda}\right).
\]

Multiplication over the orbits gives exactly the summand in the definition. The conjugacy-class decomposition of the group sum now yields

\[
F_H(f)=\sum_{[x]\subset H}\frac1{|C_H(x)|}
\sum_{y\in C_H(x)}\operatorname{Tr}_{W_x}(yq^D)
=\sum_{[x]\subset H}\operatorname{Tr}_{W_x^{C_H(x)}}q^D.
\]

Consequently every coefficient, initially at a rational degree, is a nonnegative integer. Moreover, \(x\) itself acts on degree \(d\) by \(\exp(2\pi i d)\): it rotates every one of its cycles by one step. Since \(x\in C_H(x)\), invariant vectors can occur only at integral degree. This proves \(F_H(f)\in\mathbb Z((q))\) with nonnegative coefficients.

### Modularity and leading term

A commuting pair is the monodromy of an unramified \(N\)-sheeted cover of a torus. Changing the oriented basis of the base torus changes \((x,y)\) by an invertible integral change of generators, permuting all commuting pairs. The same cover is obtained with new oriented lattice bases on its connected components. Since \(f\) is invariant under changes of those component bases, the pair sum is \(\mathrm{SL}_2(\mathbb Z)\)-invariant. It is holomorphic on the upper half-plane, as each summand is, and has bounded pole order at the cusp by the graded-space bound. It is therefore a polynomial in \(j\). Its integral Fourier expansion makes that polynomial integral, by recursively subtracting integral multiples of the monic functions \(j^r\).

For \(x=1\), the smallest degree is \(-mN\), and its space is the one-dimensional tensor power of \(W_{-m}\). It is fixed by \(H\), hence contributes coefficient one. For \(x\ne1\), with cycle lengths \(\lambda_1,\ldots,\lambda_a\), the smallest possible degree is

\[
-m\sum_{i=1}^a\lambda_i^{-1}>-mN.
\]

This proves the claimed leading term.

### Signed extension

For arbitrary integral Fourier coefficients, the same construction proves integrality, with positivity omitted. Choose a finite-dimensional super vector space at each degree whose superdimension is \(c(e)\), use Koszul signs for permutations of tensor factors, and replace traces by supertraces. On a repeated homogeneous vector of parity \(p\) in a \(\mu\)-cycle, the Koszul sign is \((-1)^{(\mu-1)p}\), while the supertrace sign is \((-1)^{\mu p}\); their product is \((-1)^p\). Thus the cycle contributes exactly the same series \(f((\mu\tau+\kappa)/\lambda)\). Averaging computes the integer superdimension of invariants. The degree-integrality argument is unchanged. For a monic seed, choose the leading one-dimensional space even, so the leading coefficient remains one. Consequently \(F_H(f)\in\mathbb Z[j]\) for every monic integral polynomial seed, with no separate output-integrality hypothesis. This signed extension has independently passed review by the construction-route agent.

### Virasoro extension

Suppose also that the seed admits a positive integral decomposition into the vacuum and positive-weight irreducible Virasoro characters at central charge \(c=24m\). Choose a unitary positive-energy Virasoro module \(W\) with this character. Its constituent modules can be constructed directly inside Fock spaces of \(c=24m\) real free bosons: a real momentum of squared length \(2h\) supplies a unitary highest-weight vector of weight \(h\). The Kac-determinant argument in the modular note shows that its Virasoro submodule is the irreducible positive-weight module for \(h>0\); at zero momentum use the vacuum Virasoro submodule. This is a representation of the Virasoro algebra, not a VOA.

On the factor corresponding to a cycle of length \(\lambda\), define

\[
L_n^{(\lambda)}=\frac1\lambda L_{\lambda n}
+\frac{c(\lambda^2-1)}{24\lambda}\delta_{n,0}.
\]

The Virasoro commutator directly gives central charge \(c\lambda\): the shift changes the linear central term from \(-cn/(12\lambda)\) to \(-c\lambda n/12\), leaving the cubic term \(c\lambda n^3/12\). The adjoint relation \((L_n^{(\lambda)})^*=L_{-n}^{(\lambda)}\) is preserved. A seed vector of conformal weight \(h\) has new weight

\[
\frac h\lambda+m\left(\lambda-\frac1\lambda\right)\geq0,
\qquad
L_0^{(\lambda)}-\frac{c\lambda}{24}
=\frac{L_0-c/24}{\lambda}.
\]

Thus its relative degree is exactly the \(e/\lambda\) used above. Rotations \(\exp(2\pi i(L_0-c/24)/\lambda)\) commute with \(L_{\lambda n}\), and permutations of factors of equal length commute with the sum of the rescaled Virasoro actions. Therefore \(W_x^{C_H(x)}\) is a unitary positive-energy Virasoro module of central charge

\[
\sum_{C}c|C|=cN.
\]

Its conformal weights are integers because its relative degrees are integers and \(cN/24=mN\). The homogeneous components are finite-dimensional. Decomposing by orthogonal complements to the descendant submodules gives nonnegative integral highest-weight multiplicities. A nonidentity permutation has a cycle longer than one and hence strictly positive minimum conformal weight; only the identity sector has a vacuum, with multiplicity one. Consequently the transformed character has a positive integral Virasoro-character decomposition at central charge \(24mN\), and this property also survives every finite iteration.

The positive-primary decompositions needed for \(j^m+1\), and for \(J^m+1\) when \(m\geq2\), are proved in [the modular note](modular-route.md). Thus the arbitrary-permutation formal tower can retain all-grade Virasoro-primary positivity as well. The \(J^m+1\) tower also retains a zero weight-one space: the identity sector has none, and every nonidentity sector has minimum weight at least \(3m/2>1\). This rescaled Virasoro construction does not furnish any vertex operator, locality relation, or actual twisted VOA module. This extension independently passed review by both the construction-route and permutation-theory agents.

## Consequence for the conjecture route

For every \(m\geq1\), the formal seed \(f=j^m+1\) satisfies the theorem. The elementary congruence \(\operatorname{CT}(j^m)\equiv0\pmod{24}\) gives

\[
\operatorname{CT}(f)\equiv1\pmod{24}.
\]

Thus the seed fails the target whenever \(12\nmid m\), yet **every finite tower of arbitrary finite permutation transforms** has modular, nonnegative integral Fourier coefficients, one leading vacuum coefficient, and a nonnegative integral Virasoro-primary decomposition at every grade.

This strengthens the symmetric-product obstruction in [the earlier permutation note](permutation-route.md). Integrality and positivity of every unrefined genus-one permutation sum, even for all finite permutation groups, cannot by themselves prove the target for the seed. The construction supplies graded vector spaces and finite-group actions, not vertex operators, twisted-sector intertwiners, compatible orbifold extensions, or higher-genus sewing. No counterexample VOA has been constructed.

## Closure question

A different question asks whether the condition \(12\mid m\operatorname{CT}(f)\), when it does hold for the seed, is preserved by \(F_H\) at label \(mN\). The [construction note](construction-route.md) proves closure for regular cyclic groups and full symmetric groups. Tensor products and iteration extend this to direct products acting on disjoint sets, wreath products of established operations, and prime-order permutations: a permutation with \(r\) cycles of length \(p\) and \(s\) fixed points gives \(f^s F_{C_p}(f^r)\).

For the positive integral seeds of the theorem, there is also a simple fixed-point case. If \(H\) has \(r\geq1\) globally fixed sheets, then \(F_H(f)=f^r F_{H'}(f)\), where \(H'\) is its action on the remaining sheets. Both factors are integral polynomials in \(j\), so \(F_H(f)(0)\) is divisible by \(f(0)^r\). As constant coefficient and evaluation at \(j=0\) agree modulo 24, this gives every prime-power divisor already supplied by \(f(0)^r\). In particular, a \(p\)-group acting on \(N\) sheets with \(p\nmid N\) has a global fixed sheet and preserves the relevant seed divisibility at \(p\).

The subsequent [integral Jacobi argument](permutation-closure.md) resolves this question for arbitrary \(H\): \(\gcd(12,\operatorname{CT}f)\mid N\operatorname{CT}F_H(f)\). It constructs an auxiliary integral Jacobi lift precisely when the seed meets the required divisor, and proves integrality of the refined permutation sum. The special cases and finite evidence below remain valid, but are no longer the limit of the closure result. Orbifold existence and a universal generation theorem remain separate questions.

### Constant seed lemma

For an integer \(k\), put

\[
O_H(k)=\frac1{|H|}\sum_{xy=yx}k^{|\operatorname{Orb}\langle x,y\rangle|}.
\]

For \(k>0\), this is an integer and

\[
k\mid N O_H(k).
\]

Indeed, it counts \(H\)-orbits of pairs \((x,c)\), where \(x\in H\), the coloring \(c:\{1,\ldots,N\}\to\mathbb Z/k\mathbb Z\) is fixed by \(x\), and \(H\) acts by conjugation on \(x\) and permutation on \(c\). Rotate all colors simultaneously by \(C_k\). If the stabilizer of one such \(H\)-orbit has order \(d\), then the multiset of its colors is invariant under the corresponding order-\(d\) color translations. Its multiplicities are constant on their size-\(d\) color orbits, so \(d\mid N\). Every \(C_k\)-orbit therefore has size \(k/d\), divisible by \(k/\gcd(k,N)\). Summing these orbit sizes proves the lemma. For negative \(k\), choose a positive \(K\equiv k\pmod{|H|\,|k|}\). The defining numerator is an integer-coefficient polynomial, so \(O_H(K)-O_H(k)\) is an integer multiple of \(|k|\). In particular, \(O_H(k)\) is integral. Since \(|k|\mid K\) and \(K\mid N O_H(K)\), it follows that \(|k|\mid N O_H(k)\) as well. For \(k=0\) and \(N>0\), \(O_H(0)=0\).

### Finite evidence

The exact script [permutation_general_check.py](permutation_general_check.py) enumerates commuting pairs, groups them by cover profile, convolves Laurent coefficients, and takes exact cyclotomic traces using Ramanujan sums. The normalized trace of an individual cover profile need not equal its constant coefficient; only the full rational sum is certified by the computation. Galois conjugation permutes the pair sum: raising \(x\) to a unit power preserves \(\lambda,\mu\) and rescales \(\kappa\) by the inverse unit. Thus its constant coefficient is rational and equals its normalized cyclotomic trace. No floating-point approximation is used.

For 23 seed polynomials of degrees 1–3 satisfying the target, the target survives all 30 tested permutation representations: cyclic and dihedral degree 2–8, symmetric degree 2–5, alternating degree 3–6, affine degree 5 and 7 generated by translations and multiplication by 2, regular elementary abelian groups of degree 4 and 8, and the wreath actions \(S_2\wr S_2\), \(S_2\wr S_3\), \(S_3\wr S_2\), \(S_2\wr S_4\). This is 690 finite checks, not an all-group result.

The initial finite calculations suggested the following stronger congruence, now disproved:

\[
N\bigl(\operatorname{CT}(F_H(P(j)))-O_H(P(0))\bigr)\equiv0\pmod{12}
\]

for arbitrary integral seed polynomials, without assuming seed divisibility. Together with the constant seed lemma, this would have implied the desired closure for every integral seed polynomial. The original 576 checks, for 24 polynomials of degrees 1 and 2 across cyclic and dihedral degree 2–9, symmetric degree 2–5, and alternating degree 3–6, remain correct. But \(H=S_9\), \(P(j)=j+1\) gives residue 6 modulo 12; the [exact proof and independent computation](permutation-congruence.md) refute the extrapolation. The analogous modulus-24 statement already fails for \(H=S_5\) and \(P(j)=j+1\):

\[
\operatorname{CT}(F_{S_5}(j+1))=75518820843763,\qquad O_{S_5}(1)=7,
\]

and five times their difference is 12 modulo 24. Neither comparison failure disproves closure for seeds satisfying Lin–Pei, because the displayed seed fails the input divisibility. The constant-color lemma and the formal permutation construction remain valid.
