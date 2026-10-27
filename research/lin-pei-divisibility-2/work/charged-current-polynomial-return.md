# Charged current polynomial return

Author derivation, bounded batch 46, from local commit \(ccba9f2\). The [entry](../ENTRY.md) and current next step were reread. A finite polynomial generalized inverse removes the current mark on its invertible Fitting summand. It leaves the actual generalized zero eigenspace and the raised charged-source return. The primitive cocycle cancels only after its first and secondary contributions are combined. This gives a precise reformulation of the complete defect, not its vanishing.

## Actual Fitting polynomial

Put \(h=nm\), \(N=2h\), and \(\epsilon=(-1)^h\). Retain the original current operator and selected lattice
\[
C=C_0=m\mathcal R_{1,0}\in\operatorname{End}_K(H),
\qquad H=P^+_h\simeq V_n,\qquad H_R=S_n.
\]
Let \(\delta_1\) be the original current coevaluation conductor and put \(a=\pi^{\delta_1}\), so \(A=aC\) is integral on \(H_R\). Write the actual characteristic polynomial
\[
\chi_A(t)=t^r q(t),\qquad q(0)=q_0\ne0,\qquad q\in R[t].
\tag{1}
\]
The case \(r=0\) is allowed; if \(A\) is nilpotent then \(q=1\). No diagonalizability is assumed.

Let \(b(t)\) be the truncation of \(q(t)^{-1}\) modulo \(t^r\), and define
\[
\begin{aligned}
\Pi_0&=q(A)b(A),\qquad \Pi_\times=I-\Pi_0,\\
v(t)&=-\frac{q(t)-q_0}{tq_0},\qquad
D=a\Pi_\times v(A).
\end{aligned}
\tag{2}
\]
For \(r=0\), take \(\Pi_0=0\). All matrices in (2) are polynomials in the actual \(C\). Cayley–Hamilton and
\(q(t)b(t)\equiv1\pmod{t^r}\), \(tv(t)\equiv1\pmod{q(t)}\)
prove
\[
\boxed{
\Pi_0^2=\Pi_0,\quad
H_0:=\Pi_0H=\ker A^r,\quad
H_\times:=\Pi_\times H=\ker q(A),\quad
CD=DC=\Pi_\times,\quad D\Pi_0=0.}
\tag{3}
\]
The projectors need not preserve \(H_R\). Thus (3) is a Fitting decomposition over \(K\), not an integral orthogonal splitting. The entire generalized zero eigenspace, including its nilpotent action, remains a residual summand; \(D\) is zero there.

Every original insertion \(B=\mathcal R_{b,j}\), as well as \(B_{\rm eff}\), commutes with all current zero modes. Hence it commutes with \(C,\Pi_0,D\). These polynomials also commute with the current action. They are self-adjoint for the original reflected top form, because \(C\) is. Therefore
\[
\boxed{
B=B^0+B^\times,\qquad
B^0=\Pi_0B,\quad B^\times=\Pi_\times B,\quad
\widetilde B=DB,\quad C\widetilde B=B^\times.}
\tag{4}
\]
These are actual marked top inputs, not new freely chosen matrices. Since the original \(B\) is self-adjoint and commutes with \(D\), the insertion \(DB\) is self-adjoint as well.

## Exact denominator

A computable sharp matrix cost is obtained without estimating the eigenvalues separately. Put \(d_H=\dim H\) and
\[
\mathcal N(z)=(-1)^{d_H}\operatorname{adj}(A-zI),
\qquad
(A-zI)^{-1}=\frac{\mathcal N(z)}{z^r q(z)}.
\]
Its Laurent expansion at zero gives
\[
\boxed{
\Pi_0=-[z^{r-1}]\frac{\mathcal N(z)}{q(z)},\qquad
a^{-1}D=[z^r]\frac{\mathcal N(z)}{q(z)}.}
\tag{5}
\]
The first coefficient is zero when \(r=0\). On the nilpotent summand the resolvent has only its finite principal part; on the invertible summand its constant term is \(A^{-1}\). This proves both identities, including the nilpotent case.

Define the actual integral numerator matrices
\[
N_E=-q_0^r[z^{r-1}]\frac{\mathcal N(z)}{q(z)},\qquad
N_D=q_0^{r+1}[z^r]\frac{\mathcal N(z)}{q(z)}.
\]
Let \(v_{\min}(X)\) be the minimum valuation of the entries of a matrix in the original \(H_R\)-basis, with \(v_{\min}(0)=+\infty\). The least matrix clearing exponents are exactly
\[
\boxed{
\begin{aligned}
\mu_E&=\bigl(r\,v_\pi(q_0)-v_{\min}(N_E)\bigr)_+,\\
\mu_D&=\bigl((r+1)v_\pi(q_0)-\delta_1-v_{\min}(N_D)\bigr)_+.
\end{aligned}}
\tag{6}
\]
This retains every numerator cancellation. The coarser bounds
\(\mu_E\le r\,v_\pi(q_0)\) and
\(\mu_D\le((r+1)v_\pi(q_0)-\delta_1)_+\)
are not substituted for (6) when the exact entries are available.

For a literal polynomial source, reduce (2) to its unique degree-\(<d_H\) representative modulo \(\chi_A\). The negative minimum valuation of its coefficients is the exact cost of that coefficient presentation. It can exceed (6), because evaluation on the actual \(A\) may cancel matrix entries. A matrix cost is not silently assigned to an unevaluated polynomial or to a canonical tensor-state representative.

Inserting \(DB\) into an original mode word also needs its actual map bound. For the finite family of return maps \(\mathcal L_\lambda\) being used, the sharp additional marked-return exponent relative to a proposed \(c^2\) is
\[
\nu_{\rm ret}
=\max_{\lambda,B}
\left(-v_{\min}\bigl(c^2\mathcal L_\lambda(DB)\bigr)\right)_+,
\tag{7}
\]
with the generalized-zero rows recorded similarly. This is finite actual data. A bound for \(c^2\mathcal L_\lambda(B)\) alone does not prove that (7) is zero. Under a supplied bound on all constituent top-labelled maps, coefficient insertion gives the expected bound by \(\mu_D\); the weaker composed-matrix premise does not imply that stronger hypothesis.

## Unmarked relative source

Use the actual operators \(P_a,H_{P_a}\) and the raised charged map
\[
\mathfrak q(u)=\sum_i\jmath(x_i)_{-1}(x^i)_0u
\quad\text{of weight }h+1
\]
from [the current boundary](charged-diagonal-current-boundary.md#raised-charged-source-and-primitive-norm). For the original indices \(p=N-a+i-1\), \(q=a-i-1\), retain
\[
\begin{aligned}
\mathcal E_{a,i}^{\mathfrak q}(B)
=\sum_{j,k}B_{kj}\Bigl(
&(\mathfrak q(v^j))_{p+1}(u_k)_q\\
&+(v^j)_p(\mathfrak q(u_k))_{q+1}\Bigr).
\end{aligned}
\tag{8}
\]
The intermediate charged grade is still \(h+i\). Apply the already established Ward identity to the actual current-invariant insertion \(\widetilde B=DB\). Equations (3)–(4) give
\[
\boxed{
\begin{aligned}
[(P_a)_{A_a},\mathsf C_{a,i}(\widetilde B)]
={}&\mathsf C_{a,i}(B^\times)
+\beta_a\mathcal E_{a,i}^{\mathfrak q}(\widetilde B)\iota_a
-2H_{P_a}\mathcal T_{a,i}(\widetilde B)\iota_a,\\
[(P_a)_{A_a},\mathsf A_{a,i}(\widetilde B)]
={}&\mathsf A_{a,i}(B^\times)
+\alpha_a\mathcal E_{a,i}^{\mathfrak q}(\widetilde B)\iota_a
-H_{P_a}\mathcal T_{a,i}(\widetilde B)\iota_a.
\end{aligned}}
\tag{9}
\]
No field is commuted through \(D\). It acts only on its stated original top index, and (8) is evaluated with that mark in place.

Apply the full original extractor
\[
\operatorname{Rel}_a(F)
=\mathbf1_{a\le N}\sum_{i=0}^{N}
F_{a,i}(\mathcal R_{N-a,N-i})
-F_{a,0}(\mathcal R_{2N-a,0}),
\qquad0\le a\le2N.
\tag{10}
\]
Let \(\mathsf C^0,\mathsf A^0\) be the returns with \(\Pi_0B\);
let \(\mathsf E_\beta^D,\mathsf E_\alpha^D\) be the respective raised returns in (9) with \(DB\); and let \(\mathsf H^D\) be its cocycle return before the factors two and one. These names include the entire extractor (10). Taking traces in (9) proves
\[
\boxed{
\begin{aligned}
\operatorname{Tr}\mathsf C^{\rm rel}
&=\operatorname{Tr}\mathsf C^0
-\operatorname{Tr}\mathsf E_\beta^D
+2\operatorname{Tr}\mathsf H^D,\\
\operatorname{Tr}\mathsf A^{\rm rel}
&=\operatorname{Tr}\mathsf A^0
-\operatorname{Tr}\mathsf E_\alpha^D
+\operatorname{Tr}\mathsf H^D.
\end{aligned}}
\tag{11}
\]
In particular, the complete reflected combination is explicitly
\[
\boxed{
\Xi=\Xi^0+\epsilon\operatorname{Tr}
\bigl(\mathsf E_\beta^D-2\mathsf E_\alpha^D\bigr),\qquad
\Xi^0=\epsilon\bigl(2\operatorname{Tr}\mathsf A^0
-\operatorname{Tr}\mathsf C^0\bigr).}
\]
The two cocycle contributions cancel only in this combined expression. Thus removing the current mark on \(H_\times\) leaves a specified generalized-zero return and a specified raised-source return. It does not remove either.

## Complete first and secondary term

Use the original, unfurled complete comparison
\[
\frac{E_0}{m}
=\operatorname{Tr}\mathsf M+V^2
+2(\mathsf S+Vq),
\]
where
\[
\mathsf M=T_{\rm sel}^2\oplus(-\epsilon\mathsf C^{\rm rel}),
\qquad
\mathsf S=\Omega+e_2(T_{\rm sel})
+\epsilon\operatorname{Tr}\mathsf A^{\rm rel},
\qquad q=\operatorname{Tr}T_{\rm sel}.
\]
Define the transformed first and secondary returns by
\[
\begin{aligned}
\operatorname{Tr}\mathsf M^\sharp
&=\operatorname{Tr}T_{\rm sel}^2
-\epsilon\operatorname{Tr}\mathsf C^0
+\epsilon\operatorname{Tr}\mathsf E_\beta^D,\\
\mathsf S^\sharp
&=\Omega+e_2(T_{\rm sel})
+\epsilon\operatorname{Tr}\mathsf A^0
-\epsilon\operatorname{Tr}\mathsf E_\alpha^D.
\end{aligned}
\tag{12}
\]
Equation (11) records the cocycle at both placements:
\[
\operatorname{Tr}\mathsf M
=\operatorname{Tr}\mathsf M^\sharp-2\epsilon\operatorname{Tr}\mathsf H^D,
\qquad
\mathsf S=\mathsf S^\sharp+\epsilon\operatorname{Tr}\mathsf H^D.
\]
Consequently the exact complete identity is
\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}\mathsf M^\sharp+V^2
+2(\mathsf S^\sharp+Vq).}
\tag{13}
\]
This is the complete marked-return effect of the polynomial operation. It is an equality of the actual finite maps and their traces; no canonical tensor-state identity is inferred from the polynomial top action. Both selected squares, \(\Omega\), \(e_2\), all positive partners and both sums remain. The \(H_P\) contribution cancels between the two displayed placements; it has not been discarded from either one separately. No physical square has been transported. If one is later compressed, its original
\(\alpha_h o(\mathfrak J_\Phi)\iota_h\)
return and corresponding \(H_D\) correction must still be retained.

At the original normalization \(c^2\), (13) gives a usable modulo-four reformulation only after the actual marked and generalized-zero returns in (7) are controlled there, including the existing current cocycle cost. Clearing them by a further \(\pi^\nu\) proves a statement at that larger scalar and does not authorize canceling \(\pi^\nu\). The earlier exterior-current conductor \(\gamma\) and the canonical-state conductor of \(B_{\rm eff}\) remain separate; the finite polynomial construction supplies neither improvement.

A sufficient additional condition is an actual integral relation, at the original \(c^2\), for the entire tuple
\[
\boxed{
c^2\left(
\operatorname{Tr}T_{\rm sel}^2
-\epsilon\operatorname{Tr}\mathsf C^0
+\epsilon\operatorname{Tr}\mathsf E_\beta^D
+2\Omega+2e_2(T_{\rm sel})
+2\epsilon\operatorname{Tr}\mathsf A^0
-2\epsilon\operatorname{Tr}\mathsf E_\alpha^D
\right)\in4R.}
\tag{14}
\]
The even vacuum terms have their original valid selected bound. Formula (14) is not reduced to an unmarked trace on \(H_\times\), nor inferred from integrality of \(D\). It specifies the residual source that must actually cancel.

## Retained zero eigenspace

There is an actual reason not to assume \(\Pi_0=0\). If \(n\ge2\), then
\[
0\ne L_{-n}\mathbf1\in V_n,\qquad
x_0L_{-n}\mathbf1=0\quad(x\in V_1),\qquad
C\,L_{-n}\mathbf1=0.
\tag{15}
\]
Current zero modes commute with Virasoro modes and kill the vacuum. Nonvanishing follows from
\[
L_nL_{-n}\mathbf1
=\frac{c_V}{12}(n^3-n)\mathbf1,\qquad c_V=24n>0.
\]
Thus the generalized-zero summand is nonzero in this entire range. This does not prove that the complete \(\Pi_0B\) return in (14) is nonzero; its correlated cancellation remains part of the task. For \(n=1\), the actual finite matrix determines the kernel and no blanket assertion is made.

The new author checks are the two polynomial congruences behind (3), the resolvent coefficients and exact numerator costs (5)–(6), and the signs and factor-two placement in (11)–(13). No spectral family, unchanged audit or new numerical divisibility scan was used. The polynomial method yields the explicit residual criterion (14); it does not prove universal divisibility.
