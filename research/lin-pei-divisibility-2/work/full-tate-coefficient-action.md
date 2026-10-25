# Full Tate coefficient action

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full for batch 33 from \(\mathtt{ad4ed3f}\). The two actual old stress currents in [the full Tate lift reduction](full-tate-stress-lift-reduction.md) have explicit marked actions on the vacuum, \(\omega\), \(T\omega\), and \(L_{-2}\omega\). Their first vacuum returns occur at sewing order two. The \(P\)-current has no vacuum return on \(\omega\) at any sewing order, whereas the \(V\)-current does. These calculations retain every nonvacuum output and use integral Hasse coefficients.

This is a coefficient-action calculation. It does not fill the retained current-bar cycle or divide out a sewing parameter, the allowed-label multiple, or a central-charge factor. The integrated and auxiliary free dual colors, raw translation-null labels, original old source, and root Tor kernel are unchanged.

## The actual current and its main expansion

Use the standing marked coefficient ring at a finite sewing truncation or coefficientwise over \(R[[Q]]\). Put

\[
\kappa=12n,\qquad \lambda\omega\in I,\qquad
a_P=J_{\lambda\omega}(P),\qquad a_V=J_{\lambda\omega}(V),
\]
\[
P=-DZ,\qquad V=\binom D2 Z-P,\qquad D=z\partial_z.
\tag{1}
\]

The allowed multiple \(\lambda\) is retained in every action. Both currents have only the old marked pole and are regular at the auxiliary mark. On a coefficient \(u\otimes\mathbf1\), their auxiliary action is therefore zero. The main action is computed in the original local coordinate \(s=z-1\).

The accepted integral Tate expansion is

\[
Z(z,Q)=\frac z{z-1}
-\sum_{r\ge1}\frac{Q^r}{1-Q^r}(z^r-z^{-r}).
\tag{2}
\]

Write \(q_r=Q^r/(1-Q^r)\). Direct differentiation of (2) gives

\[
\boxed{
zP=\frac{z^2}{(z-1)^2}
+\sum_{r\ge1}r q_r(z^{r+1}+z^{1-r}),
}
\tag{3}
\]
\[
\boxed{
zV=\frac{z^2}{(z-1)^3}
+\sum_{r\ge1}q_r
\left\{\binom r2z^{1-r}-\binom{r+1}2z^{r+1}\right\}.
}
\tag{4}
\]

In particular, (4) is an integral formula; it is not obtained by dividing an unspecified current by two. Formally \(zV=-D(zP)/2\), but the two displayed binomial coefficients establish its integrality before any such notation is used.

For \(j\ge0\), the regular Taylor coefficients in (3)–(4) are

\[
\begin{aligned}
[s^j]zP
&=\delta_{j0}
+\sum_{r\ge1}r q_r
\left\{\binom{r+1}{j}+\binom{1-r}{j}\right\},\\
[s^j]zV
&=\sum_{r\ge1}q_r
\left\{\binom r2\binom{1-r}{j}
-\binom{r+1}2\binom{r+1}{j}\right\}.
\end{aligned}
\tag{5}
\]

Generalized binomial coefficients at negative integers are integers. Hence every coefficient in (5) belongs to the actual integral sewing ring.

## The finite coefficient table

Set

\[
S_j=\sum_{r\ge1}\frac{r^jQ^r}{1-Q^r},\qquad
H_4=\frac{S_5-S_3}{24},\qquad
H_6=\frac{S_7-S_3}{120}.
\tag{6}
\]

The two quotients in (6) denote integral series. Indeed, their coefficient polynomials are

\[
\frac{r^3(r-1)(r+1)}{24},
\qquad
\frac{r^3(r-1)(r+1)(r^2+1)}{120}.
\tag{7}
\]

They are integer valued for every integer \(r\): the first numerator is divisible by \(8\) and \(3\), and the second is also divisible by \(5\). Equivalently, these integrality assertions follow directly from the \(s^4\) and \(s^5\) coefficients in (5). Thus (6) divides no state, current, or arbitrary coefficient by a nonunit.

Put \(zP=\sum_jp_js^j\) and \(zV=\sum_jv_js^j\). The complete table needed for inputs through weight four is

| \(j\) | \(p_j\) | \(v_j\) |
| --- | --- | --- |
| \(-3\) | \(0\) | \(1\) |
| \(-2\) | \(1\) | \(2\) |
| \(-1\) | \(2\) | \(1\) |
| \(0\) | \(1+2S_1\) | \(-S_1\) |
| \(1\) | \(2S_1\) | \(-S_1-S_3\) |
| \(2\) | \(S_3\) | \(-S_3\) |
| \(3\) | \(0\) | \(-4H_4\) |
| \(4\) | \(2H_4\) | \(H_4\) |
| \(5\) | \(-2H_4\) | \(-H_6\) |

Since \(\omega_j=L_{j-1}\), the actual main action is

\[
a_Pu=\lambda\sum_jp_jL_{j-1}u,\qquad
a_Vu=\lambda\sum_jv_jL_{j-1}u.
\tag{8}
\]

On the states below, every term beyond this finite table vanishes by conformal weight.

## The vacuum and conformal state

The pole parts in (3)–(4) give

\[
\boxed{
a_P\mathbf1=\lambda(T+2)\omega,\qquad
a_V\mathbf1=\lambda\bigl(T^{(2)}\omega+2T\omega+\omega\bigr).
}
\tag{9}
\]

Here \(T^{(2)}\omega=L_{-4}\mathbf1\) is the actual divided translate, already in the coefficient lattice. The regular terms annihilate the vacuum. Thus (9) has no sewing correction.

Using \(L_0\omega=2\omega\), \(L_1\omega=0\), and \(L_2\omega=\kappa\mathbf1\), formula (8) gives

\[
\boxed{
a_P\omega
=\lambda\left\{
L_{-3}\omega+2L_{-2}\omega
+(1+2S_1)T\omega+4S_1\omega
\right\},
}
\tag{10}
\]
\[
\boxed{
\begin{aligned}
a_V\omega=\lambda\{&
L_{-4}\omega+2L_{-3}\omega+L_{-2}\omega
-S_1T\omega\\
&-2(S_1+S_3)\omega-4\kappa H_4\mathbf1\}.
\end{aligned}
}
\tag{11}
\]

The absence of a scalar term in (10) is exact over the full Tate base: the coefficient \(p_3\) is identically zero in (5). In contrast, the scalar term in (11) is the actual central product multiplied by \(v_3=-4H_4\).

## The first translate

The necessary positive-mode identities are

\[
L_0T\omega=3T\omega,\quad
L_1T\omega=4\omega,\quad
L_2T\omega=0,\quad
L_3T\omega=4\kappa\mathbf1.
\tag{12}
\]

They follow directly from the Virasoro commutator and \(T=L_{-1}\). Substitution in (8) gives

\[
\boxed{
\begin{aligned}
a_P(T\omega)=\lambda\{&
L_{-3}T\omega+2L_{-2}T\omega
+(1+2S_1)T^2\omega\\
&+6S_1T\omega+4S_3\omega
+8\kappa H_4\mathbf1\},
\end{aligned}
}
\tag{13}
\]
\[
\boxed{
\begin{aligned}
a_V(T\omega)=\lambda\{&
L_{-4}T\omega+2L_{-3}T\omega+L_{-2}T\omega
-S_1T^2\omega\\
&-3(S_1+S_3)T\omega-4S_3\omega
+4\kappa H_4\mathbf1\}.
\end{aligned}
}
\tag{14}
\]

All negative-mode products in these formulas are retained as actual coefficient states.

## The quadratic conformal state

Put \(w=L_{-2}\omega\). Its positive-mode actions are

\[
\boxed{
L_0w=4w,\quad L_1w=3T\omega,\quad
L_2w=(8+2\kappa)\omega,\quad
L_3w=0,\quad L_4w=6\kappa\mathbf1.
}
\tag{15}
\]

For example, the two central contributions to \(L_2w\) are separate: one comes from \([L_2,L_{-2}]=4L_0+\kappa\), and one from \(L_{-2}L_2\omega=\kappa\omega\). Thus neither copy is omitted.

The complete actions are

\[
\boxed{
\begin{aligned}
a_Pw=\lambda\{&
L_{-3}w+2L_{-2}w+(1+2S_1)Tw
+8S_1w\\
&+3S_3T\omega-12\kappa H_4\mathbf1\},
\end{aligned}
}
\tag{16}
\]
\[
\boxed{
\begin{aligned}
a_Vw=\lambda\{&
L_{-4}w+2L_{-3}w+L_{-2}w-S_1Tw
-4(S_1+S_3)w\\
&-3S_3T\omega-8(\kappa+4)H_4\omega
-6\kappa H_6\mathbf1\}.
\end{aligned}
}
\tag{17}
\]

Equations (9)–(17) are polynomial in the actual central parameter \(\kappa\), with integral sewing coefficients. No inverse of \(\kappa\) or \(\lambda\) has been used.

## The selected coefficient and its return

Let \(K_0=T+L_0\). The selected coefficient in the current-bar reduction is \(K_0\omega=T\omega+2\omega\). Its full actions, with every nonvacuum output visible, are

\[
\boxed{
\begin{aligned}
a_P(K_0\omega)=\lambda\{&
L_{-3}K_0\omega+2L_{-2}K_0\omega
+(1+2S_1)T(K_0\omega)\\
&+6S_1T\omega+(8S_1+4S_3)\omega
+8\kappa H_4\mathbf1\},
\end{aligned}
}
\tag{18}
\]
\[
\boxed{
\begin{aligned}
a_V(K_0\omega)=\lambda\{&
L_{-4}K_0\omega+2L_{-3}K_0\omega+L_{-2}K_0\omega
-S_1T(K_0\omega)\\
&-3(S_1+S_3)T\omega-(4S_1+8S_3)\omega
-4\kappa H_4\mathbf1\}.
\end{aligned}
}
\tag{19}
\]

Writing \(\operatorname{vac}\) for the coefficient of the genuine vacuum, one therefore has

\[
\boxed{
\operatorname{vac}\bigl(a_P(K_0\omega)\bigr)=8\lambda\kappa H_4,\qquad
\operatorname{vac}\bigl(a_V(K_0\omega)\bigr)=-4\lambda\kappa H_4.
}
\tag{20}
\]

In particular,

\[
\boxed{
\operatorname{vac}\bigl((a_P+2a_V)(K_0\omega)\bigr)=0.
}
\tag{21}
\]

The current identity \(a_P+2a_V=-J_{\lambda\omega}(DP)\) follows from the actual Tate relation \(DP=-P-2V\). Equation (21) cancels precisely the displayed vacuum return. Its remaining coefficient state is the sum of the nonvacuum terms in (18) and twice those in (19); that state is not asserted to vanish.

Finally,

\[
H_4=Q^2u_4(Q),\qquad H_6=Q^2u_6(Q),
\qquad u_4(0)=u_6(0)=1.
\tag{22}
\]

This follows from (7): the \(r=1\) coefficient is zero and the \(r=2\) coefficient is one in each case. Thus the new returns vanish at the node, as required by the purely nonpositive nodal mode action, but are nonzero at positive sewing order. The factors \(u_4,u_6\) are units in the completed ring; \(Q^2\) is not. At finite truncation the same assertion holds modulo the specified sewing order, and the returns are zero when that order omits \(Q^2\).

Consequently these scalar returns cannot be cancelled as units in the original integral problem. Their factors \(Q^2\), \(\lambda\), and \(\kappa\) remain part of the actual relation. The formulas supply concrete pole-current coefficient data beyond the holomorphic-stress obstruction; a current-bar filler still has to account for every other state in (18)–(19) and preserve the prescribed source and cyclic comparison.

## The actual pole-return relation

The coefficient table gives a concrete current-bar identity. Take an actual integrated old dual label \(c\in C_2\), put \(k_g=J_{\epsilon c}(g)\), and retain \(e=E_d\), the vacuum pair \(\mathfrak v\), and \(\widehat u=u\otimes\mathbf1\). Write
\[
A_2(u;e,k)=u[e|k]-u[k|e]
\]
and define the actual coefficient state
\[
\begin{aligned}
W_V={}&L_{-4}\omega+2L_{-3}\omega+L_{-2}\omega
-S_1T\omega-2(S_1+S_3)\omega.
\end{aligned}
\tag{23}
\]
Equation (11) is \(a_V\omega=\lambda W_V-4\lambda\kappa H_4\mathbf1\).

The scalar current acts by zero, while \(k_g\) annihilates every main \(A\)-state and is regular on the auxiliary vacuum. Consequently the established six-term bar identity gives
\[
\boxed{
\begin{aligned}
4\lambda\kappa H_4 A_2(\mathfrak v;e,k_g)
={}&\lambda A_2(\widehat W_V;e,k_g)
+A_2(\widehat\omega;e,\mathscr G(a_V,k_g))\\
&-\beta\operatorname{Alt}_3(\widehat\omega;e,a_V,k_g).
\end{aligned}}
\tag{24}
\]
Here \(\mathscr G\) is the actual geometric adjoint from the full Tate stress reduction. In its raw OPE representative the additional term
\[
\lambda A_2(\widehat\omega;e,\mathcal N_c(Vg))
\tag{25}
\]
must also be retained on the right. The accepted unary comparison supplies its stated primitive; zero marked action alone does not erase it.

Thus (24) is a finite integral pole-current homotopy with an explicit vacuum return and explicit remaining coefficient and bracket terms. It works linearly on the actual free \(C\)-labels and preserves the original auxiliary vacuum. Its left side carries \(4\lambda\kappa H_4\), so it does not permit division by \(Q^2\), \(\lambda\), or \(\kappa\), and it is not a filling of the unscaled nonvacuum cycle.
