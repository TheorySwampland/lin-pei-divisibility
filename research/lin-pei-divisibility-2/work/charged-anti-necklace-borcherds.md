# Charged anti-necklace Borcherds return

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. This note applies a genuine four-top Borcherds identity to the marked square supplied by the first primitive anti-necklace source. The entire source grade, including every positive charged-level partner and the second coefficient extraction, first folds into one specified insertion on the actual zero-level current kernel, plus an explicit secondary return.

The resulting crossing has a definite limitation. For an anti-necklace zero mode \(X\), its final neutral vacuum return cancels the target \(\operatorname{Tr}(XYB)\) exactly. The identity constrains a sum of positive charge-two returns and nonvacuum neutral corrections, but supplies no coefficient of the marked square. The retained weight-one correction is an explicit inserted current trace; ordinary current tracelessness does not remove it.

There is a further actual state relation when the charged top weight is odd. The first higher same-charge Casimir is Virasoro primary, and its positive anti-necklace mode is twice a weighted top product. Under a full magnetic lattice premise that weighted product has an explicit integral norm preimage. This gives a half-return for the crossing's retained boundary, while explaining why vanishing of the unweighted lowest top product does not furnish a norm witness for the complete selected trace.

## Complete first-source folding

Use

\[
h=nm,\qquad N=2h,\qquad H=P^+_h,
\qquad \epsilon=(-1)^h.
\tag{1}
\]

Retain the actual primitive anti-necklace lattice \(A_a\), its maps \(\alpha_a,\beta_a,\iota_a\), and the operators
\(\mathsf A_{a,i}(B),\mathsf C_{a,i}(B)\)
from [the relative norm return](charged-relative-norm-return.md). In particular,

\[
\operatorname{Tr}_H\bigl((\mathcal C_{a,i}-\mathcal R_{a,i})B\bigr)
=\epsilon\left(2\operatorname{Tr}\mathsf A_{a,i}(B)
-\operatorname{Tr}\mathsf C_{a,i}(B)\right).
\tag{2}
\]

For a self-adjoint top insertion \(B\), the operator palindromic formula at \(a=2\) has just one possibly nonzero coefficient: \(\mathsf H_{2,0}=0\) and \(\mathsf H_{2,1}(B)=\mathsf C_{2,0}(B)\). Every original \(\mathcal R_{b,j}\) is such an insertion. Therefore

\[
\boxed{
\mathsf C_{2,i}(B)=f_i\mathsf C_{2,0}(B),\qquad
f_i=[y^i]\frac{1+y}{(1-y)^{N-3}}
=\binom{N+i-4}{i}+\binom{N+i-5}{i-1}.}
\tag{3}
\]

The second binomial is zero for \(i=0\). The actual allowed primes give \(h\ge5\), so the displayed generating exponent is positive. Formula (3) is an exact operator identity, not a modulo-two truncation.

Define the actual effective insertion

\[
\boxed{
B_{\rm eff}
=\sum_{i=0}^{N}f_i\mathcal R_{N-2,N-i}
-\mathcal R_{2N-2,0}.}
\tag{4}
\]

Every summand is the original reflected two-mode trace. In particular, (4) retains all positive charged-level partners of the first coefficient extraction and the entire \(a=2\) endpoint of the second. It is self-adjoint for the reflected top form, but it is not asserted to commute with the other top operators below.

Write

\[
\begin{aligned}
G_2&=\mathcal C_{2,0}-\mathcal R_{2,0},\\
\mathsf R_2
&=\mathsf A^{\rm rel}|_{A_2}
-\mathsf A_{2,0}(B_{\rm eff}),
\end{aligned}
\tag{5}
\]

where the first term of \(\mathsf R_2\) still contains the complete two extractions. The full contribution to \(\Xi\) whose first source grade is two is exactly

\[
\begin{aligned}
\Xi_2={}&\sum_{i=0}^{N}
\operatorname{Tr}_H\bigl((\mathcal C_{2,i}-\mathcal R_{2,i})
\mathcal R_{N-2,N-i}\bigr)\\
&-\operatorname{Tr}_H\bigl(G_2\mathcal R_{2N-2,0}\bigr).
\end{aligned}
\tag{6}
\]

Applying (2)–(4), and then applying (2) once more at level zero, proves

\[
\boxed{\Xi_2=\operatorname{Tr}_H(G_2B_{\rm eff})
+2\epsilon\operatorname{Tr}_{A_2}\mathsf R_2.}
\tag{7}
\]

The second term in (7) is retained in the order-four comparison. The formula does not discard a positive-level return when it replaces the first term by a zero-level kernel.

## Actual anti-necklace top operator

Let \(J=S_1\) be the seed current lattice. The whole primitive anti-necklace source in weight two is spanned by

\[
w_d(x,y)=\sum_t
\left(x^{(t)}y^{(t+d)}-y^{(t)}x^{(t+d)}\right),
\qquad x,y\in J,
\tag{8}
\]

with one representative of each nonzero distance modulo sign. These are actual primary weight-two states, and \(r_0w_d=-w_d\). No primary projector is used: every positive Virasoro mode kills each current tensor in distinct slots.

Let \(*\) be adjoint for the actual symmetric reflected form
\(\beta(u,v)=B(u,\sigma v)\) on \(H\). The invariant form gives

\[
\boxed{X=o_H(w_d)\quad\Longrightarrow\quad X^*=-X.}
\tag{9}
\]

Indeed, the usual primary weight-two adjoint contributes sign \(+1\), while transferring the reflection through the neutral field contributes \(r_0w_d=-w_d\).

The [explicit current calculation](charged-low-neutral-return.md#first-reflected-exterior-return) supplies the exact original operator

\[
\boxed{
G_2=\frac1{m^3}\sum_{d\bmod\pm}
\sum_{\Gamma_{\wedge^2J}=\sum a\otimes b}
D_{\zeta_m^d}(a)D_{\zeta_m^d}(b).}
\tag{10}
\]

Here \(D_\zeta(x\wedge y)=m\,o_H(w_d(x,y))\). Both factors are therefore actual skew-adjoint top operators of the kind (9). The coefficient tensor in (10) is the original exterior-current coevaluation, with its actual possibly nonperfect form. No replacement by an integral orthonormal basis is made.

Thus the first term of (7) is an actual sum of marked skew products \(\operatorname{Tr}(XYB_{\rm eff})\). It is this term, with its original insertion, to which the following crossing is applied.

## Vacuum Borcherds crossing

Take arbitrary primary top states \(a,d\in P^+_h\), \(b,c\in P^-_h\). The actual iterate at the vacuum coefficient gives

\[
\begin{aligned}
(a_{N-1}b)_{-1}c
=\sum_{j=0}^{N-1}(-1)^j\binom{N-1}{j}
\left(a_{N-1-j}b_{j-1}c+b_{N-2-j}a_jc\right).
\end{aligned}
\tag{11}
\]

The first product in parentheses vanishes for \(j>h\), because \(b_{j-1}c\) has nonzero charge and weight \(N-j<h\). Pair (11) with \(d\), and use only the primary adjoint of the original weight-\(h\) fields. Since \(a_{N-1}b=\epsilon B(a,b)\mathbf1\), the primary signs cancel and give

\[
\boxed{
\begin{aligned}
B(a,b)B(c,d)
={}&\sum_{j=0}^{h}(-1)^j\binom{N-1}{j}
B(b_{j-1}c,a_{j-1}d)\\
&+\sum_{j=0}^{N-1}(-1)^j\binom{N-1}{j}
B(a_jc,b_jd).
\end{aligned}}
\tag{12}
\]

The first line retains every charge-two intermediate level \(0,\ldots,h\). The second retains neutral weights \(0,\ldots,N-1\). In particular, its final vacuum term is still present.

Choose the original dual bases \(u_i,v^i\), arbitrary actual top endomorphisms \(X,Y,B\), and substitute

\[
a=Xu_i,\qquad b=v^k,\qquad
c=\sigma(YB u_k),\qquad d=\sigma v^i.
\tag{13}
\]

No commutation of \(B\) with \(X\) or \(Y\) is assumed. Define the literal weighted charged states

\[
\begin{aligned}
\kappa_t^+(X)&=\sum_i(Xu_i)_{h-t-1}\sigma v^i,\\
\kappa_t^-(Z)&=\sum_k(v^k)_{h-t-1}\sigma(Zu_k),
\qquad t\ge0,
\end{aligned}
\tag{14}
\]

and the neutral correction

\[
P_j(X,Z)=\sum_{i,k}
B\left((Xu_i)_j\sigma(Zu_k),(v^k)_j\sigma v^i\right).
\tag{15}
\]

The left side of (12), after summation, is \(\operatorname{Tr}(XYB)\). Its final neutral term has coefficient \((-1)^{N-1}=-1\), and its unweighted value is

\[
\boxed{P_{N-1}(X,YB)=\operatorname{Tr}(X^*YB).}
\tag{16}
\]

To verify (16), put \(F_{ik}=\beta(u_i,u_k)\). The two vacuum OPE coefficients are
\(\epsilon\beta(Xu_i,YB u_k)\) and
\(\epsilon B(v^k,\sigma v^i)\).
The latter pairing has matrix \(F^{-1}\); contraction gives
\(\operatorname{Tr}(F^{-1}X^{\mathsf T}FYB)\), exactly (16).

The full contracted crossing is therefore

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl((X+X^*)YB\bigr)
={}&\sum_{t=0}^{h}a_t
B\bigl(\kappa_t^-(YB),\kappa_t^+(X)\bigr)\\
&+\sum_{j=0}^{N-2}(-1)^j\binom{N-1}{j}P_j(X,YB),\\
a_t&=(-1)^{h-t}\binom{N-1}{h-t}.
\end{aligned}}
\tag{17}
\]

For an anti-necklace operator (9), this is the exact null relation

\[
\boxed{
0=\sum_{t=0}^{h}a_t
B\bigl(\kappa_t^-(YB),\kappa_t^+(X)\bigr)
+\sum_{j=0}^{N-2}(-1)^j\binom{N-1}{j}P_j(X,YB).}
\tag{18}
\]

The coefficient of the target \(\operatorname{Tr}(XYB)\) has canceled, rather than acquired a factor of two. This occurs before any arithmetic clearing. Applying (18) termwise to the actual exterior coevaluation in (10), with \(B=B_{\rm eff}\), supplies an actual relation among all its charged and neutral corrections. It does not express \(\operatorname{Tr}(G_2B_{\rm eff})\) as twice a return.

This limitation is not explained by \(G_2\) being identically zero. For example, the previously established actual current calculation, under its hypotheses \(n=1\) and abelian \(V_1\) of rank \(r>1\), gives
\(G_2=(r-1)m^{-2}I_H\).
The marked expression in (7) then remains
\((r-1)m^{-2}\operatorname{Tr}(B_{\rm eff})\).
No value or divisibility of this last trace is inferred. This is a nonzero actual kernel exhibiting the scope of (18), not a new VOA-family divisibility test.

## Retained current correction

The weight-one member of (18) is not an ordinary uninserted current trace. Let \(x_\alpha,x^\alpha\) be actual \(B_V\)-dual seed current bases, and put \(Jx=\sum_t x^{(t)}\), so

\[
B_U(Jx,Jy)=mB_V(x,y),\qquad
o_H(Jx)=x_0|_H.
\tag{19}
\]

For charged top states \(a,c\), the current Ward identity and primary adjoint give

\[
B_U(Jx,a_{N-2}c)=-\epsilon B(x_0a,c).
\tag{20}
\]

Contract the two weight-one states in (15) using (19)–(20). Current zero modes are skew-adjoint for \(\beta\). With \(X^*=-X\), the result is

\[
\boxed{
P_{N-2}(X,YB)
=-\frac1m\sum_\alpha
\operatorname{Tr}_H\left((x^\alpha)_0X(x_\alpha)_0YB\right).}
\tag{21}
\]

For an index check, the contraction before using \(X^*=-X\) is
\(m^{-1}\sum_\alpha\operatorname{Tr}((x^\alpha)_0X^*(x_\alpha)_0YB)\).
No form transpose is assumed integral in this calculation.

Its coefficient in (18) is \(N-1\), an odd integer. Thus the retained current contribution is

\[
-\frac{N-1}{m}\sum_\alpha
\operatorname{Tr}_H\left((x^\alpha)_0X(x_\alpha)_0YB\right).
\tag{22}
\]

Current tracelessness does not remove the two inserted current modes in (22). Its actual seed coevaluation and all the other neutral corrections in (18) remain. If \(V_1=0\), both the current source \(A_2\) and this particular obstruction are absent.

## First higher charged state

Assume now that \(h\) is odd, and abbreviate

\[
\kappa_t=\kappa_t^+(I)
=\sum_i(u_i)_{h-t-1}\sigma v^i.
\tag{23}
\]

The symmetric reflected top coevaluation and the charge gap give \(\kappa_0=0\), as in [the lowest four-top crossing](charged-four-top-crossing.md). For every \(j\ge1\), the original charged tops are primary, so

\[
L_j\kappa_t=\bigl(j(h-1)+t\bigr)\kappa_{t-j},
\tag{24}
\]

where a negative index is zero by the charge gap. Consequently

\[
\boxed{L_j\kappa_1=0\quad(j>0).}
\tag{25}
\]

Thus \(\kappa_1\) satisfies the primary equations at weight \(h+1\). Its vanishing has not been deduced from \(\kappa_0=0\), and no nonvanishing is claimed.

For a diagonal seed current, the ordinary current Ward commutator gives

\[
\boxed{(Jx)_1\kappa_1=\kappa_0^+(x_0).}
\tag{26}
\]

The insertion \(x_0\) is skew-adjoint. Its weighted top product is not the unweighted \(\kappa_0\) canceled by the symmetric coevaluation.

There is a direct anti-necklace relation. Take any \(w\in A_2\), and put \(X=o_H(w)=w_1|_H\). Since \(w\) is primary and \(X^*=-X\), the actual Borcherds commutators give

\[
\begin{aligned}
w_2\kappa_1
&=\sum_i(w_0u_i)_h\sigma v^i+2\kappa_0^+(X),\\
w_1\kappa_0
&=\sum_i(w_0u_i)_h\sigma v^i.
\end{aligned}
\tag{27}
\]

For the second equality, the two top-action terms cancel because
\(\sum_i u_i\otimes X\sigma v^i=-\sum_iXu_i\otimes\sigma v^i\).
The first equality's positive charged-level return has therefore been evaluated by the second equality, not discarded. Since \(\kappa_0=0\),

\[
\boxed{w_2\kappa_1=2\kappa_0^+(X).}
\tag{28}
\]

For higher primary anti-invariant states this simplification has an exact boundary. If \(w\) is primary of even weight \(s\ge2\), \(r_0w=-w\), and \(X=o_H(w)\), the same subtraction of \(w_{s-1}\kappa_0=0\) from \(w_s\kappa_1\) gives

\[
\boxed{
w_s\kappa_1
=s\kappa_0^+(X)
+\sum_{j=1}^{s-2}\binom{s-1}{j-1}
\sum_i(w_ju_i)_{s+h-2-j}\sigma v^i.}
\tag{29}
\]

Each state \(w_ju_i\) in the last line is at charged level \(s-j-1>0\). For \(s=2\) the sum is empty and (28) results. No vanishing of these higher partners is inferred. Formula (29) concerns an actual primary state when supplied; it does not introduce a rational primary projection on a general necklace.

## Integral boundary norm and half-return

For this state-level statement, supply a full magnetic vertex lattice stable under \(\sigma\), with integral normalized invariant form, and require \(X\) to preserve its positive top lattice \(L\). Choose \(c_{\rm top}\in R\setminus\{0\}\) such that the actual reflected top tensor

\[
c_{\rm top}\Gamma_\beta=c_{\rm top}\sum_i u_i\otimes\sigma v^i
\quad\text{lies in }L\otimes_RL.
\tag{30}
\]

The tensor \(c_{\rm top}(X\otimes1)\Gamma_\beta\) is then integral and antisymmetric. In an integral basis of \(L\), write it as

\[
\sum_{i<j}b_{ij}(u_i\otimes u_j-u_j\otimes u_i),
\qquad b_{ij}\in R.
\tag{31}
\]

There is no diagonal term because \(R\) has no two-torsion. Since \(h\) is odd and the charged top product \(a\star b=a_{h-1}b\) is alternating, the literal integral state

\[
\Lambda_X=\sum_{i<j}b_{ij}(u_i\star u_j)
\tag{32}
\]

satisfies

\[
\boxed{c_{\rm top}\kappa_0^+(X)=2\Lambda_X,\qquad
w_2(c_{\rm top}\kappa_1)=4\Lambda_X.}
\tag{33}
\]

This is an explicit norm preimage and an actual next-level return, without forming a half-projector. It does not make \(\kappa_0^+(X)\) zero.

If \(YB\) also preserves the chosen top lattice, let \(\mathcal R_{>0}(X,YB)\) denote the right side of (18) with its \(t=0\) charged summand omitted, and retain \(a_0=(-1)^h\binom{N-1}{h}\) from (17). Equations (18) and (33) give the exact half-return

\[
\boxed{
c_{\rm top}^2\mathcal R_{>0}(X,YB)
=-2a_0 B\bigl(c_{\rm top}\kappa_0^-(YB),\Lambda_X\bigr).}
\tag{34}
\]

All positive charge-two levels \(1,\ldots,h\) and every nonvacuum neutral correction, including (22), remain inside \(\mathcal R_{>0}\). Under the stated full-model premise the displayed half is integral. Equation (34) is a genuine norm relation for that combined return, with its half specified for a subsequent modulo-four calculation.

Its scalar is not \(\operatorname{Tr}(XYB)\): that scalar has already canceled in (17). Moreover, (30) is a full state-action premise. Applying (34) to \(B_{\rm eff}\) requires its actual clearing and the original source-coevaluation coefficients to be retained. A selected bound for the old neutral matrices does not automatically supply the same state lattice or the same scalar \(c_{\rm top}\).

## Complete selected secondary term

The first-source folding (7) can be inserted into the whole selected comparison without changing its modulus-four scope. Let \(A_{\ne2}=\bigoplus_{0\le a\le2N,\ a\ne2}A_a\), and restrict \(\mathsf A^{\rm rel},\mathsf C^{\rm rel}\) to this sum. Keep the selected physical-grade operator \(T_{\rm sel}\), the even vacuum scalar \(V\), and \(q=\operatorname{Tr}T_{\rm sel}\) from the relative norm note. Define

\[
\begin{aligned}
\mathsf M^{(2)}
&=T_{\rm sel}^2
\oplus\left(-\epsilon\mathsf C^{\rm rel}|_{A_{\ne2}}\right)
\oplus(G_2B_{\rm eff}),\\
\mathsf S^{(2)}
&=\Omega+e_2(T_{\rm sel})
+\epsilon\operatorname{Tr}\left(\mathsf A^{\rm rel}|_{A_{\ne2}}\right)
+\epsilon\operatorname{Tr}\mathsf R_2.
\end{aligned}
\tag{35}
\]

The new final block acts on the actual top \(H\). Equations (2)–(7) prove the exact whole-defect identity

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}\mathsf M^{(2)}+V^2
+2\left(\mathsf S^{(2)}+Vq\right).}
\tag{36}
\]

Suppose the original selected mode premise on the canonical necklace lattice gives a common \(c=\pi^d\) as in equation (33) of the relative norm note. Then \(cB_{\rm eff}\), \(cG_2\), \(cT_{\rm sel}\), and the required \(c^2\)-cleared compressed returns are integral. Consequently the actual operator

\[
\mathsf M_c^{(2)}
=(cT_{\rm sel})^2
\oplus\left(-\epsilon c^2\mathsf C^{\rm rel}|_{A_{\ne2}}\right)
\oplus\left((cG_2)(cB_{\rm eff})\right)
\tag{37}
\]

is integral. Put

\[
\mathsf S_c^{(2)}
=c^2\Omega+e_2(cT_{\rm sel})
+\epsilon c^2\operatorname{Tr}\left(\mathsf A^{\rm rel}|_{A_{\ne2}}\right)
+\epsilon c^2\operatorname{Tr}\mathsf R_2.
\tag{38}
\]

Since \(V\) is even, the complete formula is

\[
\boxed{
c^2\frac{E_0}{m}
\equiv\operatorname{Tr}\mathsf M_c^{(2)}
+2\mathsf S_c^{(2)}\pmod{4R}.}
\tag{39}
\]

Relative to the earlier secondary scalar, the exact change is

\[
\mathsf S_c^{(2)}-\mathsf S_c
=-\epsilon c^2\operatorname{Tr}\mathsf A_{2,0}(B_{\rm eff}).
\tag{40}
\]

Thus the first-source replacement has moved its half-return explicitly. The terms \(\Omega\), \(e_2\), the other neutral grades and every original coefficient extraction remain. The rational expansion (10) is not used to infer integrality of (37); the latter follows directly from the selected actual maps. No neutral Gram scalar has been divided.

The new state-product conclusion is the exact crossing (17) and its anti-necklace null relation (18), together with the current term (21) and genuine higher-state return (28)–(34). These explain why this natural four-top crossing construction does not supply a witness for \(\operatorname{Tr}\mathsf M_c^{(2)}\): it cancels the marked skew-square before constraining its retained companions. Equation (34) controls the half of a different explicit combined return. A further actual relation is still needed to connect those companions to the first trace and to \(\mathsf S_c^{(2)}\). The universal Lin–Pei proposition remains unresolved.
