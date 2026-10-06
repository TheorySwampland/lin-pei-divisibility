# Actual cubic action on the forty-eight-fermion GSO extension

This note independently checks the actual action, parity quotient, and inner conjugacy for the concrete example proposed by `fusion_phase`. The verdict is **pass**. The group action has no hidden order-doubling or chirality ambiguity. The neighbor lattice and the comparison with a prime-local Euler transfer are outside this audit.

## Orthogonal action and parity

Let $U=\mathbb C^{24}$, let $p$ permute six disjoint triples of complex coordinates and fix six complex coordinates, and let $t=-I_U$. The group

$$
K=\langle t\rangle\times\langle p\rangle\cong C_2\times C_3
$$

acts faithfully on the underlying real space $U_{\mathbb R}\cong\mathbb R^{48}$. Both generators have complex determinant one: a $3$-cycle has determinant $+1$, and $\det(-I_{24})=+1$. Consequently the whole representation factors through $SU(24)$.

The realification homomorphism $SU(24)\to SO(48)$ lifts uniquely to $\operatorname{Spin}(48)$ because $SU(24)$ is simply connected. On its spinor representation, the restriction to $SU(24)$ is

$$
S^+\big|_{SU(24)}\cong\bigwedge^{\mathrm{even}}U,
\qquad
S^-\big|_{SU(24)}\cong\bigwedge^{\mathrm{odd}}U.
\tag{1}
$$

The usual determinant factor in the unitary spin representation is trivial on $SU(24)$. Hence the image of $t=-I_U$ acts as $+1$ on $S^+$ and as $-1$ on $S^-$. It is exactly the volume element $\omega$ that projects to $-I_{48}$ and acts trivially on the selected positive-chirality GSO extension.

In particular, this is a parity-normalized Spin lift in the precise sense of equation (6) of [the semispin gate](clifford-semispin-lift-obstruction-2026-10-06.md). The lattice spinor coset $(1/2,\ldots,1/2)+D_{24}$ has this chirality: its finite-dimensional spinor weights have an even number of negative coordinates, and the all-positive weight has even exterior parity because the dimension is $24$.

## Actual bosonic action

Take the actual holomorphic lattice VOA

$$
V=V_{D_{24}^+}=A\oplus S^+,
\qquad A=V_{D_{24}}\cong\operatorname{Fer}(48)^{\mathrm{even}}.
$$

Its $\mathfrak{so}(48)$ zero modes integrate on each finite conformal-weight space to the Spin action described in the semispin gate. Restricting the supplied $SU(24)$ lift therefore gives an actual $K$ action on the VOA, and $t$ acts trivially on all of $V$. This descends to an actual action of

$$
K/\langle t\rangle\cong C_3.
$$

The image of $p$ has exact order three: its Spin lift is a homomorphic image of an order-three element, and its restriction to $A$ is nontrivial. The quantum involution $\tau$, equal to $+1$ on $A$ and $-1$ on $S^+$, is distinct from the image of $t$, which is the identity.

The action preserves the coordinate Ising frame. In real coordinates, each complex triple is two disjoint real triples, so $p$ has real permutation shape $3^{12}1^{12}$. It preserves the actual spinor extension, not only the binary structure codes.

## Inner conjugacy

Write $\zeta=e^{2\pi i/3}$. The complex spectrum of $p$ is

$$
1^{12},\qquad \zeta^6,\qquad \zeta^{-6}.
$$

A unitary Fourier change of basis diagonalizes each triple. Its determinant can be corrected inside the centralizer of the diagonal matrix, so a conjugating matrix can be chosen in $SU(24)$. Thus $p$ is $SU(24)$-conjugate to the diagonal element with torus parameter

$$
a=(1/3,-1/3)^6\oplus0^{12}\in\mathbb R^{24}.
\tag{2}
$$

The standard realification of this diagonal matrix multiplies the complex fermion of weight $e_j$ by $e^{2\pi i a_j}$. In the lattice VOA, this is the restriction to $A$ of

$$
g_a=\exp(2\pi i\,a(0)),
\qquad
g_a(e^x)=e^{2\pi i(a,x)}e^x.
\tag{3}
$$

Since $3a=(1,-1)^6\oplus0^{12}\in D_{24}\subset D_{24}^+$, equation (3) has cube one on all of $V_{D_{24}^+}$. It is nontrivial on $A$ and hence has exact order three. There are only two extensions of its fixed action on $A$, differing by $\tau$. The other has order six. Therefore the actual order-three action obtained from the original fermion permutation is conjugate to exactly (3), with no residual sign on the spinor summand.

This argument identifies the full VOA automorphism, not only its adjoint action on the weight-one Lie algebra or its action on the frame.

## Lattice shift check

The parameter in (2) satisfies

$$
(a,a)=\frac43.
$$

In the integer coset $D_{24}$, the vector nearest $-a$ is uniquely zero: every nonzero coordinate of $a$ has absolute value $1/3<1/2$. Its squared distance is $4/3$.

Every vector of the spinor coset $D_{24}+(1/2)^{24}$ has distance from $-a$ bounded below by

$$
12\left(\frac16\right)^2+
12\left(\frac12\right)^2=\frac{10}{3}.
$$

Thus

$$
\min_{x\in D_{24}^+}\frac12(x+a,x+a)=\frac23,
\tag{4}
$$

with a unique minimizing momentum. The same holds for $-a$. [Chigira–Lam–Miyamoto, §3.1, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1), citing Li's Proposition 5.4, constructs the $\exp(2\pi i a(0))$-twisted module using $\Delta(-a,z)$. Thus the momentum shift for (3) is $-a$, and its inverse generator has shift $+a$. Both give twisted lowest weight $\rho=2/3$ and cyclic type $9\rho\equiv0\pmod3$.

The integral Spin/String calculation is compatible with the actual-group normalization above. It must be checked on this same $SU(24)$ representation; the audit makes no independent physical-trace or spectral-section identification.
