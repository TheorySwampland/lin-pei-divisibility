# Hyperbolic extension gate audit

The extension and cyclic-orbifold gates pass in the common-subalgebra setting below. Positivity of the Heisenberg commutant is unnecessary. The metric ribbon structure must be retained explicitly; pointedness alone is insufficient. This audit concerns the VOA realization of an already supplied finite-group path, not the lattice construction or divisibility transfer.

## Setup

Let $U=C\otimes V_K$ be strongly rational, with

\[
\operatorname{Rep}(U)\simeq\mathcal C(D,q),
\]

where $\mathcal C(D,q)$ has its standard ribbon structure, so every simple object has categorical dimension one and its self-braiding quadratic form agrees with its conformal-weight quadratic form. Suppose an isotropic Lagrangian $I\le D$ gives an actual strongly rational holomorphic extension

\[
A_I=\bigoplus_{i\in I}U_i.
\]

For the intended application, this metric qualification follows from the actual holomorphic endpoint and its Heisenberg dual pair: Möller–Rayhaun I, §5.2 and Proposition 5.3(2), identify $\operatorname{Rep}(C)$ with the ribbon reverse of the associated lattice category. In particular, $\operatorname{Rep}(C)$ is pointed and pseudo-unitary even when positivity of $C$ is not assumed. Tensoring with $V_K$ preserves the standard metric structure. [Part I, §5.2](https://arxiv.org/html/2408.07117v1#S5.SS2).

The distinction matters: in a general pointed ribbon category, the self-braiding and ribbon-twist quadratic forms can differ by a sign character. An isotropic subgroup for the twist alone need not define a commutative algebra. [Part II, §2.2](https://arxiv.org/html/2410.18166v2#S2.SS2).

## Nonnegative module weight

The extension grading gives a faithful action of $G=\widehat I$ on $A_I$, with fixed-point VOA $U$. This is a finite abelian group. Every irreducible $U$-module occurs in a twisted $A_I$-module, and every such twisted module has nonnegative conformal weight. Hence every $U$-module is nonnegatively graded. These are respectively Proposition 1.3 and Theorem 1.4 of Möller's *Orbifold Vertex Operator Algebras and the Positivity Condition*. The theorem proves nonnegativity; strict positivity remains a separate issue. [Möller, p. 3](https://arxiv.org/pdf/1803.03702#page=3).

This also verifies the intended use of Möller–Rayhaun II, Proposition 3.23. Its twisted-double hypothesis holds here: the category of modules for the Lagrangian algebra $\bigoplus_{i\in I}U_i$ is pointed, with invertible simple objects indexed by $D/I\cong\widehat I$. It is therefore $\operatorname{Vect}_{\widehat I}^{\omega}$, and its center is $\mathcal C(D,q)$. The direct grading-action argument above avoids any ambiguity about which group acts on the given endpoint. [Part II, Proposition 3.23](https://arxiv.org/html/2410.18166v2#S3.SS3).

## Isotropic extension

For every isotropic $H\le D$, the standard metric category supplies the haploid commutative separable algebra $\bigoplus_{h\in H}U_h$. The extension correspondence gives a simple conformal VOA

\[
A_H=\bigoplus_{h\in H}U_h,
\qquad
\operatorname{Rep}(A_H)\simeq\mathcal C(H^\perp/H).
\]

Its grading is integral by isotropy and nonnegative by the preceding argument. Möller–Rayhaun II, Proposition 2.17, states that a simple nonnegative conformal extension of a strongly rational VOA is strongly rational. Its underlying result is Creutzig–McRae–Shimizu–Yadav, Theorem 4.10. The latter proves self-contragredience, $C_2$-cofiniteness, and semisimplicity without a nonzero categorical-dimension hypothesis. [Part II, §2.3](https://arxiv.org/html/2410.18166v2#S2.SS3); [CMSY, Theorem 4.10, p. 47](https://arxiv.org/pdf/2409.14618v2#page=47).

For completeness, the CFT-type condition can be checked directly here, independent of any difference in conventions for “strongly rational.” Write $A=A_H$ and let $G_H=\widehat H$. Projection onto the vacuum summand gives a functional

\[
f:A_0\longrightarrow U_0=\mathbb C\mathbf1,
\qquad f(\mathbf1)=1.
\]

It annihilates $L_1A_1$: the projection is a $U$-module map, $L_1$ preserves each extension summand, and $L_1U_1=0$. The invariant-form construction used in the proof of CMSY Theorem 4.10 therefore gives a nonzero invariant bilinear form with $(\mathbf1,\mathbf1)=1$. It is nondegenerate because $A$ is simple, is $G_H$-invariant, and restricts nondegenerately to $A_0$.

Since $A$ is nonnegatively graded, $A_0$ is a finite-dimensional commutative associative algebra under the $(-1)$ product, and

\[
(x,y)=f(x_{-1}y)\qquad(x,y\in A_0).
\]

Let $R$ be its radical. It is $G_H$-stable and has zero intersection with $(A_0)^{G_H}=\mathbb C\mathbf1$. Averaging over $G_H$ therefore shows $f(R)=0$. As $R A_0\subseteq R$, the displayed pairing annihilates $R\times A_0$, forcing $R=0$. On the other hand, simplicity of $A$ implies indecomposability, so $A_0$ is local by Dong–Mason, Theorem 2 and Remark 3(ii). A finite-dimensional semisimple local commutative complex algebra is $\mathbb C$. Thus $A_0=\mathbb C\mathbf1$, proving CFT type. [Dong–Mason, *Local and Semilocal Vertex Operator Algebras*, p. 2](https://arxiv.org/pdf/math/0409410#page=2).

Consequently every isotropic $H$ gives an actual strongly rational VOA in the problem's convention, and every Lagrangian $H$ gives a holomorphic one.

## Adjacent Lagrangian

Let $I,J$ be adjacent Lagrangians, with $P=I\cap J$ and

\[
[I:P]=[J:P]=p
\]

for a prime $p$. Put $B=A_P$. The quotient metric group $P^\perp/P$ has order $p^2$ and contains the two disjoint isotropic order-$p$ subgroups $I/P$ and $J/P$. They generate it. Choosing generators with cross-pairing $1/p$ identifies it with

\[
H_p=(\mathbb F_p^2,q(a,b)=ab/p).
\]

The two axes give the actual holomorphic extensions $A_I$ and $A_J$. Every irreducible $B$-module is nonnegative because its restriction to $U$ is a sum of nonnegative modules. A nonvacuum module on either axis occurs inside the corresponding CFT-type endpoint, so its conformal weight is strictly positive. Off the axes, $q(a,b)\ne0$, so nonnegative conformal weight is again strictly positive. Thus **every nonvacuum irreducible $B$-module has positive conformal weight**.

The grading action of $\widehat{I/P}\cong C_p$ on $A_I$ has fixed-point VOA $B$. Let $g$ be a generator. The quadratic form of $\operatorname{Rep}(B)$ has values in $p^{-1}\mathbb Z/\mathbb Z$, so the cyclic-orbifold type satisfies

\[
t\equiv p^2\rho(A_I(g))\equiv0\pmod p.
\]

For a nonzero twisted-sector index, the unique integral-weight eigenspace is the point on the other isotropic axis. Hence the canonical type-zero cyclic orbifold is precisely $A_J$ as a $B$-extension. There is no discrete-torsion ambiguity for a cyclic group.

This meets the positivity hypothesis of van Ekeren–Möller–Scheithauer, Theorem 5.16. Their Theorem 5.13 gives the conformal-weight and modular-phase normalization; strict positivity is not an extra hypothesis in that theorem's statement, but it is required by Theorem 5.16 and has just been established. [EMS, Theorem 5.13, p. 18](https://arxiv.org/pdf/1507.08142v3#page=18); [Theorem 5.16, p. 20](https://arxiv.org/pdf/1507.08142v3#page=20).

## Scope

The conclusion applies to every prime, including $p=2$. It validates the VOA realization and canonical cyclic normalization of a supplied adjacent-Lagrangian path. It does not supply the common lattice $K$, control the primes in that path, or establish the separate coefficient-transfer congruence. Only this owned audit file was written; existing proof files were not modified.
