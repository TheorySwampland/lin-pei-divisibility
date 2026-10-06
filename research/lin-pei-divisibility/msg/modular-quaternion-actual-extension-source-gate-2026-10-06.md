# Actual extension for the quaternion quotient

This source gate addresses the actual-existence question in [the quaternion assignment](root-quaternion-comparison-next-2026-10-06.md). It leaves the frozen cyclic-four and finite-group notes unchanged. The conclusion is an actual strongly rational holomorphic extension, rather than a formal average of characters.

Let $n\ge2$ be even, let $V=V_{D_{24n}^{+}}$, and let $A=Q_8/\{\pm1\}\cong C_2^2$ act by the actual bosonic quotient action specified in the assignment. Take the full anomaly vanishing $[\omega]=0\in H^3(A,\mathbb C^\times)$ from the separate group-cohomology gate, and choose one coherent trivialization. This note proves that there is an actual strongly rational holomorphic conformal extension $W$ of $U=V^A$ whose restriction is

\[
W\big|_U\cong\bigoplus_{g\in A}M_{(g,1)}.
\tag{1}
\]

The labels in (1) are those of that chosen coherent trivialization. The proof neither identifies different choices of extension algebra nor fixes the physical scalar on a pair of independent quotient elements. Those remain comparison questions, not existence assumptions.

## Fixed point and module

[Carnahan–Miyamoto, Corollary 5.25](https://arxiv.org/html/1603.05645v4#S5.SS5) applies to the positive-definite lattice VOA $V$ and the solvable group $A$: $U$ is simple, regular, nonnegatively graded, and self-contragredient. Its weight-zero space is the vacuum line, inherited from $V$. Regularity supplies $C_2$-cofiniteness; this is also recorded in their Lemma 3.5. Thus $U$ is strongly rational.

[Gannon–Riesen, Theorem 3.1 and its following restriction formula](https://arxiv.org/html/2410.00809v1#S3.SS1) identify the braided category of $U$-modules with $\mathcal Z(\operatorname{Vec}_A^\omega)$. With the chosen trivialization this is $\mathcal Z(\operatorname{Vec}_A)$. Its sixteen simple objects are the invertible objects $(g,\chi)$, $g\in A$, $\chi\in\widehat A$. Every one occurs in the restriction of the unique $g$-twisted $V$-module. In this abelian case each occurs once. This uses the actual fixed-point VOA whose regularity was just proved; no general orbifold-rationality conjecture is being assumed.

## Positivity

The nontrivial untwisted summands $M_{(1,\chi)}$, $\chi\ne1$, occur inside $V$ but do not contain its unique vacuum vector. Their conformal weights are therefore at least one.

For $g\ne1$, diagonalize a quaternion generator in the defining real representation. Its real two-plane rotation angles are $\pm\pi/2$. In the corresponding lattice chart the bosonic automorphism is an inner automorphism with shift vector $\beta$ whose coordinates are $\pm1/4$, possibly changed by integers according to the Spin lift. The actual Li-shift construction gives the twisted momentum set

\[
D_{24n}^{+}+\beta
\]

up to the harmless inverse-twist convention. The primary construction is Li's $\Delta$-operator, recalled with its irreducibility assertion in [Lam–Shimakura, Proposition 3.1 and equation (3.2)](https://arxiv.org/html/1501.05094#S3.SS1): its conformal operator is $L^{(\beta)}(0)=L(0)+\beta(0)+(\beta,\beta)/2$. On a lattice state of momentum $\alpha$ and oscillator energy $N_{\rm osc}$ this is $N_{\rm osc}+\lVert\alpha+\beta\rVert^2/2$. This is the same actual construction used in [the completed quartic note](../work/quartic-fermion-sigma-comparison.md), in its local action and shifted-momentum calculation; no averaged character is used here.

Every coordinate of a vector of $D_{24n}^{+}$ is either integral, or every coordinate is half-integral. Consequently every coordinate of every shifted momentum has absolute value at least $1/4$. Its conformal energy therefore satisfies

\[
\frac{\lVert p\rVert^2}{2}\ge\frac{24n}{32}=\frac{3n}{4}>0.
\tag{2}
\]

The oscillator energies are nonnegative. The bound is insensitive to the integral shift distinguishing the two Spin lifts, so it does not presuppose a choice of cyclic scalar. All nonidentity twisted $V$-modules have strictly positive conformal weight. Since every simple $U$-module occurs in one of the restrictions above, every simple $U$-module other than $U$ has strictly positive conformal weight.

## Ribbon and magnetic subgroup

A braided equivalence by itself would not justify transporting an independently chosen ribbon twist. Here positivity removes that issue before the desired extension is constructed.

The proof of [van Ekeren–Möller–Scheithauer, Theorem 4.1](https://arxiv.org/html/1507.08142#S4) proves, for positive simple-current VOAs, that each simple-current categorical dimension is one and its self-braiding scalar equals its VOA twist. Its displayed identities give $q_\Omega=-q_\Delta$ and then $c_{x,x}=e^{2\pi i q_\Delta(x)}$. Their Theorem 4.2 constructs a strongly rational extension from every conformal-weight-isotropic subgroup; the extension is holomorphic when that subgroup is its own orthogonal complement.

Apply these statements to $U$. In the untwisted double the self-braiding of $(g,\chi)$ is $\chi(g)$, hence the conformal weight obeys

\[
e^{2\pi i\rho(M_{(g,\chi)})}=\chi(g).
\tag{3}
\]

In particular the magnetic subgroup

\[
H=\{(g,1):g\in A\}\subset A\oplus\widehat A
\]

is isotropic for the actual conformal-weight quadratic form. This establishes its integral grading without using an already existing magnetic extension.

The monodromy between $(g,\chi)$ and $(h,1)$ is $\chi(h)$. Thus an object is orthogonal to all of $H$ exactly when its character is trivial. Consequently $H^\perp=H$.

## Actual extension

All hypotheses of the cited simple-current extension theorem have now been verified: $U$ is simple, rational, $C_2$-cofinite, self-contragredient, of CFT type, with group-like fusion and positive nonvacuum module weights; $H$ is isotropic and self-orthogonal. The resulting VOA is exactly the direct sum (1), with a genuine vertex operation extending that of $U$. It is simple, rational, $C_2$-cofinite, self-contragredient, of CFT type, and holomorphic. The conformal vector and central charge $24n$ are unchanged.

Equivalently, after identifying the magnetic subgroup one may first extend $U$ by the order-two subgroup generated by one magnetic simple current, and then extend by the remaining order-two magnetic coset. The same theorem applies at each stage; the intermediate fusion group is $H_1^\perp/H_1$, and the final one is $H^\perp/H=0$. The direct construction above is shorter and already proves existence.

At $n=2$, (2) also shows that the magnetic summands contribute no weight-one vector: their weights are integral by (3) and at least $3/2$. Therefore $W_1=U_1$. This observation does not compute that Lie algebra or its level.

## Scope and source check

The proof is conditional only on the actual $A$-action and the full anomaly vanishing assigned to the independent gates. It does not replace the full anomaly by its inflation to $Q_8$, and it does not use [the finite-group elliptic note](../work/finite-group-elliptic-congruence.md) as an existence theorem. In particular, that note's argument deriving ribbon normalization from two actual extensions is not used here.

The coherent trivialization determines which ordinary centralizer character is called $1$. Different coherent trivializations can encode discrete torsion; this proof gives an actual extension for the magnetic subgroup associated with each such choice. Matching (1) to the physical traces at nonliftable quotient holonomy pairs is still a separate normalization gate.

The primary source statements above were opened and checked on 2026-10-06, including the positivity-dependent self-braiding computation in the proof of Theorem 4.1 and the full strong-rationality conclusion of Theorem 4.2. This message is an author derivation requiring independent readback; it does not assert that the complete quaternion comparison has passed review.
