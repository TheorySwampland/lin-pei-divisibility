# Three-group current obstruction

Status: the construction below gives an anomaly-free compact inner three-group action for which the invariant-current argument has no simple factor of level prime to three. Author readback and the sole independent whole-proof review passed, including the separate invariant-Ising obstruction. It disproves the proposed representation-theoretic reduction; it does not disprove the three-primary divisibility statement.

## Result

There is a finite group \(H\) of order \(3^6\) and a faithful real representation \(R\) of dimension \(78\) such that

\[
\lambda_R=0\in H^4(BH;\mathbb Z),
\qquad R^H=0,
\tag{1}
\]

and every irreducible constituent of a complex polarization of \(R\) has degree three. Consequently \(8R\) has real dimension \(624=48\cdot13\) and complex dimension \(312\), which is not divisible by nine. Thus vanishing of \(\lambda\), together with absence of linear constituents, does not force complex dimension divisible by nine.

The unique Spin lift of \(8R\) gives an actual anomaly-free compact inner action on

\[
B=V_{D_{312}^+},\qquad c(B)=312=24\cdot13.
\tag{2}
\]

For every actual full magnetic orbifold \(W\) of this action, with any coherent anomaly trivialization,

\[
W_1=(B_1)^H\cong\mathfrak{gl}_8^{\oplus13}.
\tag{3}
\]

Each simple \(\mathfrak{sl}_8\) factor has affine level three. In particular, twisted sectors do not supply an additional simple affine factor of level prime to three. No assertion that every other conformal-factor argument fails is made.

These orbifolds exist for every coherent trivialization by the [odd-group existence theorem](lattice-odd-group-existence.md); the full anomaly vanishes and the twisted-sector bounds below verify strict positivity directly. Thus (3) concerns actual target VOAs.

## Group and representation

Put \(V=\mathbb F_3^3\), \(Z=\Lambda^2V\), and define

\[
H=V\oplus Z,\qquad
(v,z)(v',z')=(v+v',z+z'+\tfrac12v\wedge v').
\tag{4}
\]

Here \(1/2=2\) in \(\mathbb F_3\). Bilinearity proves associativity, the commutator is \((0,v\wedge v')\), and every element has order dividing three. The center is exactly \(Z\). The group \(\Gamma=\operatorname{GL}(V)\) acts by \((v,z)\mapsto(gv,\Lambda^2g(z))\).

For each nonzero \(b\in Z^*\), the alternating form \((v,v')\mapsto b(v\wedge v')\) has a one-dimensional radical \(K_b\). The subgroup \(K_b\oplus\ker b\) is normal, and

\[
H/(K_b\oplus\ker b)
\tag{5}
\]

is the order-27 Heisenberg group. Let \(\rho_b\) be its degree-three irreducible representation with central character \(z\mapsto\zeta_3^{b(z)}\), pulled back to \(H\). This is a canonical isomorphism class: the clock and shift matrices on \(\mathbb C^3\) generate the full matrix algebra and give the unique irreducible representation for that nontrivial central character. In particular, the representation is trivial on the radical subgroup \(K_b\).

Distinct \(b\)'s give distinct irreducibles, \(\overline{\rho_b}=\rho_{-b}\), and \(\Gamma\) permutes these isomorphism classes. Choose one representative from each of the thirteen pairs \(\{b,-b\}\), let \(Q\) be the sum of the corresponding \(\rho_b\)'s, and let \(R=Q_{\mathbb R}\). Then

\[
R\otimes_{\mathbb R}\mathbb C
\cong\bigoplus_{0\ne b\in Z^*}\rho_b.
\tag{6}
\]

Thus the real isomorphism class of \(R\) is \(\Gamma\)-invariant. It has dimension \(78\), has no fixed vector, and is faithful. For faithfulness, a nonzero \(v\) has noncentral image in (5) for some \(b\); a nonzero central \(z\) is detected by some \(b(z)\ne0\). The clock and shift model is faithful on each Heisenberg quotient.

Because \(|H|\) is odd, its positive-degree cohomology with coefficients \(C_2\) vanishes. Hence every oriented real \(H\)-representation has a unique Spin lift. Equivalently for present purposes, multiplication by two is invertible on \(H^4(BH;\mathbb Z)\), so \(\lambda_R\) is the uniquely defined class \(p_1(R)/2\). Its \(\Gamma\)-invariance follows from that of \(R\).

## Cohomology calculation

First, \(\lambda_R|_Z=0\). Indeed \(\rho_b|_Z\) is the sum of three copies of the line of character \(b\). If \(x_b\in H^2(BZ;\mathbb Z)\) denotes its first Chern class, this restriction has first Chern class \(3x_b=0\) and second Chern class \(3x_b^2=0\). Equation (6), the Whitney formula, and \(p_1(R)=-c_2(R\otimes\mathbb C)\) therefore prove the claim.

Consider the integral Lyndon–Hochschild–Serre spectral sequence for (4):

\[
E_2^{p,q}=H^p\bigl(V;H^q(Z;\mathbb Z)\bigr)
\Longrightarrow H^{p+q}(H;\mathbb Z).
\tag{7}
\]

It is \(\Gamma\)-equivariant. For an elementary abelian three-group \(A\), the low-degree integral cohomology is

\[
H^1(A;\mathbb Z)=0,\quad
H^2(A;\mathbb Z)=A^*,\quad
H^3(A;\mathbb Z)=\Lambda^2A^*,\quad
H^4(A;\mathbb Z)=\operatorname{Sym}^2A^*\oplus\Lambda^3A^*.
\tag{8}
\]

These are natural \(\mathbb F_3\)-module identifications. They follow from the integral Künneth theorem and the Bockstein on \(H^*(A;\mathbb F_3)=\Lambda(A^*)\otimes\operatorname{Sym}(A^*[2])\): in degree four its two images have respectively zero and two exterior generators, giving the two indicated summands. Also \(H^2(V;\mathbb F_3)=V^*\oplus\Lambda^2V^*\).

The only nonzero total-degree-four terms with \(p>0\) are therefore

\[
\begin{aligned}
E_2^{4,0}&=\operatorname{Sym}^2V^*\oplus\Lambda^3V^*,\\
E_2^{2,2}&=(V^*\oplus\Lambda^2V^*)\otimes Z^*,\\
E_2^{1,3}&=V^*\otimes\Lambda^2Z^*.
\end{aligned}
\tag{9}
\]

The central element \(-I\in\Gamma\) acts by \(-1\) on \(V^*\) and by \(+1\) on \(Z^*=\Lambda^2V^*\). Its negative eigenspaces have no trivial composition factor. This removes \(\Lambda^3V^*\), the \(V^*\otimes Z^*\) summand, and all of \(E_2^{1,3}\). The remaining modules are \(\operatorname{Sym}^2V^*\) and

\[
Z^*\otimes Z^*
\cong(V\otimes V)\otimes(\det V)^{-2}
\cong\operatorname{Sym}^2V\oplus\Lambda^2V.
\tag{10}
\]

The middle determinant character is trivial because \(\det g\in\{1,-1\}\). All three modules in question are nontrivial simple \(\mathbb F_3[\Gamma]\)-modules. For \(\Lambda^2V\), use \(\Lambda^2V\cong V^*\otimes\det V\) and simplicity of the natural module. Here is a direct proof for \(\operatorname{Sym}^2V\), avoiding a semisimplicity assumption in characteristic three. The diagonal sign subgroup has order eight, so its character projectors isolate each mixed monomial \(e_ie_j\), \(i\ne j\). If a nonzero invariant subspace contains one mixed monomial, a transvection gives a square; permutations and further transvections then give every square and mixed monomial. Otherwise a nonzero vector of that subspace has a nonzero square coefficient. A transvection creates a nonzero mixed coefficient, since \(2\ne0\), reducing to the first case. This proves simplicity; duality proves the corresponding statement for \(\operatorname{Sym}^2V^*\).

Consequently no term in (9), and no subquotient of such a term, has a trivial \(\Gamma\)-composition factor. The positive-filtration part \(F^1H^4(H;\mathbb Z)\) of (7) therefore has no nonzero \(\Gamma\)-fixed element. This conclusion does not assume that the whole cohomology group has exponent three: a nonzero fixed element would have a nonzero fixed image in its last nonzero filtration quotient, and each quotient is an \(E_\infty\)-subquotient of (9).

The edge restriction to \(H^4(Z;\mathbb Z)\) has kernel \(F^1\). The class \(\lambda_R\) is \(\Gamma\)-fixed and restricts to zero on \(Z\), so it lies in this fixed submodule of \(F^1\). It must vanish. This proves (1).

## Actual action and current algebra

The representation \(8R\) has an invariant complex polarization consisting of eight copies of each of thirteen degree-three irreducibles. It admits a monomial orthonormal basis, either from the explicit Heisenberg models above or from the general three-group argument in the [odd GSO transfer theorem](odd-gso-anomaly-transfer.md). Combining that theorem with the [monomial three-group anomaly theorem](monomial-three-group-anomaly.md) gives the actual class identity \(\alpha(B,H)=\lambda_{8R}=0\). This uses equality of full anomaly classes, not only cyclic restrictions.

The weight-one algebra of \(B\) is \(\mathfrak{so}_{624}\). Its \(H\)-fixed algebra is the complexification of the orthogonal centralizer of \(8R\), namely \(\mathfrak{gl}_8^{\oplus13}\). In a block \(\mathbb C^3\otimes\mathbb C^8\), the multiplicity current for \(X\in\mathfrak{sl}_8\) is

\[
J_X(z)=\sum_{a=1}^3\sum_{i,j=1}^8
X_{ij}:\!\psi^+_{a,i}(z)\psi^-_{a,j}(z)\!:
\tag{11}
\]

Its double contraction with \(J_Y\) is \(3\operatorname{tr}(XY)/(z-w)^2\), so the affine level is three. The identity current in each block has squared norm \(3\cdot8=24\).

We also check that passing to an actual magnetic orbifold cannot add a weight-one factor from a twisted sector. Summing the characters in (6) gives, for \((v,z)\ne1\),

\[
\chi_R(v,z)=
\begin{cases}
-3,&v=0,\\
6\text{ or }-3,&v\ne0.
\end{cases}
\tag{12}
\]

For \(v\ne0\), only the two nonzero forms with radical \(\mathbb F_3v\) contribute, giving \(3(\zeta_3^{b(z)}+\zeta_3^{-b(z)})\). For \(v=0\), the sum over all nonzero central characters is \(-1\), which gives \(-3\). Hence the vector representation \(8R\) has \(k=192\) or \(216\) nontrivial real rotation planes for a nonidentity element; its trace is \(624-3k\).

Choose the toral logarithm with \(k\) coordinates of absolute value \(1/3\) and the other \(312-k\) coordinates zero. It represents the unique order-three Spin lift: its triple has an integral coordinate sum of even parity, since \(k\) is even. The [actual Li-shifted lattice module](semispin-omitted-holonomy.md) has momenta in \(D_{312}^+-v_h\). Dropping the parity constraint only lowers the minima on its integral and half-integral cosets, giving the respective lower bounds

\[
\frac{k}{18}\in\left\{\frac{32}{3},12\right\},
\qquad
\frac{k}{72}+\frac{312-k}{8}
=39-\frac{k}{9}
\in\left\{\frac{53}{3},15\right\}.
\tag{13}
\]

All oscillator contributions are nonnegative. Thus every nontrivial twisted sector starts above weight two, independently of coherent scalar choices. In particular, only \((B_1)^H\) contributes to \(W_1\), proving (3).

## Invariant Ising vector

A separate toral example shows that an invariant simple Ising vector is not forced either. For \(N=24n\), let \(C\subset\mathbb F_3^N\) be the orthogonal sum of \(6n\) copies of the tetracode generated by \((1,1,1,0)\) and \((0,1,-1,1)\). Both generators have norm zero and are orthogonal modulo three, so \(C=C^\perp\). Identify the three-torsion of a maximal Spin torus with \(D_N/3D_N\cong\mathbb F_3^N\), and take the subgroup \(H_C\cong C\) corresponding to this code. Its class \(\lambda=\tfrac12\sum_i\chi_i^2\) is zero: the associated quadratic form on \(C\) is identically zero. Thus its actual action on \(B=V_{D_N^+}\) is anomaly-free by the same two anomaly theorems.

Put \(L=D_N^+\). A momentum \(\ell\in L\) is \(H_C\)-invariant exactly when its reduction modulo three belongs to \(C^\perp=C\). The inclusion \(D_N\subset L\) has index two, so reduction modulo three identifies their quadratic spaces. Every invariant momentum consequently satisfies \(\ell^2\equiv0\pmod3\); none has norm two or four. The torus fixes the Heisenberg algebra pointwise, and hence

\[
(B^{H_C})_2=M(1)_2.
\tag{14}
\]

This space contains no simple Ising vector. Indeed, in an orthonormal Heisenberg basis every element has the form

\[
e=\frac12\sum_{i,j}A_{ij}h_i(-1)h_j(-1)\mathbf1
+\sum_i b_i h_i(-2)\mathbf1,
\qquad A=A^{\mathsf T}.
\tag{15}
\]

The quadratic part of the Virasoro identity \(e_1e=2e\) gives \(A^2=A\). If \(A=0\), then \(e_1\) vanishes on the Heisenberg vacuum module, so the same identity forces \(e=0\). Thus a nonzero Virasoro vector has a nonzero idempotent \(A\). On \(M(1)_1\), its operator \(e_1\) is precisely \(A\), since the derivative term acts there as \(-b(0)=0\). It therefore has an eigenvector of eigenvalue one. But the simple Ising VOA is regular by [Dong–Li–Mason, Theorem 3.13](https://arxiv.org/html/q-alg/9508018), so its restriction on this ambient weak module would be a direct sum of the three ordinary Ising modules. None has \(L_0\)-eigenvalue one: the two nonvacuum lowest weights are \(1/2\) and \(1/16\), while level one of the vacuum module is zero. This contradiction proves the assertion, including possible derivative terms in (15). It excludes a forced invariant Ising vector, without excluding other arguments for this toral example.

## Scope

This is a concrete obstruction to the proposed implication that an anomaly-free three-group representation of complex dimension of three-adic valuation one must have a linear constituent. It also shows that an actual magnetic extension need not acquire a simple affine factor of level prime to three from its twisted sectors. The [current-trace criterion](trace-review.md) therefore does not automatically produce its missing factor of three here. The critical grade is thirteen; equation (13) does not remove all twisted contributions at that grade. No value or nondivisibility assertion for \(\dim W_{13}\) is inferred.

## Review

The author read the complete saved proof and directly checked the minimal-model regularity statement in Dong–Li–Mason, Theorem 3.13. The sole independent reviewer passed the complete note, including the canonical representations, integral spectral-sequence filtration, elementary irreducibility argument, actual anomaly bridge, affine levels, both twisted-coset bounds, and the tetracode and derivative-term Ising argument. No mathematical correction was required. The anomaly identification uses the two established linked theorems; their proofs were not reopened here.
