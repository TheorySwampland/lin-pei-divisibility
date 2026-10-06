# Review of the extraspecial quotient anomaly

**Verdict: PASS.** The entire saved [extraspecial Spin and anomaly gate](fusion-extraspecial-spin-and-anomaly-gate-2026-10-06.md) has been read. Its actual action, genuine-involution shifts, both choices of cyclic lift, complete cyclic detector, and exact statement for all sixteen Spin lifts are correct. No mathematical correction is required.

For the canonical lift, the full positive-GSO quotient anomaly vanishes exactly when $n$ is even. Among all normalized lifts, vanishing occurs exactly for even $n$ and the canonical lift. This review makes no spectral comparison or extension-existence claim.

## Actual action and cyclic chart

The diagonal Spin map on $k=12n$ quaternion blocks kills the Spin(4) kernel element because it maps to $(-1)^k=1$. In fact, the canonical lift extends to the connected group $SO(4)$ acting diagonally. This explains rigorously why conjugating the left and right actions by simultaneous quaternion conjugation introduces no additional Spin character: the two lifts of the conjugated connected action agree at the identity and therefore agree everywhere.

The parity lift is positive volume because the same possible block sign occurs an even number of times. Every Spin character kills $[E,E]=\langle t\rangle$, giving exactly sixteen normalized lifts. The kernel of the Spin action on the positive GSO VOA is $\{1,\omega\}$, so the induced quotient actions are faithful. A character change acts by the actual quantum involution $\tau$, not by an independently chosen lattice lift.

For the six classes with an order-four lift, the canonical action is conjugate to the frozen quarter-turn branch. Its twisted minimum is $3n/4$; multiplying by $\tau$ changes this to $(3n+1)/4$. This agrees with the saved type $n+\ell(v)$.

For the other nine classes, connected left-right conjugation reduces to $[i,i]$. Its vector action has two positive and two negative real directions in each block. The corresponding actual Spin path has plane angles $0,\pi$, hence lattice shift $a=(0,1/2)^k$. A uniform reversal of the half-angle sign gives the same action: the difference is an integer vector of even sum, since $k$ is even.

The two Spin choices are represented by $L+a$ and $L+a+e_j$. Each integer or spinor component has exactly $k$ half-integral coordinates, so every vector has norm at least $k/4$. In either required parity class, choose the signs of these half-coordinates to obtain that norm. Flipping one sign repairs the parity without changing the norm. This works even when $e_j$ is in a coordinate with zero shift: absorb that integer displacement first and repair its parity on a half-coordinate. Consequently both choices have

\[
\rho=\frac{k}{8}=\frac{3n}{2},\qquad 4\rho=0\pmod2.
\]

Thus the saved Boolean type function

\[
T_\ell(v)=(n+\ell(v))q(v)
\]

is the type function of the actual quotient action on every one of its fifteen nonidentity elements.

## Full anomaly detector

The anomaly being computed is the associator class of the actual twisted-module category. Since $A=C_2^4$ is solvable, its fixed-point VOA is strongly rational. The category is therefore $\operatorname{Vec}_A^\alpha$ by [Gannon–Riesen, Theorem 3.1 and the solvable-group discussion in Section 2.2](https://arxiv.org/html/2410.00809v1#S3.SS1). Restricting the grading restricts the cocycle. On an order-two subgroup, its class is the cyclic type $4\rho\bmod2$ from [van Ekeren–Möller–Scheithauer, Section 5](https://arxiv.org/html/1507.08142#S5). Thus the computed cyclic types really are restrictions of the full bosonic anomaly.

The independent [elementary-two detector review](walsh-review-elementary-two-anomaly-detection-2026-10-06.md) proves

\[
H^4(BA;\mathbb Z)\cong(C_2)^{14}
\]

using split integral Künneth and the universal coefficient theorem, excluding hidden order-four extensions. Its Bockstein basis is exactly the one displayed in the saved note. The same count and complete normalized cocycle parametrization follow from [Huang–Wan–Ye, Corollary 2.2 and Section 3.2](https://arxiv.org/html/1703.03266#S3.SS2).

The line restrictions are the fourteen squarefree Boolean monomials of degrees one, two, and three. Their independence can be proved without enumeration: first evaluate at weight-one vectors, then at weight-two vectors, then at weight-three vectors. Each stage isolates the corresponding coefficients. In particular, a type-III coefficient is detected on its three-coordinate diagonal line. All fifteen cyclic restrictions therefore detect the whole anomaly. Their only relation is that their total sum is zero.

## Exact class for every Spin character

Here is an expanded version of the saved coefficient prescription. Write $\ell(v)=\sum_i l_i v_i$, let $\bar n=n\bmod2$, and put $\gamma_{ijk}=\beta(x_ix_jx_k)$. Then

\[
\begin{aligned}
\alpha_\ell={}&\sum_{i=1}^4(\bar n+l_i)u_i^2
+\bar n(u_1u_2+u_3u_4)\\
&+\sum_{i\in\{1,2\},\ j\in\{3,4\}}(l_i+l_j)u_iu_j\\
&+l_3\gamma_{123}+l_4\gamma_{124}
+l_1\gamma_{134}+l_2\gamma_{234}.
\end{aligned}
\]

All coefficients are modulo two. This follows by expanding $(\bar n+\ell)q$ with $x_i^2=x_i$ and applying the proven restriction detector. It confirms both the canonical quadratic formula and the possible type-III terms for noncanonical lifts. Indeed, every nonzero $\ell$ introduces a nonzero type-III coefficient.

For even $n$, zero type on the six order-four classes forces $\ell=0$, since those classes span $A$. For odd $n$, it would require a linear functional to be one on all three nonzero vectors of a two-dimensional summand, which is impossible. Hence the saved all-sixteen conclusion is exact.

## Remaining whole-file check

The integral String calculation also passes. Pairing real blocks identifies the canonical lift with the special-unitary complexification lift, giving $\lambda(kR)=6n\,p_1(R)$ without dividing a torsion class. The two adjoint summands of $\Lambda^2R$ have Pontryagin classes killed by two, while the integral rank-four Chern identity gives $p_1(\Lambda^2R)=2p_1(R)$. Thus $4p_1(R)=0$. Its quaternion restriction is $-2c_2(U)$ of exact order four, proving equality. The connected-lift identification and the central-character argument establish the claim for all sixteen lifts.

The child detector review is complete. This whole-file review closes the bounded extraspecial gate; no subsequent group, twisted trace, spectral comparison, or holomorphic extension construction was investigated.
