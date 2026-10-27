# Charged all-weight Casimir return

Author derivation, 2026-10-27, batch 43, continuing from `de5b177`. The [entry](../ENTRY.md) was reread in full, together with the current next step. The actual Borcherds iterate extends the [four-top crossing](charged-four-top-crossing.md) to every ordinary weight, including regular OPE products. Applied before an outer trace is expanded, it expresses the complete same-charge Casimir one-point series as a product of two finite rational matrix functions.

The source matrices are the original neutral returns and the retained charge-two loops. Consequently every selected same-charge coefficient, and both of its integral Möbius coefficient polynomials, has the original two-top conductor under a bound for those selected matrices. This conclusion concerns these scalar traces; it does not supply integral same-charge states or arbitrary charge-two maps. The lowest component's one-dual improvement is not extended to higher components.

## Original matrix source

Use the actual magnetic extension and reflection

\[
A=\bigoplus_{c\in\mathbb Z/m}P^c,\qquad
P^0=U,\qquad \sigma P^c=P^{-c},\qquad
\sigma^2=1,\qquad r_0=\sigma|_U,
\qquad h=nm,\quad N=2h.
\tag{1}
\]

Here \(m>3\) is odd and \(n>0\), as in the original construction. Every nonzero sector has no weight below \(h\). Put \(H=P^+_h\), \(D=\dim H\), and retain the original actual invariant-form dual bases

\[
u_i\in H,\qquad v^k\in P^-_h,
\qquad B(u_i,v^k)=\delta_{ik}.
\tag{2}
\]

All these top states are primary. The original level-zero matrices from [the cross-grade return](charged-cross-grade-singular-return.md) are

\[
\begin{aligned}
(\mathcal C_a)_{ki}
&=(-1)^h\operatorname{Tr}_{U_a}
(v^k)_{N-a-1}(u_i)_{a-1},\\
(\mathcal R_a)_{ki}
&=(-1)^h\operatorname{Tr}_{U_a}
r_0(v^k)_{N-a-1}(u_i)_{a-1}.
\end{aligned}
\tag{3}
\]

Set both matrices to zero for negative \(a\). The vacuum grade gives \(\mathcal C_0=\mathcal R_0=I_H\). Retain also the actual charge-two loops

\[
(\mathcal T_a)_{ki}
=(-1)^h\operatorname{Tr}_{P^2_{N-a}}
(u_i)_{a-1}(v^k)_{N-a-1},
\qquad 1\leq a\leq h,
\tag{4}
\]

and set \(\mathcal T_a=0\) for \(a>h\). The latter is the actual charge-two gap. In particular, \(\mathcal T_h\) is the full charge-two top loop, not its vacuum part.

Define two matrix sequences by literal fused-state traces:

\[
\boxed{
\begin{aligned}
(\mathcal U_s)_{ki}
&=(-1)^h\operatorname{Tr}_{H}
o\bigl((u_i)_{N-s-1}v^k\bigr),\\
(\mathcal V_s)_{ki}
&=(-1)^h\operatorname{Tr}_{H}
\sigma\,o\bigl((\sigma u_i)_{N-s-1}v^k\bigr),
\qquad s\geq0.
\end{aligned}}
\tag{5}
\]

The first fused state is neutral of weight \(s\). The second has charge \(-2\), and its zero mode takes \(P^+_h\) to \(P^-_h\) before \(\sigma\) returns it. Thus both expressions are traces of actual endomorphisms of \(H\). Their first coefficients satisfy

\[
\mathcal U_0=D I_H,
\qquad \mathcal V_s=0\quad(0\leq s<h).
\tag{6}
\]

The states in (5) are regular OPE products when \(s\geq N\). Those weights will remain in the calculation.

## Parameterized four-top crossing

For any \(s\geq0\), put \(p=N-s-1\) and \(q=s-1\), so \(p+q=N-2\). The full iterate on a top vector \(c\) is

\[
(a_p b)_q c
=\sum_{j\geq0}(-1)^j\binom pj
\left(a_{p-j}b_{q+j}c-(-1)^p b_{N-2-j}a_jc\right).
\tag{7}
\]

Generalized binomial coefficients are used when \(p<0\); they are integers. The actual weight bounds below make each application finite even in that case.

For \(a,d\in P^+_h\) and \(b,c\in P^-_h\), the primary adjoint formula gives the exact scalar tensor identity

\[
\boxed{
\begin{aligned}
B\bigl((a_{N-s-1}b)_{s-1}c,d\bigr)
={}&(-1)^h\sum_{j=0}^{h-s}(-1)^j\binom{N-s-1}{j}
B(b_{s+j-1}c,a_{s+j-1}d)\\
&+(-1)^{h-s}\sum_{j=0}^{N-1}(-1)^j\binom{N-s-1}{j}
B(a_jc,b_jd).
\end{aligned}}
\tag{8}
\]

A sum with negative upper limit is empty. The first line pairs charge \(-2\) and charge \(+2\) states of weight \(N-s-j\geq h\). The second line retains neutral states of every possible weight \(N-j-1\), with their actual binomial coefficients. In particular, if \(s>h\), the first line is zero and the iterate is a pure neutral-return identity. If \(s<h\), every surviving charged intermediate return in the displayed first line is retained. At \(s=h\), the first line consists of its one top term and (8) is exactly the preceding four-top crossing.

To prove (8), use \(b_{q+j}c\in P^{-2}_{N-s-j}\) and \(a_jc\in U_{N-j-1}\) in (7). Move only the original primary fields across the invariant pairing, using

\[
(x_r)^\dagger=(-1)^h x_{N-r-2}.
\tag{9}
\]

The first adjoint mode is \(a_{s+j-1}\); the second is \(b_j\). The two signs in the second term reduce to \((-1)^{h-s+j}\). No primary property is imposed on the fused neutral state.

If instead \(a,b\in P^+_h\) and \(c,d\in P^-_h\), the same formula holds with the first upper limit replaced by \(N-s\). Both families of intermediate states are then neutral. This is the same-charge fused action used in the tensor Casimir below; it has not been discarded in favor of a vacuum projection.

## Every fused top trace

Apply (7) directly to the traces in (5), before inserting any further dual basis. The resulting finite matrix identities are

\[
\boxed{
\begin{aligned}
\mathcal U_s
&=\sum_{j\geq0}(-1)^j\binom{N-s-1}{j}
\left(\mathcal C_{N-s-j}+(-1)^s\mathcal T_{j+1}\right),\\
\mathcal V_s
&=\sum_{j\geq0}(-1)^j\binom{N-s-1}{j}
\left(\mathcal R_{N-s-j}+(-1)^s\mathcal R_{N-j-1}\right).
\end{aligned}}
\tag{10}
\]

For the first terms in these sums, \(j\leq N-s\). The second term in the first line has \(j\leq h-1\), and that in the second line has \(j\leq N-1\). These restrictions, together with the zero conventions following (3) and (4), specify the complete sums. They hold for all \(s\), including \(s\geq N\) with negative upper binomial argument.

For the first line, cycle the first ordering in (7) through \(U_{N-s-j}\). The reverse ordering passes through \(P^2_{N-j-1}\), giving \(\mathcal T_{j+1}\). The identity \(-(-1)^{N-s-1}=(-1)^s\) gives its sign.

For the reflected line, write \(a=\sigma u_i\) and \(b=v^k\). The two actual ordered traces in the iterate satisfy

\[
\begin{aligned}
\operatorname{Tr}_{H}\sigma(\sigma u_i)_{p-j}(v^k)_{q+j}
&=(-1)^h(\mathcal R_{N-s-j})_{ki},\\
\operatorname{Tr}_{H}\sigma(v^k)_{N-2-j}(\sigma u_i)_j
&=(-1)^h(\mathcal R_{N-j-1})_{ki}.
\end{aligned}
\tag{11}
\]

The first equality is cyclicity through its indicated neutral grade. For the second, cycle through \(U_{N-j-1}\), use the actual reflection, and take the bilinear adjoint of the whole degree-zero neutral product. The two primary adjoint signs cancel, and the neutral modes become \((v^k)_j(u_i)_{N-j-2}\), precisely the original \(\mathcal R\) entry. This step does not transpose a chosen top Gram matrix or insert another coevaluation.

For example, the first regular reflected trace is

\[
\mathcal V_N
=\mathcal R_0+\sum_{a=0}^{N-1}\mathcal R_a.
\tag{12}
\]

It remains an actual regular fused return. Formula (10) expresses it and every later coefficient through the finite original matrix source.

## Complete tensor coefficient

On \(A\otimes A\), put \(r=1\otimes\sigma\) and \(Q=(\sigma\otimes1)s\), with \(s\) the factor interchange. Retain

\[
x_{ik}=u_i\otimes\sigma u_k,
\qquad y^{ik}=v^i\otimes\sigma v^k,
\qquad Qx_{ik}=u_k\otimes u_i.
\tag{13}
\]

The weight-indexed same-charge state is

\[
c_{Q,d}=\sum_{i,k}(Qx_{ik})_{2N-d-1}y^{ik}.
\tag{14}
\]

Its exact factor decomposition is

\[
c_{Q,d}
=\sum_{\substack{s+t=d\\s\geq0,\ t\geq h}}
\sum_{i,k}
\bigl((u_k)_{N-s-1}v^i\bigr)
\otimes
\bigl((u_i)_{N-t-1}\sigma v^k\bigr).
\tag{15}
\]

There is no omitted component: the first factor is neutral and the second has charge two. On \(\mathcal M_N=P^+_h\otimes P^-_h\), the zero mode of a tensor in (15) is the tensor product of its individual zero modes. Every other distribution of degree would put one output nonzero charged factor below weight \(h\).

In the second factor, cyclicity through the two charged tops gives

\[
\operatorname{Tr}_{P^-_h}\sigma o\bigl((u_i)_{N-t-1}\sigma v^k\bigr)
=\operatorname{Tr}_{H}\sigma o\bigl((\sigma u_i)_{N-t-1}v^k\bigr)
=(-1)^h(\mathcal V_t)_{ki}.
\tag{16}
\]

The first factor contributes \((-1)^h(\mathcal U_s)_{ik}\). The two signs cancel. Thus the original full coevaluation gives

\[
\boxed{
\lambda_+(c_{Q,d})
:=\operatorname{Tr}_{\mathcal M_N}(r\,o(c_{Q,d}))
=\sum_{\substack{s+t=d\\s\geq0,\ t\geq h}}
\operatorname{Tr}_{H}(\mathcal U_s\mathcal V_t).}
\tag{17}
\]

This is an exact higher-weight continuation of the lowest component, not a restriction to a single tensor factor. The order of the two matrix factors is retained. All outer operations are ordinary traces; no additional dual Gram is introduced by (17).

## Finite rational kernel

Define integer polynomials

\[
\begin{aligned}
P_{N,0}(z)&=z^N,\\
P_{N,a}(z)&=\sum_{s=0}^{N-a}
(-1)^{N-a-s}\binom{N-s-1}{a-1}z^s,
\qquad 1\leq a\leq N,
\end{aligned}
\tag{18}
\]

and rational functions regular at zero

\[
\boxed{
G_{N,j}(z)
=\sum_{k=0}^{j}
\frac{(-1)^k\binom Nk}{(1+z)^{j-k+1}},
\qquad j\geq0.}
\tag{19}
\]

Their coefficient identity is

\[
[z^s]G_{N,j}(z)
=(-1)^{s+j}\binom{N-s-1}{j}.
\tag{20}
\]

Indeed, summing first in \(s\) gives

\[
\begin{aligned}
\sum_{s\geq0}(-1)^s z^s\binom{N-s-1}{j}
&=[u^j]\frac{(1+u)^N}{1+z+u},
\end{aligned}
\tag{21}
\]

whose finite coefficient expansion is (19) after multiplication by \((-1)^j\). An exact coefficient calculation checked 6,160 instances of the new identity (20), for even \(N=2,4,\ldots,20\), all \(j<N\), and \(0\leq s<4N\). These are finite coefficient checks, not VOA-family tests.

Now put

\[
\mathsf U(z)=\sum_{s\geq0}\mathcal U_s z^s,
\qquad
\mathsf V(z)=\sum_{s\geq0}\mathcal V_s z^s.
\tag{22}
\]

Summing (10) yields the exact finite rational expressions

\[
\boxed{
\begin{aligned}
\mathsf U(z)
&=\sum_{a=0}^{N}\mathcal C_a P_{N,a}(z)
+\sum_{j=0}^{h-1}\mathcal T_{j+1}G_{N,j}(z),\\
\mathsf V(z)
&=\sum_{a=0}^{N}\mathcal R_a P_{N,a}(z)
+\sum_{j=0}^{N-1}\mathcal R_{N-j-1}G_{N,j}(z).
\end{aligned}}
\tag{23}
\]

For the first sum, set \(a=N-s-j\). If \(a=0\), the binomial coefficient is zero unless \(s=N\), giving \(P_{N,0}\). If \(a\geq1\), the remaining finite coefficients are exactly (18). Thus (23) includes the endpoints and all negative-binomial regular products.

Equation (17) proves the full selected one-point identity

\[
\boxed{
H_+(z):=\sum_{d\geq0}\lambda_+(c_{Q,d})z^d
=\operatorname{Tr}_{H}\bigl(\mathsf U(z)\mathsf V(z)\bigr).}
\tag{24}
\]

It holds as the formal expansion at zero of this actual rational function, for all weights. In particular, it covers every coefficient \(h\leq d\leq4h-1\) retained by the original state \(Z_2\).

## Actual polynomial source

Define

\[
\mathsf U^\#(z)=(1+z)^h\mathsf U(z),
\qquad
\mathsf V^\#(z)=(1+z)^N\mathsf V(z),
\qquad
\mathscr N_Q(z)=\operatorname{Tr}_H
\bigl(\mathsf U^\#(z)\mathsf V^\#(z)\bigr).
\tag{25}
\]

These are actual finite polynomials, with

\[
\boxed{
H_+(z)=\frac{\mathscr N_Q(z)}{(1+z)^{3h}},
\qquad \deg\mathscr N_Q\leq7h.}
\tag{26}
\]

The highest pole and the highest polynomial term are specified by the original return maps:

\[
\boxed{
\mathscr N_Q(-1)=\operatorname{Tr}_H\mathcal T_h,
\qquad [z^{7h}]\mathscr N_Q(z)=D.}
\tag{27}
\]

For the first equality, (19) gives \(\mathsf U^\#(-1)=\mathcal T_h\) and \(\mathsf V^\#(-1)=\mathcal R_0=I\). For the second, the leading terms of the two polynomial parts in (23) are respectively \(z^N\mathcal C_0\) and \(z^N\mathcal R_0\). Thus \(H_+(z)\) has leading polynomial term \(D z^{2N}\). These arguments do not commute the matrix source factors.

The charged gap and the previously proved odd-weight boundary cancellation give

\[
\boxed{
z^h\mid\mathscr N_Q(z),
\qquad h\text{ odd}\Longrightarrow z^{h+1}\mid\mathscr N_Q(z).}
\tag{28}
\]

In particular, \([z^h]\mathscr N_Q=D\,B(\kappa_-,\kappa_+)\), with the original charge-two top Casimirs from [the boundary calculation](charged-four-top-crossing.md#lowest-same-charge-casimir-component). Its vanishing for odd \(h\) does not remove \(\operatorname{Tr}\mathcal T_h\) in (27); these are different contractions of the nonopposite products.

The complete original same-charge return and the complete Ward endpoint now have the finite source expressions

\[
\boxed{
\begin{aligned}
\lambda_+(Z_2)
&=[z^{4h-1}](1+z)^{h-1}\mathscr N_Q(z),\\
b_{N-1}
&=[z^{4h-1}](1+z)^{-h-1}\mathscr N_Q(z).
\end{aligned}}
\tag{29}
\]

The first line is the original kernel with upper binomial argument \(2N-1\). The second is its Ward functional with upper argument \(N-1\), as identified in [the integral normal form](charged-integral-casimir-normal-form.md#ward-endpoint-and-dyadic-support). Both use every contributing coefficient of the same actual polynomial. No inference that its value at \(-1\) alone determines either extraction is made.

## Finite integral Möbius polynomial

Let

\[
w=\frac{z^2}{1+z}.
\tag{30}
\]

The identities

\[
z^2=wz+w,
\qquad (1+z)^{-1}=1+w-z
\tag{31}
\]

prove the integral direct-sum decomposition

\[
\boxed{R[z,(1+z)^{-1}]=R[w]\oplus zR[w].}
\tag{32}
\]

Existence follows by reducing every power of \(z\) with the first relation. Uniqueness follows from the distinct lowest powers \(z^{2a}\) and \(z^{2a+1}\) of \(w^a\) and \(zw^a\). No division by two is used.

Consequently the two coefficient series of the [same-charge normal form](charged-integral-casimir-normal-form.md#integral-normal-form) are actual finite polynomials:

\[
\boxed{
H_+(z)=\mathcal A(w)+z\mathcal B(w),
\qquad \deg\mathcal A,\deg\mathcal B\leq4h-1.}
\tag{33}
\]

For the degree bound, the polynomial part of (24) has degree at most \(4h\), and its principal part at \(-1\) has order at most \(3h\). The normal form of \(z^r\), for \(r\geq2\), has both coefficient degrees at most \(r-1\), with leading coefficient one. The normal form of \((1+z)^{-r}\) has first degree at most \(r\) and second degree at most \(r-1\). Since the actual \(h>1\), its pole part has smaller degree than \(4h-1\), and (27) additionally gives

\[
\boxed{
[w^{4h-1}]\mathcal A(w)
=[w^{4h-1}]\mathcal B(w)=D.}
\tag{34}
\]

This is a finite actual source for every retained coefficient. It does not identify the original coefficient \(b_{N-1}=b_{2h-1}\) with the highest coefficient in (34), or make the inserted function a vacuum character.

## Selected conductor and scope

Let \(R\) be a characteristic-zero DVR and supply the original top lattice \(H_R\). Suppose one original scalar \(c=\pi^\delta\) clears the finite selected matrices

\[
c\mathcal C_a\in\operatorname{End}_R(H_R)
\quad(0\leq a\leq3h),
\qquad
c\mathcal R_a\in\operatorname{End}_R(H_R)
\quad(0\leq a\leq N).
\tag{35}
\]

The fixed-model top conductor supplies this premise; the appropriate original selected map bounds also suffice. By the integer binomial inversion already proved in [the selected conductor theorem](charged-cross-grade-singular-return.md#selected-conductor-without-perfectness), the same \(c\) clears \(\mathcal T_1,\ldots,\mathcal T_h\). Its recovery uses \(\mathcal C_a\) for \(h+1\leq a\leq h+N=3h\), where the charge-two loop is zero, and then subtracts the resulting singular polynomial at the lower grades. No charge-two Gram is needed for this selected matrix bound.

Every coefficient in (10), (18), and (19) is integral. Therefore

\[
\boxed{
c\mathcal U_s,\quad c\mathcal V_s\in\operatorname{End}_R(H_R)
\quad\text{for all }s,}
\tag{36}
\]

and the outer trace and the integral change (32) give

\[
\boxed{
\begin{gathered}
c^2\lambda_+(c_{Q,d})\in R\quad\text{for all }d,\\
c^2\mathscr N_Q(z)\in R[z],
\qquad c^2\mathcal A(w),\ c^2\mathcal B(w)\in R[w].
\end{gathered}}
\tag{37}
\]

This inherits exactly the two original top-dual costs used for the full selected contraction. In particular, no new cost is introduced by regular OPE products, the full outer trace, the rational pole, or the finite Möbius conversion. The local one-dual gain for \(c_{Q,h}\), when a full magnetic model is supplied, remains local.

There is a sharper **scalar** scope at the lowest component. Put \(q_h=\lambda_+(c_{Q,h})\). Equations (6) and (17) give \(q_h=D\operatorname{Tr}_H\mathcal V_h\), while the boundary calculation identifies \(q_h=D B(\kappa_-,\kappa_+)\). Directly tracing (5) also gives the pairing itself: the same-charge top skew relation implies \(\sum_i(\sigma u_i)_{h-1}v^i=(-1)^h\kappa_-\), and the cyclic three-top pairing then gives

\[
\boxed{
\operatorname{Tr}_H\mathcal V_h=B(\kappa_-,\kappa_+),
\qquad q_h=D\operatorname{Tr}_H\mathcal V_h.}
\tag{38}
\]

In (10) with \(s=h\), \(\mathcal V_h\) is an integer combination of \(\mathcal R_a\) with \(1\leq a\leq N-1\). Therefore a bound only for these original reflected neutral composite matrices already proves

\[
\boxed{
c\mathcal R_a\in\operatorname{End}_R(H_R)\ (1\leq a<N)
\quad\Longrightarrow\quad
c\,B(\kappa_-,\kappa_+)\in R,
\qquad c q_h\in R.}
\tag{39}
\]

For odd \(h\), both scalars are zero by the actual boundary state cancellation. For even \(h\), (39) supplies their one-dual bound without a full magnetic model or an unreflected matrix bound. This strengthens the premise for the local scalar conclusion in [the four-top conductor calculation](charged-four-top-crossing.md#original-conductor-and-remaining-component). It does not infer that \(c\kappa_+\) or \(c\,c_{Q,h}\) is an integral state under this weaker premise, and it does not lower the conductor of the complete family in (37).

The premise (35) is a bound for specified matrices. Equations (36)–(37) control the stated fused traces and their scalar polynomial source through exact identities; they do not assert that each state \(c_{Q,d}\) is integral or that all its zero-mode actions preserve an integral model. Nor do they make arbitrary marked intermediate paths integral. A mark generally stays between the two modes in (11), and its adjoint or transported position must be retained. The different full-state and selected-map premises are not identified by this reduction.

The new comparison is the full rational identity (24), with its polynomial source (26)–(29) and original-conductor version (37). It supplies a genuine state-product continuation beyond the boundary component and retains the complete neutral and charged returns. A further relation must compare this source with the neutral \(J\)-Casimir return or control the required first and secondary residues. The formulas do not discard \(\Xi\), \(2\Omega\), the elementary-symmetric correction, or the stress-square term. The universal Lin–Pei assertion remains unresolved.
