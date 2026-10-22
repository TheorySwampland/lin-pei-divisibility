# Cyclic sewing symmetry

Status: exact calculation of two actual VOA sewing sectors and of their ordinary cyclic tensor Tate obstruction. These results exclude a direct free-orbit or alternating-pairing argument on the specified sectors. They do not exclude identities involving other OPE coefficients, or a derived construction with additional states and a differential. No VOA family is checked. Sources accessed on 2026-10-22.

## Sewing convention

Let $V$ be a self-contragredient VOA of CFT type with nondegenerate normalized invariant bilinear form $B$. In particular, the hypotheses hold for every VOA in the [specified proposition](../input/01-lin-pei-divisibility.md). Put $d_h=\dim V_h$.

The form $B$ is symmetric, different conformal weights are orthogonal, and its restriction to each $V_h$ is nondegenerate. Sewing an oriented edge of parameter $t$ inserts

\[
\sum_{h\geq0}t^h\operatorname{Id}_{V_h}
\in\prod_{h\geq0}(V_h\otimes V_h^\vee)t^h.
\tag{1}
\]

Identification of $V_h^\vee$ with $V_h$ uses $B$ and changes the identity tensor into the inverse-pairing tensor. These are the pairing and sewing conventions in Carpi–Codogni, [arXiv:2605.26972v1, Section 2.1, equations (15)–(17), and Section 5.8, equation (28)](https://arxiv.org/html/2605.26972v1#S5.SS8). The calculation below concerns this formal sewing expression with $t^{L_0}$ propagators, before a global Hodge trivialization or Heisenberg normalization.

On a rational component, place the outgoing edge at $1$, the incoming edge at $\infty$, and a third edge at $0$. Use the usual translated local coordinates at $0,1$ and the contragredient convention at $\infty$. When the third edge carries the vacuum, the three-point block is

\[
T(a,\mathbf1,b)=B(Y(a,1)\mathbf1,b)
=B(e^{L_{-1}}a,b).
\tag{2}
\]

For $a\in V_k$ and $b\in V_\ell$, this is zero unless $\ell\geq k$, and it equals $B(a,b)$ if $\ell=k$. Thus this assertion includes all descendants. It uses the creation identity and grading orthogonality, not a restriction to quasi-primary states.

## Genus-three curve

Take four copies of $\mathbb P^1$, with one component for each vertex of the tetrahedral graph $K_4$, and identify their marked points according to its six edges. Every component has three distinct nodal points, so this is a stable curve. Its arithmetic genus is $6-4+1=3$.

Every graph automorphism lifts to an automorphism of this nodal curve: on each component there is a unique Möbius transformation with the prescribed permutation of the three marked points. The two cyclic actions below admit coordinate choices that make the active-cycle calculation especially direct.

For $C_3$, let $r=(123)$ fix component $4$. On components $1,2,3$, orient the triangle $1\to2\to3\to1$ and put its outgoing, incoming, and spoke nodes at $1,\infty,0$, respectively. The map from one triangle component to the next is literally the identity in these coordinates. On component $4$, the automorphism cyclically permutes its three nodes. This fourth component will carry only vacuum states, so its block is $1$ and all its coordinate transformations act trivially.

For $C_4$, let $r=(1234)$. Orient the square $1\to2\to3\to4\to1$ and put the outgoing, incoming, and diagonal nodes on each component at $1,\infty,0$. Again $r$ is the identity in these coordinates from one component to the next. Its square reverses the diagonal edges $13$ and $24$; those edges will carry the vacuum.

In both cases the cyclic action transports the active local coordinates without a phase. Any alternative consistent contragredient convention must transform the legs and propagators together; a sign belonging to one leg cannot be retained after omitting its compensating duality transformation.

## Exact vacuum sector

For $r=3$ use the triangle edges, with parameters $t_1,t_2,t_3$, and set the exponents of the three spoke parameters to zero. For $r=4$ use the square edges, with parameters $t_1,\ldots,t_4$, and set the exponents of the two diagonal parameters to zero. In either case every active vertex has the block (2).

If consecutive active edges have weights $h_j,h_{j-1}$, equation (2) requires $h_{j-1}\geq h_j$. Going around the oriented cycle forces all these inequalities to be equalities. Consequently all translation-descendant terms disappear, and every active vertex reduces exactly to $B$.

Choose a $B$-orthonormal basis $\{e_i\}_{i=1}^{d_h}$ of the common weight space. The coefficient with every cycle edge of weight $h$ is then

\[
\sum_{i_1,\ldots,i_r}
\delta_{i_1i_2}\delta_{i_2i_3}\cdots
\delta_{i_ri_1}
=d_h.
\tag{3}
\]

Equivalently, this is the basis-independent trace of the identity on $V_h$. If $\mathcal S_V$ denotes the formal sewing expression and $[\mathbf s^0]$ selects the indicated vacuum edges, the entire sector is

\[
[\mathbf s^0]\mathcal S_V
=\sum_{h\geq0}d_hQ^h,
\qquad Q=t_1\cdots t_r,
\qquad r=3,4.
\tag{4}
\]

This is a calculation within the actual genus-three OPE sewing expression. It requires neither modularity of the genus-one character nor a permutation orbifold.

The only nonzero summands in (3) have

\[
i_1=i_2=\cdots=i_r.
\tag{5}
\]

Every one of these $d_h$ summands is fixed by the cyclic graph automorphism. Thus the critical coefficient occurs entirely in fixed contributions, each equal to $1$. It is not a sum of free orbits of length three or four. This obstruction remains even in this particularly favorable sector where the individual contributions are already integers.

## Critical moment and duality

An insertion of $L_0$ on edge $j$ is the sewing Euler operator

\[
D_j=t_j\frac{\partial}{\partial t_j}.
\]

Applying it to (4) gives

\[
D_j[\mathbf s^0]\mathcal S_V
=\sum_{h\geq0}h\,d_hQ^h.
\tag{6}
\]

The cyclic action permutes these insertion positions. On this sector their values agree individually. The invariant sum satisfies

\[
\left(\sum_{j=1}^rD_j\right)
[\mathbf s^0]\mathcal S_V
=r\sum_{h\geq0}h\,d_hQ^h.
\tag{7}
\]

At $h=n$, equation (6) contains precisely $n\dim V_n$. Equation (7) supplies $r\,n\dim V_n$, whose factor $r$ comes from counting insertion positions. Averaging by $r$ returns equation (6); covariance does not assert that this averaged expression belongs to $r$ times an integral lattice. At three this does not establish $3\mid n\dim V_n$, and at four it does not establish $4\mid n\dim V_n$.

Neither edge reversal nor Serre duality changes the pairing in (3) into an alternating form on $V_h$. The inverse-pairing tensor is fixed by swapping its two factors because $B$ is symmetric. In the square construction the only edges reversed by $r^2$ are the diagonal vacuum edges. In the triangle construction no active edge is reversed.

For completeness, the geometry itself has no hidden determinant phase for these actions. Since every normalization component is rational, $H^1(\mathcal O_C)$ is the first cohomology of $K_4$. The order-three action has eigenvalues $1,\zeta_3,\zeta_3^2$. The order-four action has eigenvalues $1,i,-i$: its traces on graph cohomology at $r$ and $r^2$ are $1$ and $-1$, computed from the oriented-edge and vertex complexes. Both determinants are $1$. Equivariant Serre duality pairs this three-dimensional curve cohomology with $H^0(\omega_C)$; it supplies no identification with $V_h$ and no skew form on that state space.

## Tate obstruction

The following paragraph adds an explicit hypothesis that is not part of the problem: suppose a chosen $V_h$ has a finite free lattice $M_h$ over $\mathbb Z_{(p)}$ on which $B$ is perfect. Let $M=M_h/pM_h$, with dimension $d=d_h$. This permits identification of incoming and outgoing integral state spaces. The ordinary cyclic action on $M^{\otimes r}$ is the permutation of tensor factors, with no super sign, because $V$ is an ordinary bosonic VOA.

At $p=r=3$, choose a basis of $M$. There are $d$ basis tensors with all three indices equal, each fixed by $C_3$. Every other basis tensor has an orbit of length three. Hence

\[
M^{\otimes3}\cong
\mathbb F_3^{\,d}
\oplus
\bigl(\mathbb F_3[C_3]\bigr)^{(d^3-d)/3}.
\tag{8}
\]

For the Tate group $\widehat H^0(C_3,-)=(-)^{C_3}/N(-)$, the norm is zero on each trivial summand and is onto the invariants of each regular summand. Therefore

\[
\dim_{\mathbb F_3}\widehat H^0(C_3,M^{\otimes3})=d.
\tag{9}
\]

In particular this ordinary tensor state space is not projective when $d>0$, even when $d$ is divisible by three.

At $p=2,r=4$, the cyclic action on four-index basis tensors has $d$ orbits of length one, $(d^2-d)/2$ orbits of length two, and $(d^4-d^2)/4$ orbits of length four. Thus

\[
M^{\otimes4}\cong
\mathbb F_2^{\,d}
\oplus
\bigl(\mathbb F_2[C_4/C_2]\bigr)^{(d^2-d)/2}
\oplus
\bigl(\mathbb F_2[C_4]\bigr)^{(d^4-d^2)/4}.
\tag{10}
\]

The $C_4$ norm vanishes on the length-one and length-two permutation modules in characteristic two. Each contributes a one-dimensional invariant quotient; a regular module contributes zero. Consequently

\[
\dim_{\mathbb F_2}\widehat H^0(C_4,M^{\otimes4})
=d+\frac{d^2-d}{2}
=\frac{d(d+1)}2.
\tag{11}
\]

This module is again nonprojective for every $d>0$, independently of divisibility of $d$ by four. The graph contraction (3) retains the length-one diagonal terms. Thus a proposal to obtain the desired arithmetic by making the ordinary cyclic tensor sewing state space projective fails on these explicit Tate classes. A new differential, quotient, or virtual construction would have to remove the diagonal classes and, at two, the period-two classes as well. No such construction is supplied by raw sewing covariance.

## Positive Frobenius comparison

There is a finite-dimensional algebraic model showing why positivity and symmetric tensor contraction do not repair this issue by themselves. For any integer $d\geq1$, take

\[
A=\mathbb C^d,\qquad
\epsilon(a)=\frac1d\sum_{i=1}^da_i,\qquad
B_A(a,b)=\epsilon(ab),
\]

with componentwise multiplication and complex conjugation as the involution. This is a commutative symmetric Frobenius algebra with $\epsilon(\mathbf1)=1$ and positive Hermitian form $\epsilon(\overline a\,a)$.

Its three-point tensor is fully symmetric. In the idempotent basis, a tetrahedral contraction vanishes unless all six edge labels agree. For a common label, the four vertex tensors contribute $d^{-4}$ and the six inverse pairings contribute $d^6$. Summing over $d$ labels gives $d^3$, with all cyclic graph symmetries present. In particular $d=1$ yields a positive value not divisible by three or four.

This is an actual Frobenius algebra, not a VOA counterexample. It has no conformal grading, Virasoro central charge, or holomorphic VOA realization asserted here. It isolates the limitation of the symmetric contraction, associativity, cyclic invariance, and positivity mechanism.

## Remaining question

These computations identify the fixed contribution carrying the desired critical moment and show that the simplest proposed cyclic-projectivity condition fails even under an extra perfect-lattice assumption. They leave open a relation coupling the non-vacuum OPE sectors to this fixed contribution, or a coefficient-sensitive complex in which the displayed Tate classes cancel. Such a relation would be new input beyond the actual cyclic covariance analyzed here.
