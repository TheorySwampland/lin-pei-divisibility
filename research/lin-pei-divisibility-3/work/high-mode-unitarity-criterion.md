# Prescribed positivity on a higher Zhu algebra

Research date: 2026-10-28. Status: author derivation awaiting review. This note gives a finite algebra reformulation and an exact obstruction; it does not establish a positive real structure on every target VOA or prove Lin–Pei divisibility.

The fresh Kac–Möseneder Frajria–Papi theorem and its selected high-mode version were already incorporated in the preceding unit's [finite conjugation note](../../lin-pei-divisibility-2/work/finite-conjugation-positivity.md). They are not reconstructed here. The new point is the distinction between an abstract positive structure on a semisimple higher Zhu algebra and positivity of its **prescribed VOA involution**. There is a canonical positive functional on every higher Zhu algebra that sees only the vacuum, even when that prescribed involution has indefinite blocks.

## Setup

Let \(V\) be strongly rational, holomorphic, of CFT type, and have real central charge \(c>0\). Every target VOA has these properties. Fix an actual antilinear multiplicative involution \(\theta\) fixing the vacuum and conformal vector. Existence of such a \(\theta\) is an extra premise here. Normalize the invariant bilinear form \(B\) by \(B(\mathbf1,\mathbf1)=1\), and put

\[
H_\theta(u,v)=B(\theta u,v).
\]

This is the normalized invariant Hermitian form, and its restriction \(H_r\) to each nonzero \(V_r\) is nonsingular. It need not be positive.

For \(N\geq0\), holomorphicity and rationality give

\[
A_N(V)\simeq\bigoplus_{\substack{0\leq r\leq N\\V_r\ne0}}
\operatorname{End}_{\mathbb C}(V_r).
\tag{1}
\]

The state operation

\[
[a]^{\star_\theta}
=\bigl[e^{L_1}(-1)^{L_0}\theta a\bigr]
\tag{2}
\]

defines a conjugate linear algebra involution on \(A_N(V)\). The linear anti-isomorphism underlying (2) is [Dong–Li–Mason, arXiv:q-alg/9612010v2, Theorem 2.3(ii)](https://arxiv.org/html/q-alg/9612010v2#S2); their Proposition 3.4 and Theorem 4.10 supply the simple blocks and semisimplicity used in (1). VOA Hermitian invariance identifies (2), on the \(r\)-th block, with the adjoint for \(H_r\). Thus in a basis with Hermitian Gram matrix \(G_r\),

\[
X^{\star_\theta}=G_r^{-1}X^\dagger G_r.
\tag{3}
\]

Define the ordinary trace functional

\[
\tau_N(X)=\sum_{0\leq r\leq N}\operatorname{Tr}_{V_r}(X_r).
\tag{4}
\]

Zero homogeneous spaces are omitted throughout. A positive functional \(\ell\) means \(\ell(x^{\star_\theta}x)\geq0\) for every \(x\); it is faithful when this quantity is strictly positive for every nonzero \(x\).

## Exact matrix obstruction

**Lemma.** Let \(G\) be a nonsingular Hermitian matrix and equip \(A=\operatorname{Mat}_d(\mathbb C)\) with \(X^\star=G^{-1}X^\dagger G\).

* If \(G\) is definite, the ordinary trace is faithful positive.
* If \(G\) is indefinite, every positive functional on \(A\) is zero.

**Proof.** A change of basis and positive rescaling diagonalize \(G\) to \(\operatorname{diag}(\epsilon_1,\ldots,\epsilon_d)\), with \(\epsilon_i\in\{1,-1\}\). Then

\[
E_{ij}^{\star}=\epsilon_i\epsilon_j E_{ji},
\qquad
E_{ij}^{\star}E_{ij}=\epsilon_i\epsilon_j E_{jj}.
\tag{5}
\]

If all signs agree, this is the usual matrix adjoint and the first assertion follows. If both signs occur and \(\ell\) is positive, positivity on \(E_{jj}\) and on \(E_{ij}\), choosing \(i\) of opposite sign to \(j\), gives \(\ell(E_{jj})=0\) for every \(j\). Hence \(\ell(I)=0\). The Cauchy–Schwarz inequality for the positive semidefinite sesquilinear form \((x,y)\mapsto\ell(x^\star y)\) now gives \(\ell(x)=0\) for all \(x\). ∎

Consequently every positive functional on (1) kills every block whose actual form \(H_r\) is indefinite. Conversely it may be chosen independently on the definite blocks. In particular,

\[
\begin{aligned}
&\text{a faithful positive functional on }(A_N(V),\star_\theta)\text{ exists}\\
&\quad\Longleftrightarrow\quad
\tau_N(x^{\star_\theta}x)>0\text{ for all }x\ne0\\
&\quad\Longleftrightarrow\quad
H_r\text{ is definite for every }r\leq N.
\end{aligned}
\tag{6}
\]

The word *faithful* is essential. For every \(N\), projection onto the vacuum block \(\operatorname{End}(V_0)=\mathbb C\) gives a nonzero positive functional. These vacuum functionals are compatible with all quotient maps \(A_{N+1}\to A_N\). Thus even a compatible positive functional at every level is automatic and does not establish positivity on the physical nonvacuum state spaces.

## Fixing the energy-block sign

**Theorem.** For \(N\geq2\), the three conditions in (6) are equivalent to

\[
H_\theta>0\text{ on }\bigoplus_{r=0}^{N}V_r.
\tag{7}
\]

**Proof.** Only definiteness versus positivity needs attention. The vacuum has positive norm. For every \(r\geq2\), Hermitian Virasoro invariance gives the actual positive vector

\[
H_\theta(L_{-r}\mathbf1,L_{-r}\mathbf1)
=\frac{c}{12}(r^3-r)>0.
\tag{8}
\]

Hence a definite \(H_r\) at these grades must be positive definite. Self-contragredience gives \(L_1V_1=0\), so for \(v\in V_1\),

\[
H_\theta(L_{-1}v,L_{-1}v)=2H_\theta(v,v).
\tag{9}
\]

The map \(L_{-1}:V_1\to V_2\) is injective: applying \(L_1\) to a vector in its kernel gives \(2v=0\). Positivity of \(H_2\) therefore forces positivity of \(H_1\). ∎

This is exactly what \(N\geq2\) adds. A negative definite form on a single matrix block induces the same involution as its negative, so that block's algebra alone cannot distinguish its sign. The actual Virasoro transitions and the positive vacuum descendants remove this ambiguity by grade two. They do not supply positivity of any indefinite block.

Combining the theorem with the preceding unit's non-effective finite cutoff yields: for each fixed target \(V\), there is some finite \(N_V\geq2\), independent of the chosen multiplicative conjugation, for which \(V\) is unitary for \(\theta\) exactly when \((A_{N_V}(V),\star_\theta)\) admits a faithful positive functional. The cutoff and existence of a suitable \(\theta\) remain unknown. This is a finite algebra reformulation of the existing positivity problem, not a proof that its feasible set is nonempty.

## Actual eligible obstruction

The prescribed involution need not be positive even on an eligible, unitarizable VOA. Let

\[
V=V_{E_8}^{\otimes3},\qquad c=24,
\]

with its standard positive form \(H_0\) and PCT conjugation \(\theta_0\). The compact Lie algebra structure on the weight-one space of the first \(E_8\) factor has a nontrivial order-two unitary inner automorphism \(g\). Extend it by the identity on the other factors. It commutes with \(\theta_0\). Then

\[
\theta=g\theta_0
\]

is another antilinear multiplicative involution. Uniqueness of the normalized bilinear form gives

\[
H_\theta(u,v)=H_0(gu,v).
\tag{10}
\]

The \(+1\)- and \(-1\)-eigenspaces of \(g\) in \(V_1\) are both nonzero: a nontrivial compact order-two torus element acts trivially on its Cartan and nontrivially on some root space. They are orthogonal for \(H_0\), and (10) is positive on the first and negative on the second. Thus \(H_1\) is indefinite. By (5), there is an actual element of its full higher-Zhu matrix block with

\[
\tau_N(x^{\star_\theta}x)=-1
\qquad(N\geq1),
\tag{11}
\]

after choosing normalized positive and negative basis vectors and taking the corresponding matrix unit. Formula (1) ensures this endomorphism is represented by an element of the actual higher Zhu algebra.

This example uses the standard compact lattice/affine unitary structure; see [Dong–Lin, *Unitary vertex operator algebras*, arXiv:1308.2361v1, §§4.2 and 4.4](https://arxiv.org/html/1308.2361v1#S4). It disproves automatic positivity of a supplied multiplicative conjugation and of its prescribed higher-Zhu involution. It does not disprove unitarizability of \(V\), and is not a counterexample to Lin–Pei.

Every abstract algebra in (1) admits a positive matrix adjoint, even in this example. Choosing one separately in each block, or compatibly under the block-deletion quotient maps, changes the problem: such a collection need not be the adjoint of one multiplicative VOA conjugation. Ordinary Zhu induction of the positive vacuum functional likewise does not preserve positivity for the chosen \(\theta\); its induced VOA module is the original \(V\), with (10).

## Boundary

The exact missing premise is faithful positivity for the prescribed common involution, not existence of positive functionals, abstract semisimplicity, or independently chosen positive matrix structures. Strong finite generation supplies the earlier finite real-structure equations and non-effective cutoff; it does not establish positivity on an indefinite higher-Zhu block. The new matrix support calculation makes this loss explicit and leaves the universal arithmetic goal unresolved.
