# Collection of the dyadic Jacobi moment

For odd \(n\), the complete weighted zero-\(q\) moment of the order-four refinement reduces to an explicit integer contact plus one half of an integer made from actual odd-channel mode returns. Its remaining parity is exactly \(4\mid\dim V_n\). The finite return formula retains every prime-form binomial and every intermediate descendant. An independent collision expansion of the same collected moment reduces it to one quasiprimary weight-two OPE state, with its translation correction displayed.

This establishes identities for the selected scalar, not its required evenness. No integrality of individual charged coefficients or of their individual mode returns is asserted. These are author derivations awaiting independent review.

## Setup and the half period value

Assume \(n\) is odd. Retain the actual scalar construction and collision normalization from [the order-four calculation](twist-associative-order.md#order-four-holonomy-and-half-period-descent) and [the charged coefficient formula](jacobi-extraction.md#one-exact-charged-coefficient). Write

\[
f=Z_V,\qquad D=\dim V_n,\qquad
h=\frac{15n}{4},\qquad \nu=2h=\frac{15n}{2}.
\]

Let \(B\) be the actual holomorphic subgroup orbifold of \(V^{\otimes4}\) by \(\langle(13)(24)\rangle\), and put

\[
f_H=Z_B=q^{-4n}\sum_{j\ge0}b_jq^j,\qquad
C=b_{4n},\qquad
S_H=\sum_{s=1}^{4n}\sigma_1(s)b_{4n-s}.
\tag{1}
\]

Thus \(c_B=96n\) and \(S_H\in\mathbb Z\). The scalar Jacobi function \(\Psi_H\) has index \(15n\), collision \(f_H\), and Fourier expansion

\[
\Psi_H(\tau,z)=\sum_{a,r}c_H(a,r)q^a\zeta^r,
\qquad \zeta=e^{2\pi iz}.
\]

Its zero-\(q\) coefficient is an even Laurent polynomial supported on \(|r|\le8n\).

There is an exact second specialization. In flat holonomy coordinates the scalar row is \(\frac12\sum_{a,b\text{ even}}\), and the corrected unit translation acts by

\[
(PZ)_{a,b}=i^{-na}Z_{a,b+1}.
\]

Since the insertion separation in \(\Psi_H\) is \(2z\), evaluating at \(z=\frac12\) gives

\[
\begin{aligned}
\Psi_H(\tau,\tfrac12)
&=\frac12\bigl(Z_{0,1}+Z_{0,3}-Z_{2,1}-Z_{2,3}\bigr)(\tau,0)\\
&=f(4\tau)-f(\tau+\tfrac12).
\end{aligned}
\tag{2}
\]

The minus sign uses odd \(n\); it is the phase \(i^{-2n}\). Both terms in the last expression have constant coefficient \(D\). Hence

\[
\boxed{\sum_r(-1)^r c_H(0,r)=0.}
\tag{3}
\]

Combining this with \(\sum_r c_H(0,r)=C\) and \(c_H(0,r)=c_H(0,-r)\) gives

\[
\boxed{
\mathcal O_n:=\sum_{\substack{r>0\\r\ \mathrm{odd}}}c_H(0,r)=\frac C4,
\qquad
L_n:=2\mathcal O_n=\frac C2.
}
\tag{4}
\]

The scalar collision formula and the inherited polynomial-character congruence give

\[
C=\frac{\operatorname{CT}f^4+3\operatorname{CT}f^2}{2}
\equiv\frac{D^4+3D^2}{2}\pmod4.
\tag{5}
\]

The residue in (5) is zero for \(4\mid D\) and two for the other three residue classes. Therefore

\[
\boxed{L_n\in\mathbb Z,
\qquad L_n\equiv0\pmod2\ \Longleftrightarrow\ 4\mid D.}
\tag{6}
\]

This is an unconditional integrality statement for the collected odd-channel scalar. The target is its additional factor of two.

## The complete finite odd return

Use the simple-module labels

\[
H=\{(0,0),(0,2),(2,0),(2,2)\},\qquad
H_{\mathrm o}=\{(0,2),(2,0)\}.
\]

Fix the same bare opposite twist vectors \(u,v\) and the same paired intertwiners as in the source coefficient formula. Their vacuum OPE coefficient is one. For \(w,J\in\mathbb Z_{\ge0}\), define the actual finite return

\[
\boxed{
\mathcal R_{w,J}
=\sum_{x\in H_{\mathrm o}}
\operatorname{Tr}_{U_x[w]}
\left(v_{\nu+J-w-1/2}\,u_{w-J-3/2}\right).
}
\tag{7}
\]

The intermediate conformal weight is \(h+\frac12+J\); under the original order-four twisted-module identification it is the seed space \(V_{4J+2}\). In particular, \(\mathcal R_{w,0}=R_w\) is exactly the first odd-channel return already recorded in [the source formula](jacobi-extraction.md#one-exact-charged-coefficient). All descendants in the intermediate seed space and both original intertwiner maps remain.

Put \(t=\zeta^2\), and retain the full prime-form product

\[
\mathcal P(q,t)=\prod_{m\ge1}
\left(\frac{(1-tq^m)(1-t^{-1}q^m)}{(1-q^m)^2}\right)^\nu
=\sum_{a\ge0}P_a(t)q^a,
\qquad
P_a(t)=\sum_{\ell=-a}^{a}p_{a,\ell}t^\ell.
\tag{8}
\]

All coefficients in (8) are fixed universal rational numbers. No replacement by their extreme coefficients is made. For each \(w\le4n\), set \(a=4n-w\), and define

\[
N_{w,J,\ell}=4n-1-J+w-\ell,
\]

\[
\boxed{
K_{w,J}=
\sum_{\substack{-a\le\ell\le a\\N_{w,J,\ell}\ge0}}
p_{a,\ell}(-1)^{N_{w,J,\ell}}
\binom{\nu-1}{N_{w,J,\ell}}.
}
\tag{9}
\]

Then the complete odd scalar is

\[
\boxed{
L_n=\sum_{w=0}^{4n}\sum_{J=0}^{8n-1}
K_{w,J}\mathcal R_{w,J}
=\frac C2\in\mathbb Z.
}
\tag{10}
\]

To prove the formula, the factor multiplying \(p_{a,\ell}\mathcal R_{w,J}\) in the zero-\(q\) term before collecting charges is

\[
t^{1/2+J-w+\ell}(1-t)^\nu.
\tag{11}
\]

Every exponent in (11) corresponds to an odd Jacobi charge. The lowest possible exponent is at least \(-4n+\frac12\); the highest charge that must be retained is \(8n-1\). Thus the sum of all retained odd coefficients of this term is

\[
p_{a,\ell}\mathcal R_{w,J}
\sum_{j=0}^{N_{w,J,\ell}}(-1)^j\binom\nu j
=p_{a,\ell}\mathcal R_{w,J}
(-1)^{N_{w,J,\ell}}\binom{\nu-1}{N_{w,J,\ell}}.
\tag{12}
\]

The partial-binomial identity is a direct consequence of Pascal's identity. Since \(w+a=4n\), no term with \(J\ge8n\) can enter the retained charge range. Summing (12) proves (10), because the sum over all odd charges is \(2\mathcal O_n=L_n\).

The finite bounds are explicit: \(w\le4n\), \(J\le8n-1\), \(a\le4n\), and every binomial order in (9) is at most \(8n-1\). The largest intermediate seed grade is \(32n-2\). The mode trace in (7) is basis independent; resolving it in coordinates still uses the original pairings in the outer and intermediate spaces. None is replaced by a dimension or an idempotent rank.

It is essential to truncate and collect the actual finite charge interval before evaluating at \(t=1\). Individual factors (11) have infinite binomial series. Substituting \(t=1\) into each factor before summing the intermediate returns would discard the singularity cancellation that produces the nonzero collision.

## The weighted moment and its integer contact

The desired collected moment is

\[
\mathcal M_n=\sum_{r>0}r^2c_H(0,r).
\]

The Jacobi Ward identity at index \(15n\), with the actual collision \(f_H\), gives

\[
\mathcal M_n=\frac{15n}{12}\operatorname{CT}(E_2f_H)
=\frac{5n}{4}(C-24S_H).
\tag{13}
\]

Consequently (10) supplies a finite complete mode-return expression for the weighted moment:

\[
\boxed{
\mathcal M_n
=\frac{5n}{2}\sum_{w=0}^{4n}\sum_{J=0}^{8n-1}
K_{w,J}\mathcal R_{w,J}-30nS_H.
}
\tag{14}
\]

In particular, the entire even-charge return sector disappears from this collected identity. It has not been discarded term by term; its contribution is included through the exact Ward and half-period relations.

Because \(n\) is odd and \(L_n\) is integral, the complete fractional part simplifies further:

\[
\boxed{
\mathcal M_n=\frac{L_n}{2}
+\left(\frac{5n-1}{2}L_n-30nS_H\right),
\qquad
\frac{5n-1}{2}L_n-30nS_H\in\mathbb Z.
}
\tag{15}
\]

Thus the marked residual is exactly \(L_n/2\pmod{\mathbb Z}\), with order at most two. Showing this residual vanishes is equivalent to the missing dyadic divisibility.

## An actual collision state

The integer contact in (14) can also be identified before invoking the Jacobi moment theorem. Let

\[
a_k=v_{\nu-k-1}u\in U_k\subset B_k,
\qquad a_0=\mathbf1.
\tag{16}
\]

These are the actual opposite-twist OPE states in the radial ordering used in (7). Strip only the nonconstant-\(q\) prime-form product from the complete two-point trace, and denote the result by \(\mathscr R(q,t)\). Associativity in the collision region gives

\[
\boxed{
\mathscr R(q,t)
=\sum_{k\ge0}\left(\frac{1-t}{t}\right)^k
\operatorname{Tr}_B\!\left(o(a_k)q^{L_0-4n}\right),
\qquad
\Psi_H=\mathcal P\mathscr R.
}
\tag{17}
\]

Indeed the cylindrical factor is \(t^h\), the opposite OPE contributes \((1-t)^{-\nu}\sum_k(1-t)^ka_k\), and the one-point trace at radial position \(t\) contributes \(t^{-k}\). The prefactor \(t^{-h}(1-t)^\nu\) cancels precisely the first two common factors. This fixes all scalar and translation contacts in (17).

Write \(\vartheta=t\partial_t\). Since \(\mathcal P(q,1)=1\) and \(\mathcal P\) is invariant under \(t\mapsto t^{-1}\),

\[
\vartheta\mathcal P(q,1)=0,\qquad
\vartheta^2\mathcal P(q,1)
=-2\nu\sum_{s\ge1}\sigma_1(s)q^s.
\tag{18}
\]

The second identity follows by logarithmically differentiating the product in (8). In (17), only \(k=1,2\) contribute to the second collision derivative. Define the quasiprimary state

\[
\boxed{\eta=a_2-\frac12L_{-1}a_1\in B_2.}
\tag{19}
\]

Primary covariance of the bare twist vectors gives \(L_1a_2=a_1\), \(L_1a_1=0\), so \(L_1\eta=0\). Also \(o(L_{-1}a_1)=-o(a_1)\). Using \(\vartheta((1-t)/t)|_{t=1}=-1\) and \(\vartheta^2((1-t)/t)|_{t=1}=1\), the complete second derivative of (17) therefore yields

\[
\boxed{
\mathcal M_n
=4\operatorname{Tr}_{B_{4n}}o(\eta)-30nS_H.
}
\tag{20}
\]

Here \(\mathcal M_n=2\operatorname{CT}(\vartheta^2\Psi_H)|_{t=1}\), because \(t=\zeta^2\) and the positive-charge moment is half the full symmetric moment. The contact \(-30nS_H=-4\nu S_H\) comes exactly from (18), rather than from deleting the oscillator part of the prime form.

The Virasoro commutator gives \(L_2a_2=h\mathbf1\), while \(L_2L_{-1}a_1=0\). Hence

\[
B_B(\omega_B,\eta)=h.
\]

The complete critical trace state of the actual holomorphic endpoint \(B\) is \((C/12)\omega_B\). Applying that inherited identity to \(\eta\) gives

\[
\operatorname{Tr}_{B_{4n}}o(\eta)=\frac{hC}{12}=
\frac{5nC}{16}.
\tag{21}
\]

This independently recovers (13) from actual OPE associativity, the prime-form product, and the critical trace-state formula. The state itself has the decomposition

\[
\eta=\frac5{64}\omega_B+p_2,
\qquad p_2\text{ a Virasoro-primary state of weight two}.
\tag{22}
\]

The genuine OPE-dependent part \(p_2\) has zero trace on \(B_{4n}\). Thus weighting and collecting all charged coefficients cancels the higher OPE data in this particular scalar. The normalization \(5/64\), the critical trace, and the remaining parity in (15) are retained; no mode-integrality conclusion follows from this cancellation.

## Polynomial form of the residual

Let \(F_0(\zeta)=\sum_r c_H(0,r)\zeta^r\). It is invariant under \(\zeta\mapsto\zeta^{-1}\), and (3) gives \(F_0(-1)=0\). Hence there is a polynomial \(Q_n\in\mathbb C[s]\), of degree at most \(8n-1\), such that

\[
F_0(\zeta)=(\zeta+2+\zeta^{-1})
Q_n(\zeta+\zeta^{-1}).
\tag{23}
\]

The two relevant evaluations are

\[
\boxed{
2Q_n(2)=L_n\in\mathbb Z,
\qquad
4Q_n'(2)=\frac{5n-1}{2}L_n-30nS_H\in\mathbb Z.
}
\tag{24}
\]

Indeed \(F_0(1)=4Q_n(2)=C\), while half its second logarithmic derivative is \(Q_n(2)+4Q_n'(2)=\mathcal M_n\). Thus a quadratic refinement or a selected arithmetic construction only needs to remove the possible half-integer value of \(Q_n(2)\). Coefficientwise integrality of \(Q_n\), or of the original Jacobi polynomial, is stronger than this task and is not asserted.

The finite scalar (10), its evenness criterion (6), and the integer-contact identity (15) give the requested complete collection. A proof of its evenness still requires additional arithmetic structure; the collision Ward identity determines its value but does not supply that structure.
