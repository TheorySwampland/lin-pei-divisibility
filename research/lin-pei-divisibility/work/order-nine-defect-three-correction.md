# Order-nine defect-three correction

The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied. This note corrects the remaining primitive insertion residue when the fixed Gram matrix is divisible by three. All constructions apply to actual lattice orbifolds. No frozen predecessor is modified.

## Result

Let $L$ be positive definite, even, and unimodular of rank $24n$, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,\qquad K=L^\nu,
\]

be an actual type-zero automorphism of order nine, where $\widehat\nu$ is a standard lift and $\nu$ has exact order nine. Write

\[
\chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,
\qquad r>s.
\]

Let $d_0$ be the rank modulo three of a Gram matrix of $K$, let $D$ be the primitive twisted defect, and put $W=V_L^{\operatorname{orb}(g)}$. Then

\[
\boxed{d_0=0,\quad D=3
\quad\Longrightarrow\quad24\mid\dim(V_L^{\operatorname{orb}(g)})_n.}
\tag{1}
\]

Together with [the primitive-sector sum theorem](order-nine-primitive-sum.md), this proves the conclusion for $r>s$, $d_0=0$, and every $D\ge3$. The argument does not require $h=0$ or a conformal-weight cutoff.

## Common series and trace

Put $R=\mathbb Z_{(3)}$ and $v=9h\in K$. Since $d_0=0$,

\[
B(K,K)\subset3\mathbb Z,
\qquad 3h=v/3\in K^*.
\tag{2}
\]

Let $S$ be any rational self-adjoint operator commuting with $\nu$ and preserving $L\otimes R$. Define

\[
q_S(x)=\tfrac12B(x,Sx),\qquad
t_i(S)=\operatorname{Tr}(S|_{V_i}),\quad i=1,3,9,
\]

where $V_i$ is the rational $\Phi_i$ constituent. Then

\[
t_i(S)\in R,\qquad t_9(S)\in3R,
\qquad q_S(v)\in3R.
\tag{3}
\]

The first two assertions follow from the stable constituent lattices and the field-trace calculation in [the preceding note](order-nine-primitive-sum.md#integral-operator-and-cyclotomic-trace). The last follows from (2).

As proved in [its common-character argument](order-nine-primitive-sum.md#common-primitive-character), the six primitive momentum cosets $K^*-ah$, $a\in(\mathbb Z/9)^\times$, agree up to sign. Both their ordinary and $q_S$-weighted theta series are therefore common:

\[
\Theta=\sum_{\beta\in K^*-h}q^{Q(\beta)},\qquad
\Theta_S=\sum_{\beta\in K^*-h}q_S(\beta)q^{Q(\beta)}.
\tag{4}
\]

Their uninserted oscillator product $\mathcal F$ and oscillator minimum $\rho_{\mathrm{osc}}$ are common as well. Put

\[
H_0=q^{\rho_{\mathrm{osc}}-n}\mathcal F\Theta,
\qquad B_0=\operatorname{CT}H_0\in\mathbb Z.
\tag{5}
\]

Thus $3H_0$ is each uninserted primitive twisted character. The series $H_0$ has integral coefficients because it counts momenta and oscillator monomials, with the common defect factor removed. All series below may have fractional exponents and finitely many negative exponents; congruences are coefficientwise.

## Exact primitive residue

Set $x=q^{1/9}$ and $\mathcal L(y)=\sum_{m\ge1}\sigma_1(m)y^m$. Let $\mathcal E_a$ be the ordinary oscillator insertion ratio for the quadratic state $a_S$ in the $g^a$-twisted module. Summing over the six primitive powers gives

\[
\begin{aligned}
\sum_a\mathcal E_a
={}&6t_1(S)\mathcal L(q)
+t_3(S)\bigl(\mathcal L(x^3)-3\mathcal L(x^9)\bigr)\\
&+\frac{t_9(S)}9
\bigl(\mathcal L(x)-3\mathcal L(x^3)\bigr).
\end{aligned}
\tag{6}
\]

For a third-root eigenvalue, primitive powers visit each nonzero third-root frequency three times; for a ninth-root eigenvalue they visit each primitive ninth-root frequency once. This gives (6) by summing the frequency-weighted geometric series. Equation (3) shows that multiplication by $D=3$ makes (6) integral over $R$.

The vacuum anomalies have the exact sum

\[
\sum_a\delta_a(S)=\frac{t_3(S)}3+
\frac{7t_9(S)}{27},
\tag{7}
\]

as established by the six-angle calculation in [the primitive-sector sum](order-nine-primitive-sum.md#primitive-insertion-sum). Multiplication by $D=3$ leaves vacuum residue $7t_9(S)/9$ modulo $R$.

For the momentum residue, let $\pi_K=\frac19\sum_{j=0}^8\nu^j$. Unimodularity gives $K^*=\pi_KL$, so any momentum in (4) is $\beta=\pi_K\lambda-v/9$ for some $\lambda\in L$. Commutation and self-adjointness give

\[
18q_S(\beta)
=\sum_{j=0}^8 B(\lambda,S\nu^j\lambda)
-2B(\lambda,Sv)+\frac{2q_S(v)}9.
\tag{8}
\]

The first two terms belong to $R$. The six equal momentum contributions have multiplicity $6D=18$, so (8) proves

\[
18\Theta_S\equiv\frac{2q_S(v)}9\Theta\pmod R.
\tag{9}
\]

Let $A_a$ denote the ordinary inserted character in the primitive twist $g^a$. Equations (6)–(9), with the common factor (5), give the full series congruence

\[
\boxed{\sum_a A_a
\equiv H_0\frac{2q_S(v)+7t_9(S)}9\pmod R.}
\tag{10}
\]

Define the $R$-linear functional

\[
\ell_v(S)=\frac{2q_S(v)+t_9(S)}3\in R.
\tag{11}
\]

Since $t_9(S)\in3R$, (10) is equivalently $\sum_a A_a\equiv H_0\ell_v(S)/3\pmod R$. In particular the critical residue is $B_0\ell_v(S)/3$. The proof will kill this functional exactly; no divisibility assumption on $B_0$ is needed.

For primitive twists, every integer-weight state is in the canonical selected constituent. Thus coefficient extraction in (10) is the sum of the six actual selected critical insertion traces, without a projection denominator. This is the canonical type-zero convention already checked in the preceding note.

## Shift-independent correction

The complete $\mathbb Z_3[C_9]$ lattice classification, recorded with its primary sources in [the local trace note](order-nine-fixed-trace.md#indecomposable-input), has the following useful property: every indecomposable has primitive ninth-cyclotomic multiplicity zero or one. Since $\nu$ has exact order nine, at least one indecomposable summand of $L\otimes\mathbb Z_3$ has multiplicity one.

Let $P$ be the integral commuting projection onto such a summand, with rational profile $(r_i,s_i,1)$, and form

\[
T_3=\frac12\left((\nu-1)P+\bigl((\nu-1)P\bigr)^*\right).
\tag{12}
\]

The perfect lattice form makes the adjoint integral at three. Hence $T_3$ is integral, self-adjoint, and commuting. It annihilates $V_1$: the original operator does, and the rational cyclotomic constituents are orthogonal, so its adjoint does too. Symmetrization preserves constituent traces. The traces of $\nu$ on one $\Phi_3$ and one $\Phi_9$ constituent are $-1$ and $0$, respectively. Therefore

\[
\operatorname{Tr}T_3=-3s_i-6\in3\mathbb Z_3,
\qquad t_9(T_3)=-6.
\tag{13}
\]

Replace $T_3$ by a rational operator $T$ preserving these exact conditions. This uses the established rational-realization argument: self-adjointness, commutation, annihilation of $V_1$, and the two trace values in (13) are rational linear equations. Their affine solution space has the displayed three-adic point, hence has dense rational points. A sufficiently close rational point preserves integrality at three. Consequently

\[
T(L\otimes R)\subset L\otimes R,
\quad T|_{V_1}=0,
\quad\operatorname{Tr}T=-3s_i-6,
\quad t_9(T)=-6.
\tag{14}
\]

In particular $q_T(v)=0$ for every fixed shift, and

\[
\ell_v(T)=-2.
\tag{15}
\]

Now $r>s$ supplies a rational integral commuting self-adjoint operator $S_0$ of unit trace by [the local trace theorem](order-nine-fixed-trace.md#result). Set

\[
S=S_0+\frac{\ell_v(S_0)}2T.
\tag{16}
\]

The coefficient belongs to $R$. Equations (14)–(15) give

\[
\ell_v(S)=0,
\qquad\operatorname{Tr}S\equiv\operatorname{Tr}S_0\pmod{3R}.
\tag{17}
\]

Thus $S$ retains unit trace, and (10) has integral coefficients. This constructs the required operator for every actual fixed shift; the correction does not depend on a special value of $B_0$.

## Cube sector and conclusion

Write $A_K\cong(\mathbb Z/3)^{a_1}\oplus(\mathbb Z/9)^b$. Since $d_0=0$, $a_1+b=r$. With primitive defect exponent $e=1$, the cube fixed-dimension formula is

\[
k=t-b=2e+(r-s)=r-s+2\ge5,
\tag{18}
\]

because the rank identity forces $r-s$ to be a positive multiple of three.

For the operator (16), all cube momentum and oscillator insertion eigenvalues have denominator at most three, and the cube anomaly has the same bound. This is the explicit averaging calculation in [the preceding cube-sector proof](order-nine-primitive-sum.md#cube-sector-and-conclusion); it applies to every integral commuting self-adjoint $S$ under (2). The selected finite defect multiplicity is divisible by $3^{\lceil k/2\rceil-1}\ge9$. Nonfixed momentum orbits retain the full cube defect, at least $3^{\lceil k/2\rceil}\ge27$. Both selected cube critical traces are therefore integral in the appropriate integral closure of $R$.

The untwisted invariant insertion trace is integral by its stable integral lattice. Together with (10) and (17), this makes the total critical insertion trace integral. The quadratic primary identity gives

\[
\operatorname{Tr}_{W_n}o(a_S)
=\frac{\operatorname{Tr}S}{24}\dim W_n.
\tag{19}
\]

Its right side is rational, so integrality in the algebraic extension descends to $R$. Unit trace now implies $3\mid\dim W_n$. Combining this with the established divisor eight proves (1).

## Scope and review

Together with [the smaller-defect shift theorem](order-nine-small-defect-shift.md) and [the primitive-sector sum theorem](order-nine-primitive-sum.md), the only $r>s$, $D\ge3$ case not covered by these criteria is $D=3$, $d_0=2$, and $3h\notin K^*$. Some such parameters may be covered by other previously established tests. Defect one and the balanced trace-divisible cases are not settled by this note.

The author, supervising literature agent, shifted-quadratic author, two independent local reviewers, and research lead passed the complete saved note and its dependencies, including the primitive residue, indecomposable correction, rational realization, cube bound, and scope. A separate source check reopened the completed-three-adic classification and verified the multiplicity-one input. Review found one notation omission, corrected by defining $W$ in the result statement. Final review status: **PASS**. These are exact algebraic arguments; no numerical certificate is needed.
