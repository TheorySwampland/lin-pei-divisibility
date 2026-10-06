# Two normalized Spin lifts for the quartic scalar action

This note checks the bounded $C_4$ example proposed by `fusion_phase`. Both normalized Spin lifts are String, but they induce different involutions on the bosonic GSO extension. Their twisted lowest weights are respectively $3/4$ and $1$, so their cyclic types are respectively $1$ and $0$. No spectral/physical trace equality is inferred.

## Group and lift

Let $h=iI_{24}$ act on $\mathbb C^{24}$, viewed as $\mathbb R^{48}$, and put

$$
G=\langle h\rangle\cong C_4,
\qquad t=h^2=-I_{48}.
$$

Use the oriented Clifford convention $e_j^2=-1$. For $1\le j\le24$, put $B_j=e_{2j-1}e_{2j}$ and choose

$$
\omega=B_1\cdots B_{24}.
$$

Its projection is $-I_{48}$, and the chosen positive-chirality spinor module has $\omega=+1$. The standard Spin lift of $h$ is

$$
s_0(h)=\prod_{j=1}^{24}\exp\left(\frac\pi4B_j\right).
\tag{1}
$$

The bivectors commute and each has square $-1$. Consequently

$$
s_0(h)^2=\prod_j B_j=\omega,
\qquad s_0(h)^4=1.
$$

Thus (1) defines a genuine homomorphism $s_0:C_4\to\operatorname{Spin}(48)$. The other lift is

$$
s_1(h)=-s_0(h).
\tag{2}
$$

It also has square $\omega$ and fourth power one. These are exactly the two lifts: any two lifts of a fixed orthogonal representation differ by a homomorphism $C_4\to\{\pm1\}$. Both send the distinguished parity element $t$ to the same positive volume element $\omega$. In particular, parity normalization does not distinguish (1) and (2).

## Integral String class

This calculation uses actual Spin circles, so there is no division of a torsion Pontryagin class by two. For an integer vector $k=(k_1,\ldots,k_{24})$ of even coordinate sum, the map

$$
\widetilde\gamma_k(e^{i\theta})
=\prod_j\exp\left(\frac{k_j\theta}{2}B_j\right)
\tag{3}
$$

is a well-defined Spin circle: changing $\theta$ by $2\pi$ multiplies the expression by $(-1)^{\sum k_j}=1$. Its orthogonal projection rotates the $j$th plane with weight $k_j$.

Take

$$
k_0=(1^{24}),\qquad k_1=(5,1^{23}).
$$

Their restrictions to the fourth roots of unity give (1) and (2), since the additional four units in the first weight give one extra $2\pi$ rotation at $h=e^{i\pi/2}$, hence the central Spin factor $-1$.

Let $u\in H^2(BS^1;\mathbb Z)$ be the standard generator. On this torsion-free cohomology group the relation $2\lambda=p_1$ determines

$$
\widetilde\gamma_k^*\lambda
=\frac12\left(\sum_j k_j^2\right)u^2.
\tag{4}
$$

The coefficient is integral because $\sum k_j$ is even. The two coefficients are

$$
\frac12\sum_j(k_0)_j^2=12,
\qquad
\frac12\sum_j(k_1)_j^2=\frac{25+23}{2}=24.
$$

Restriction sends $u$ to the generator $x\in H^2(BC_4;\mathbb Z)$, where $H^4(BC_4;\mathbb Z)=\mathbb Z/4\{x^2\}$. Therefore

$$
s_0^*\lambda=12x^2=0,
\qquad
s_1^*\lambda=24x^2=0.
\tag{5}
$$

Both specified Spin structures admit integral String trivializations. Since $H^3(BC_4;\mathbb Z)=0$, the homotopy classes of String trivializations form a singleton for each specified Spin lift. This is an existence and uniqueness statement for each lift separately; the two Spin lifts themselves remain distinct.

## Actual parity quotient

Let

$$
D=D_{24},\qquad s=(1/2)^{24},\qquad
L=D_{24}^+=D\cup(D+s),
$$

and use the actual holomorphic bosonic extension

$$
V_L=V_D\oplus V_{D+s}
=\operatorname{Fer}(48)^{\mathrm{even}}\oplus S^+.
$$

The zero-mode Spin action on the full extension has kernel $\langle\omega\rangle$, while the central element $-1$ acts as the quantum involution $\tau$, equal to $+1$ on $V_D$ and $-1$ on $S^+$. This actual action and its kernel are proved in [the reviewed semispin gate](clifford-semispin-lift-obstruction-2026-10-06.md).

Put

$$
a=(1/4)^{24},\qquad b=a+e_1.
$$

The two actual bosonic quotient automorphisms are

$$
g_0=\exp(2\pi i\,a(0)),\qquad
g_1=\exp(2\pi i\,b(0))=\tau g_0.
\tag{6}
$$

Indeed, (3) gives the zero-mode torus actions at parameters $k_0/4=a$ and $k_1/4=b$. Also $\exp(2\pi i e_1(0))$ acts trivially on every integer lattice momentum in $D$ and by $-1$ on every momentum in $D+s$, so it is exactly $\tau$.

Both are involutions on the whole VOA because

$$
2a=s\in L,\qquad 2b=s+2e_1\in L=L^*.
$$

They are nontrivial on $V_D$: for example, both send the root exponential $e^{e_1+e_2}$ to its negative. Thus each is a faithful action of the quotient $G/\langle t\rangle\cong C_2$. In both cases the original fermion parity $t$ acts trivially on the bosonic extension. The difference between the two quotient involutions is the residual quantum symmetry $\tau$, not the original parity.

They have the same fixed action on the even fermion algebra. Conversely, every extension of that fixed action differs by $1$ or $\tau$, so (6) lists all possibilities. This is a concrete instance where two parity-normalized global Spin choices remain visible on the actual bosonic quotient.

## Twisted lowest weight

[Chigira–Lam–Miyamoto, §3.1, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1), citing Li's Proposition 5.4, constructs the $\exp(2\pi i c(0))$-twisted module using $\Delta(-c,z)$. Its lattice momenta are $L-c$. Negating momenta preserves norms, so it suffices to minimize squared norm in $L+c$.

Let $O=D+e_1$ be the coset of integer vectors with odd coordinate sum. Since $a+s=-a+(1^{24})$ and $(1^{24})\in D$, there are exact identities

$$
a+L=(a+D)\cup(-a+D),
\qquad
b+L=(a+O)\cup(-a+O).
\tag{7}
$$

Every coordinate of $a$ is $1/4$. For $a+D$ the unique minimum is $a$ itself; any nonzero integer perturbation increases the squared norm. Likewise the unique minimum in $-a+D$ is $-a$. Hence there are two minimizing momenta, with

$$
\min_{x\in L+a}(x,x)=24/16=3/2,
\qquad \rho(g_0)=3/4.
\tag{8}
$$

For $a+O$, zero perturbation is excluded by odd parity. The smallest increase comes from subtracting $e_j$ at one coordinate, and it is

$$
(-3/4)^2-(1/4)^2=1/2.
$$

The $24$ minimizing momenta are $a-e_j$. For $-a+O$ the $24$ minimizing momenta are their negatives. Thus

$$
\min_{x\in L+b}(x,x)=2,
\qquad \rho(g_1)=1,
\tag{9}
$$

with $48$ minimizing momenta. Oscillator excitation cannot lower either minimum.

For an involution, cyclic type is $4\rho\pmod2$, using the convention of [van Ekeren–Möller–Scheithauer, §5, after Theorem 5.11](https://arxiv.org/html/1507.08142v3#S5). Equations (8) and (9) give

$$
\operatorname{type}(g_0)=1,
\qquad
\operatorname{type}(g_1)=0.
\tag{10}
$$

The two different quotient types are therefore compatible with the same vanishing integral String obstruction on $BC_4$: (5) concerns the specified lifted fermion action of $C_4$, while (10) concerns the resulting actual bosonic action of its quotient $C_2$. They are different data. A proposed comparison or gauging construction must retain the chosen Spin lift through this quotient; the vanishing class and the parity normalization alone do not identify which involution in (6) is intended.
