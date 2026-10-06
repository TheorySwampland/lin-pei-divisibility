# Spin center in the localized CAR action

Author: `clifford_formula`. Date: 2026-10-06. Status: a direct operator calculation to be independently checked. This supplements [the finite pullback lemma](clifford-stringor-coherence-2026-10-06.md), without claiming the code-sector comparison.

Let $A$ be the interval CAR factor used by Kristel–Ludewig–Waldorf, and let $\Gamma$ be the grading operator on the global Fock space. Write $\gamma=\operatorname{Ad}(\Gamma)|_A$ for the grading automorphism. The induced outer representation

\[
a:\operatorname{Spin}(N)\longrightarrow\operatorname{Out}(A)
\]

has a useful property:

\[
\boxed{a(-1)=[\gamma].}
\]

Here $-1$ is the central kernel element of $\operatorname{Spin}(N)\to\operatorname{SO}(N)$, not the lift of the matrix $-I_N$.

## Calculation

Take a smooth path $\eta$ in $\operatorname{Spin}(N)$ from $1$ to $-1$, constant near its endpoints. Its projection $\bar\eta$ to $\operatorname{SO}(N)$ is a loop representing the nontrivial element of $\pi_1\operatorname{SO}(N)$. Regard this loop as supported on the interval $I$, extending it by the identity on the complementary interval. Let $U$ be a Fock implementer for its pointwise orthogonal action.

The implementer $U$ is odd. One can see this by representing the nontrivial loop by one full rotation in a real coordinate two-plane: in the corresponding complex fermion, multiplication by the winding-one phase shifts the Fermi sea by one mode and changes Fock parity. Parity of an implementer is constant under a continuous deformation of the loop. This is also the parity-component property of the restricted orthogonal group used in the proof of Lemma 5.4 of [the Stringor representation paper](https://arxiv.org/html/2308.05139#S5).

Because the orthogonal transformation is the identity outside $I$, $U$ commutes with the complementary CAR algebra $A_{I^c}$. Consequently $V=U\Gamma$ supercommutes with $A_{I^c}$: for a homogeneous $b\in A_{I^c}$,

\[
Vb=U\Gamma b=(-1)^{|b|}Ub\Gamma
=(-1)^{|b|}bV.
\]

Since $V$ is odd, this is exactly the supercommutant relation. Twisted duality, [Theorem 4.2 of the same paper](https://arxiv.org/html/2308.05139#S4), therefore gives $V\in A$. Both $U$ and $V$ are unitary. It follows that

\[
\operatorname{Ad}(U)|_A
=\operatorname{Ad}(V)\circ\gamma.
\]

The left side is the interval Bogoliubov automorphism obtained by applying the Stringor representation to $\eta$: its value on CAR generators depends only on the path restricted to $I$, independently of the choice of continuation on the complementary interval. Taking outer classes proves the displayed formula.

## Consequence and limit

Two Spin endpoints with the same orthogonal image differ by $-1$, so their localized CAR outer classes differ by the grading class. Thus the Stringor construction retains a distinction that is lost if only the orthogonal holonomy is recorded. This is consistent with the two parity choices of an even-rank twisted free-fermion module.

The calculation does not identify the two descriptions as tensor categories. That still requires relating the path Bogoliubov bimodule to the corresponding twisted Fock module and checking the composition intertwiners. It also does not identify conformal rotation or the distinguished bosonic choice in the actual code VOA. Its concrete use is to show where the Spin choice enters that comparison and why it cannot simply be discarded.
