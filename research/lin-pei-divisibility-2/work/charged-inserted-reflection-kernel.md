# Charged inserted reflection kernel

Author derivation, 2026-10-27, batch 45, continuing from `3e3b2d6`. The [entry](../ENTRY.md) and the current Next step were reread in full. This note determines the shape of the actual reflection-ground kernels left open by [the first-factor ground reduction](charged-inserted-ground-kernel.md). It retains their complete regular OPE tails, the original dual top inputs, and the distinction between the transformed-cusp ground coefficient and the original Ward constant.

The new obstruction concerns a uniform dyadic conductor for the **whole ordinary regular coefficient sequence**. That conductor cannot exist for the actual contracted ground kernels when the original charged top is nonzero. The original Ward coefficient uses a finite projection which kills the forced leading term. Its remaining matrix moment is displayed explicitly; no divisibility conclusion for that coefficient is inferred from the full-tail obstruction.

## Actual ground input

Keep

\[
h=nm,\qquad N=2h,\qquad
H=(M_1)_h,\qquad d=\dim H=\dim V_n,
\qquad m>\max(2n,3)\text{ prime},
\tag{1}
\]

and the original dual inputs

\[
u_i\in H,\qquad v^k\in(M_{-1})_h,
\qquad B(u_i,v^k)=\delta_{ik}.
\tag{2}
\]

Write \(b^k=Rv^k\in H\). These are dual to \(u_i\) for the actual nondegenerate symmetric form

\[
G(u,v)=B(u,Rv),
\qquad G(u_i,b^k)=\delta_{ik}.
\tag{3}
\]

No orthogonal basis or perfect integral Gram matrix is assumed.

Let

\[
F_R=A(R)_{\rho_R},\qquad
\rho_R=\frac{3n(m-1)}4,\qquad \dim F_R=1,
\qquad \theta(a)=\operatorname{Tr}_{F_R}o_R(a).
\tag{4}
\]

For a homogeneous state with mixed reflection parity, \(o_R(a)\) means the coefficient with mode index \(\operatorname{wt}(a)-1\) in its actual twisted field. It therefore selects the invariant component and satisfies \(o_R(Ra)=o_R(a)\); no new integral projector is asserted.

Set

\[
\ell=\begin{cases}1,&V_1\ne0,\\2,&V_1=0,\end{cases}
\qquad d_\ell=\dim V_\ell.
\tag{5}
\]

The actual character \(f(\tau)f(\tau/2)^{(m-1)/2}\) from [the dihedral calculation](charged-dihedral-character.md#reflection-character) gives the following relative spectrum on \(A(R)\). The first positive energy of the same reflection parity as the ground is \(1\). The first energy of the opposite parity is

\[
\delta_R=\ell-\frac12.
\tag{6}
\]

When \(V_1=0\), the latter energy is \(3/2\), since \(L_{-3}\mathbf1\ne0\). The reflection lift may act on the ground by either sign; (6) is a statement about relative parity, and is independent of that sign.

Define the complete actual kernels

\[
\begin{aligned}
(B_{Q,s})_{ki}
&=(-1)^h\theta\bigl((u_i)_{2h-s-1}b^k\bigr),\\
(B_{J,s})_{ki}
&=(-1)^h\theta\bigl((Ru_i)_{2h-s-1}b^k\bigr),\\
B_P(z)&=\sum_{s\geq0}B_{P,s}z^s,
\qquad P=Q,J.
\end{aligned}
\tag{7}
\]

Every series includes the regular products. The initial terms and the actual charged gap are

\[
\boxed{B_{Q,0}=0,\qquad B_{J,0}=I_H,
\qquad B_Q(z)=O(z^h).}
\tag{8}
\]

The last assertion follows because the state defining \(B_{Q,s}\) has magnetic charge two, whose state space below weight \(h\) is zero.

## Reflection parity polynomial

Use the sums

\[
D_+(z)=B_Q(z)+B_J(z),\qquad
D_-(z)=B_Q(z)-B_J(z).
\tag{9}
\]

Their first input is \(u_i+Ru_i\) and \(u_i-Ru_i\), respectively. These are sums of the original states, with no division by two. Recovery is

\[
\boxed{B_Q=\frac{D_++D_-}{2},\qquad
B_J=\frac{D_+-D_-}{2}.}
\tag{10}
\]

The factor in (10) is retained throughout.

The lowest-space twisted Zhu relation from [Dong–Li–Mason, Lemma 2.2(i) and Theorem 5.3](https://arxiv.org/html/q-alg/9509005v1), in the fractional-mode convention fixed in the ground-kernel note, gives

\[
P_+(z):=(1+z)^hD_+(z),\qquad \deg P_+\leq2h,
\tag{11}
\]

and

\[
P_-(z):=(1+z)^{h-1/2}D_-(z),\qquad
\deg P_-\leq2h-1.
\tag{12}
\]

These are identities of full formal series, hence include all regular terms. For (11), the invariant input has the Zhu relation with denominator \(z^{a+2}\). For (12), the anti-invariant input has denominator \(z^{a+1}\) and exponent \(h-1/2\).

The invariant Zhu product fixes the highest coefficient in (11). Put

\[
f_i=\theta(u_i),\qquad g^k=\theta(b^k),\qquad
E_{ki}=g^kf_i.
\tag{13}
\]

Then

\[
\operatorname{rank}E\leq1,\qquad
[z^{2h}]P_+(z)=2(-1)^hE.
\tag{14}
\]

Indeed, the ground action of the Zhu product is the product of the two ground zero modes, and \(\theta(u_i+Ru_i)=2f_i\). This retains the one original dual input in each matrix entry.

The actual \(R\)-twisted module is self-contragredient: its contragredient is again the unique irreducible \(R\)-twisted module. Its invariant bilinear pairing is nondegenerate on the one-dimensional ground. Each \(u_i\) and \(b^k\) is primary of weight \(h\). The degree-preserving adjoint formula therefore gives

\[
\boxed{h\text{ odd}\quad\Longrightarrow\quad
f_i=g^k=0,\quad E=0.}
\tag{15}
\]

This uses a bilinear adjoint, not positivity.

For the plus input, the allowed fractional-mode commutator at shift zero acts on a one-dimensional space, so its trace is zero. In polynomial form this says

\[
[z^{2h-1}](1+z)^{-1}P_+(z)=0,
\quad\text{or equivalently}\quad
P_+(-1)=[z^{2h}]P_+.
\tag{16}
\]

Consequently \(P_+(z)-2(-1)^hEz^{2h}\) is divisible by \(1+z\), and

\[
\boxed{
D_+(z)=(1+z)^{1-h}S_+(z)
 +2(-1)^hEz^{2h}(1+z)^{-h},
\qquad \deg S_+\leq2h-2,\quad S_+(0)=I_H.}
\tag{17}
\]

For the minus input, the allowed shifts are \(1/2+\mathbb Z\). If \(\ell=2\), the spectral gap (6) makes both products vanish at shifts \(1/2\) and \(-1/2\). The corresponding polynomial equations are

\[
[z^{2h-1}]P_-(z)=0,\qquad
[z^{2h-1}](1+z)^{-1}P_-(z)=0.
\tag{18}
\]

Thus \(\deg P_-\leq2h-2\) and \(P_-(-1)=0\). If \(\ell=1\), there is no such interior half-integer shift. Both cases give the single formula

\[
\boxed{
D_-(z)=(1+z)^{\ell-1/2-h}S_-(z),
\qquad \deg S_-\leq2h-2\ell+1,
\quad S_-(0)=-I_H.}
\tag{19}
\]

The exact charged gap (8) is a further relation between these two finite polynomials:

\[
\boxed{
S_+(z)+(1+z)^{\ell-3/2}S_-(z)
\equiv0\pmod{z^h}.}
\tag{20}
\]

The rank-one term in (17) begins at degree \(2h\), so it does not enter (20).

## Invariant coordinate

The original pairing and twisted-ground adjoint give, entry by entry,

\[
B_P(z)=B_P\left(-\frac z{1+z}\right),
\qquad P=Q,J.
\tag{21}
\]

The [pairing-transpose derivation](charged-inserted-pairing-transpose.md) proves (21) together with the \(G\)-self-adjointness of every coefficient. Introduce

\[
\iota(z)=-\frac z{1+z},\qquad
w=\frac{z^2}{1+z}.
\tag{22}
\]

Equation (17) and invariance give a matrix polynomial \(\mathcal P_+\) with

\[
D_+(z)=\mathcal P_+(w)+2(-1)^hEw^h,
\qquad \deg\mathcal P_+\leq h-1,
\quad \mathcal P_+(0)=I_H.
\tag{23}
\]

For (19), write \(a=h-\ell\). The transformed polynomial satisfies
\(S_-(z)=(1+z)^{2a+1}S_-(\iota(z))\). At the fixed point \(z=-2\), this forces \(S_-(-2)=0\). After factoring \(z+2\), the remaining reciprocal polynomial has even degree at most \(2a\), and therefore is \((1+z)^a\) times a polynomial in \(w\). Since

\[
\frac{z+2}{\sqrt{1+z}}=2\sqrt{1+\frac w4},
\tag{24}
\]

with formal square roots normalized to have constant term one, this gives

\[
\boxed{
D_-(z)=\sqrt{1+\frac w4}\,\mathcal R_-(w),
\qquad \deg\mathcal R_-\leq h-\ell,
\quad \mathcal R_-(0)=-I_H.}
\tag{25}
\]

The factor four in (24)–(25) has not been made a unit. In particular, no dyadic integrality of the polynomial change of coordinates or of \(\mathcal R_-\) is asserted without its actual source conductor. The charged-gap relation becomes

\[
\boxed{
\mathcal P_+(w)+\sqrt{1+\frac w4}\,\mathcal R_-(w)
\equiv0\pmod{w^{\lceil h/2\rceil}}.}
\tag{26}
\]

Equations (10), (23), (25), and (26) are finite constraints on the two actual reflection kernels. Their unconstrained coefficients remain inserted OPE data; character integrality does not determine them.

## Forced dyadic tail

For \(1\leq j<m\), retain the actual first-factor kernel from the previous note:

\[
A_j(z)=(1+z)^{\beta_j}Q_j(z),\qquad
\beta_j=1-\ell-\frac jm+\nu_{m-j},
\qquad \deg Q_j\leq d_j\leq4,
\quad Q_j(0)=d_\ell I_H.
\tag{27}
\]

The original tensor coevaluation gives the full ordinary ground kernels

\[
\mathcal H_{P,j}(z)=\operatorname{Tr}_H\bigl(A_j(z)B_P(z)\bigr),
\qquad P=Q,J.
\tag{28}
\]

Their difference is an actual half-integral binomial branch with a prescribed nonzero constant when \(d>0\):

\[
\boxed{
\mathcal H_{Q,j}(z)-\mathcal H_{J,j}(z)
=(1+z)^{\eta_j}C_j(z),
\quad
\eta_j=\beta_j+\ell-\frac12-h,
\quad C_j(z)=\operatorname{Tr}_H(Q_j(z)S_-(z)),
\quad C_j(0)=-d_\ell d.}
\tag{29}
\]

The exponent satisfies \(v_2(\eta_j-a)=-1\) for every integer \(a\). By contrast, (17) gives

\[
\begin{aligned}
\mathcal H_{Q,j}(z)+\mathcal H_{J,j}(z)
={}&(1+z)^{\beta_j+1-h}
\operatorname{Tr}_H(Q_j(z)S_+(z))\\
&+2(-1)^hz^{2h}(1+z)^{\beta_j-h}
\operatorname{Tr}_H(Q_j(z)E).
\end{aligned}
\tag{30}
\]

Both exponents in (30) are in \(\mathbb Z_2\). Thus, in any valued realization of the finite actual coefficients, the coefficients in (30) have a common lower valuation bound. No assumed integral action on the whole twisted module is needed for this observation: only finitely many polynomial coefficients must be cleared.

Here is the exact obstruction from (29). Let \(\mathcal O\) be a DVR containing the retained finite coefficient data in its fraction field, with valuation \(v_\pi\) and \(v_\pi(2)=e>0\). Write \(C_j(z)=\sum_{s=0}^{D_j}c_sz^s\), where \(c_0=-d_\ell d\ne0\). For every \(r\geq0\),

\[
v_\pi\binom{\eta_j}{r}
=-e\bigl(r+v_2(r!)\bigr).
\tag{31}
\]

Choose \(r=2^t>D_j\). For \(1\leq s\leq D_j\),

\[
\frac{\binom{\eta_j}{r-s}}{\binom{\eta_j}{r}}
=\frac{r(r-1)\cdots(r-s+1)}
{(\eta_j-r+1)\cdots(\eta_j-r+s)},
\tag{32}
\]

and, once \(2^t>D_j\), its valuation is exactly

\[
e\bigl(t+s+v_2((s-1)!)\bigr).
\tag{33}
\]

As \(t\) grows, each nonconstant summand in
\(\sum_sc_s\binom{\eta_j}{r-s}/\binom{\eta_j}{r}\)
therefore acquires valuation strictly greater than \(v_\pi(c_0)\). The constant term is the unique least-valuation summand. Since \(v_2((2^t)!)=2^t-1\), one obtains the exact eventual equality

\[
\boxed{
v_\pi\bigl([z^{2^t}](\mathcal H_{Q,j}-\mathcal H_{J,j})\bigr)
=v_\pi(d_\ell d)-e(2^{t+1}-1).}
\tag{34}
\]

The bounded branch (30) cannot cancel this term for large \(t\). Recovering each original kernel introduces the retained factor \(1/2\), giving

\[
\boxed{
v_\pi\bigl([z^{2^t}]\mathcal H_{Q,j}\bigr)
=v_\pi\bigl([z^{2^t}]\mathcal H_{J,j}\bigr)
=v_\pi(d_\ell d)-e\,2^{t+1}
\quad\text{for all sufficiently large }t.}
\tag{35}
\]

Consequently, when \(d>0\), **no fixed dyadic scalar clears every ordinary regular coefficient of either actual contracted reflection-ground kernel**. This is a statement in every such valued realization of the finite data; it does not assume that the full complex VOA came with a preferred integral model. If \(d=0\), the original top coevaluation is empty and this obstruction has no nonzero source.

At three, all exponents in (29)–(30) belong to \(\mathbb Z_3\), and \(1/2\) is a unit. A scalar clearing the finitely many polynomial coefficients consequently clears every regular coefficient. This is a propagation assertion conditional on those actual finite trace costs, not a claim that the original magnetic state order supplies them.

## Finite Ward contraction

The odd Ward projection does not retain the nonzero constant \(C_j(0)\) used in (34). The pairing-transpose note gives the unique integral-coordinate decomposition

\[
A_j(z)=a_j(w)+z\,b_j(w),
\tag{36}
\]

and the exact original ground Ward coefficient

\[
\boxed{L_{Q,j}(0)
=[w^{2h-1}]\operatorname{Tr}_H\bigl(b_j(w)B_Q(w)\bigr).}
\tag{37}
\]

The actual low-state adjoint identities give

\[
b_j(w)\in w^\ell\operatorname{Mat}_d[[w]],
\qquad b_{m-j}(w)=-b_j(w),
\tag{38}
\]

and the coefficients are finite expressions in the retained first-factor matrices:

\[
\boxed{
[w^k]b_j(w)
=\sum_{r=0}^{d_j}
\binom{\beta_j+k}{2k+1-r}Q_{j,r}.}
\tag{39}
\]

The binomial coefficient is zero when its lower index is negative. Because \(\beta_j\in\mathbb Z_2\cap\mathbb Z_3\), (39) introduces no new factor at two or three beyond the actual first-factor conductor. The same note retains the original Gram matrix in the remaining self-adjoint trace and identifies its possible diagonal residue modulo two.

Substitute (10), (23), and (25) into (37). The complete finite result is

\[
\boxed{
\begin{aligned}
L_{Q,j}(0)
={}&\frac12[w^{2h-1}]
\operatorname{Tr}_H\left(
b_j(w)\left(\mathcal P_+(w)
+\sqrt{1+\frac w4}\,\mathcal R_-(w)\right)\right)\\
&+(-1)^h[w^{h-1}]\operatorname{Tr}_H(b_j(w)E).
\end{aligned}}
\tag{40}
\]

The last line vanishes when \(h\) is odd. In the square-root term, only coefficients through

\[
M=2h-1-\ell
\tag{41}
\]

can occur. For \(r\geq1\), the exact universal coefficient cost is

\[
\boxed{
v_2\left([w^r]\sqrt{1+\frac w4}\right)
=-3r-v_2(r!),}
\tag{42}
\]

while these coefficients are three-integral. Thus a safe finite dyadic clearing bound for (40), **in addition to the actual finite contracted matrix costs**, is

\[
2^{\,1+3M+v_2(M!)}.
\tag{43}
\]

This bound is not asserted to be optimal. It keeps the half in (10), the quarter in (25), and the coefficient factorial. Any scalar used with (43) must still clear the relevant coefficients of the contractions with \(\mathcal P_+\), \(\mathcal R_-\), and \(E\), including both original top-dual inputs and the twisted-ground actions. No perfect pairing or automatic twisted-module integrality has been inserted.

The coefficient in (40) enters the original Ward function only as the transformed-cusp coefficient

\[
[q^{\ell+\rho_R-N}](x_{1,0}|_{4h-1}S)
=\frac1m\sum_{j=1}^{m-1}\zeta_m^jL_{Q,j}(0).
\tag{44}
\]

It is distinct from \([q^0]x_{1,0}=b_{N-1}\). The [complete fractional moment](charged-inserted-fractional-moment.md) remains necessary to return to that original constant. Its neutral vacuum subtraction, shortened moment length, dyadic projector cost, half-grid cost, bracket conversion, and actual twisted-module conductor all remain in force.

## Outcome and limit

The new exact information is the full finite reflection-parity reduction (17), (19), its invariant-coordinate form (23), (25), the charged-gap coupling (26), and the actual full-tail conductor obstruction (35). Together with the previous first-factor reduction, the ground Ward coefficient is now the finite matrix moment (40), with at most two unknown first-factor self-adjoint matrices after the companion low-state reduction.

The unbounded-tail result prevents the use of a single unproved dyadic conductor for all regular reflection-twisted insertions. It does not force an extra divisor on the original \(b_{N-1}\), prove that the ground Ward coefficient is nonzero, or supply an actual VOA counterexample. The remaining arithmetic issue is the finite contracted diagonal moment at its retained original source conductor, followed by the complete transport back to the original Ward constant.
