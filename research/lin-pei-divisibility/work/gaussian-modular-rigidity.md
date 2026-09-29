# Gaussian modular rigidity

## Result and scope

This note concerns the rank-72 equality case of the [Gaussian glue model](gaussian-glue-model.md): \(J\) is a positive definite even unimodular lattice of rank 24, and \(M\) is an even Gaussian lattice of rank 48 with complex structure \(\iota\), \(\pi=1-\iota\), and \(\pi M^*=M\). Its discriminant norms are integral. An isometry

\[
f:V=J/2J\longrightarrow M/\pi M
\]

of the finite quadratic spaces produces the actual even unimodular lattice

\[
L_f=\frac1{\sqrt2}\{(x,u)\in J\perp M:
u+\pi M=f(x+2J)\}.
\tag{1}
\]

The remaining exact arithmetic test is

\[
48\mid P_{L_f}(0)
\quad\Longleftrightarrow\quad
\frac{a_3(M)}8+S_3(f)\equiv0\pmod2,
\qquad
S_3(f)=\sum_{a\in V}\sum_{\substack{r,s>0\\r+s=6}}
\alpha_a(r)\beta_{f(a)}(s).
\tag{2}
\]

Here \(a_3(M)\) counts norm-six vectors, while \(2\alpha_a(r)\) and \(4\beta_b(s)\) count norm-\(2r\) and norm-\(2s\) vectors in the indicated cosets. The divisibility \(8\mid a_3(M)\) is established in the linked model using an actual gluing.

Three concrete restrictions are proved below. First, if two Gaussian coset theta vectors have exactly the same norm-two, norm-four, and norm-six counts in every labelled coset, their contribution to (2) is the same modulo two, for every fixed \(J\) and \(f\). The norm-eight ambiguity is annihilated by an integral Weil-invariant constraint; norm-ten counts cannot change under this hypothesis. Second, changing a glue by a nonsingular orthogonal transvection is an actual even two-neighbor operation, with an explicit formula for the change in \(S_3\). Third, the contribution with both shell indices odd always vanishes modulo two, leaving only the norm-four/norm-eight mixed term.

These modular arguments by themselves do not establish that (2) always vanishes. The separate [Gaussian current-orbit proof](gaussian-current-orbit.md) now proves that vanishing for every actual lattice in this model, including the unequal-rank case; the present note retains the more detailed coset identities and neighbor interpretation. The low-coset-count hypothesis in the first result is exact equality, not equality modulo two. No uniform eight-divisibility of Gaussian coset counts is assumed.

## Weil normalization

Write \(q(a)=x^2/2\bmod2\) for \(a=x+2J\), and let

\[
B(a,b)=q(a+b)-q(a)-q(b)\in\mathbb F_2.
\]

After identifying the two finite quadratic spaces by \(f\), define

\[
\begin{aligned}
A_a(\tau)&=\Theta_{a+2J}(\tau/2)
=\delta_{a,0}+2\sum_{r>0}\alpha_a(r)q^{r/2},\\
C_a(\tau)&=\Theta_{f(a)+\pi M}(\tau/2)
=\delta_{a,0}+4\sum_{s>0}\beta_{f(a)}(s)q^{s/2}.
\end{aligned}
\tag{3}
\]

In these expansions, \(q=e^{2\pi i\tau}\). The first vector is the discriminant theta vector of \(\sqrt2J\). The second is that of the isometric copy \(\pi M/\sqrt2\) of \(M\), whose dual is \(M/\sqrt2\). Both discriminant groups have order \(2^{24}\). Poisson summation gives the same real orthogonal Weil matrices in weights 12 and 24:

\[
\begin{aligned}
\rho(T)e_a&=(-1)^{q(a)}e_a,\\
\rho(S)e_a&=2^{-12}\sum_{b\in V}(-1)^{B(a,b)}e_b.
\end{aligned}
\tag{4}
\]

The signature phase is one in both ranks. Thus \(A|_{12}\gamma=\rho(\gamma)A\) and \(C|_{24}\gamma=\rho(\gamma)C\), with an immaterial transpose according to the column convention. The matrices here are symmetric and orthogonal. In particular

\[
\Theta_{L_f}(\tau)=\sum_a A_a(\tau)C_a(\tau).
\tag{5}
\]

The representation has finite image: its matrices satisfy \(S^2=T^2=(ST)^3=1\), so it factors through \(SL_2(\mathbb F_2)\).

## Integral invariant constraint

Let \(u=(u_a)_{a\in V}\in\mathbb Z^V\) satisfy \(\rho(S)u=\rho(T)u=u\). Then

\[
\boxed{6\mid\sum_{a\in V}\alpha_a(2)u_a.}
\tag{6}
\]

To prove this without any assertion about an integral basis of Weil invariants, set

\[
D=\sum_a\alpha_a(2)u_a.
\]

For \(v,w\in J\), take currents \(h=\sqrt2v\), \(k=\sqrt2w\) in \(N=\sqrt2J\). The polynomial on \(N\otimes\mathbb R\)

\[
H_{h,k}(p)=(p,h)(p,k)-\frac{(h,k)}{24}p^2
\]

is harmonic of degree two. The weighted theta transformation has weight \(12+2=14\); see [Zagier, printed page 37](https://www.its.caltech.edu/~matilde/Zagier123ModularForms.pdf) for the homogeneous harmonic theta construction. The invariant linear combination is consequently a scalar holomorphic modular form of that weight. It has zero constant term because \(H_{h,k}(0)=0\); hence it is a cusp form for the full modular group. Since \(S_{14}(SL_2(\mathbb Z))=0\), it vanishes identically. One can see the last dimension statement by dividing a hypothetical cusp form by \(\Delta\): this would give a holomorphic modular form of weight two, and no such nonzero form exists.

At coefficient \(q^1\), the contributing momenta are \(p=x/\sqrt2\), \(x\in J\), \(x^2=4\). Therefore

\[
\sum_{\substack{x\in J\\x^2=4}}
u_{[x]}(v,x)(w,x)
=\frac{(v,w)}3D.
\tag{7}
\]

The left side is an even integer: the vectors \(x,-x\) share their class modulo \(2J\), have identical integer summands, and are distinct. Unimodularity supplies \(v,w\in J\) with \((v,w)=1\). Equation (7) then says \(D/3\in2\mathbb Z\), proving (6).

This argument permits signed entries in \(u\). It neither assumes positivity nor constructs a VOA or a lattice from \(u\). In particular, it also controls integral invariant vectors that might lie only in the saturation of the span of isotropic-subspace indicators.

For comparison, if \(H\subset V\) is maximal totally singular, its indicator \(1_H\) is invariant under (4). The lattice

\[
J_H=\frac1{\sqrt2}\{x\in J:[x]\in H\}
\]

is even unimodular of rank 24. Its number of roots is \(2\sum_{a\in H}\alpha_a(2)\). The harmonic proof above gives the needed evenness of that half-root count for this example and for every integral invariant at once.

## Determination by the first three coset shells

Suppose \(C\) and \(C'\) are theta vectors of two actual Gaussian lattices satisfying the hypotheses, with identified finite quadratic spaces and

\[
\beta'_a(s)=\beta_a(s)
\qquad(a\in V,\ s=1,2,3).
\tag{8}
\]

Their zero-vector terms also agree. Consequently \(C'-C=O(q^2)\). Since \(\Delta\) has no zero in the upper half-plane, the vector

\[
U(\tau)=\frac{C'(\tau)-C(\tau)}{4\Delta(\tau)^2}
\tag{9}
\]

is holomorphic there and at infinity. It is a weight-zero modular function with representation \(\rho\). Transformation by any modular matrix expresses its expansion at any cusp as a constant linear combination of its components at infinity, so it is holomorphic at all cusps. On the compact modular curve for the finite-index kernel of \(\rho\), each component is therefore constant. Write \(U=u\).

The leading coefficient in (9) is

\[
u_a=\beta'_a(4)-\beta_a(4)\in\mathbb Z,
\]

and its transformation law makes \(u\) Weil invariant. Thus the exact difference is

\[
\boxed{C'-C=4\Delta^2u,
\qquad u\in(\mathbb Z^V)^\rho.}
\tag{10}
\]

Since \(\Delta^2\) has only integer exponents, comparison of the \(q^{5/2}\) coefficient gives

\[
\beta'_a(5)=\beta_a(5).
\tag{11}
\]

In the sum \(S_3\), only the term \(r=2,s=4\) can consequently change. Equations (6) and (10) give the stronger integer conclusion

\[
\boxed{S'_3(f)-S_3(f)=\sum_a\alpha_a(2)u_a\in6\mathbb Z.}
\tag{12}
\]

Here the vectors have already been pulled back to \(V\) by \(f\). Changing that identification preserves integrality and invariance, since every finite quadratic isometry commutes with \(\rho(S)\) and \(\rho(T)\). Moreover \(a_3(M)=4\sum_a\beta_a(3)\), so the pure Gaussian term in (2) is unchanged. This proves the stated equality of the parity tests.

The same result applies to a fixed \(M\) and a finite quadratic isometry that preserves its labelled counts for \(s=1,2,3\): changing the glue by this isometry preserves the parity in (2), even if no lattice isometry of \(M\) has been exhibited. Exact agreement in (8) is essential to this proof. Congruence modulo two would not make (9) holomorphic at infinity.

## Transvection variation

Let \(v\in V\) be nonsingular, \(q(v)=1\). The map

\[
t_v(a)=a+B(a,v)v
\tag{13}
\]

is an orthogonal transvection. It fixes the classes with \(B(a,v)=0\) and swaps the pairs \(\{a,a+v\}\) with \(B(a,v)=1\). Directly grouping the two terms of each swapped pair gives

\[
\boxed{
S_3(f\circ t_v)-S_3(f)
\equiv
\sum_{\{a,a+v\}:B(a,v)=1}
\ \sum_{\substack{r,s>0\\r+s=6}}
\bigl(\alpha_a(r)+\alpha_{a+v}(r)\bigr)
\bigl(\beta_{f(a)}(s)+\beta_{f(a+v)}(s)\bigr)
\pmod2.
}
\tag{14}
\]

Each unordered pair occurs once. This formula does not assert that the displayed sum vanishes. It does vanish if \(t_v\) preserves the relevant \(\alpha\) counts, or if the corresponding transvection on the Gaussian side preserves the relevant \(\beta\) counts. In particular, if \(v\) has a norm-two representative in \(J\), the ordinary root reflection induces \(t_v\) and preserves every \(\alpha\) count. The first-three-shell result provides the further sufficient condition that the Gaussian transvection preserve \(\beta(s)\) exactly for \(s=1,2,3\).

## Actual two-neighbor interpretation

The transvection operation in (13) also has a direct lattice meaning. Work before the Gaussian rotation, so \(L_f\subset N^*\perp M^*\), \(N=\sqrt2J\), is the inverse image of the graph of the discriminant isometry. Let \(H\subset L_f\) be the sublattice whose \(J/2J\) class \(a\) satisfies \(B(a,v)=0\). It has index two in \(L_f\).

Choose \(x\in J\) representing \(v\), and put

\[
w=(x/\sqrt2,0).
\]

Then \(w\in H^*\), \(2w\in H\), and \(w^2=x^2/2\) is odd. The lattice \(H\cup(w+H)\) is therefore odd unimodular. Choose \(\ell\in L_f\) whose class \(a\) has \(B(a,v)=1\). The other even unimodular neighbor is

\[
H\cup(w+\ell+H)=L_{f\circ t_v}.
\tag{15}
\]

Indeed \(w^2\) is odd and \(2(w,\ell)\) is odd, so \((w+\ell)^2\) is even. Adding \(w\) changes the \(J/2J\) class from \(a\) to \(a+v\) while leaving the Gaussian discriminant class \(f(a)\) unchanged; because \(t_v(a+v)=a\), this is exactly the new graph condition. Their intersection is \(H\), and both indices are two.

The action \((-1,\iota)\) preserves \(H\) and all three neighbor cosets: its action on the discriminant labels is trivial, and it sends \(w\) to \(-w\equiv w\pmod H\). Thus (15) is an actual equivariant two-neighbor operation. The odd neighbor is auxiliary; no even-lattice VOA is assigned to it.

Equations (12) and (14) isolate two different restrictions. Modular covariance and harmonic theta force parity invariance under changes invisible in the first three Gaussian coset shells. A general transvection may alter these shells, and (14) gives its explicit finite variation. Its vanishing modulo two now also follows from the separate current-orbit theorem for every actual glue.

## Odd-shell cancellation

There is a further restriction using the full weight-24 coset modularity. Continue to index the Gaussian counts on \(V\) by pulling back through \(f\), and abbreviate \(\beta_a(s)=\beta_{f(a)}(s)\). Define the unnormalized finite Fourier coefficient

\[
H_s(b)=\sum_{a\in V}(-1)^{B(a,b)}\beta_a(s).
\tag{16}
\]

Only classes with \(q(a)\equiv s\pmod2\) contribute. For every nonsingular \(b\), one has the exact rational identity

\[
\boxed{
\beta_b(5)=48-450\beta_b(1)-28\beta_b(3)
+\frac{45}{2}H_1(b)+2H_2(b)+\frac18H_3(b).
}
\tag{17}
\]

The fractional terms on the right are retained as rational numbers until combined. No separate integrality of \(H_3(b)/8\) is assumed.

Here is a complete finite modular derivation. Put \(t=q^{1/2}\), \(x=\vartheta_3(\tau)^4\), and \(y=\vartheta_4(\tau)^4\). The theta-ring description for \(\Gamma(2)\), obtained from [Zagier, printed pages 28–29](https://www.its.caltech.edu/~matilde/Zagier123ModularForms.pdf) by the usual conjugation with \(\Gamma_0(4)\), says that \(M_{24}(\Gamma(2))\) consists of homogeneous degree-twelve polynomials in \(x,y\). The transformation \(T\) swaps \(x,y\), while \(S\) sends them to \(-x,-(x-y)\) under the weight-two slash operation. Thus the six forms

\[
p_j=(x-y)(x+y)^{11-2j}(xy)^j,\qquad 0\le j\le5,
\tag{18}
\]

are a basis of the \(T\)-odd subspace. Under \(S\), the common minus sign disappears in degree twelve, so substitution \((x,y)\mapsto(x,x-y)\) computes \(p_j|_{24}S\).

For any form \(F\) in this subspace, write \(a_s=[t^s]F\) and \(b_s=[t^s](F|_{24}S)\). The following table proves, on a basis, the universal relation

\[
a_5=-450a_1-28a_3
+786432b_0+92160b_1+8192b_2+512b_3.
\tag{19}
\]

| \(j\) | \(a_1\) | \(a_3\) | \(a_5\) | \(b_0\) | \(b_1\) | \(b_2\) | \(b_3\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 32768 | 8781824 | 1081540608 | 1 | 256 | 29856 | 2096128 |
| 1 | 8192 | 1671168 | 150847488 | 0 | 16 | 3456 | 335040 |
| 2 | 2048 | 286720 | 16216064 | 0 | 0 | 256 | 45056 |
| 3 | 512 | 38912 | 777216 | 0 | 0 | 0 | 4096 |
| 4 | 128 | 1536 | -100608 | 0 | 0 | 0 | 0 |
| 5 | 32 | -1664 | 32192 | 0 | 0 | 0 | 0 |

For \(F=C_b\), equation (4) gives \(b_0=2^{-12}\), \(b_s=2^{-10}H_s(b)\) for \(s>0\), and \(a_s=4\beta_b(s)\). Substituting in (19) proves (17). The [exact checker](gaussian_beta_modular_check.py) constructs the theta polynomials with integer arithmetic, verifies all six rows, and separately checks six actual anisotropic coset types in \(D_4^{12}\).

Let \(\mathcal R\subset V\) be the set of root classes of \(J\), each containing one pair of opposite roots. The [Niemeier coset identities](niemeier-coset-parity.md) give the exact relation

\[
\alpha_a(3)=1-4\alpha_a(1)+\frac{R_a}{16}
\quad(q(a)=1),\qquad
R_a=2\sum_{b\in\mathcal R}(-1)^{B(a,b)},
\quad 16\mid R_a.
\tag{20}
\]

They also give evenness of every \(\alpha_a(4)\) and \(\alpha_a(5)\). The portion of \(S_3\) with odd \(r,s\) is consequently congruent modulo two to

\[
\sum_{b\in\mathcal R}\beta_b(5)
+\sum_{q(a)=1}\alpha_a(3)\beta_a(3).
\]

Using (20), the latter expression differs from

\[
\sum_{b\in\mathcal R}
\left(\beta_b(5)+\frac18H_3(b)\right)
\]

by an even integer: the remaining terms are \(\sum_a\beta_a(3)=a_3(M)/4\), which is even by (2), and \(-4\sum_{b\in\mathcal R}\beta_b(3)\). The summed fractional expression is an integer by this same calculation.

Rearrange (17) as

\[
\beta_b(5)+\frac18H_3(b)
=2\beta_b(5)-48+450\beta_b(1)+28\beta_b(3)
-\frac{45}{2}H_1(b)-2H_2(b).
\]

After summing over \(\mathcal R\), all terms on the right are even integers. For the only term with a denominator, equation (20) gives

\[
\sum_{b\in\mathcal R}H_1(b)
=\frac12\sum_{q(a)=1}\beta_a(1)R_a\in8\mathbb Z.
\]

This proves cancellation of the entire odd-shell contribution and hence, restoring the original Gaussian indexing, the sharper remaining test

\[
\boxed{
S_3(f)\equiv\sum_{a\in V}\alpha_a(2)\beta_{f(a)}(4)\pmod2,
\qquad
48\mid P_{L_f}(0)
\ \Longleftrightarrow\
\frac{a_3(M)}8+\sum_a\alpha_a(2)\beta_{f(a)}(4)\equiv0\pmod2.
}
\tag{21}
\]

Thus, uniformly for all Niemeier \(J\), the mixed contribution involves only norm-four vectors in \(J\) and norm-eight vectors in \(M\). Equations (10)–(12) show simultaneously that its parity is determined by the first three labelled Gaussian coset shells, although (21) is the direct finite counting formula. The separate current-orbit theorem proves that this sum cancels \(a_3(M)/8\) modulo two; it does not require either summand to vanish individually.

## Review

The `beta_modular` agent independently checked the integral-invariant harmonic argument, the weight-zero quotient argument, and the distinction between exact equality and congruence in (8), and derived the odd-shell modular identity. The `gaussian_beta_relation_review` agent and a separate Weil auditor independently passed (17) and its parity consequence. The `gaussian_rigidity_review` agent passed the complete assembled proof (1)–(21), including aggregate integrality in the last section, the transvection construction, and the exact checker; its indexing and source-escape corrections were applied. Final review status: **PASS**.
