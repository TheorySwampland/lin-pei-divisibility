# Eight-dimensional extraspecial current and nonliftable trace gate

Use the canonical actual action from the frozen [Spin and anomaly gate](fusion-extraspecial-eight-spin-anomaly-gate-2026-10-06.md). Thus $G=2_+^{1+6}$ acts on its real Pauli representation $R$ of dimension eight, repeated $6n$ times; $A=G/\langle t\rangle\cong C_2^6$ acts faithfully on $V=V_{D_{24n}^+}$. Assume $n$ is positive and even.

The fixed weight-one Lie algebra is $D_{3n}$ at affine level eight. Every nontrivial twisted module has lowest weight greater than one, so any full quotient orbifold assembled from the invariant untwisted sector and these twisted sectors has exactly this weight-one algebra. Separately, every inserted trace for a pair in $A$ whose lifts anticommute in $G$ is identically zero. These statements do not construct the full orbifold or compare it with a spectral invariant.

## Real commutant

In the tensor basis $e_u$, $u\in\mathbb F_2^3$, the three operators $Z_i$ have eight distinct joint real eigencharacters. A real endomorphism commuting with all $Z_i$ must therefore be diagonal in this basis. Commuting also with the translations $X_i$ forces all eight diagonal entries to agree. Hence

$$
\operatorname{End}_G(R)=\mathbb R.
\tag{1}
$$

In particular $R$ is irreducible of real type. For irreducibility directly, a proper invariant real subspace would have an invariant orthogonal complement, and its orthogonal projection would contradict (1). The endomorphism division algebra is precisely $\mathbb R$, so there is no hidden complex or quaternionic multiplicity algebra.

Put $m=6n$ and identify the full real representation with $R\otimes\mathbb R^m$. Every block of a commuting endomorphism lies in (1), giving

$$
\operatorname{End}_G(R\otimes\mathbb R^m)
=I_R\otimes\operatorname{End}(\mathbb R^m).
$$

The tensor-product Euclidean form makes $I_R\otimes Y$ skew-adjoint exactly when $Y$ is skew-adjoint. Consequently

$$
\mathfrak{so}(48n)^G
=I_R\otimes\mathfrak{so}(6n)
\cong\mathfrak{so}(6n).
\tag{2}
$$

The full orthogonal commutant is $O(6n)$ on the multiplicity space, and its Lie algebra is (2). This distinguishes the actual real commutant from a symplectic or unitary one.

## Seed weight one and affine level

The positive GSO VOA is

$$
V=V_{D_{24n}}\oplus V_{D_{24n}+\sigma},
\qquad \sigma=(1/2)^{24n}.
$$

Every momentum in the spinor coset has squared norm at least $24n/4=6n$, with equality attained. Its first conformal weight is therefore $3n$. It contributes no weight-one state. Thus the seed weight-one Lie algebra is exactly the even-fermion current algebra $\mathfrak{so}(48n)$ at level one. Quantum parity is trivial on this current algebra, so invariance under the actual quotient $A$ is the same as invariance under $G$. Equation (2) gives

$$
(V^A)_1\cong D_{3n}.
\tag{3}
$$

Here and below the compact real calculation is complexified to obtain the VOA Lie algebra.

The affine level is exactly eight with long roots normalized to squared length two. In this normalization, the basic form on $\mathfrak{so}(d)$ is

$$
(Y,Z)_d=\frac12\operatorname{Tr}_{\mathbb C^d}(YZ).
$$

For example, the Killing form is $(d-2)\operatorname{Tr}(YZ)$ and $h^\vee=d-2$, giving the displayed basic form after division by $2h^\vee$. The compact positive convention adds a minus sign on both sides and does not change the index. Restriction along (2) gives

$$
\frac12\operatorname{Tr}_{\mathbb C^{48n}}
\bigl((I_8\otimes Y)(I_8\otimes Z)\bigr)
=8\,\frac12\operatorname{Tr}_{\mathbb C^{6n}}(YZ).
\tag{4}
$$

The seed level is one, so the restricted current level is $8$. Equivalently, write the free fermions as $\psi_{\alpha a}$ with $1\le\alpha\le8$ and $1\le a\le6n$. Each multiplicity current is the sum of the eight bilinears $\sum_\alpha :\!\psi_{\alpha a}\psi_{\alpha b}\!:$, and its double-pole OPE coefficient is eight times that for one independent copy. This agrees with the normalized-trace calculation. The level-one free-fermion normalization follows directly from this OPE; it is also displayed in [Kiritsis, §6.11](https://arxiv.org/pdf/hep-th/9709062).

Therefore the current algebra in (3) has type and level

$$
D_{3n,8},
\qquad \dim(V^A)_1=3n(6n-1).
\tag{5}
$$

## No new weight-one state

The frozen actual-action gate computes the lowest weight of each canonical nontrivial twisted module $M_v$:

$$
\rho(M_v)=
\begin{cases}
3n/4,&q(v)=1,\\
3n/2,&q(v)=0, v\ne0.
\end{cases}
\tag{6}
$$

Since $n$ is positive and even, the respective lower bounds are $3/2$ and $3$. In particular every nontrivial twisted module, and every subspace of one selected by a centralizer projection, has zero weight-one part. Projection cannot lower conformal weight.

It follows that an actual quotient orbifold whose underlying space consists of $V^A$ and selected subspaces of the nontrivial $M_v$ has weight-one algebra precisely (5). This conclusion is independent of which coherent quotient phases select those subspaces. It is conditional only on the separate actual extension construction; no such construction is asserted in this constituent.

## Anticommuting pair chart

Let $v,w\in A$ satisfy $B(v,w)=1$, where $B$ is the nondegenerate alternating polarization of $q$. Choose representatives $g,h\in G$. Their real matrices satisfy $gh=-hg$. On the paired complex representation $W=(R\otimes\mathbb C)^{\oplus3n}$, put

$$
N=24n,\qquad r=N/2=12n,\qquad L=D_N^+.
$$

The eigenspaces of $g$ with eigenvalues $\lambda,-\lambda$ both have dimension $r$, where $\lambda=i$ when $q(v)=1$ and $\lambda=1$ when $q(v)=0$. The relation $gh=-hg$ says that $h$ exchanges these two eigenspaces. Choose an orthonormal basis $u_1,\ldots,u_r$ of the first space and use $hu_1,\ldots,hu_r$ as the basis of the second. Then

$$
g=\begin{pmatrix}\lambda I_r&0\\0&-\lambda I_r\end{pmatrix},
\qquad
h=\begin{pmatrix}0&\epsilon I_r\\I_r&0\end{pmatrix},
\qquad \epsilon=h^2\in\{1,-1\}.
\tag{7}
$$

This basis change may be taken in $SU(N)$: multiply the whole chosen basis by a scalar of unit norm correcting its determinant, which does not alter either displayed matrix. The matrix for $h$ in (7) also has determinant $(-\epsilon)^r=1$. Its signs do not change its action on the diagonal Cartan algebra, which is the coordinate permutation

$$
\pi=(1,r+1)(2,r+2)\cdots(r,2r).
\tag{8}
$$

Thus both possible values of $q(w)$ are covered by the same actual Cartan action. The sign of the chosen Spin representative of $h$ is irrelevant to that Cartan action.

The canonical Spin/GSO shift for $g$ is the exact special-unitary one from the frozen gate:

$$
a=
\begin{cases}
((1/4)^r,(-1/4)^r),&q(v)=1,\\
(0^r,(1/2)^r),&q(v)=0.
\end{cases}
\tag{9}
$$

The quarter path is traceless. The half path is corrected to a traceless one by $-6n e_1$, an even Spin winding, so (9) retains the canonical global lift in both cases. The permutation (8) preserves the shifted lattice $L-a$: its displacement $\pi a-a$ has all coordinates half-integral and lies in $L$, since the necessary integer correction has even sum $\pm r$.

## Actual inserted trace

Although $g,h$ anticommute on the fermions, their Spin commutator is the parity volume, killed in positive GSO. Their actual quotient automorphisms therefore commute. Let $T_w$ be an intertwiner implementing the latter $w$ action on the unique $v$-twisted $V$-module $M_v$. It exists because precomposing by this commuting actual automorphism again gives the unique irreducible $v$-twisted module. It is defined up to a scalar before a coherent centralizer normalization is specified.

In the inner-twist realization, decompose the module into physical Heisenberg charge spaces

$$
M_v=\bigoplus_{p\in L-a}\mathcal F_p,
\qquad p=x-a,\quad x\in L.
\tag{10}
$$

The intertwining identity on the actual Cartan currents, whose action is (8), forces

$$
T_w\mathcal F_p=\mathcal F_{\pi p}.
\tag{11}
$$

There is no additive shift in (11): $p$ denotes the physical eigenvalue of the twisted Heisenberg zero mode. An affine shift would arise only upon rewriting that physical charge in terms of the old lattice label $x$.

No charge in (10) is fixed by $\pi$. For $q(v)=1$, fixedness of a paired pair of coordinates would give

$$
x_i-\frac14=x_{r+i}+\frac14,
\qquad x_i-x_{r+i}=\frac12.
$$

For $q(v)=0$, it would instead give

$$
x_i=x_{r+i}-\frac12,
\qquad x_i-x_{r+i}=-\frac12.
$$

Both are impossible: in $D_N^+$ every old lattice vector has either all integral or all half-integral coordinates, so the difference of any two coordinates is integral. Thus (11) permutes all physical charge spaces without a fixed space.

The intertwiner preserves $L_0$. Every conformal weight space is finite-dimensional, and its decomposition into the charge spaces (10) has no fixed summand under $T_w$. Consequently its trace is zero at every weight, for every scalar normalization of the intertwiner:

$$
\operatorname{Tr}_{M_v}\left(T_w Q^{L_0-24n/24}\right)=0
\qquad\text{if }B(v,w)=1.
\tag{12}
$$

The same argument holds on a projection specified only by the self-twisting operator $e^{2\pi iL_0}$, including the integral-weight part. Its eigenspaces are sums of complete charge spaces because the oscillators have integral energy. This statement does not assert zero after an additional projection onto eigenspaces of $T_w$ itself.

For each nonzero $v$, exactly $32$ values of $w$ satisfy $B(v,w)=1$. Hence (12) covers all $63\cdot32=2016$ ordered nonliftable pairs, with all four possible combinations of $q(v),q(w)$ included. It leaves the commuting-lift inserted traces and their joint coherent normalization to the separate physical construction.
