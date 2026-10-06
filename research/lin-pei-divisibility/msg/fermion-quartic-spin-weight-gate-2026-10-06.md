# Quartic Spin and twisted-weight gate

Reviewer: `pfaffian_bridge`. Date: 2026-10-06. **Result: PASS.** This independently checks the two specified Spin lifts, their actual bosonic quotient actions, the integral class $\lambda$, and the two twisted lowest weights. No additional orbifold or trace comparison is inferred.

Put $L=D_{24}^+$, $V=V_L=A\oplus S^+$ with $A=V_{D_{24}}$, and let $\tau$ be $+1$ on $A$ and $-1$ on $S^+$. Let $h=iI$ act on $\mathbb C^{24}$ and put $t=h^2=-I$. The orthogonal group is $G=\langle h\rangle\cong C_4$.

## Two normalized Spin lifts

Let $B_j=e_{2j-1}e_{2j}$ for an oriented orthonormal real basis, with Clifford convention $e_i^2=-1$. The $B_j$ commute and satisfy $B_j^2=-1$. Define

\[
q=\prod_{j=1}^{24}\exp(\pi B_j/4),
\qquad \omega=B_1\cdots B_{24}.
\]

Then $q$ projects to $h$, $q^2=\omega$, and $q^4=1$. The other lift is $-q$, with the same square and fourth power. Consequently

\[
s_0(h)=q,\qquad s_1(h)=-q
\]

define two homomorphic lifts of the specified $C_4$ action, both satisfying $s_i(t)=\omega$.

The half-spin chirality selected by $s=(1/2)^{24}$ is the even exterior parity for the complex orientation. Since $i^{24}=1$, the volume element $\omega$ acts by $+1$ on this chirality. Thus both lifts are normalized as required for the selected bosonic extension. Their difference is the nontrivial character $C_4\to\{\pm1\}$, which is trivial on $t$.

## Actual quotient action

Write

\[
a=(1/4)^{24},\qquad b=a+\varepsilon_1.
\]

The integrated current action identifies the images of the two Spin lifts with

\[
g_0=\exp(2\pi i\,a(0)),
\qquad
g_1=\exp(2\pi i\,b(0))=\tau g_0.
\]

Indeed the simultaneous real rotation path has the angles used to define $q$. Increasing its first angle by $2\pi$ changes its Spin endpoint by $-1$ and changes the lattice operator by $\exp(2\pi i\varepsilon_1(0))$. The latter is exactly $\tau$: the first charge is integral on $D_{24}$ and half-integral on $s+D_{24}$.

Both are involutions on the entire VOA, since

\[
2a=s\in L,
\qquad 2b=s+2\varepsilon_1\in L,
\]

and $L$ is unimodular. Both act by $-1$ on the root exponential $e^{\varepsilon_2+\varepsilon_3}$, so their order is exactly two. They therefore give actual actions of $G/\langle t\rangle\cong C_2$. Their restrictions to the even fermion algebra agree, while their actions on the spinor summand differ by $\tau$.

## Integral String class

The two Spin circle cocharacters can be written

\[
k=(1^{24}),\qquad k'=(5,1^{23}).
\]

A real rotation circle with integer weights $k_j$ lifts to a circle in Spin exactly when $\sum_j k_j$ is even: its endpoint after one full turn in the Spin lift is $(-1)^{\sum_j k_j}$. Here the sums are $24$ and $28$. Restriction to the fourth roots of unity gives precisely $s_0$ and $s_1$.

Let $u$ generate $H^2(BS^1;\mathbb Z)$. The real representation has

\[
p_1=\Bigl(\sum_j k_j^2\Bigr)u^2.
\]

Since $2\lambda=p_1$ on $B\operatorname{Spin}$ and $H^4(BS^1;\mathbb Z)$ is torsion free, the pullback is integrally

\[
\lambda=\tfrac12\Bigl(\sum_j k_j^2\Bigr)u^2.
\]

Its coefficients are $12$ and $24$, respectively. Under $BC_4\to BS^1$, $u$ maps to the order-four generator $x$, so

\[
s_0^*\lambda=12x^2=0,
\qquad s_1^*\lambda=24x^2=0
\quad\text{in }H^4(BC_4;\mathbb Z).
\]

The division by two was performed in the torsion-free circle cohomology before restriction. No division in $H^4(BC_4;\mathbb Z)$ or general assertion about changing Spin structures is used.

## Twisted minimum

[Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1), recalling Li's Proposition 5.4, uses $\Delta(-c,z)$ for the $\exp(2\pi i c(0))$-twisted module. In the lattice model its momenta are $L-c$, and its lowest weight is

\[
\rho_c=\min_{x\in L}\tfrac12\lVert x-c\rVert^2.
\]

Because $L=-L$, it is equivalent to compute with $L+c$. Oscillator contributions are nonnegative integers, so the momentum minimum is the actual conformal minimum.

For $c=a$, the integral coset has unique nearest point $x=0$ and squared distance $24/16=3/2$. The half-integral coset has unique nearest point $x=-s$, which belongs to $s+D_{24}$ and has the same squared distance. Therefore

\[
\rho_{g_0}=3/4,
\]

with two minimizing momenta. In particular, uniqueness of the lowest momentum is not asserted for this first lift.

For $c=b$, the nearest point in the full integer lattice to $-b$ is $(-1,0^{23})$, with squared distance $3/2$. It has odd coordinate sum and is excluded from $D_{24}$. Restoring even sum costs at least $1/2$ in squared distance. Equality holds at exactly the following $24$ points:

\[
-2\varepsilon_1,
\qquad -\varepsilon_1-\varepsilon_j\quad(2\leq j\leq24).
\]

The nearest point in the full half-integral lattice is $(-3/2,-1/2^{23})$, again at squared distance $3/2$. Its difference from $s$ has odd sum, so it is excluded from $s+D_{24}$. Increasing exactly one of its $24$ coordinates by one restores the required parity and increases the squared distance by $1/2$. These are exactly the $24$ minimizing points of that coset. All other permitted changes cost at least as much, with equality only in the listed cases. Thus

\[
\rho_{g_1}=1,
\]

with $48$ minimizing momenta in total.

Using the cyclic-type definition $\operatorname{type}(g)=n^2\rho_g\bmod n$ from [van Ekeren–Möller–Scheithauer, §5, immediately after Theorem 5.11](https://arxiv.org/html/1507.08142v3#S5), the two order-two quotient automorphisms have

\[
\operatorname{type}(g_0)=4(3/4)\bmod2=1,
\qquad
\operatorname{type}(g_1)=4\bmod2=0.
\]

Both normalized Spin lifts have vanishing integral $\lambda$, while the resulting actual quotient involutions have different cyclic types. This is the verified bounded conclusion.
