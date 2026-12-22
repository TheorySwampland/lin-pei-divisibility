# The triangle moment as an actual trace-state cubic

The selected genus-three triangle moment has an exact realization as the invariant cubic of an actual VOA state. The required correction is a finite multiple of the conformal vector, determined by lower graded dimensions. Comparing it with the original critical trace contraction leaves one explicit half-integral diagonal contact; the rest of the transgression is an integer-valued finite trace.

This establishes a finite OPE interface for the geometric moment. It does not prove that the moment is integral for every eligible VOA, so the universal Lin–Pei proposition remains unresolved. The comparison below is a proved scalar identity using the complete trace-state identity and modular Ward identities; it does not identify plumbing and period coefficients term by term. These author derivations have not received an independent proof review.

## The corrected state and its cubic

Let \(V\) satisfy the specified hypotheses, let \(c=24n\), and put

\[
d_r=\dim V_r,\qquad
D=d_n,\qquad
S=\sum_{r=1}^{n}\sigma_1(r)d_{n-r},\qquad
\beta=D-24S=\operatorname{CT}(E_2Z_V).
\tag{1}
\]

Use the normalized invariant form \(B_V(\mathbf1,\mathbf1)=1\). The complete trace state from [the critical-order note](critical-order.md#a-scalar-substitute-with-the-exact-arithmetic-strength) is characterized by

\[
B_V(\tau_n,a)=\operatorname{Tr}_{V_n}o(a)\quad(a\in V_2),
\qquad
\tau_n=\frac D{12}\omega.
\tag{2}
\]

The underlying inherited result is [the complete trace-Casimir formula](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility/work/full-grade-trace-casimir.md). Define the actual state

\[
\boxed{\widehat\tau_n=\tau_n-2S\omega=\frac{\beta}{12}\omega.}
\tag{3}
\]

Let \(F_{V,3}\) denote the canonically Hodge-normalized genus-three Siegel form from [the geometric derivation](genus-three-arithmetic.md). With the exact period convention used there,

\[
w_{ij}=2\pi i z_{ij},\qquad
C=[w_{12}w_{13}w_{23}]F_{V,3},\qquad
\mathscr D_n=\prod_{i=1}^3\Delta(\tau_i)^n,
\]

the modular Ward calculation proves

\[
\operatorname{CT}\frac{C}{\mathscr D_n}=\frac{n\beta^3}{72}.
\tag{4}
\]

The VOA identities

\[
\omega_1\omega=2\omega,\qquad
B_V(\omega,\omega)=12n
\]

give \(B_V(\omega,\omega_1\omega)=24n\). Consequently (3) and (4) yield the exact comparison

\[
\boxed{
\operatorname{CT}\frac{C}{\mathscr D_n}
=B_V(\widehat\tau_n,(\widehat\tau_n)_1\widehat\tau_n).
}
\tag{5}
\]

In particular the selected geometric normalization is

\[
\boxed{
\mathcal I_n(F_{V,3})
=\frac n2B_V(\widehat\tau_n,(\widehat\tau_n)_1\widehat\tau_n)
=\frac{n^2\beta^3}{144}.
}
\tag{6}
\]

For the uncorrected state, the same literal cubic gives the original contraction:

\[
\boxed{
\mathcal T_3
=\operatorname{Tr}_{V_n}\!\bigl(o(\tau_n)^2\bigr)
=\frac n2B_V(\tau_n,(\tau_n)_1\tau_n)
=\frac{n^2D^3}{144}.
}
\tag{7}
\]

Thus the geometric triangle and the critical contraction are now linked by the actual state subtraction (3), including the lower-grade term forced by Hodge normalization.

## A complete finite OPE expression

For actual \(B_V\)-dual bases \(u_i,u^i\) of \(V_n\), retain every descendant term in

\[
\tau_n=(-1)^n\sum_{i,j,k\ge0}(-1)^j
\bigl(L_1^{[k]}u_i\bigr)_{2n-j-k-3}L_1^{[j]}u^i.
\tag{8}
\]

The sums over \(j,k\) are finite. Substitution of (8) into (3), followed by the cubic in (6), is a finite expression involving three original grade-\(n\) coevaluations, divided \(L_1\) operations, actual mode products, and \(S\). Its state inputs have weights at most \(n\), the trace-state outputs have weight two, and the final product and pairing stay in weight two. Therefore only graded dimensions through \(n\), the grade-\(n\) pairing, and OPE data in grades through \(\max(n,2)\) occur. No infinite coefficient tail is needed for this selected scalar.

The invariant trilinear form \(B_V(a,b_1c)\) is symmetric on the span of \(\tau_n,\omega\), since both states are multiples of \(\omega\). Expanding (3) before any valuation gives

\[
\begin{aligned}
B_V(\widehat\tau_n,(\widehat\tau_n)_1\widehat\tau_n)
={}&B_V(\tau_n,(\tau_n)_1\tau_n)\\
&-6S\,B_V(\omega,(\tau_n)_1\tau_n)\\
&+12S^2B_V(\omega,\omega_1\tau_n)
-8S^3B_V(\omega,\omega_1\omega).
\end{aligned}
\tag{9}
\]

The three correction pairings are respectively

\[
\frac{nD^2}{6},\qquad 2nD,\qquad 24n.
\]

Hence the complete transgression is

\[
\boxed{
\mathcal T_3-\mathcal I_n
=n^2\left(\frac{SD^2}{2}-12S^2D+96S^3\right).
}
\tag{10}
\]

This retains the half-integral term. In particular, congruence \(\beta\equiv D\pmod{24}\) does not by itself imply that the two rational scalars differ by an integer.

## The lower-grade correction as a finite mode trace

The integer \(S\) has a uniform operator realization even if \(V_1=0\). Introduce an auxiliary rank-one Heisenberg Fock space \(\mathcal F\), with

\[
[a_r,a_s]=r\delta_{r+s,0},\qquad
N_{\mathcal F}=\sum_{r\ge1}a_{-r}a_r.
\tag{11}
\]

The sum is finite on every homogeneous space. In the creation-monomial basis, \(N_{\mathcal F}\) has eigenvalue \(\sum_r r m_r\) on \(\prod_r a_{-r}^{m_r}\mathbf1\). Its matrix entries and eigenvalues are integral; no inverse Fock Gram matrix is used. Put

\[
P(q)=\prod_{r\ge1}(1-q^r)^{-1},
\qquad
P(q)^{-1}=\sum_{t\ge0}\epsilon_tq^t,\quad \epsilon_t\in\mathbb Z.
\]

Direct differentiation of the product gives

\[
\operatorname{Tr}_{\mathcal F}(N_{\mathcal F}q^{N_{\mathcal F}})
=qP'(q)
=P(q)\sum_{r\ge1}\sigma_1(r)q^r.
\tag{12}
\]

It follows that

\[
\boxed{
S=\sum_{t=0}^{n}\epsilon_t
\operatorname{Tr}_{(V\otimes\mathcal F)_{n-t}}N_{\mathcal F}.
}
\tag{13}
\]

This is a finite integer linear combination of actual Heisenberg mode traces. The auxiliary Heisenberg algebra is used to realize the correction; no holomorphic extension of \(V\) by this factor is asserted.

A useful equivalent form puts both \(D\) and \(S\) on one finite superspace. Let \(U=\bigoplus_{r\ge1}\mathbb C\psi_r\), with \(\psi_r\) odd and of weight \(r\), and set

\[
\mathcal M_n=(V\otimes\mathcal F\otimes\Lambda U)_n.
\tag{14}
\]

Its exterior supercharacter is \(P(q)^{-1}\). Therefore

\[
\boxed{
\operatorname{sdim}\mathcal M_n=D,\qquad
\operatorname{str}_{\mathcal M_n}N_{\mathcal F}=S,\qquad
\operatorname{str}_{\mathcal M_n}(I-24N_{\mathcal F})=\beta.
}
\tag{15}
\]

These identities use a finite auxiliary complex and integer-spectrum mode operators. They do not assert that \(\mathcal M_n\) is itself a VOA homogeneous space.

## The diagonal contact and an integral transgression

The only possible fractional part of (10) can be isolated as the diagonal contribution to a transposition. Explicitly,

\[
\boxed{
\mathcal T_3-\mathcal I_n-\frac{n^2DS}{2}
=n^2\left(\binom D2 S-12DS^2+96S^3\right)\in\mathbb Z.
}
\tag{16}
\]

This is an unconditional integer-valued transgression, with its contact term displayed. It follows either from \(D^2=D+2\binom D2\), or from a finite tensor trace. Indeed, let \(\sigma_{12}\) be the graded swap of the first two factors of \(\mathcal M_n^{\otimes3}\), and let \(N_3\) act as \(N_{\mathcal F}\) on the third. Then

\[
\operatorname{str}(N_3)=D^2S,\qquad
\operatorname{str}(\sigma_{12}N_3)=DS.
\tag{17}
\]

The antisymmetric part contributes

\[
\operatorname{str}_{\Lambda^2_{\mathrm{super}}\mathcal M_n\otimes\mathcal M_n}
(I\otimes N_{\mathcal F})
=\binom D2 S\in\mathbb Z.
\tag{18}
\]

Equation (18) is an integer trace on the actual graded exterior square, not an assumption that the projector \((1-\sigma_{12})/2\) is integral at two. The remaining terms in (16) are products of the integer traces in (15).

At three the difference (10) is always integral. At two it is integral exactly when \(nDS\) is even. If the weaker selected genus-two condition

\[
\mathcal T_2=\frac{nD^2}{12}\in\mathbb Z
\tag{19}
\]

is available, that parity follows: an even \(n\) suffices directly, while odd \(n\) in (19) forces even \(D\). Thus (19) allows an integral comparison of the two cubic scalars. Without such a premise, the half-contact in (16) cannot be dropped.

## What the auxiliary Ward identity does establish

The superspace construction has a literal Koszul differential. Write \(x_r=a_{-r}\) on the polynomial Fock realization, and define

\[
d=\sum_{r\ge1}x_r\partial_{\psi_r},\qquad
h=\sum_{r\ge1}\psi_r a_r,\qquad
N_\Lambda=\sum_{r\ge1}r\psi_r\partial_{\psi_r}.
\]

These operators preserve total weight, and on each finite grade

\[
d^2=0,\qquad dh+hd=N_{\mathcal F}+N_\Lambda.
\tag{20}
\]

The auxiliary Koszul cohomology is the vacuum, so tensoring by \(V\) recovers \(V_n\) in cohomology. Supertrace cyclicity in (20) proves the exact Ward relation

\[
S=\operatorname{str}_{\mathcal M_n}N_{\mathcal F}
=-\operatorname{str}_{\mathcal M_n}N_\Lambda.
\tag{21}
\]

It does not make either side zero. In fact

\[
[N_{\mathcal F},d]=\sum_{r\ge1}r x_r\partial_{\psi_r}\ne0,
\]

so \(N_{\mathcal F}\) alone is not a chain map. The correction survives although the auxiliary complex has only vacuum cohomology. Substituting (21) into the contact term changes its presentation, not its value or its possible factor of one half.

This also locates the limitation of a free-oscillator commutator argument. Equations (11)–(21) remain valid for an arbitrary nonnegatively graded vector space with finite pieces. They therefore cannot by themselves exclude formal characters such as \(Z=j+6\), for which \(n=1,D=750,S=1,\beta=726\) and both cubic scalars have denominator two. No VOA with that character is asserted.

## Remaining arithmetic statement

The problem is now expressed as the concrete finite VOA assertion

\[
\boxed{
\frac n2 B_V\!\left(
\tau_n-2S\omega,\,
(\tau_n-2S\omega)_1(\tau_n-2S\omega)
\right)\in\mathbb Z.
}
\tag{22}
\]

The geometric Ward theorem identifies (22) with the selected triangle moment. Equations (8)–(18) give its complete finite OPE source, an operator realization of the Hodge correction, and the precise diagonal contact in comparison with the uncorrected cubic. They leave the three original grade-\(n\) coevaluations and the factor \(n/2\) intact.

Neither a critical perfect seed nor universal Fourier integrality is available as a general shortcut, by the actual obstructions in [critical-order.md](critical-order.md) and [genus-three-arithmetic.md](genus-three-arithmetic.md). A remaining proof must control this selected cubic directly, or find an additional VOA identity that makes its complete contraction integral. The free auxiliary Ward identity above supplies an exact transgression but not that missing arithmetic cancellation.
