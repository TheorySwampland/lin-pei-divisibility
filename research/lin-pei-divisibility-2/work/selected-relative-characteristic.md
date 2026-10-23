# Selected characteristic defect with zero vacuum action

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full. The full ordinary quarter-Ward lift is unavailable by the [actual weight-four obstruction](ordinary-dyadic-ward-obstruction.md). This note instead normalizes the actual integral divided-coordinate defect at its vacuum and computes its entire characteristic determinant modulo four on the original free state lattice.

The resulting operator kills the vacuum and has image in the original ideal \(I_4\), but on every odd free grade it is invertible modulo four. Its first two exterior traces modulo two recover the full critical quarter-phase, including the rank carry. This supplies a concrete selected characteristic target without imposing the false full Ward lift. It does not prove that target vanishes.

## The actual relative operator

Retain the odd-\(n\) conformal-line setting over a DVR \(R\) above two:

\[
A\subseteq L=L^\#\subseteq U=A^\#,
\qquad I_4=A\cap4U,
\qquad \nu=n/12,
\qquad P=A_n.
\tag{1}
\]

Write \(H=L_0\), \(e=L_{-2}\), \(f=L_2\), and \(M=ef\). The [actual divided-coordinate calculation](dyadic-selected-lifting.md#an-actual-divided-commutator-carries-the-full-quarter-phase) constructed the integral operator

\[
\mathcal K
=(2H+6n+3)M+3H^2+(24n+6)H+18n(2n-1)I.
\tag{2}
\]

Its vacuum scalar is

\[
k_0=18n(2n-1)\equiv2\pmod{4R}.
\]

Remove exactly that scalar and define

\[
\boxed{
\mathcal K^\circ=\mathcal K-k_0I
=(2H+6n+3)M+3H^2+(24n+6)H.
}
\tag{3}
\]

This is an actual integral balanced ordinary-mode word, with no division in a torsion quotient. It satisfies

\[
\boxed{
\mathcal K^\circ\mathbf1=0,
\qquad \mathcal K^\circ A\subseteq I_4.
}
\tag{4}
\]

Indeed, every ordinary Virasoro mode is zero on \(A/I_4\), while every summand of (3) contains such a mode. The vacuum assertion follows from \(H\mathbf1=f\mathbf1=0\). Thus (3) is a definite normalization of the operator, rather than a proposed invariant correction.

The scalar being removed has the same normalized linking value as the actual weight-four Ward obstruction. For \(a=u_2\), the earlier calculation gives

\[
B(a,a)-k_0=36n(n+1),
\qquad \nu\bigl(B(a,a)-k_0\bigr)\in R.
\tag{5}
\]

Equation (5) identifies the scalar values. It does not identify a chain-level subtraction of the ordinary Ward class, and no such subtraction is assumed below.

## The full rectangular determinant calculation

Let \(M_h=ef|_{A_h}\), with \(A_h=0\) for negative \(h\). Virasoro commutation gives

\[
fe|_{A_{h-2}}
=M_{h-2}+\bigl(4(h-2)+12n\bigr)I.
\tag{6}
\]

Apply the integral rectangular determinant identity to
\(e:A_{h-2}\to A_h\) and \(f:A_h\to A_{h-2}\):

\[
\begin{aligned}
\det(1-tM_h)
&=\det\!\left(1-t\left(M_{h-2}+
\bigl(4(h-2)+12n\bigr)I\right)\right)\\
&\equiv\det(1-tM_{h-2})\pmod{4R[t]}.
\end{aligned}
\tag{7}
\]

The initial operators \(M_0,M_1\) are zero. Repeatedly applying (7) proves the stronger version of the previous trace divisibility:

\[
\boxed{
\det(1-tM_h)\equiv1\pmod{4R[t]}
\quad\text{for every }h\ge0.
}
\tag{8}
\]

There is also operator nilpotence modulo four. Since \([f,e]=4H+12nI\), the operators \(e,f\) commute after reduction modulo four on the whole graded lattice. Consequently

\[
M_h^s\equiv e^sf^s|_{A_h}=0\pmod4
\qquad(2s>h).
\tag{9}
\]

The determinant assertion (8) uses (7), not just nilpotence. This distinction matters over \(R/4R\): a nilpotent matrix over a nonreduced ring need not have characteristic determinant equal to one.

On grade \(h\), formula (3) reads

\[
\mathcal K_h^\circ=a_hM_h+c_hI,
\qquad
a_h=2h+6n+3,
\qquad
c_h=3h^2+(24n+6)h.
\tag{10}
\]

The scalar satisfies

\[
c_h\equiv
\begin{cases}
0&h\text{ even},\\
1&h\text{ odd}
\end{cases}
\pmod4.
\tag{11}
\]

Factoring out \(1-tc_h\) in \(R[[t]]\), then using (8), proves the entire characteristic identity

\[
\boxed{
\det(1-t\mathcal K_h^\circ)
\equiv
\begin{cases}
1&h\text{ even},\\
(1-t)^{d_h}&h\text{ odd}
\end{cases}
\pmod{4R[t]},
\qquad d_h=\operatorname{rank}_R A_h.
}
\tag{12}
\]

Thus the vacuum normalization removes the even-grade characteristic contribution while retaining the entire odd-grade free rank. At the critical grade, (12) gives

\[
\det(1-t\mathcal K_n^\circ)\equiv(1-t)^{d_n},
\qquad
\det(1-t\mathcal K_n)\equiv(1+t)^{d_n}
\pmod4.
\tag{13}
\]

The second equality uses \(k_0\equiv2\). It strengthens the earlier linear trace formula while keeping the same free critical carrier.

## The selected quarter-phase survives the normalization

First consider the ordinary normalized trace. Equation (12) gives

\[
\nu\operatorname{Tr}_P\mathcal K_n^\circ
=\nu d_n\pmod R.
\tag{14}
\]

The unnormalized defect has \(\nu\operatorname{Tr}_P\mathcal K_n=-\nu d_n\). Their difference is the expected scalar contribution \(\nu k_0d_n\). If \(d_n\) is even, that difference is integral, and the full characteristic determinants in (13) agree modulo four:

\[
d_n\in2\mathbb Z
\quad\Longrightarrow\quad
(1+t)^{d_n}\equiv(1-t)^{d_n}\pmod4.
\tag{15}
\]

For all ranks, the first two characteristic coefficients after reduction modulo two give a direct two-bit detector. Put

\[
\overline P=P/2P,
\qquad T=\mathcal K_n^\circ\bmod2,
\qquad
q_1=\operatorname{Tr}_{\overline P}T,
\qquad
q_2=\operatorname{Tr}_{\wedge^2\overline P}(\wedge^2T).
\tag{16}
\]

These traces are formed on finite free \(R/2R\)-modules; no residue-field replacement or freeness of \(A/I_4\) is involved. Equation (12) proves

\[
\boxed{
q_1=d_n\bmod2,
\qquad q_2=\binom{d_n}{2}\bmod2.
}
\tag{17}
\]

In particular both traces belong to the distinguished copy of \(\mathbb F_2\) in \(R/2R\), even if \(R\) is ramified. Let \(\epsilon_i\in\{0,1\}\) be their integer representatives. The elementary binary identity

\[
d_n\equiv\epsilon_1+2\epsilon_2\pmod4
\]

therefore gives the original selected value exactly:

\[
\boxed{
\nu d_n
=\nu\bigl(\epsilon_1+2\epsilon_2\bigr)\pmod R.
}
\tag{18}
\]

This retains the whole quarter-phase without assuming that \(d_n\) is even. Since \(k_0\) is even, \(\mathcal K_n\) and \(\mathcal K_n^\circ\) induce exactly the same operator on \(\overline P\); thus both exterior traces are unchanged by the vacuum-scalar subtraction. In the residual branch \(d_n\equiv0\pmod2\), the sole remaining bit is

\[
\boxed{
q_2=d_n/2\bmod2,
\qquad
\nu d_n=2\nu\epsilon_2\pmod R.
}
\tag{19}
\]

The general characteristic/Witt mechanism is already discussed in [quadratic OPE descent](quadratic-ope-descent.md). The new content here is the explicit actual operator (3), its zero vacuum action, its ideal-valued image, and the full determinant computation (12). These identify that mechanism on this particular divided-coordinate relation without a hypothetical primitive.

## Why passing to the vacuum quotient loses the target

Equation (4) says the relative operator is zero on \(A/I_4\). Nevertheless, for odd \(h\), equations (9)–(11) show

\[
\mathcal K_h^\circ\equiv I+a_hM_h\pmod4,
\]

which is invertible on \(A_h/4A_h\): its inverse is the finite geometric polynomial in the nilpotent operator \(-a_hM_h\). In particular,

\[
\boxed{
\mathcal K_n^\circ\in\operatorname{Aut}_{R/4R}(P/4P),
\qquad
\mathcal K^\circ|_{A/I_4}=0.
}
\tag{20}
\]

Thus quotienting out an ideal-valued state or operator relation can remove the entire selected free carrier even after its vacuum scalar has been removed. The quotient \(A/I_4\) cannot compute (18).

Likewise, ordinary additive cyclic descent would discard the second bit. Over any characteristic-two field, the actual matrix commutator

\[
[E_{12},E_{21}]=I_2
\]

has ordinary trace zero but second exterior trace one. A proof that \(\mathcal K^\circ\) is a sum of additive commutators would therefore not suffice to kill (19). A comparison must preserve the characteristic operation, such as a compatible perfect-complex endomorphism homotopy, with its selected free carrier retained. No such homotopy is constructed here.

## The critical lattice excludes the simple fractional witness

There is a useful separation from the full Ward obstruction. Since the original critical row premise gives \(A_n\subseteq(I_4)_n\), one has

\[
(I_2)_n=(I_4)_n=A_n,
\qquad
\bigl(I_2/(I_4+2A)\bigr)_n=0,
\qquad
B(A_n,A_n)\subseteq4R.
\tag{21}
\]

The intermediate-elementary-divisor family of [ordinary fractional Ward witnesses](ordinary-dyadic-ward-obstruction.md#the-general-lattice-obstruction), when its two lattice vectors are both in critical weight \(n\), therefore has integral normalized vacuum value. In particular, the weight-four \(u_2\) witness cannot be transferred to critical weight by merely replacing its two vectors with critical ones. This does not exclude a relation using other grades or brackets of critical currents.

The remaining finite target is precise: annihilate the selected characteristic bits (16), or just the second bit after a separate parity argument, through an actual relation that preserves the original critical module and its characteristic operation. The universal ordinary Ward lift, a quotient by \(I_4\), and an additive commutator quotient are all too strong or lose the required value. No vanishing of (16), and hence no new Lin–Pei divisibility claim, is made.
