# Actual failure of genus-two Fourier integrality

Status: an actual family of strongly rational holomorphic VOAs has normalized genus-two Siegel Fourier coefficients with arbitrarily large denominators at two and three. In particular, a charge-216 example has a coefficient \(2169/2\). This disproves universal Fourier integrality as an arithmetic premise for the higher-genus route. It does not contradict Lin–Pei: the Moonshine tensor factor supplies the stronger divisor 24. Independent whole-note and integrating review passed.

## Normalization and coefficient

Let \(V\) be a strongly rational holomorphic VOA of central charge \(c\), and let \(N=\dim V_1\). Use the normalized genus-two form \(F_V\) whose pullback to Schottky coordinates is
\[
\widehat F_V=Z_V^{(2)}\bigl(Z_{M(1)}^{(2)}\bigr)^{-c}.
\tag{1}
\]
This is the normalization of [Carpi–Codogni, Theorem 1.1](https://arxiv.org/html/2605.26972v1), used in the [charge-32 integrality theorem](genus-two-charge32.md). It gives \(F_{V_L}=\Theta_L^{(2)}\) for a lattice VOA. The vacuum Fourier coefficient is one.

On \(V_1\) write
\[
\kappa(a,b)\mathbf1=a_1b,
\qquad
C=\sum_a\operatorname{Tr}_{V_1}\bigl((u_a)_0(u^a)_0\bigr),
\tag{2}
\]
where \(u_a,u^a\) are \(\kappa\)-dual bases. The form \(\kappa\) is nondegenerate and invariant. If
\[
V_1=\mathfrak z\oplus\bigoplus_i\mathfrak g_{i,k_i},
\]
then the central summand contributes zero, and the normalized Killing-form identity gives
\[
C=\sum_i\frac{2h_i^\vee\dim\mathfrak g_i}{k_i}.
\tag{3}
\]
This is the bilinear current contraction denoted \(C_{111}\) in the partition-function literature. No Hermitian structure is needed.

With
\[
T_{A_2}=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix},
\]
the universal formula is
\[
\boxed{a(F_V;T_{A_2})=C-6N+6c.}
\tag{4}
\]
Thus Fourier integrality at a prime requires \(C\) to be integral at that prime. Higher affine levels can violate this condition in actual holomorphic VOAs.

## Current-mode proof

Put \(u=x+x^{-1}-2\). The coefficient of \(p_1p_2\) in the Schottky partition function is the inverse-Gram contraction of four weight-one fields. The bilinear sewing and trace formulas in [Gaberdiel–Keller–Volpato, equations (3.2) and (3.6)](https://arxiv.org/html/1002.3371#S3) give
\[
C_{11}(x)=(x-1)^2\sum_a
\operatorname{Tr}_{V_1}\bigl(J_{u_a}(1)J_{u^a}(x)\bigr).
\tag{5}
\]
All weight-one states are quasiprimary. Equation (5) also follows directly from the inverse-metric version of [Keller–Mathys–Zadeh, equation (3.3)](https://arxiv.org/html/1705.05862#S3.SS1), before imposing positivity.

For the currents \(J_a(z)=\sum_m a_mz^{-m-1}\), use
\[
[a_m,b_n]=[a,b]_{m+n}+m\kappa(a,b)\delta_{m+n,0}.
\]
Grading and the cyclic trace determine the contracted Laurent series:
\[
\sum_a\operatorname{Tr}_{V_1}\bigl(J_{u_a}(1)J_{u^a}(x)\bigr)
=\frac N{x^2}+\frac Cx+N+\frac{N^2}{(1-x)^2}.
\tag{6}
\]
Here the mode pair \((-1,1)\) contributes \(Nx^{-2}\), the zero modes contribute \(Cx^{-1}\), and the mode pair \((1,-1)\) has the additional rank-one term \(N\). For positive mode number \(m\), the central commutator contributes \(mN^2x^{m-1}\), whose sum is the last term. The contracted Lie bracket vanishes by invariance. All other negative-mode pairs vanish on \(V_1\) by grading.

Multiplying (6) by \((x-1)^2\) yields the exact expression
\[
[p_1p_2]Z_V^{(2)}
=N^2+N(u^2+2u)+Cu.
\tag{7}
\]
The coefficient of either single \(p_i\) is \(N\). For \(c\) Heisenberg currents, the corresponding data are \(N=c\) and \(C=0\). Division in (1), with \(D=N-c\), therefore gives
\[
[p_i]\widehat F_V=D,
\qquad
[p_1p_2]\widehat F_V=D^2+D(u^2+2u)+Cu.
\tag{8}
\]

Let \(q_i=e^{2\pi i\Omega_{ii}}\) and \(r=e^{2\pi i\Omega_{12}}\). The low-order period map is
\[
q_1=p_1(1+2up_2+\cdots),\quad
q_2=p_2(1+2up_1+\cdots),\quad
r=x+O(p_1p_2),
\tag{9}
\]
as in [Gaberdiel–Keller–Volpato, equations (A.26)–(A.27) and Table 1](https://arxiv.org/html/1002.3371#A5). Terms omitted in (9) do not affect the mixed coefficient. The two single-handle terms add \(4Du\) after pullback. Thus (8) implies, now with \(u=r+r^{-1}-2\),
\[
[q_1q_2]F_V=D^2+D(u^2-2u)+Cu.
\tag{10}
\]
Since \([r]u=1\) and \([r](u^2-2u)=-6\), equation (4) follows. This argument works at arbitrary central charge; it does not extrapolate a low-charge modular-form formula.

## Actual seed and cyclic extension

Let \(U\) be the standard \((-1)\)-orbifold of the Niemeier lattice VOA with root system \(A_2^{12}\). It is a strongly rational holomorphic VOA of charge 24 with
\[
U_1=A_{1,4}^{12},\qquad \dim U_1=36,\qquad C_U=36.
\tag{11}
\]
The lattice and current identification is recorded in [Kawasetsu–Lam–Lin, Table 1, case (A) at \(n=1\)](https://arxiv.org/html/1611.07655#S3.SS3), using their convention \(B_{1,k}=A_{1,2k}\). Existence also follows directly from the cyclic extension theorem: the lattice involution has twisted ground weight \(24/16=3/2\), hence type zero; its integral extension is strongly rational and holomorphic. No twisted state has weight one. The fixed algebra in each \(A_2\) factor is the principal \(A_1\), whose embedding index is four, giving (11). This uses an actual construction, independently of the uniqueness statement in that paper.

For an integer \(m\ge2\), let \(g\) be the standard \(m\)-cycle on \(U^{\otimes m}\). The permutation-twisted energy formula in [Barron–Dong–Mason, Theorem 3.9 and its proof](https://arxiv.org/html/math/9803118#S3) gives, for \(1\le i<m\) and \(d=\gcd(i,m)\),
\[
\rho_i=\frac{24}{24}\,d\left(\frac md-\frac dm\right)
=m-\frac{d^2}{m}.
\tag{12}
\]
Because \(d\le m/2\), every such weight is at least \(3m/4>1\). The \(g\)-twisted weight is \(\rho_1=m-1/m\), and its type is
\[
m^2\rho_1=m(m^2-1)\equiv0\pmod m.
\]
Nontrivial untwisted eigenspaces also have positive weight, since the vacuum is fixed. The hypotheses of [van Ekeren–Möller–Scheithauer, Theorem 5.16 and the following type-zero construction](https://arxiv.org/html/1507.08142#S5) therefore give the actual strongly rational holomorphic cyclic extension
\[
B_m=(U^{\otimes m})^{\operatorname{orb}(\langle g\rangle)}.
\tag{13}
\]
The selected nontrivial twisted sectors have no weight-one states by (12). Thus \((B_m)_1\) is precisely the diagonal copy of \(U_1\). The diagonal current form is multiplied by \(m\), so
\[
(B_m)_1=A_{1,4m}^{12},\qquad C_{B_m}=\frac{36}{m}.
\tag{14}
\]

Finally tensor with the Moonshine VOA:
\[
V_m=B_m\otimes V^\natural.
\]
This is strongly rational and holomorphic, with
\[
c=24(m+1),\qquad N=36,\qquad C=\frac{36}{m}.
\tag{15}
\]
Applying (4) gives
\[
\boxed{
a(F_{V_m};T_{A_2})=144m-72+\frac{36}{m}.
}
\tag{16}
\]

At \(m=8\), the three possible nontrivial ground weights are \(63/8,15/2,6\). The resulting VOA has charge 216, so \(n=9\) is odd, and
\[
a(F_{V_8};T_{A_2})=\frac{2169}{2}\notin\mathbb Z_{(2)}.
\tag{17}
\]
More generally, \(m=2^a\), \(a\ge3\), gives a coefficient of two-adic valuation \(2-a\), always at odd parameter \(n=2^a+1\). Likewise \(m=3^a\), \(a\ge3\), gives valuation \(2-a\) at three, with \(3\nmid n=3^a+1\). These denominators are unbounded.

## Consequence for the arithmetic route

An integral genus-three Siegel form has an integral genus-two Siegel boundary: its coefficient at \(T\oplus0\) is the boundary coefficient at \(T\). Therefore \(V_8\) cannot have an integral normalized genus-three Siegel lift with the required boundary. The same obstruction applies to the indicated primes throughout (16).

This is a counterexample to universal Fourier integrality of normalized higher-genus partition functions. It concerns Siegel Fourier coefficients themselves, beyond the earlier [analytic sewing-coordinate obstruction](genus-two-arithmetic.md). It does not invalidate the conditional [genus-two](genus-two-arithmetic.md), [weight-12 genus-three](genus-three-arithmetic.md), or [weight-36 genus-three](genus-three-weight36.md) arithmetic theorems.

In fact, every \(V_m\) has \(24\mid\dim(V_m)_{m+1}\), directly from its Moonshine factor. Write \(Z_{B_m}=P_m(j)\in\mathbb Z[j]\). Then
\[
Z_{V_m}=(j-744)P_m(j),\qquad P_{V_m}(0)=-744P_m(0)\in24\mathbb Z.
\]
The established [character constant-term congruence](construction-route.md) gives \(\operatorname{CT}P(j)\equiv P(0)\pmod{24}\), so the critical dimension is divisible by 24. This argument requires only the actual cyclic extension and tensor product, without an identification of its permutation character. Thus (17) is not a counterexample to the original conjecture. A universal higher-genus proof would need weaker arithmetic of an appropriate coefficient combination, or a different refinement, rather than full Fourier integrality.

## Review

Independent derivations passed the current-mode contraction, the positive sign of \(C\), Heisenberg division, and period-map correction in (4). Separate source checks verified the seed, diagonal affine levels, permutation-twisted ground weights, type-zero extension, and strong-rationality hypotheses. The trace reviewer and a separate complete-note reviewer both passed the entire family, the denominator \(m/\gcd(m,36)\), the genus-three boundary obstruction, and the distinction from Lin–Pei. The Moonshine constant-term argument was independently checked. The integrating reviewer independently derived the current-mode formula and passed the full proof, normalization, period-map signs, and primary-source checks for every step of the actual construction.
