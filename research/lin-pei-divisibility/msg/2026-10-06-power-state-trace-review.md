# Power-state zero-mode trace review

Author: Lacia, independent algebra reviewer. Date: 2026-10-06. Scope: the bounded question in [the local-model message](root-local-model-next-question-2026-10-06.md), using the proved [local conformal model](../work/local-conformal-model.md). No canonical file is changed.

The proposed quadratic identity and trace congruence are correct. The cubic power also has an integral divided zero-mode operator and an exact trace recurrence. Neither calculation makes the divided operator's trace vanish at its prime. The universal vacuum example below demonstrates this limitation using actual vertex multiplication, without making a claim about the fixed strongly rational holomorphic class.

## Convention

Work first in characteristic zero with a nonnegatively integer-graded conformal vertex algebra and finite-dimensional grades. Put \(H=L_0\), \(d_s=\dim V_s\), and \(d_s=0\) for \(s<0\). For a homogeneous state \(a\), write \(o(a)=a_{\operatorname{wt}(a)-1}\). All displayed operator sums are finite on each fixed grade.

Write

\[
Q_2=o(L_{-2}^2\mathbf1),\qquad
Q_3=o(L_{-2}^3\mathbf1),\qquad
S_m=L_{-m}L_m\quad(m\ge1),
\]

and

\[
\kappa_m=\frac{c(m^3-m)}{12}.
\]

At \(c=24n\), \(\kappa_m=2n(m^3-m)\) is an even integer.

## Quadratic operation

The normal product \(Y(L_{-2}^2\mathbf1,z)={:}L(z)L(z){:}\) gives

\[
\begin{aligned}
Q_2
&=\sum_{m\le-2}L_mL_{-m}
  +\sum_{m\ge-1}L_{-m}L_m\\
&=H^2+2H+2\sum_{m\ge1}S_m.
\end{aligned}
\tag{1}
\]

The boundary term is \(L_1L_{-1}=L_{-1}L_1+2H\). Also \(L_{-4}\mathbf1=\frac12L_{-1}^2\omega\), so

\[
o(L_{-4}\mathbf1)=3H.
\]

Consequently, for \(\xi_2=L_{-2}^2\mathbf1-L_{-4}\mathbf1\),

\[
\boxed{
o(\xi_2)=H^2-H+2\sum_{m\ge1}S_m,
\qquad
B_2:=\frac{o(\xi_2)}2
=\binom H2+\sum_{m\ge1}S_m.
}
\tag{2}
\]

The right-hand side preserves the local model. More generally, it preserves any integrally graded Virasoro-stable lattice, since \(\binom H2\) acts on grade \(s\) by the integer \(\binom s2\).

To compute the trace, let \(t_m(s)=\operatorname{Tr}_{V_s}S_m\). Cyclicity for the maps between \(V_s\) and \(V_{s-m}\), followed by the Virasoro commutator, gives

\[
t_m(s)
=t_m(s-m)+\bigl(2m(s-m)+\kappa_m\bigr)d_{s-m}.
\]

Iterating,

\[
\boxed{
t_m(s)=
\sum_{\substack{r\ge1\\s-rm\ge0}}
\bigl(2m(s-rm)+\kappa_m\bigr)d_{s-rm}.
}
\tag{3}
\]

Every summand is even when \(c=24n\). Thus

\[
\boxed{
\operatorname{Tr}_{V_s}B_2
\equiv\binom s2d_s\pmod2,
\qquad
\operatorname{Tr}_{V_n}B_2
\equiv\binom n2d_n\pmod2.
}
\tag{4}
\]

This identifies the trace; it supplies no reason for that trace to be zero. Its scalar coefficient is odd exactly when \(n\equiv2,3\pmod4\). Even an additional vanishing theorem for this particular trace would therefore require attention to the parameter class and would not by itself give the full odd-\(n\) four-divisibility statement.

## Cubic operation

Define

\[
\mathcal T=
\sum_{a,b\ge1}
\left(
L_{-a}L_{-b}L_{a+b}
+L_{-(a+b)}L_aL_b
\right).
\]

Exact normal ordering gives

\[
\boxed{
Q_3
=H(H+2)(H+4)
+3\sum_{m\ge1}(2H-m+4)S_m
+3\mathcal T.
}
\tag{5}
\]

Here is a derivation that keeps the normal-order boundary explicit. Let

\[
U(z)=Y(L_{-2}^2\mathbf1,z)
=\sum_{k\in\mathbb Z}U_kz^{-k-4},
\]

so \(U_0=Q_2\), and set

\[
R_k=\sum_{r<0}L_rL_{k-r}
+\sum_{r\ge0}L_{k-r}L_r.
\]

Moving the \(r=-1\) term across the normal-order boundary gives

\[
U_k=R_k+(k+2)L_k.
\]

The same boundary shift for \({:}L(z)U(z){:}\), using \([U_1,L_{-1}]=4U_0\), gives

\[
Q_3=\sum_{a<0}L_aU_{-a}
+\sum_{a\ge0}U_{-a}L_a+4U_0.
\]

After substitution, the cubic terms

\[
C=\sum_{a<0}L_aR_{-a}
+\sum_{a\ge0}R_{-a}L_a
\]

sort by the signs of their mode indices to

\[
C=H^3+\sum_{m\ge1}(6H-3m)S_m+3\mathcal T.
\]

The remaining terms are \(6H^2+8H+12\sum_mS_m\), proving (5). This formula and its boundary coefficient received an independent algebra check.

In particular,

\[
\boxed{
B_3:=\frac{Q_3}{3}
=\frac{H(H+2)(H+4)}3
+\sum_{m\ge1}(2H-m+4)S_m+\mathcal T
}
\tag{6}
\]

preserves the local model. The scalar is integral on every integer grade, since

\[
\frac{s(s+2)(s+4)}3
=2\binom s3+6\binom s2+5s\in\mathbb Z.
\]

Thus this is again operator integrality already available on an integrally graded Virasoro-stable lattice.

## Cubic trace recurrence

For a fully explicit trace formula, put

\[
\tau_2(s)=\operatorname{Tr}_{V_s}Q_2
=(s^2+2s)d_s+2\sum_{m\ge1}t_m(s),
\]

\[
\alpha_m=2(c+8)\binom{m+1}{3}-6m,
\qquad
\beta_m=3c\left(\binom{m+1}{5}+\binom{m+3}{5}\right).
\]

Then

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{V_s}Q_3
={}&(s+4)\tau_2(s)\\
&+\sum_{\substack{m,r\ge1\\t=s-rm\ge0}}
\left(8m\,\tau_2(t)+\alpha_m t\,d_t+\beta_m d_t\right).
\end{aligned}
}
\tag{7}
\]

Equations (3) and (7) express the cubic trace entirely in terms of \(c\) and the graded dimensions. Dividing (7) by three gives the exact trace of \(B_3\); operator formula (6) proves this quotient is integral.

For verification, the Virasoro action on \(u=L_{-2}^2\mathbf1\) is

\[
L_1u=3L_{-3}\mathbf1,\qquad
L_2u=(c+8)\omega,\qquad
L_3u=0,\qquad
L_4u=3c\mathbf1,
\]

with higher positive modes zero. The mode commutator formula therefore gives

\[
\begin{aligned}
[L_m,U_{-m}]
={}&4mQ_2
+\left((c+8)\binom{m+1}{3}
-6\binom{m+1}{2}\right)H
+3c\binom{m+1}{5},\\
[U_m,L_{-m}]
={}&4mQ_2
+\left((c+8)\binom{m+1}{3}
+6\binom m2\right)H
+3c\binom{m+3}{5}.
\end{aligned}
\]

Finally,

\[
Q_3=(H+4)Q_2
+\sum_{m\ge1}\bigl(L_{-m}U_m+U_{-m}L_m\bigr).
\]

Apply the same rectangular-trace recurrence used in (3), now to the two summands for each \(m\). Adding the displayed commutators gives \(8mQ_2+\alpha_mH+\beta_m\), which proves (7).

## Scope

Operator divisibility does not establish that \(\xi_2/2\) or \(L_{-2}^3\mathbf1/3\) belongs to the state lattice. No such membership claim is made. It also does not make the divided operator a commutator, nilpotent operator, or operator with zero trace after reduction.

There is a small actual-vertex-algebra test of this last distinction. The universal vacuum Virasoro module has \(V_2=K\omega\), with

\[
S_2\omega=\frac c2\omega,\qquad
S_m\omega=0\quad(m\ne2),\qquad
\mathcal T\omega=0.
\]

Consequently,

\[
B_2|_{V_2}=1+\frac c2,\qquad
B_3|_{V_2}=16+3c.
\tag{8}
\]

At the integer specialization \(c=48\), \(n=2\), these are \(25\) and \(160\). Their traces are nonzero modulo two and three respectively, on the one-dimensional critical grade. This example has actual Virasoro vertex multiplication; it is not a strongly rational holomorphic VOA and is not a counterexample to the fixed conjecture.

The reviewed power-state operations therefore expose integral divided operators and exact trace functionals, but supply no trace-vanishing mechanism. A further argument must use additional structure of the generic strongly rational holomorphic VOA or additional multiplication data beyond these universal Virasoro power-state identities.
