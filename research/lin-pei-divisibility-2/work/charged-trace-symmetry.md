# Charged trace symmetry

Author derivation, 2026-10-27. The [entry](../ENTRY.md) was read in full. This note reduces every quadratic scalar in the [complete charged row formula](charged-mobius-row-contraction.md) to the simultaneous invariant space of two actual base involutions. After its actual pairing conductor is retained, every odd-weight quadratic scalar is divisible by four at two. Every even-weight residue modulo four is determined by a diagonal tensor quotient at half the weight, using one-point traces, two-point traces and the second characteristic-polynomial coefficient of its actual zero-mode matrices.

When the lattice is stable under divided positive Möbius operators, the half-weight quotient is further constrained by a Frobenius descent of those operators. This is a restriction on actual residue classes, not an assertion that every residual invariant lifts to a quasiprimary state. The new divisibility bounds do not remove the row projector conductor or the derivative Gram factors in the complete charged formula. An explicit stress-square line remains in the even-weight quotient and retains the critical dimension.

## Actual symmetry

Use the [charged sewing setup](charged-sewing-reduction.md), with

\[
U=(V^{\otimes m})^{C_m},\qquad B=U\otimes U,\qquad
N=2nm,\qquad H=(U_{1,0})_{nm}\cong V_n.
\tag{1}
\]

The reflection intertwiner identifies the charged top with \(H\otimes H\), and its operator \(J\) is the ordinary flip. Put

\[
r_1=r_0\otimes1,\qquad r_2=1\otimes r_0=r,\qquad
s(u\otimes v)=v\otimes u,\qquad k=r_1r_2,\qquad\gamma=ks.
\tag{2}
\]

These are actual isometries of the invariant base form and commute with the Möbius action. The involutions \(k,s\) commute, while \(s r_1s=r_2\). Write \(O(a)=o_B(a)|_{H\otimes H}\) for a homogeneous state. The reflection identification gives

\[
J O(a)J=O(\gamma a).
\tag{3}
\]

Indeed, let \(X(u)=o_U(u)|_H\). On the tensor lowest space,

\[
O(u\otimes v)=X(u)\otimes X(r_0v).
\tag{4}
\]

Only the two individual zero modes can survive: the individual degree changes must both be nonnegative on the two lowest spaces and must sum to zero. Formula (3) follows by flipping the two factors in (4). The maps in (4) are the actual \(U\)-module actions, not the ordinary seed Zhu action.

For \(h\ge1\), let

\[
Q_h=\ker L_1\cap B_h,\qquad
E_h=Q_h^{s,k},\qquad
P_h=\frac14(1+k)(1+s)=\frac14(1+k)(1+\gamma).
\tag{5}
\]

The Möbius decomposition in the preceding note makes the restricted form on \(Q_h\) nondegenerate. On this space, \(P_h\) is a self-adjoint idempotent, so \(E_h\) is nondegenerate and its orthogonal complement is \(\ker P_h\). Moreover, \(rkr=k\) and \(rsr=ks\), so \(r\) preserves \(E_h\).

Let \(\Gamma_{Q_h}\) and \(\Gamma_{E_h}\) denote their actual form coevaluations. The quadratic scalar occurring in both charged contractions is

\[
z_h=\operatorname{Tr}_{H\otimes H}(JZ_h)
=\sum_{\Gamma_{Q_h}=\sum a\otimes a^\vee}
\operatorname{Tr}_{H\otimes H}\bigl(JO(a)O(ra^\vee)\bigr).
\tag{6}
\]

## Exact invariant reduction

For an isometry \(g\) of \(Q_h\), define

\[
T_h(g)=\sum_{\Gamma_{Q_h}=\sum a\otimes a^\vee}
\operatorname{Tr}_{H\otimes H}\bigl(JO(a)O(ga^\vee)\bigr).
\tag{7}
\]

The twisted cyclicity consequence of (3) is

\[
\operatorname{Tr}(JO(a)O(b))
=\operatorname{Tr}(JO(\gamma b)O(a)).
\tag{8}
\]

Move the isometry \(\gamma g\) from the first coevaluation factor to the second in (8). Symmetry of the coevaluation gives the exact identity

\[
T_h(g)=T_h(g^{-1}\gamma).
\tag{9}
\]

Starting with \(g=r\), the four successive arguments in (9) are

\[
r,\quad r\gamma,\quad r_1,\quad r_1\gamma,\quad r.
\]

Since (7) is linear in its endomorphism argument, averaging these four equal quantities gives

\[
T_h(r)=T_h\!\left(\frac14(r+r\gamma+r_1+r_1\gamma)\right)
=T_h(rP_h).
\tag{10}
\]

The identity \((1\otimes P_h)\Gamma_{Q_h}=\Gamma_{E_h}\) now proves

\[
\boxed{
z_h=\sum_{\Gamma_{E_h}=\sum a\otimes a^\vee}
\operatorname{Tr}_{H\otimes H}\bigl(JO(a)O(ra^\vee)\bigr).
}
\tag{11}
\]

Thus every quadratic row outside \(E_h\) disappears from the selected scalar exactly over the fraction field. This is not an integral averaging assertion. The singular OPE return states in the first charged contraction are not covered by (11).

## Lattice and conductor

Work over a characteristic-zero DVR \(R\) of residue characteristic two, with fraction field \(K\), uniformizer \(\pi\), and all the preceding data defined over \(K\). Supply a graded lattice \(\Lambda\subset U\), finite free in each weight and stable under \(r_0\), and a finite free lattice \(H_R\subset H\) preserved by every zero mode from the relevant grades of \(\Lambda\). No perfect form on either lattice is assumed. Put

\[
L_h=(\Lambda\otimes_R\Lambda)_h,\qquad
J_{Q,h}=Q_h\cap L_h,\qquad J_{E,h}=E_h\cap L_h.
\tag{12}
\]

These intersection lattices are saturated in the indicated ambient lattices. The actual reflected tensor and its conductor are

\[
\mathsf C_{E,h}=(1\otimes r)\Gamma_{E_h},\qquad
\delta_{E,h}=\min\{d\ge0:\pi^d\mathsf C_{E,h}
\in J_{E,h}\otimes_RJ_{E,h}\}.
\tag{13}
\]

Reflection preserves \(J_{E,h}\), so the same conductor clears \(\Gamma_{E_h}\). The tensor in (13) is symmetric: \(r\) is a self-adjoint involution of the restricted form. With a basis \(a_i\) of \(J_{E,h}\), write

\[
\pi^{\delta_{E,h}}\mathsf C_{E,h}
=\sum_{i,j}c_{ij}a_i\otimes a_j,\qquad
c_{ij}=c_{ji}\in R.
\tag{14}
\]

For \(a\in J_{E,h}\), the state \(\eta=ra\) is integral and swap invariant, because \(sra=r_1sa=rka=ra\). In terms of the ordinary zero-mode map \(X\),

\[
O(a)=(X\otimes X)(\eta).
\tag{15}
\]

In particular, all matrices in (15) are integral and commute with \(J\).

There is an explicit comparison with the conductor \(\delta_{Q,h}\) of \(\Gamma_{Q_h}\) in \(J_{Q,h}\otimes J_{Q,h}\):

\[
\boxed{\delta_{E,h}\le\delta_{Q,h}+v_\pi(4).}
\tag{16}
\]

Indeed, \(4P_h\) preserves \(J_{Q,h}\), so
\(4\pi^{\delta_{Q,h}}\Gamma_{E_h}
=(1\otimes4P_h)\pi^{\delta_{Q,h}}\Gamma_{Q_h}\)
is integral in \(J_{Q,h}\otimes J_{Q,h}\). It lies in \(E_h\otimes E_h\). Saturation over a DVR gives

\[
(J_{Q,h}\otimes J_{Q,h})\cap(E_h\otimes_KE_h)
=J_{E,h}\otimes J_{E,h},
\]

which proves (16). This estimate can spend the entire factor of four obtained below. Keeping the actual value of \(\delta_{E,h}\), rather than replacing it by zero, is essential.

## Integral norm contraction

For integral endomorphisms of \(H_R\otimes H_R\), set

\[
b(A,B)=\operatorname{Tr}(JAB),\qquad q(A)=b(A,A),\qquad
\mathcal N(X,Y)=X\otimes Y+Y\otimes X.
\tag{17}
\]

On the swap-invariant submodule, \(b\) is symmetric. The flip trace identity
\(\operatorname{Tr}(J(X\otimes Y))=\operatorname{Tr}(XY)\)
gives

\[
\begin{aligned}
b(\mathcal N(X,Y),\mathcal N(U,V))
&=2\operatorname{Tr}(XUYV)+2\operatorname{Tr}(XVYU),\\
b(\mathcal N(X,Y),Z\otimes Z)
&=2\operatorname{Tr}(XZYZ),\\
q(\mathcal N(X,Y))&=4\operatorname{Tr}(X^2Y^2).
\end{aligned}
\tag{18}
\]

For example, the two mixed terms in the last line are
\(\operatorname{Tr}(XYYX)\) and \(\operatorname{Tr}(YXXY)\), both equal to \(\operatorname{Tr}(X^2Y^2)\) by cyclicity. Thus every norm-image matrix \(A\) and every swap-invariant matrix \(B\) satisfy

\[
b(A,B)\in2R,\qquad q(A)\in4R.
\tag{19}
\]

The first conclusion follows by writing \(B\) in diagonal and norm basis tensors. For a sum of norm matrices, the second follows from (18) and the polarization term \(2b\). Consequently, for any symmetric integral coefficient matrix \((c_{ij})\) and norm-image matrices \(A_i\),

\[
\sum_{i,j}c_{ij}b(A_i,A_j)
=\sum_i c_{ii}q(A_i)+2\sum_{i<j}c_{ij}b(A_i,A_j)\in4R.
\tag{20}
\]

These are identities for integral matrices. They use neither diagonalization of \(J\) over \(R\) nor a perfect adjoint form.

If \(h\) is odd, every integral swap-invariant state in \(L_h\) is a sum of tensors \(u\otimes v+v\otimes u\). There is no equal-factor diagonal, since the two factor weights would have to be \(h/2\). Applying (20) to (14) and (15) proves

\[
\boxed{\pi^{\delta_{E,h}}z_h\in4R\qquad(h\text{ odd}).}
\tag{21}
\]

This covers every odd quasiprimary weight, including those entering only the second contraction at weights above \(N\).

## Even diagonal residue

Let \(h=2r\), and choose an \(R\)-basis \(u_\alpha\) of \(\Lambda_r\). Every \(\eta_i=ra_i\) from (14) has a decomposition

\[
\eta_i=\sum_\alpha d_{i\alpha}u_\alpha\otimes u_\alpha
+\text{an integral norm tensor},\qquad d_{i\alpha}\in R.
\tag{22}
\]

Put

\[
X_\alpha=X(u_\alpha),\qquad
H_{\alpha\beta}=\sum_{i,j}c_{ij}d_{i\alpha}d_{j\beta}.
\tag{23}
\]

The matrix \(H\) is integral and symmetric. Replacing any \(O(a_i)\) by its diagonal part changes the symmetric contraction (14) by an element of \(4R\): the diagonal change is \(q(A+N)-q(A)=2b(A,N)+q(N)\), and the off-diagonal change has an additional factor two. Equations (18) and (19) therefore yield

\[
\begin{aligned}
\pi^{\delta_{E,2r}}z_{2r}
\equiv{}&\sum_\alpha H_{\alpha\alpha}\operatorname{Tr}(X_\alpha^4)\\
&+2\sum_{\alpha<\beta}H_{\alpha\beta}
\bigl(\operatorname{Tr}(X_\alpha X_\beta)\bigr)^2
\pmod{4R}.
\end{aligned}
\tag{24}
\]

Here the exact off-diagonal term before reduction is
\(2H_{\alpha\beta}\operatorname{Tr}((X_\alpha X_\beta)^2)\).
The replacement in (24) uses
\(\operatorname{Tr}(Y^2)=(\operatorname{Tr}Y)^2-2e_2(Y)\)
for an integral matrix \(Y\).

There is a further reduction of the fourth matrix power. Write \(e_i(X)\) for the coefficient determined by
\(\det(1+tX)=\sum_i e_i(X)t^i\), with \(e_1(X)=\operatorname{Tr}X\). Newton's identity gives

\[
\operatorname{Tr}(X^4)
=e_1(X)^4-4e_1(X)^2e_2(X)+2e_2(X)^2
+4e_1(X)e_3(X)-4e_4(X).
\tag{25}
\]

Hence the complete even-row residue is

\[
\boxed{
\begin{aligned}
\pi^{\delta_{E,2r}}z_{2r}
\equiv{}&\sum_\alpha H_{\alpha\alpha}
\left[(\operatorname{Tr}X_\alpha)^4+2e_2(X_\alpha)^2\right]\\
&+2\sum_{\alpha<\beta}H_{\alpha\beta}
\bigl(\operatorname{Tr}(X_\alpha X_\beta)\bigr)^2
\pmod{4R}.
\end{aligned}}
\tag{26}
\]

Thus no fourth matrix moment is needed to compute this residue. The coefficients in \(H\) still come from the actual restricted reflected coevaluation.

## Canonical Frobenius quotient

Formula (26) has an intrinsic source independent of the basis in (22). Set \(A=R/2R\), allowing ramification, and let \(F:A\to A\) be Frobenius. For a graded \(A\)-module \(M\), write \(F^*M=A\otimes_{F,A}M\). There is a canonical isomorphism

\[
\frac{(\Lambda\otimes_R\Lambda)_h^s}
{(1+s)(\Lambda\otimes_R\Lambda)_h}
\cong
\begin{cases}
0,&h\text{ odd},\\
F^*(\Lambda_r/2\Lambda_r),&h=2r.
\end{cases}
\tag{27}
\]

The map in even weight sends \(1\otimes\bar u\) to the class of \(u\otimes u\). It is additive because the cross term is a norm, and it is Frobenius semilinear because \((cu)\otimes(cu)=c^2(u\otimes u)\). A basis shows that it is an isomorphism: the quotient retains precisely the diagonal coefficients modulo two.

On this quotient, \(b\bmod2\) and \(q\bmod4\) are well-defined by (19). If \(t_r(u,v)=\operatorname{Tr}(X(u)X(v))\), their values on diagonal generators are

\[
\begin{aligned}
\bar b(1\otimes\bar u,1\otimes\bar v)
&=\overline{t_r(u,v)}^{\,2},\\
\bar q(1\otimes\bar u)&=\operatorname{Tr}(X(u)^4)\pmod{4R},\\
\bar q(d+e)-\bar q(d)-\bar q(e)&=2\bar b(d,e).
\end{aligned}
\tag{28}
\]

In the last line, multiplication by two means the canonical map \(R/2R\to2R/4R\). Scalar homogeneity of \(\bar q\) uses the square of any lift of a scalar in \(A\); this is well-defined modulo four. Thus (24) is a quadratic contraction on the Frobenius quotient, and (26) computes its quadratic refinement with characteristic-polynomial data. The argument uses the quotient by \(2R\), not merely the residue field \(R/\pi R\), so it retains the stated modulus in the ramified case.

There is a further actual restriction if \(\Lambda\) is stable under every relevant divided operator \(L_1^{[j]}=L_1^j/j!\). Let \(d(a)\) denote the class of \(ra\) in the even quotient (27). Since \(a\in E_{2r}\),

\[
\boxed{
F^*(\overline{r_0})d(a)=d(a),\qquad
F^*(\overline{L_1^{[j]}})d(a)=0\quad(1\le j\le r).
}
\tag{29}
\]

For a proof, the integral polynomial action \(\exp(tL_1)=\sum_jt^jL_1^{[j]}\) fixes \(ra\) exactly, since \(L_1ra=0\). On the quotient (27), its action on a diagonal generator is

\[
\left[\exp(tL_1)u\otimes\exp(tL_1)u\right]
=\sum_jt^{2j}\left[L_1^{[j]}u\otimes L_1^{[j]}u\right].
\tag{30}
\]

Every cross term is a norm. Comparing powers of \(t\) proves the divided-operator statement; the \(k\)-invariance gives the reflection statement. This identifies a finite half-weight source for every even-row residue: the simultaneous kernel in (29). It does not identify that kernel with the reduction of an actual \(r_0\)-fixed quasiprimary lattice. Neither reduction of kernels nor lifting of invariants is automatic here.

## Secondary trace residue

The half-weight description gives a precise sufficient condition for one more factor of two. Suppose every diagonal class that occurs in (22) can be expressed using generators \(1\otimes\bar u_\alpha\) whose integral lifts satisfy

\[
\operatorname{Tr}X(u_\alpha)\in2R.
\tag{31}
\]

The chosen lifts need not form a basis of all \(\Lambda_r\). They suffice to express each \(ra_i\) modulo norms, and the definition (23) applies to such a generating list. Then (26) proves

\[
\pi^{\delta_{E,2r}}z_{2r}\in2R,
\tag{32}
\]

and computes the remaining residue exactly:

\[
\boxed{
\frac{\pi^{\delta_{E,2r}}z_{2r}}2
\equiv\sum_\alpha\bar H_{\alpha\alpha}\,\overline{e_2(X_\alpha)}^{\,2}
+\sum_{\alpha<\beta}\bar H_{\alpha\beta}
\overline{\operatorname{Tr}(X_\alpha X_\beta)}^{\,2}
\pmod{2R}.
}
\tag{33}
\]

This is the Frobenius twist of the second characteristic-coefficient quadratic form on the trace-even action. The elementary identity

\[
e_2(X+Y)=e_2(X)+e_2(Y)+\operatorname{Tr}X\operatorname{Tr}Y-\operatorname{Tr}(XY)
\tag{34}
\]

shows its polar form modulo two. Equation (33), rather than tracelessness alone, is the remaining condition for divisibility by four in this situation.

There is one unconditional half-weight application within the supplied lattice premise. The space \(U_1\) is the diagonal copy of \(V_1\), and physical reflection fixes it pointwise. Its zero modes on \(H\) are skew-adjoint for a nondegenerate bilinear form, hence have trace zero. Therefore

\[
\boxed{\pi^{\delta_{E,2}}z_2\in2R.}
\tag{35}
\]

If \(V_1=0\), then \(U_1=0\), the quotient (27) at weight two vanishes, and the stronger bound is

\[
\boxed{\pi^{\delta_{E,2}}z_2\in4R\qquad(V_1=0).}
\tag{36}
\]

For completeness, the adjoint statement does not require a perfect or positive form. Let \(f:U_{1,0}\to U_{-1,0}\) be the reflection intertwiner, and define \(\beta(u,v)=\langle u,fv\rangle\) using the nondegenerate contragredient pairing. Relative to \(\beta\otimes\beta\), \(J\) is self-adjoint and quasiprimary covariance gives

\[
O(a)^\dagger=(-1)^hO(ka),\qquad a\in Q_h.
\tag{37}
\]

The one-factor version proves the current assertion used in (35). It also gives

\[
\operatorname{Tr}(JO(a))=0\qquad(a\in E_h,\ h\text{ odd}).
\tag{38}
\]

The factor four in (21) uses the norm-tensor calculation in addition to this vanishing. For general even weight, (29) does not by itself supply the trace-even lifts required in (31).

## Actual even survivor

The even quotient is nontrivial in the actual VOA, independently of possible lattice complications. Let \(\omega_U\) be the conformal vector of \(U\), of central charge \(24nm\), and set

\[
a=\omega_U\otimes\omega_U\in E_4.
\tag{39}
\]

Both factors are quasiprimary, so \(a\) is quasiprimary; it is fixed by \(s,k,r\). Its form and top action are

\[
(a,a)=(12nm)^2,\qquad O(a)=(nm)^2I_{H\otimes H}.
\tag{40}
\]

To see an integral diagonal survivor for any supplied lattice, choose a primitive generator \(u\) of the saturated rank-one lattice \(K\omega_U\cap\Lambda_2\). Then \(u\otimes u\in J_{E,4}\) has a nonzero class in (27): extend \(u\) to a basis of \(\Lambda_2\), where its diagonal coefficient is one. It lies on the same generic line as \(a\). The line contribution below is unchanged by this rescaling; no integrality or primitivity of \(\omega_U\) itself is required.

The line \(Ka\) is nondegenerate and \(r\)-stable, so it has an actual orthogonal coevaluation summand inside \(E_4\). With \(D=\dim V_n=\operatorname{Tr}J\), its contribution to the quadratic scalar is

\[
\boxed{
z_{4,\,Ka}=\frac{\operatorname{Tr}(JO(a)^2)}{(a,a)}
=\frac{(nm)^2D}{144}.
}
\tag{41}
\]

This is only a summand of \(z_4\). It does not evaluate the full weight-four row, its singular OPE returns, or the selected defect. It exhibits an actual diagonal survivor whose normalized trace still contains the critical dimension. The symmetry argument cannot discard this class.

## Retained arithmetic task

In the [complete charged formula](charged-mobius-row-contraction.md#complete-charged-formula), the quadratic coefficient of \(z_h\) is

\[
\begin{cases}
\displaystyle(-1)^h\left[
\frac{w_{h,0}(N)}{t_h(N)}
-\frac{\binom{2N-1}{h-1}^2}{t_h(2N)}\right],&1\le h\le N,\\[1.2ex]
\displaystyle-\frac{(-1)^h\binom{2N-1}{h-1}^2}{t_h(2N)},&N<h\le2N.
\end{cases}
\tag{42}
\]

Equations (11), (21), (26), and (29) apply to those actual scalars. They leave the coefficients (42) unchanged. The positive-weight OPE returns, the actual conductor \(\delta_{E,h}\), and both derivative Gram factors remain part of the arithmetic calculation. Formula (16) prevents treating the invariant reduction as a free integral projection.

The new finite target in even weight is the actual coevaluation-induced quadratic form on the half-weight module in (29), with the residue (26), or (33) when trace-even lifts are available. Recombination before quasiprimary projection may control its conductor more efficiently; this note does not assume such a cancellation. The current and weight-two primary estimates retain their stronger specialized conclusions. No VOA-family divisibility scan or independent audit of unchanged work was added. The universal Lin–Pei proposition remains unresolved.
