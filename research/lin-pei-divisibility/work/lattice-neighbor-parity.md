# An \(E_8^3\) obstruction to the neighbor search

The full entry, fixed problem, current status, [square-parity criterion](lattice-square-parity.md), and [involution normalization](involution-route.md) were read. This note applies the Markdown skill and continues the actual lattice construction search on 2026-09-29.

## Result

Let \(M\) be positive definite, even and unimodular of rank \(24m\), and let

\[
L_0=M\perp E_8\perp E_8\perp E_8.
\]

The zero-rank choice \(M=0\) is also allowed. Write \(v=(v_M,v_1,v_2,v_3)\in L_0\), and assume

\[
v\notin2L_0,\qquad
v_M^2,v_1^2,v_2^2,v_3^2\in4\mathbb Z.
\tag{1}
\]

Let \(L'\) be the even two-neighbor of \(L_0\) associated to the character \((-1)^{(v,\lambda)}\). Then its actual lattice character satisfies

\[
\boxed{384\mid P_{L'}(0).}
\tag{2}
\]

No decomposability of \(L'\) is assumed. The arithmetic therefore also excludes indecomposable neighbors in this family from the bad-seed search.

There is a useful equivariant consequence. Suppose \(\nu\) preserves each summand of \(L_0\), and on each of the three \(E_8\) summands it satisfies \(\nu_j^2=-1\). Then every \(\nu\)-stable even two-neighbor satisfies (2). This includes the proposed one-step search from a rank-72 seed of the form \(A_2^{12}\)-Niemeier \(\perp\) Leech \(\perp E_8^3\), whenever the proposed order-four action has these summand properties. The conclusion does not require preservation of the minus-one lattice in the neighbor.

The result is about one step from a lattice with the displayed \(E_8^3\) summand. Iterating after the summand has disappeared is not covered.

## Actual neighbor and its phase

Set

\[
J=\{\lambda\in L_0:(v,\lambda)\in2\mathbb Z\}.
\]

Because \(v\notin2L_0\) and \(L_0\) is unimodular, \(J\) has index two. Choose \(\lambda_0\in L_0\) with

\[
(v,\lambda_0)\equiv v^2/4\pmod2.
\tag{3}
\]

Such a choice exists because the character is nontrivial. The even neighbor is

\[
L'=J\ \cup\ (v/2+\lambda_0+J).
\tag{4}
\]

Indeed the new coset has integral pairing with \(J\), its double lies in \(J\), and (3) makes its norm even. The determinant is one. Thus (4) is an actual positive-definite even unimodular lattice. If \(v^2\equiv0\pmod8\), one can take \(\lambda_0=0\); assumption (1) alone does not guarantee that simplification.

The inner involution

\[
\sigma=\exp(\pi i v_0)
\]

on \(V_{L_0}\) is nontrivial and type zero. Its twisted module is the shifted lattice module for \(L_0+v/2\). Since

\[
\frac{(\lambda+v/2)^2}{2}
\equiv\frac{v^2}{8}+\frac{(v,\lambda)}2\pmod{\mathbb Z},
\]

its integral-weight part is precisely the coset in (4). Thus the canonical involution orbifold is \(V_{L'}\). Positivity follows from the nonzero shifted lattice coset. This is the same actual shift construction used in the reviewed [lattice involution analysis](lattice-involution.md); no formal neighbor character is substituted for a lattice.

## The \(E_8\) trace

For \(E_8/2E_8\), the quadratic form is \(q(\bar a)=a^2/2\bmod2\). The primary article [Dutour Sikirić–Hulek, *Moduli of polarised Enriques surfaces — Computational aspects*, immediately before Theorem 4.3](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12828) records the three Weyl-group orbits of sizes \(1,120,135\). The 120 root pairs give the nonsingular orbit; the other nonzero orbit is singular.

Condition (1) makes each \(v_j\bmod2E_8\) singular. If it is zero, the component involution is the identity, whose character is

\[
A(\tau)=\frac{E_4(\tau)}{\eta(\tau)^8}.
\tag{5}
\]

For the nonzero singular class, use the representative \(2e_1\) in the usual \(E_8=D_8\cup(D_8+s)\) coordinate model. The involution is positive on \(D_8\) and negative on the spinor coset. Its character is therefore

\[
G_8(\tau)=\frac{\vartheta_3(\tau)^8+\vartheta_4(\tau)^8-\vartheta_2(\tau)^8}
{2\eta(\tau)^8}
=\frac{\vartheta_3(\tau)^4\vartheta_4(\tau)^4}{\eta(\tau)^8}
=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^8.
\tag{6}
\]

Here the Jacobi theta functions have their usual analytic normalization, rather than the integral-lattice normalization in the square-parity note. The first equality is the coordinate theta sum, the second uses \(\vartheta_3^4=\vartheta_2^4+\vartheta_4^4\), and the last follows from \(\vartheta_2=2\eta(2\tau)^2/\eta(\tau)\) and \(\vartheta_2\vartheta_3\vartheta_4=2\eta(\tau)^3\).

## Integral elliptic value

Put

\[
\zeta=e^{2\pi i/3},\qquad
t(\tau)=\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24},
\qquad u(\tau)=4096/t(\tau).
\]

The modular identity

\[
j(\tau)=\frac{(t(\tau)+256)^3}{t(\tau)^2}
\tag{7}
\]

and the nonvanishing of eta in the upper half-plane give

\[
t(\zeta)=-256,\qquad u(\zeta)=-16,\qquad A(\zeta)=0.
\tag{8}
\]

The component involution \(\sigma_M\) is type zero by \(v_M^2\in4\mathbb Z\). If it is nontrivial, the reviewed integral two-cusp lemma in [involution-route.md](involution-route.md#integral-function-ring), using the exact twined-to-twisted transformation, gives

\[
G_M(\tau)=\operatorname{Tr}_{V_M}\sigma_M q^{L_0-m}
\in\mathbb Z[t,u].
\tag{9}
\]

If it is trivial, \(G_M=P_M(j)\in\mathbb Z[j]\), which also belongs to this ring because (7) expands as \(j=t+768+48u+u^2\). In either case \(G_M(\zeta)\) is an integer. For \(M=0\), put \(G_M=1\).

The full twining character \(G\) consequently has

\[
G(\zeta)=
\begin{cases}
0,&\text{some \(v_j\) is zero modulo \(2E_8\)},\\
-256\,G_M(\zeta),&\text{all three classes are nonzero}.
\end{cases}
\tag{10}
\]

The equality in the second case uses three copies of (6), so their multiplier cancels exactly into \(t\).

## Elliptic orbifold identity

Let \(Z,G,H,K\) be the untwisted character, untwisted twining character, full twisted character, and canonical twisted twining character of the order-two construction. Its character is

\[
Z_{L'}=\frac12(Z+G+H+K).
\tag{11}
\]

The exact normalization from [van Ekeren–Möller–Scheithauer, Proposition 5.5](https://arxiv.org/abs/1507.08142) gives \(H=G|S\). Since the total central charge is divisible by 24, canonical type zero gives \(K=H|T\), with no extra central-charge phase. At the elliptic point,

\[
S\zeta=\zeta+1,\qquad S(\zeta+1)=\zeta,\qquad G|T=G.
\]

Therefore

\[
H(\zeta)=K(\zeta)=G(\zeta).
\tag{12}
\]

The seed has \(Z_{L_0}=P_M(j)j\), so \(Z_{L_0}(\zeta)=0\). Evaluating (11) and using \(j(\zeta)=0\) gives the exact formula

\[
\boxed{
P_{L'}(0)=
\begin{cases}
0,&\text{some \(E_8\) component involution is trivial},\\
-384\,G_M(\zeta),&\text{otherwise}.
\end{cases}}
\tag{13}
\]

This proves (2). It retains the canonical orbifold phase rather than treating all three nontrivial traces as equal by an arbitrary choice.

## Equivariant two-neighbor

For the equivariant consequence, start from an actual even two-neighbor \(L'\) stable under \(\nu\), and put \(J=L_0\cap L'\). Pick \(x\in L'\setminus J\), and set \(v=2x\in L_0\). Then

\[
v\notin2L_0,\qquad v^2\in8\mathbb Z,\qquad
J=\{\lambda\in L_0:(v,\lambda)\in2\mathbb Z\}.
\]

The quotient \(L'/J\) has one nonzero element. Stability under \(\nu\) therefore gives \(\nu x-x\in J\), and hence

\[
\nu v-v\in2L_0.
\tag{14}
\]

On an \(E_8\) summand define

\[
w_j=\frac{v_j-\nu_jv_j}{2}\in E_8.
\]

Using \(\nu_j^2=-1\),

\[
v_j=(1+\nu_j)w_j,\qquad
(w_j,\nu_jw_j)=0,\qquad
v_j^2=2w_j^2\in4\mathbb Z.
\tag{15}
\]

The total \(v^2\) is divisible by eight, so subtracting the three norms in (15) makes \(v_M^2\) divisible by four as well. Thus every such actual neighbor satisfies (1). No assumption about \(v\) being orthogonal to the minus-one lattice is required.

## Scope and review

This rules out the entire first step of the proposed equivariant-neighbor construction when the initial action preserves the three \(E_8\) summands individually and squares to minus one on each. It does not assume that the action or these summands survive as a decomposition of the new lattice. Subsequent neighbors require another argument.

The framed_chain_review agent independently approved the main theorem, the \(E_8\) orbit source, the theta normalization, the integral elliptic value, the exact canonical phases, the nontriviality requirement, and the correction in (3)–(4). The same reviewer separately approved the final equivariant formulation, including the representation of every actual stable neighbor and the component norm argument in (14)–(15).
