# Aggregate ground relation and the adjoint cap

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fourteenth batch. This focused note derives the two charge directions and the original coevaluation seam for the [charged opposite-cap aggregate](charged-opposite-cap.md). It does not retest the accepted fieldwise lattice obstruction. The derivations are author work awaiting independent review.

The new conclusion is limited but concrete: the first reverse ground contact has the same residue coefficient as the forward contact; BPZ transports the level-two relation without an odd sign; and a literal paired level-two descendant block has an original reciprocal-three Gram coefficient even after its translation row is retained. Thus neither charge reversal nor the factor twelve in the coevaluation seam proves that the aggregate antipodal mark vanishes. No nonzero full aggregate scalar is asserted.

## The complete reverse contact

Write \(x_j=h_{-j}\), with \([h_j,h_{-j}]=12j\). For a Heisenberg-ground vector of charge \(q\), the actual integral ground relation is

\[
G_m(q)b=12L_{-m}b-qx_mb-\frac12\sum_{i=1}^{m-1}x_ix_{m-i}b
=12L^C_{-m}b.
\tag{1}
\]

The last equality is an identity over the fraction field, not a new integral splitting. The first expression belongs to the original creation closure. It is ground because the positive Heisenberg modes cancel term by term.

Let the two dressed inserted fields have common charge \(a\in\{-4,4\}\), and retain their actual product \(O\), scale selection, cocycle, and fixed evaluator in \(\mathcal E_a\). Put

\[
\Phi_a=\mathcal E_a(O),\qquad
\Psi^a_j(b)=\mathcal E_a(p_j^-Ob),\qquad
\Psi^a_{i,j}(b)=\mathcal E_a(p_i^-p_j^-Ob),
\quad p_j^-=s^{-j}(t^{-j}+1).
\]

The exact current commutator is

\[
x_j^{\mathrm{out}}O-Ox_j^{\mathrm{in}}=a p_j^-O.
\tag{2}
\]

Move every creator in (1) through \(O\), then pass to the actual target creation quotient \(q_{\mathrm{out}}\). This gives

\[
\boxed{
q_{\mathrm{out}}\Phi_a(G_m(q)b)
=12q_{\mathrm{out}}\Phi_a(L_{-m}b)
 +qa\,q_{\mathrm{out}}\Psi^a_m(b)
 -\frac{a^2}{2}\sum_{i=1}^{m-1}q_{\mathrm{out}}\Psi^a_{i,m-i}(b).
}
\tag{3}
\]

The forward pair has \((q,a)=(1,-4)\), giving coefficients \(-4,-8\). The reverse pair has \((q,a)=(-7,4)\), giving coefficients \(-28,-8\). In particular, the reverse integral ground mark is

\[
G_2(-7)c=12L_{-2}c+7x_2c-\frac12x_1^2c.
\tag{4}
\]

The original reverse scale density is \(r^{2D+2}\varepsilon_+^{-1}u^3(u-1)^{2D-4}\), whereas the forward density is \(s^{2D-2}\varepsilon_-^{-1}t(t-1)^{2D-4}\). Equation (3) keeps these different grade selections.

Since \(I(f)\equiv f(-1)\pmod3\), the complete contact in either direction has zero first residue for odd \(m\). For even \(m\), the coefficient of its own retained antipodal product is \(-m s^{-m}\) modulo three. Indeed, the linear contact contributes \(-2\), and the \(m/2-1\) even quadratic summands each contribute \(4\), so the total is \(2m-6\equiv-m\). In degree two,

\[
\boxed{
q_{\mathrm{out}}\Phi_a(G_2(q)b)
\equiv-q_{\mathrm{out}}\Psi^a_2(b)\pmod3
}
\tag{5}
\]

in both actual directions. This is equality of the algebraic contact coefficients; the two actual fields, kernels, and cocycles have not been identified. There is no opposite-sign cancellation supplied merely by replacing the charged fields by their paired opposite fields.

## The original coevaluation seam

Put \(H_x(e)=M_x[e]\), and let

\[
\Omega_x(e)\in H_x(e)\otimes H_{-x}(e)
\]

be the original graded coevaluation over the fraction field. Thus every inverse entry of the actual Gram matrix is part of \(\Omega_x(e)\). BPZ gives \((L^C_{-m})^t=L^C_m\), and hence the exact identity

\[
\boxed{
(G_m(q)\otimes1)\Omega_x(e-m)
=12(1\otimes L^C_m)\Omega_x(e).
}
\tag{6}
\]

The full-VOA formula has the same result. Namely, \(h_j^t=-h_{-j}\), so

\[
G_m(q)^t=12L_m+qh_m-\frac12\sum_{i=1}^{m-1}h_i h_{m-i},
\]

which restricts to \(12L_m^C\) on the contragredient ground space. In particular, level two has positive BPZ parity. Equation (6) changes the two outer grades from \((e-m,e-m)\) to \((e,e-m)\); it is a two-ended tensor identity, not a scalar trace vanishing statement.

Retain the full original charged cap. In arbitrary bases of \(U=M_8[d]\) and its opposite \(V=M_4[d]\), with pairing matrix \(G_U\), the complete return is

\[
R_1(e)=\sum_{i,j,k,l}(G_U^{-1})^{ik}(G_U^{-1})^{jl}
B_{kl}(e)A_{ij}(e).
\tag{7}
\]

The symmetric-square version of (7) has the original off-diagonal factor two. Applying (6) gives

\[
\boxed{
\sum_{i,j,k,l}(G_U^{-1})^{ik}(G_U^{-1})^{jl}
(B_{kl}(e)A_{ij}(e)G_m(q)\otimes1)\Omega_1(e-m)
=12(R_1(e)\otimes L_m^C)\Omega_1(e).
}
\tag{8}
\]

The analogous formula for \(R_5(e)\) uses its own reverse source relation. Both lower-grade and selected-grade Gram coefficients are retained. The right side of (8) is a multiple of three in a specified integral tensor lattice only if its factor after twelve is integral in that same lattice. The original cap conductor cannot be omitted from this implication.

BPZ also does not identify the physical reverse map with the transpose of the forward map. The transpose of \(A:M_1\to M_5\) acts on \(M_7\to M_{11}\), while the opposite charged map \(B\) acts on \(M_5\to M_1\). Passing between these requires the actual charged evaluation and its other tensor legs, not an assumed Hermitian adjoint or an unprovided charge-conjugation symmetry.

## A retained level-two Gram coefficient

Here is an explicit cost in (8), rather than an unspecified possible denominator. Set

\[
c=24n-1,\qquad e=E=\frac c{24},\qquad h=e-2=n-\frac{49}{24}.
\]

Suppose an actual pair of Virasoro-primary lower spaces \(P_x(h),P_{-x}(h)\) is present, with its original nondegenerate restricted pairing \(G_P\). The statement is conditional on that space; its existence at this grade is not inferred from \(C[1]=0\).

On a paired primary \(b,b'\), the ordinary Virasoro level-two Gram matrix in the rows \(L^C_{-2}b,(L^C_{-1})^2b\) is

\[
\begin{pmatrix}
\kappa&6h\\
6h&4h(2h+1)
\end{pmatrix}G_P,
\qquad
\kappa=4h+\frac c2=16n-\frac{26}{3}.
\tag{9}
\]

Thus the original marked descendant \(w_2=12L^C_{-2}b\) has paired Gram scalar

\[
144\kappa=96(24n-13),\qquad v_3(144\kappa)=1.
\tag{10}
\]

The corresponding positive-mode return is already a three-unit:

\[
L^C_2w_2=12\kappa b=8(24n-13)b.
\tag{11}
\]

The current-free hypothesis does not remove this stress/central contact.

Retain the translation row rather than projecting it away. The literal integral vector

\[
w_{11}=\frac12G_1(q)^2b=72(L^C_{-1})^2b
\]

lies in the same creation closure: in physical modes it is

\[
w_{11}=72L_{-1}^2b-12q x_1L_{-1}b-6q x_2b+\frac{q^2}{2}x_1^2b.
\tag{12}
\]

The actual quasiprimary combination is

\[
\begin{aligned}
Q_2b&=\left(L^C_{-2}-\frac{3}{2(2h+1)}(L^C_{-1})^2\right)b,\\
w_Q&=12Q_2b
=w_2-\frac{3}{24n-37}w_{11}.
\end{aligned}
\tag{13}
\]

The denominator \(24n-37\) is a three-unit. This is an integral combination of the actual two ground marks and includes the complete level-two translation row. It is orthogonal to that row, and its paired Gram is

\[
\boxed{
\langle w_Q,w_Q'\rangle
=144\kappa_QG_P,
\qquad
\kappa_Q=\kappa-\frac{9h}{2h+1},
\qquad
v_3(144\kappa_Q)=1.
}
\tag{14}
\]

Indeed, \(v_3(\kappa)=-1\), while \(h/(2h+1)\) is a three-unit, so the correction has valuation two and cannot cancel the leading term. Equation (13) also shows that the modulo-three marked contact of \(w_Q\) is exactly that of \(w_2\): its translation-row correction has an actual factor three before applying the established integral partial map.

Over the fraction field the nondegenerate span of these \(w_Q\) has an orthogonal complement. The component of the original selected coevaluation on that span is exactly

\[
\boxed{
\Omega_{Q_2}
=\frac1{144\kappa_Q}
\sum_{a,b}(G_P^{-1})^{ab}w_{Q,a}\otimes w'_{Q,b}.
}
\tag{15}
\]

The reciprocal-three scalar in (15) is dictated by the original physical pairing. It is not an optional normalization. This is the exact cost of the rational orthogonal component, not a claim that the full original ground lattice is nonunimodular: other original ground rows may mix integrally with this block, and their complementary coevaluation may cancel denominators in the total tensor. Proving a denominator in the full original coevaluation would require its actual lattice intersection and saturation. An enlargement or saturation of the ambient ground lattice must retain that conductor and the complementary coevaluation; it does not authorize dropping (15).

For example, its exact contribution to the original aggregate trace is

\[
\frac1{144\kappa_Q}
\sum_{i,j,k,l,a,b}
(G_U^{-1})^{ik}(G_U^{-1})^{jl}(G_P^{-1})^{ab}
\left\langle w'_{Q,b},B_{kl}(e)A_{ij}(e)w_{Q,a}\right\rangle.
\tag{16}
\]

The full trace also contains the entire orthogonal complement. Formula (16) is neither a proof of nonvanishing nor permission to drop that complement. It makes precise why a naive BPZ factor-of-twelve argument is insufficient even after retaining the translation contact.

## The actual graded trace identity

A scalar contraction of the grade-two seam necessarily retains an additional lowering map. For any actual graded return \(R(e)\), put \(J=L^C_{-2}\), \(D=L^C_2\), and

\[
W(e)=R(e)J-JR(e-2).
\]

Finite rectangular trace cyclicity gives the exact relation

\[
\boxed{
\operatorname{Tr}_{H(e-2)}(DW(e))
=\operatorname{Tr}_{H(e)}(JD R(e))
-\operatorname{Tr}_{H(e-2)}(JD R(e-2))
-\kappa\operatorname{Tr}_{H(e-2)}R(e-2).
}
\tag{17}
\]

The last term is the actual Virasoro commutator \(DJ-JD=4L_0+c/2\) evaluated at grade \(e-2\). For the charged aggregate,

\[
W_1(e)=\sum_{i,j,k,l}(G_U^{-1})^{ik}(G_U^{-1})^{jl}
\left[B_{kl}(e)\bigl(A_{ij}(e)J-JA_{ij}(e-2)\bigr)
 +\bigl(B_{kl}(e)J-JB_{kl}(e-2)\bigr)A_{ij}(e-2)\right].
\tag{18}
\]

Thus both endpoint Ward defects, their original caps, the lower-grade return, and the central contact are present. There is no general trace-of-a-commutator zero here at one selected grade. Summing (17) through a grade range merely telescopes its first two terms and retains the actual range boundary and the weighted lower-grade sum. Neither \(C[1]=0\) nor Möbius covariance removes the \(L_{\pm2}\) defects in (18).

## Scope

Equations (3), (8), and (17) are exact identities for the actual fields and their original pairings; they do not assume a fieldwise integral extension. Equations (9)–(16) apply when the stated paired lower primary space is present and exhibit its literal cap cost without claiming the whole aggregate is nonzero.

The original source and target torsion, cap conductor, scale-circle Bockstein, two Hodge factors of valuation \(3/4\), and inverse quantum elliptic phase remain. No integral primitive or aggregate annihilation has been constructed. A successful cancellation must evaluate the full Gram-weighted expression, including the paired Ward defects and complementary cap in (16)–(18), or use a genuinely additional relation beyond \(C[1]=0\).
