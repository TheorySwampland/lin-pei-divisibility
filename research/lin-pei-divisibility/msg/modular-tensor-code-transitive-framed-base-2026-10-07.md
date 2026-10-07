# A transitive framed base from an invariant tensor-code support

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded construction. Its purpose is to supply an actual strongly rational holomorphic VOA with no currents, an explicit finite solvable group fixing only the conformal vector in weight two, and a uniform strictly positive twisted minimum. It does not assert that this group already has vanishing anomaly or that its orbifold has been constructed.

## Result

Fix an integer \(m\ge9\). There is a strongly rational holomorphic framed VOA \(F\), a finite two-group \(G\le\operatorname{Aut}(F)\), and an elementary abelian normal subgroup \(E\triangleleft G\), such that

\[
c_F=2^{m+4},\qquad
F_1=0,\qquad
F_2=\bigoplus_{j=1}^{r}\mathbb C e_j,\qquad
r=2^{m+5},
\tag{1}
\]

where the \(e_j\) are its individual Ising frame vectors. The quotient \(G/E\cong\mathbb F_2^{m+5}\) acts regularly on these vectors. Consequently

\[
(F_2)^G=\mathbb C\omega_F,\qquad
\rho(F(g))\ge\frac12\quad(1\ne g\in G).
\tag{2}
\]

The lower bound is attained. Thus (2) supplies strict twisted positivity for a subsequent construction, not the stronger bound \(>2\).

## The code VOA

Let \(R=\operatorname{RM}(2,m)\) be the evaluation code of Boolean polynomials of degree at most two on \(\mathbb F_2^m\), and put

\[
N=2^m,\qquad
s=1+m+\binom m2,\qquad
A=R^\perp,\qquad U=V_A.
\tag{3}
\]

The code \(R\) contains the all-one word and has dimension \(s\). Its minimum weight is \(2^{m-2}\). A quadratic Boolean function with polar rank \(2a\) has weight \(2^{m-1}\) or \(2^{m-1}\pm2^{m-a-1}\); the zero and constant functions are included separately. Since \(a\le\lfloor m/2\rfloor\), every weight is divisible by \(2^{\lceil m/2\rceil-1}\), hence by sixteen.

The dual Reed–Muller identity gives \(A=\operatorname{RM}(m-3,m)\), with minimum weight eight. These elementary code facts can also be obtained directly: products of monomials of total degree below \(m\) sum to zero on \(\mathbb F_2^m\), giving the duality by the dimension count; the minimum-distance formula follows by induction after separating the last variable. In particular \(A\) is even, since \(\mathbf1\in R\).

The code VOA \(U\) is an actual strongly rational VOA. Its frame decomposition is the sum of the tensor products of the Ising vacuum and weight-\(1/2\) modules specified by \(A\). Every nonzero codeword contributes first at weight at least four. Therefore

\[
c_U=N/2,\qquad
U_1=0,\qquad
U_2=\bigoplus_{x\in\mathbb F_2^m}\mathbb C e_x.
\tag{4}
\]

Translations of \(\mathbb F_2^m\) preserve \(A\) and act honestly on \(U\). One can realize \(U\) inside the Neveu–Schwarz fermion superalgebra and use its actual coordinate-permutation action. This avoids a Spin-lift issue: no spinor extension is being used at this step. The translations permute the vectors \(e_x\) regularly.

## The complete fusion group

Irreducible \(U\)-modules have labels \(M_A(\beta,\gamma)\) with \(\beta\in R\). For a nonzero \(\beta\), consider the punctured code \(\beta R\) on \(\operatorname{supp}\beta\). The identity

\[
2\,\operatorname{wt}(\beta\alpha)
=\operatorname{wt}(\beta)+\operatorname{wt}(\alpha)
-\operatorname{wt}(\beta+\alpha)
\tag{5}
\]

shows that this code is doubly even; it contains the all-one word on its support. That support has length divisible by eight. Extend \(\beta R\) to a doubly even self-dual code \(H\) on the same support. Such a completion exists by the coding theorem recalled as Theorem 5.3 of [Lam–Yamauchi](https://arxiv.org/html/math/0605176v3).

For \(h\in H\) and \(\alpha\in R\), one has \(\langle h,\alpha\rangle=\langle h,\beta\alpha\rangle=0\). Thus \(H\subset A_\beta\). Lam–Yamauchi, Corollary 4.18, now makes every \(M_A(\beta,\gamma)\) a simple current. Their Proposition 4.11 makes every such module self-dual, because \(H\) is doubly even. The modules with \(\beta=0\) have these properties directly.

Consequently the entire fusion group \(D=\operatorname{Irr}(U)\) is elementary abelian. Their module-isomorphism criterion, Lemma 4.7, identifies the \(\gamma\)-labels exactly modulo \(A\), since \(H^{\perp_\beta}=H\subset A\). There are \(2^s\) choices at each of \(2^s\) flux labels, so

\[
D\cong\mathbb F_2^{\,2s},\qquad
q(d)=\rho(U_d)\pmod{\mathbb Z}
\ \in\left\{0,\frac12\right\}.
\tag{6}
\]

For the second assertion, every Ising constituent at flux \(\beta\) has weight congruent to \(\operatorname{wt}(\beta)/16\) plus a half-integer. The first term is integral here. The form \(q\) is nondegenerate by modularity of the representation category of \(U\).

There is also a uniform actual lower bound. Nonzero flux gives weight at least \(\operatorname{wt}(\beta)/16\ge2^{m-6}\). At zero flux a nontrivial coset \(\gamma+A\) has minimum Hamming weight at least one. Hence

\[
\rho(U_d)\ge\frac12\quad(d\ne0).
\tag{7}
\]

In particular all nonvacuum modules satisfy the positivity hypothesis needed for the conformal twist and simple-current extension theorem.

## An invariant Lagrangian with a support gap

Take the outer code \(C=\operatorname{RM}(2,5)\). It is a binary self-dual code of length thirty-two and dimension sixteen, has minimum weight eight, and is doubly even. Its parameters follow from the same quadratic-function and monomial calculations above. Define

\[
\mathcal L=D\otimes_{\mathbb F_2}C
\ \subset D^{32}.
\tag{8}
\]

Let \(b(d,d')=q(d+d')-q(d)-q(d')\). The quadratic form of a pure tensor \(d\otimes c\) is \(\operatorname{wt}(c)q(d)=0\) modulo integers. The pairing of two pure tensors is \(\langle c,c'\rangle b(d,d')=0\) modulo integers, because \(C\) is self-orthogonal. Expanding a sum of pure tensors therefore proves that \(\mathcal L\) is isotropic. Its dimension is sixteen times \(\dim D\), exactly half the dimension of \(D^{32}\). Nondegeneracy yields \(\mathcal L=\mathcal L^\perp\).

Every nonzero \(\ell\in\mathcal L\) has at least eight nonzero coordinates. Indeed, choose an \(\mathbb F_2\)-linear functional \(f:D\to\mathbb F_2\) nonzero on one nonzero coordinate of \(\ell\). Applying it coordinatewise gives a nonzero word of \(C\), whose support is contained in that of \(\ell\). By (7), the actual \(U^{\otimes32}\)-module at \(\ell\) therefore has lowest weight at least four.

The positive simple-current extension theorem ([van Ekeren–Möller–Scheithauer, Theorems 4.1 and 4.2](https://arxiv.org/html/1507.08142#S4)) now constructs the actual VOA

\[
F=\bigoplus_{\ell\in\mathcal L}(U^{\otimes32})_\ell.
\tag{9}
\]

It is strongly rational and holomorphic, since the local module group is \(\mathcal L^\perp/\mathcal L=0\). Its frame is inherited from \(U^{\otimes32}\). The support gap leaves weights one and two unchanged, proving (1). No choice of a particular magnetic reference or of arbitrary module-label parameters is needed to make the support (8) invariant.

## Actual finite lift

Let \(T_m\) be the translations on the inner coordinates, acting diagonally on all thirty-two copies of \(U\), and let \(T_5\) be the translations on the outer coordinates \(\mathbb F_2^5\). These are commuting actual automorphism groups of \(U^{\otimes32}\). The former acts by one common linear isometry on every copy of \(D\); the latter preserves \(C\). Therefore \(H_0=T_m\times T_5\) preserves \(\mathcal L\).

Put \(E=\mathcal L^*\), the quantum grading group of (9). The simple-current lift theorem gives a surjective restriction map from the normalizer of \(E\) onto the automorphisms of \(U^{\otimes32}\) preserving the module support, with kernel \(E\). This is [Shimakura, Corollary 2.2 and equation (2.1)](https://arxiv.org/html/math/0610671#S2). Take \(G\) to be the complete inverse image of \(H_0\). It is an actual finite group fitting into

\[
1\longrightarrow E\longrightarrow G
\longrightarrow T_m\times T_5\longrightarrow1,\qquad
|G|=2^{32s+m+5}.
\tag{10}
\]

There is no need to split this extension. Its kernel and quotient are two-groups, so \(G\) is solvable. It acts faithfully because it is a subgroup of \(\operatorname{Aut}(F)\). Its permutation action on the frame is the regular translation action on \(\mathbb F_2^m\times\mathbb F_2^5\). This proves the fixed-space assertion in (2).

## Actual twisted positivity

For a nonidentity \(g\in E\), nondegeneracy identifies its character with a nonzero coset \(x+\mathcal L\subset D^{32}\), through the pairing with \(\mathcal L\). Simple-current induction gives its actual twisted module as

\[
F(g)\big|_{U^{\otimes32}}
\cong\bigoplus_{\ell\in\mathcal L}
(U^{\otimes32})_{x+\ell}.
\tag{11}
\]

This is twisted induction, rather than a formal sum: [Yamauchi, Theorem 3.2](https://arxiv.org/html/math/0211255#S3), constructs the irreducible twisted module; Theorem 3.3 identifies its twisting character. Here the simple-current stabilizer is trivial, and \(\mathcal L=\mathcal L^\perp\) identifies the cosets with all of \(E\). Since \(x\notin\mathcal L\), every label in (11) is nonzero. Formula (7) gives \(\rho(F(g))\ge1/2\).

If \(g\notin E\), its image in \(H_0\) is a nonzero translation. On the \(r\) individual Ising factors it is therefore a fixed-point-free involution with \(r/2\) two-cycles. Restrict the actual \(g\)-twisted module to this conformal frame. The permutation-twisted module classification applies even when \(g\) itself has larger order: on the frame the automorphism has order two. For an \(\ell\)-cycle on a VOA of central charge \(c_0\), the conformal operator is

\[
L_0^{\mathrm{cycle}}
=\frac1\ell L_0
+\frac{c_0}{24}\left(\ell-\frac1\ell\right).
\tag{12}
\]

This is the conformal-operator calculation in [Barron–Dong–Mason, equation (3.6) and Theorem 3.9](https://arxiv.org/html/math/9803118#S3); their Theorem 6.4(3) supplies semisimplicity and completeness for arbitrary permutations. At \(c_0=1/2\), each two-cycle contributes at least \(1/32\), since all Ising modules have nonnegative lowest weight. Consequently

\[
\rho(F(g))\ge\frac{r}{64}=2^{m-1}
\qquad(g\notin E).
\tag{13}
\]

Together with (11), this proves (2) without a general unitarity or orbifold-positivity assertion.

For sharpness, take one coordinate of \(D^{32}\) to be an electric odd-coset module with lowest weight \(1/2\), and every other coordinate to be vacuum. This word \(x\) is not in \(\mathcal L\), whose nonzero support has size at least eight. Its induced module contains the weight-\(1/2\) state. For nonzero \(\ell\in\mathcal L\), the support of \(x+\ell\) has size at least seven, giving lowest weight at least \(7/2\). Thus one nontrivial element of \(E\) has twisted minimum exactly \(1/2\).

## Scope and review

For \(m=9\), the construction gives \(\dim D=92\), \(\dim\mathcal L=1472\), \(c_F=8192\), and a group of order \(2^{1486}\). Its central charge is not yet a multiple of twenty-four. Taking \(F^{\otimes3}\) gives central charge \(24\cdot2^{m+1}\); a diagonal \(G\)-action together with the cyclic permutation of the three copies still fixes only the total conformal vector at weight two, because \(F_1=0\). This observation does not assert anomaly cancellation for that action.

The author read the complete saved proof and checked the cited primary-source gates: **PASS**. The assigned independent reviewer read the entire file and all thirteen displays, including actual induction, the frame restriction for lifts of higher order, and the numerical scope: **PASS**. No mathematical correction was required; the final citation names Theorem 6.4(3) explicitly. The proof is frozen. A subsequent anomaly-cancellation construction is separate; the present result does not by itself construct a holomorphic VOA with one-dimensional full weight-two space.
