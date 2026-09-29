# Compatibility of framed signs

The full [entry](../ENTRY.md), the current framed records, and the Markdown skill were read on 2026-09-29. This note concerns actual strongly rational holomorphic framed VOAs of central charge $24n$, with the exact class and normalization in [the problem](../input/problem.md). It studies the signs in the [elliptic-point formula](framed-parity.md), retaining the genuine module-extension constraints.

## Result

Fix an actual framed VOA $V$ and its structure codes $(C,D)$, where $C=D^\perp$, $r=48n$, and $s=\dim D$. Every other holomorphic framed extension with these codes is obtained by a linear twist

\[
\delta\in Q_D:=\{\delta:D\longrightarrow D^*:
\delta\text{ is linear},\ \delta(I)(\mathbf1+I)=0\text{ for every }I\in D\}.
\tag{1}
\]

Conversely, every element of $Q_D$ is realized by an actual strongly rational holomorphic framed extension. Its effect on the signs is exactly

\[
\epsilon_\delta(I,\beta)
=\epsilon_0(I,\beta)(-1)^{B_\delta(I,\beta)},
\qquad B_\delta(I,\beta)=\delta(I)(\beta),
\tag{2}
\]

where $B_\delta$ is symmetric bilinear and satisfies $B_\delta(I,I)=B_\delta(I,\mathbf1)$.

This is a complete family of relative twists after fixing the original code subalgebra. It does not make the absolute signs bilinear. In fact, an actual $E_8$ frame rules out representing all absolute signs by a single Boolean polynomial of degree at most three in the original pair of code variables.

The unordered-partition form below identifies the character constants as a finite Walsh transform over this realized family. It also proves a one-step improvement for transferring divisibility between extensions with the same code. The unrestricted framed $2$-primary target remains unresolved.

## Absolute partial relation

Write $\epsilon(I,\beta)=(-1)^{e(I,\beta)}$ for disjoint $I,\beta\in D$. The outside-label coset of $V^I$ gives

\[
e(I,\beta)=\langle w_I,\beta\rangle.
\]

Consequently $e(I,-)$ is linear on the subcode of words supported on $I^c$. The complete branching vector is invariant under the Ising $S$-matrix. In the variables $x_i=a_i+b_i$, $y_i=a_i-b_i$, $z_i=\sqrt2c_i$, this matrix fixes $x_i$ and exchanges $y_i,z_i$. Comparing complete monomials gives

\[
e(I,\beta)=e(\beta,I).
\tag{3}
\]

Thus $e(-,\beta)$ is also linear whenever its arguments are supported on $\beta^c$. Explicitly,

\[
e(I+J,\beta)=e(I,\beta)+e(J,\beta)
\quad\text{if }\beta\cap I=\beta\cap J=\varnothing.
\tag{4}
\]

Equation (4) also follows directly from the nonzero intertwining operator $V^I\times V^J\to V^{I+J}$: on the coordinates of $\beta$, the two outside $0,1/2$ labels add by the Ising fusion rule. Evaluation against $\beta\in C^\perp$ is unchanged by moving within a code orbit.

The use of the complete branching vector in (3) matters. Scalar modular invariance alone does not distinguish permutations of the Ising coordinates. One may obtain the complete statement from Zhu covariance of all one-point traces with insertions in the Ising tensor subalgebra, whose module trace functions are linearly independent. Equivalently, it is the complete extension modular-invariance statement used in the earlier multiplicity proof.

Integral conformal weights give a second exact constraint. Since the minimum Ising weight of a constituent in $V^I$ is $|I|/16+|w_I|/2$,

\[
\boxed{e(I,\mathbf1+I)=|I|/8\pmod2.}
\tag{5}
\]

Equations (3)–(5) are partial relations on disjoint pairs. Extending them to a global bilinear form would add an unjustified hypothesis.

## Complete relative family

Identify $D^*$ with $\mathbb F_2^r/C$. For $\lambda\in D^*$ let $J_\lambda=M_C(0,\lambda)$ be the corresponding code-coset module. Relative to the given extension $V=\bigoplus_{I\in D}V^I$, every irreducible $V_C$-module has the form

\[
W_{I,\lambda}=J_\lambda\boxtimes_{V_C}V^I.
\tag{6}
\]

These modules are pairwise inequivalent simple currents. Indeed, fusing a module of support $I$ with the actual simple current $V^I$ produces a support-zero code-coset module; fusing back proves the claim. Their fusion group is

\[
\mathcal A=D\oplus D^*,
\qquad W_{I,\lambda}\boxtimes W_{J,\mu}
\cong W_{I+J,\lambda+\mu}.
\]

The conformal-weight quadratic form is

\[
q_\Delta(I,\lambda)=\frac{\lambda(\mathbf1+I)}2\pmod{\mathbb Z}.
\tag{7}
\]

This follows from the code-coset fusion weight shift in Lam–Yamauchi, Lemma 4.12. Its polar form is nondegenerate and pairs the two summands by evaluation.

For necessity, [Lam–Shimakura, Lemma 3.12](https://arxiv.org/html/1209.4677) states that two actual holomorphic framed extensions with the same $D$ differ by a unique $\delta\in Q_D$. The lemma's statement is for general length divisible by 16; it does not impose the exceptional-code condition from the later uniqueness theorem. Fusion forces linearity of $\delta$, while integral conformal weights force (1). Polarizing (1) gives symmetry of $B_\delta$. The coset-label shift gives (2).

For sufficiency, the graph

\[
L_\delta=\{(I,\delta(I)):I\in D\}\subset\mathcal A
\]

is isotropic by (1) and (7). It has dimension $s$ in the nondegenerate $2s$-dimensional space $\mathcal A$, so $L_\delta=L_\delta^\perp$.

Every nonvacuum $V_C$-module has positive lowest conformal weight. If $I\ne0$, any constituent has weight at least $|I|/16>0$. If $I=0$ and $\lambda\ne0$, its nonzero code coset has positive minimum weight divided by two. The code VOA is simple, rational, $C_2$-cofinite, self-contragredient, and of CFT type. Hence the isotropic extension theorem [van Ekeren–Möller–Scheithauer, Theorem 4.2](https://arxiv.org/html/1507.08142) applies and produces

\[
V_\delta=\bigoplus_{I\in D}W_{I,\delta(I)}.
\]

It is strongly rational and holomorphic, retains the original Ising frame, and has exactly the same structure codes $(C,D)$. Thus every relative twist in (1) is genuinely realized.

## Ineffective twist

For $\gamma\in\mathbb F_2^r$, define $\eta(\gamma)(I)=\gamma\cdot I+C$, where $\cdot$ is coordinatewise product. Then $\eta(\gamma)\in Q_D$ and

\[
B_{\eta(\gamma)}(I,\beta)
=\langle\gamma,I\cdot\beta\rangle=0
\]

on disjoint pairs. Such a twist does not change any sign in the character formula. Consequently the character family factors through

\[
\overline Q_D=Q_D/\operatorname{im}\eta.
\tag{8}
\]

By Lam–Shimakura, Lemmas 3.9–3.11,

\[
\dim Q_D=1+\binom s2,\qquad
\ker\eta=(D\cdot D)^\perp,
\]

so

\[
\dim\overline Q_D=1+\binom s2-\dim(D\cdot D).
\tag{9}
\]

This yields an upper bound on the number of distinct character polynomials. It is not an injective classification: different classes can still give the same character or isomorphic VOAs.

## Unordered partition formula

Let $\mathcal P$ be the set of unordered triples $\pi=\{\gamma,\beta,I\}$ of pairwise disjoint codewords whose union is the full coordinate set, excluding $\{\mathbf1,0,0\}$. Their members are distinct, even when one is empty. Write

\[
A=|\gamma|/8,\quad B=|\beta|/8,\quad C=|I|/8,
\qquad A+B+C=6n.
\]

Define

\[
w_\pi=\epsilon_0(I,\beta)(-1)^A.
\tag{10}
\]

This is independent of the ordering. Swapping $I,\beta$ uses (3). Swapping $\beta,\gamma$ changes $\epsilon(I,\beta)$ by $(-1)^C$ using linearity and (5), and changes $(-1)^A$ to $(-1)^B$; their product is unchanged because $A+B+C$ is even.

Since $A+B+C\equiv0\pmod3$, the three residues modulo three are either all equal or all distinct. Let $\mathcal P_{=}$ and $\mathcal P_{\ne}$ denote these two types. For a primitive cube root $\zeta$, the six ordered contributions of a partition satisfy

\[
\sum_{\text{orders}}\zeta^{2A+B}
=\begin{cases}6,&\pi\in\mathcal P_=,\\-3,&\pi\in\mathcal P_{\ne}.\end{cases}
\]

The excluded triple $\{\mathbf1,0,0\}$ has three orders and contributes three. The elliptic-point formula therefore becomes

\[
\boxed{
P_{V_\delta}(0)
=3\cdot2^{8n-s}
\left(
1+2\sum_{\pi\in\mathcal P_=}w_\pi(-1)^{\ell_\pi(\delta)}
-\sum_{\pi\in\mathcal P_{\ne}}w_\pi(-1)^{\ell_\pi(\delta)}
\right),}
\tag{11}
\]

where $\ell_\pi(\delta)=B_\delta(I,\beta)$. Symmetry and $B_\delta(I,\mathbf1+I)=0$ make this independent of the selected pair in the partition, and it descends to a linear functional on $\overline Q_D$.

After collecting partitions with the same $\ell_\pi$, the bracket in (11) is a Walsh transform of a fixed integer function on $\overline Q_D^*$. All of its arguments $\delta$ correspond to actual VOAs. The unresolved target asks for additional powers of two in these particular Walsh values; it is not a sum with freely chosen signs.

## Transfer between extensions

In (11), changing $\delta$ changes each sign by zero or twice an integer. Hence

\[
P_{V_\delta}(0)-P_{V_0}(0)
\in3\cdot2^{8n-s+1}\mathbb Z.
\tag{12}
\]

When the displayed exponent is negative, this is understood as an inclusion of rational lattices; both polynomial constants are still integers. Equivalently, the difference is divisible by $3\cdot2^{\max\{0,8n-s+1\}}$. Reducing character constants modulo 24 gives

\[
3\cdot2^{\min\{3,\max\{0,8n-s+1\}\}}
\mid\left(\dim(V_\delta)_n-\dim(V_0)_n\right).
\tag{13}
\]

Thus, if the target is already known for one actual extension with code $D$, it holds for every extension with that code whenever

\[
s\le8n-a(n)+1,
\qquad a(n)=\max\{0,2-v_2(n)\}.
\tag{14}
\]

For the nontrivial $2$-primary cases this reaches one code dimension beyond the direct elliptic bound. The hypothesis that one extension is known remains essential; (14) is not a proof for all codes.

## Obstruction to a low-degree absolute phase

The relative twists in (2) have degree two. The absolute exponent $e(I,\beta)$ need not have that degree, or even degree three.

Take the actual $E_8$ frame with support code $D_8=\operatorname{RM}(1,4)$. Label its codewords by affine functions on $\mathbb F_2^4$:

\[
I(a)=a_0+\sum_{j=1}^4a_jx_j.
\]

The zero and constant-one words have weights zero and sixteen, while every nonconstant affine word has weight eight. Therefore

\[
\frac{|I(a)|}{8}\pmod2
=1+\prod_{j=1}^4(1+a_j).
\tag{15}
\]

This Boolean function has algebraic degree four. If a single polynomial $E(I,\beta)$ of total degree at most three represented the absolute sign exponent on all disjoint pairs, the affine substitution $\beta=\mathbf1+I$ would have degree at most three. Equation (5) would then contradict (15).

For the required central charges, use the tensor frame in $V_{E_8}^{\otimes3n}$ and restrict $I$ to one block. The global complement is still an affine function of the five block variables, so the same contradiction applies to actual VOAs of central charge $24n$.

This rules out one Boolean phase polynomial of degree at most three on the original code-pair coordinates. It does not rule out introducing auxiliary variables, splitting the sum into several pieces, or a different reorganization of the final character. In particular, applying a standard quadratic or cubic Gauss-sum valuation directly to the absolute signs would miss genuine framed data.

## Review and remaining question

The `sign_review` agent independently checked the general-length scope of Lam–Shimakura's comparison lemma, the group of all code-VOA modules, the quadratic form (7), every positivity hypothesis for the isotropic extension theorem, and the sufficiency of every $\delta\in Q_D$. It also checked the partial sign relations, the scope of the ineffective-twist quotient, the unordered-orbit formula, and the relative divisibility in (12)–(14), including negative exponents in the rational-lattice statement. The quartic obstruction was checked independently; it is an obstruction inside an actual frame, not a formal violating character.

The remaining arithmetic question is to control the specific Walsh values in (11) beyond their integrality. A proof must use either the partition geometry and the compatible reference signs together, or an additional structural property of the VOA. The relative quadratic freedom does not turn the reference phase into an ordinary quadratic or cubic Gauss phase.

The [block-extension theorem](reed-muller-extension.md) now proves the target for every holomorphic extension of \((V_{\sqrt2E_8}^{+})^{\otimes3n}\), including all twists with \(D=\operatorname{RM}(1,4)^{\oplus3n}\). Its Boolean filtration accommodates the actual higher-degree local phase. The [incidence theorem](isotropic-incidence.md) supplies a second conditional transfer through smaller support codes; its [cutoff audit](isotropic-cutoff.md) shows why exact multiplicities or branching characters are still needed beyond the listed congruences.
