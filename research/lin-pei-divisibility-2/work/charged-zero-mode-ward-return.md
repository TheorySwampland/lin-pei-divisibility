# Charged zero-mode Ward return

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was reread in full for this continuation. This note applies an exact finite zero-mode Ward identity to the complete states in [the charge-averaged return](charged-average-state-return.md). The neutral Ward trace is zero, while the complete charge average retains one actual charge-two return. It is precisely the coefficient \(b_{N-1}\) of the antisymmetric part of the integral Casimir normal form.

The result permits a shorter state representative with the same conductor, provided that this residual coefficient is retained. An additional exact expression in the original selected kernels bounds the residual scalar under their weaker conductor premise, and removes its explicit charge-two top loop. No vanishing or extra divisibility of the remaining coefficient is proved.

## Finite commutator

Retain \(h=nm\), \(N=2h\), the actual magnetic extension \(A\), and

\[
\mathcal T=A\otimes A,\qquad
B=U\otimes U,\qquad
\mathcal M=P^+\otimes P^-,
\qquad r=1\otimes\sigma.
\]

Let \(x_I,y^I\) be the original invariant-form dual tensor-top bases, with \(z_I=Jx_I\). Their charges are \((1,-1)\), \((-1,1)\), and \((1,-1)\), respectively. All are primary of even weight \(N\). Set

\[
A_I=o(z_I),\qquad B_I=o(y^I),\qquad C_I=o(rz_I),
\qquad D_c=e_c\otimes\sigma.
\tag{1}
\]

These zero modes all preserve physical weight. The actual commutator identity gives

\[
\begin{aligned}
W_0&=\sum_{I,\ell=0}^{N-1}
\binom{N-1}{\ell}(z_I)_\ell y^I,
&
o(W_0)&=\sum_I[A_I,B_I],\\
W_2&=\sum_{I,\ell=0}^{N-1}
\binom{N-1}{\ell}(rz_I)_\ell y^I,
&
o(W_2)&=\sum_I[C_I,B_I].
\end{aligned}
\tag{2}
\]

The two states have charges \((0,0)\) and \((0,2)\). Every homogeneous component in (2) has weight between \(N\) and \(2N-1\).

Let \({}^*\) denote the adjoint for the actual invariant bilinear form on \(\mathcal T_N\). Primarity and even weight give

\[
A_I^*=A_I,\qquad B_I^*=B_I,\qquad C_I^*=C_I,
\qquad D_0^*=D_0.
\tag{3}
\]

Thus, for each \(I\),

\[
\operatorname{Tr}_{\mathcal T_N}D_0[A_I,B_I]
=-\operatorname{Tr}_{\mathcal T_N}D_0[A_I,B_I]=0.
\]

The last equality is in characteristic zero. It introduces no division by two into any state or lattice. Charge support then proves the exact neutral Ward identity

\[
\boxed{\operatorname{Tr}_{B_N}r\,o(W_0)=0.}
\tag{4}
\]

This argument keeps the complete original coevaluation and \(J\). It does not require an orthogonal basis, positivity, or a perfect integral form.

## Complete charge average

For \(R_j=g^j\otimes\sigma\), put \(q_j=\zeta_m^{-j}\). Covariance gives

\[
R_j^{-1}A_IR_j=q_jC_I,\qquad
R_j^{-1}C_IR_j=q_jA_I.
\]

Finite trace cyclicity therefore yields

\[
\begin{aligned}
\mathcal W
&=\frac1m\sum_{j,I}
\operatorname{Tr}_{\mathcal T_N}
R_j[A_I-q_jC_I,B_I]\\
&=\sum_I\operatorname{Tr}_{\mathcal T_N}
\bigl((D_0+D_2)A_IB_I-2D_1C_IB_I\bigr).
\end{aligned}
\tag{5}
\]

Equivalently, (2) and the exact charge support of the original comparison give

\[
\mathcal W
=\operatorname{Tr}_{B_N}r\,o(W_0)
-\operatorname{Tr}_{\mathcal M_N}r\,o(W_2)
=-\operatorname{Tr}_{\mathcal M_N}r\,o(W_2).
\tag{6}
\]

In particular, the complete Ward term is not supplied as a trace-null combination by (4).

Define the actual same-grade return space and scalars

\[
\begin{aligned}
K_2&=(U_{2,0}\otimes U)_N,\\
S_0&=\sum_I\operatorname{Tr}_{B_N}rA_IB_I,\\
S_2&=\sum_I\operatorname{Tr}_{K_2}rA_IB_I.
\end{aligned}
\tag{7}
\]

Here \(2\) is a magnetic charge modulo \(m\). The literal paths in the two traces are

\[
\begin{aligned}
B_N
&\xrightarrow{\,B_I\,}\overline{\mathcal M}_N
\xrightarrow{\,A_I\,}B_N
\xrightarrow{\,r\,}B_N,\\
K_2
&\xrightarrow{\,B_I\,}P^+_h\otimes P^+_h
\xrightarrow{\,A_I\,}K_2
\xrightarrow{\,r\,}K_2.
\end{aligned}
\tag{8}
\]

They are finite actual mode compositions. The middle spaces are tensor tops because their two nonzero charges have lowest weight \(h\) and the total physical weight is \(N=2h\).

Since \(rC_I=A_Ir\), cyclicity through \(B_N\), followed by (4), gives

\[
\begin{aligned}
\sum_I\operatorname{Tr}_{\mathcal M_N}rC_IB_I
&=\sum_I\operatorname{Tr}_{B_N}rB_IA_I
=S_0.
\end{aligned}
\tag{9}
\]

Likewise \(C_Ir=rA_I\), and cyclicity through \(K_2\) gives

\[
\sum_I\operatorname{Tr}_{\mathcal M_N}rB_IC_I
=\sum_I\operatorname{Tr}_{K_2}rA_IB_I=S_2.
\tag{10}
\]

Consequently the complete residual is

\[
\boxed{
\operatorname{Tr}_{\mathcal M_N}r\,o(W_2)=S_0-S_2,
\qquad
\mathcal W=S_2-S_0.}
\tag{11}
\]

The neutral return and the return through charge \((2,0)\) cannot be identified just by trace cyclicity. Equations (8)–(11) display the actual additional comparison required for complete Ward vanishing.

## Antisymmetric coefficient

For the full charge-two Casimir, write its homogeneous state of weight \(t\) as

\[
c_{Q,t}=\sum_I(rz_I)_{2N-t-1}y^I,
\qquad
H_Q^+(z)=\sum_{t\geq0}
\operatorname{Tr}_{\mathcal M_N}r\,o(c_{Q,t})\,z^t.
\tag{12}
\]

The coefficient needed below uses only the finite singular part. Use [the integral Casimir normal form](charged-integral-casimir-normal-form.md) to write

\[
w=\frac{z^2}{1+z},
\qquad
H_Q^+(z)=\mathcal A(w)+z\mathcal B(w),
\qquad
\mathcal B(w)=\sum_{a\geq0}b_aw^a.
\tag{13}
\]

Define the finite coefficient functional

\[
L_N(H)=[z^{2N-1}](1+z)^{N-1}H(z).
\tag{14}
\]

It annihilates every \(w^a\) and selects exactly \(zw^{N-1}\):

\[
\boxed{L_N(w^a)=0,\qquad
L_N(zw^a)=\delta_{a,N-1}.}
\tag{15}
\]

Indeed, for \(0\leq a\leq N-1\), the two coefficients are respectively

\[
\binom{N-1-a}{2N-1-2a}=0,
\qquad
\binom{N-1-a}{2N-2-2a}=\delta_{a,N-1};
\]

larger \(a\) have excessive lowest degree. Equations (2), (12), and (14) therefore give

\[
\boxed{
b_{N-1}
=\operatorname{Tr}_{\mathcal M_N}r\,o(W_2)
=S_0-S_2,
\qquad
\mathcal W=-b_{N-1}.}
\tag{16}
\]

Thus the finite Ward calculation identifies one precise coefficient of the antisymmetric charge-two data. Integrality of \(\mathcal A,\mathcal B\), after the common clearing scalar, does not by itself make \(b_{N-1}\) zero or divisible by two. Its possible extra arithmetic remains an actual return question.

## Shorter state representative

Let

\[
d_\ell=\binom{2N-1}{\ell}-\binom{N-1}{\ell},
\]

with the second binomial zero for \(\ell>N-1\), and define

\[
\begin{aligned}
\widehat Z_0&=\sum_{I,\ell=0}^{2N-1}
d_\ell(z_I)_\ell y^I=Z_0-W_0,\\
\widehat Z_2&=\sum_{I,\ell=0}^{2N-1}
d_\ell(rz_I)_\ell y^I=Z_2-W_2.
\end{aligned}
\tag{17}
\]

Combining the original complete state comparison with (16) gives

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}_{B_N}r\,o(\widehat Z_0)
-\operatorname{Tr}_{\mathcal M_N}r\,o(\widehat Z_2)
-b_{N-1}.}
\tag{18}
\]

One may instead shorten only the neutral state, leaving \(Z_2\) unchanged; (4) then gives no additional correction. Shortening both states requires the last term of (18).

The coefficient polynomial factors integrally:

\[
\sum_{\ell=0}^{2N-1}d_\ell x^\ell
=(1+x)^{N-1}\bigl((1+x)^N-1\bigr).
\tag{19}
\]

In particular \(d_0=0\). For a prime \(p\) and \(\rho=v_p(N)\),

\[
d_\ell\equiv0\pmod p
\qquad(0\leq\ell<p^\rho).
\tag{20}
\]

More precisely, for \(\ell\geq1\),

\[
v_p(d_\ell)\geq
\max\{0,\rho-\lfloor\log_p\ell\rfloor\}.
\tag{21}
\]

To obtain (21), expand (19) using \(\binom Nt=(N/t)\binom{N-1}{t-1}\). Each contributing \(1\leq t\leq\ell\) has the indicated valuation bound. These are coefficient bounds for the shortened states; the separate residual in (18) must still be controlled.

Only state weights \(N,\ldots,2N-1\) change in (17). Every component of weight less than \(N\) is unchanged. In particular, the vacuum is unchanged, and the stress and stress-square components are unchanged whenever \(N>4\). The original charge-two support cutoff also remains valid.

## Full state conductor

Use the full actual magnetic model and charged-top conductor from [the original state comparison](charged-average-state-return.md#conductor-and-selected-scope). If \(c=\pi^{\delta_{\mathrm{top}}}\), the original tensor dual vector costs at most \(c^2\). Every new state or mode composition contains the same one tensor-dual insertion. Consequently

\[
c^2W_0,\ c^2W_2,\ c^2\widehat Z_0,\ c^2\widehat Z_2
\quad\text{are integral actual states},
\qquad
c^2S_0,\ c^2S_2,\ c^2b_{N-1}\in R.
\tag{22}
\]

The charge projector is integral at two and three because \(m\) is a unit. No extra Gram conductor or division by two is used. This state-action argument uses the full-model premise. A bound only for neutral composed kernels does not establish integral maps along the paths through \(K_2\) in (8), but the next scalar identity supplies a conductor bound without those map claims.

## Selected kernel expression

Use the original level-zero matrices \(\mathcal C_a=\mathcal C_{a,0}\), \(\mathcal R_b=\mathcal R_{b,0}\), and the actual charge-two return \(\mathcal T_b=\mathcal T_{b,0}\) from [the cross-grade singular return](charged-cross-grade-singular-return.md). For \(H=P^+_h\), their entries are

\[
\begin{aligned}
(\mathcal C_a)_{ij}
&=(-1)^h\operatorname{Tr}_{U_a}
(v^i)_{N-a-1}(u_j)_{a-1},\\
(\mathcal R_b)_{ji}
&=(-1)^h\operatorname{Tr}_{U_b}
r_0(v^j)_{N-b-1}(u_i)_{b-1},\\
(\mathcal T_b)_{ij}
&=(-1)^h\operatorname{Tr}_{P^2_{N-b}}
(u_j)_{b-1}(v^i)_{N-b-1}.
\end{aligned}
\tag{23}
\]

The top basis from the state comparison is \(x_{ij}=u_i\otimes\sigma u_j\), \(z_{ij}=u_j\otimes\sigma u_i\), and \(y^{ij}=v^i\otimes\sigma v^j\). For \(a+b=N\), expanding the literal tensor zero modes in \(S_0\) gives the product of traces

\[
\operatorname{Tr}_{U_a}
(u_j)_{b-1}(v^i)_{a-1}
\quad\text{and}\quad
\operatorname{Tr}_{U_b}
r_0(\sigma u_i)_{a-1}(\sigma v^j)_{b-1}.
\tag{24}
\]

The bilinear adjoint identifies the first trace with \((-1)^h(\mathcal C_a)_{ij}\). In the second trace, first use covariance of the genuine \(\sigma\), then take the bilinear adjoint; its value is \((-1)^h(\mathcal R_b)_{ji}\). The signs cancel. For \(S_2\), replace \(U_a\) in the first trace by \(P^2_a\). Its value is then exactly \((-1)^h(\mathcal T_b)_{ij}\), with the index \(b\), while the second trace is unchanged. Hence

\[
\boxed{
S_0=\sum_{b=0}^{N}
\operatorname{Tr}_H(\mathcal C_{N-b}\mathcal R_b),
\qquad
S_2=\sum_{b=0}^{N}
\operatorname{Tr}_H(\mathcal T_b\mathcal R_b).}
\tag{25}
\]

This derivation uses the complete original top coevaluation and preserves the displayed matrix order. There is no independent transpose or altered top pairing in (25).

Let \(\mathsf P,\mathsf Q\) be the singular-return matrix polynomials from the cross-grade identity. Their exact relations are

\[
\mathcal C_b=\mathsf P(b)+\mathcal T_b,
\qquad
\mathsf Q(b)=\mathcal R_b-\mathcal R_{N-b},
\qquad
\mathcal T_b=0\quad(b>h).
\tag{26}
\]

Reindexing the first sum of (25) and using (26), with all products in their original order, proves

\[
\begin{aligned}
S_2-S_0
&=\sum_{b=0}^{N}
\operatorname{Tr}_H
\bigl(\mathcal C_b\mathsf Q(b)-\mathsf P(b)\mathcal R_b\bigr)\\
&=\sum_{b=0}^{N}
\operatorname{Tr}_H
\bigl(\mathcal T_b\mathsf Q(b)-\mathsf P(b)\mathcal R_{N-b}\bigr).
\end{aligned}
\tag{27}
\]

At the threshold, \(\mathsf Q(h)=\mathcal R_h-\mathcal R_h=0\). Combining this exact cancellation with (16) yields the finite singular-return expression

\[
\boxed{
b_{N-1}
=\sum_{b=0}^{N}
\operatorname{Tr}_H\bigl(\mathsf P(b)\mathcal R_{N-b}\bigr)
-\sum_{b=0}^{h-1}
\operatorname{Tr}_H\bigl(\mathcal T_b\mathsf Q(b)\bigr).}
\tag{28}
\]

Every term contains a selected singular OPE return. The explicit charge-two top loop \(\mathcal T_h\mathsf Q(h)\) is zero in this formula. The remaining \(\mathcal T_b\) pass through \(P^2_{N-b}\) at weight strictly greater than \(h\). This cancellation does not set \(\mathcal T_h\) itself to zero, remove it from \(S_2\), or erase any term of the full original defect without its compensating singular return.

There is a separate selected scalar conductor consequence. Suppose \(\gamma=\pi^\delta\) clears the original \(\mathcal C_a,\mathcal R_a\) on one top lattice for \(0\leq a\leq3h\). The [integer finite-difference recovery](charged-cross-grade-singular-return.md#selected-conductor-without-perfectness) then clears the coefficients of \(\mathsf P,\mathsf Q\) and every required \(\mathcal T_b\) at the same \(\gamma\). Equations (25) and (28) imply

\[
\boxed{\gamma^2S_0,\ \gamma^2S_2,\ \gamma^2b_{N-1}\in R.}
\tag{29}
\]

Only the stated common bound for the original selected matrices is needed for (29). This does not assert integral same-charge state action, lattice preservation of the paths in (8), or integral closure of the full magnetic extension. When a full model is available, its top conductor supplies this selected bound as well. No uniform bound in the auxiliary prime is obtained.

## Inserted trace location

The Ward residual also specifies one exact inserted character coefficient. With \(q=e^{2\pi i\tau}\), define

\[
\begin{aligned}
C_Q(t)&=\sum_{I,\ell\geq0}
\binom{N+t-1}{\ell}(rz_I)_\ell y^I,\\
\Phi_{b,Q}(\tau;t)
&=\frac1m\sum_{j=0}^{m-1}\zeta_m^{-bj}
\operatorname{Tr}_{\mathcal T}
\left(R_j\,o(C_Q(t))q^{L_0-N}\right).
\end{aligned}
\tag{30}
\]

The state sum is finite by the charge gap. At \(t=0\), it is exactly \(W_2\). Equivalently, the usual change of coordinate in the Zhu bracket gives \(a[0]b=\sum_{\ell\geq0}\binom{N-1}{\ell}a_\ell b\) for a state \(a\) of weight \(N\), so \(W_2=\sum_I(rz_I)[0]y^I\).

The central shift is \(c_{\mathcal T}/24=N\). Its constant Fourier coefficient is therefore the physical-grade-\(N\) trace, and (16) gives

\[
\boxed{
b_{N-1}
=[q^0]\Phi_{1,Q}(\tau;0)
=[q^0]\operatorname{Tr}_{\mathcal T}
\left(D_1\,o(W_2)q^{L_0-N}\right).}
\tag{31}
\]

At this Ward parameter, \(o(W_2)^*=-o(W_2)\) and \(D_1^*=D_{-1}\). Taking the adjoint on each physical grade yields \(\Phi_{-1,Q}(\tau;0)=-\Phi_{1,Q}(\tau;0)\). Hence the selector-odd difference \(\Delta_Q(\tau;0)=\Phi_{1,Q}(\tau;0)-\Phi_{-1,Q}(\tau;0)\) satisfies

\[
\boxed{[q^0]\Delta_Q(\tau;0)=2b_{N-1}.}
\tag{32}
\]

The direct selected trace in (31) carries \(b_{N-1}\), while the odd difference carries twice that coefficient. Equation (29) bounds the direct coefficient without dividing the odd difference by two. These coefficient identities locate the residual; they do not supply a modular vanishing or an additional arithmetic estimate.

The exact new reduction is (16), (18), and (28). Complete Ward vanishing is equivalent to the remaining equality \(S_0=S_2\), or \(b_{N-1}=0\), for the actual selected Casimir. The original positive-state, stress-square, and secondary arithmetic contributions have not been discarded.
