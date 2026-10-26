# Permutation relative trace

Author derivation, 2026-10-27, batch 41. The [entry](../ENTRY.md) was read in full. The chiral necklace pairs in the actual cyclic tensor reflection class admit an exact marked-mode comparison. Their two scalar evaluations differ by an actual commutator with the physical reflection. This commutator has no vacuum, weight-one, or weight-two singular return. Its generating function has an integral odd-degree palindromic reduction, and the complete first convolution has explicit Lucas-polynomial coefficients with shifted dyadic support.

These statements apply to the actual lattice \(U_{\mathcal O}=(S^{\otimes m})^{C_m}\) and its canonical charged module \(S_{n+mi}\). They introduce no quasiprimary projector or new inverse form. The reflection-class calculation supplies the necklace coefficients; the result here supplies their actual mode evaluators. The first and second grade contributions are not asserted to cancel. The same-charge positive output in the physical-grade formula for \(\tau_{\mathrm{rel}}\), and the secondary term \(\Omega\) modulo four, remain.

## Actual marked kernel

Use

\[
h=nm,\qquad N=2h,\qquad
H=(U_{1,0})_h\cong V_n,
\tag{1}
\]

with the [canonical lattice](permutation-top-lattice.md)
\(H_{\mathcal O}=S_n\) and \((U_{1,0})_{h+i}=S_{n+mi}\).
Let \(\sigma\) be an actual involutive reflection lift to the cyclic extension, restricting to \(r_0\) on \(U\). Choose invariant-form dual top bases \(u_k\in H\), \(v^j\in(U_{-1,0})_h\). Write

\[
F_{jk}=B(u_j,\sigma u_k).
\tag{2}
\]

The [reflection lift](charged-reflection-lift.md#reflected-pairing) gives \(F^{\mathsf T}=F\). Let \(B_0\in\operatorname{End}_K(H)\) satisfy

\[
B_0^{\mathsf T}F=FB_0.
\tag{3}
\]

The application is \(B_0=\pi^{\delta_b}\mathcal R_{b,j}\), or an integral linear combination of these matrices. No integral perfection of \(F\) is needed.

For \(a\ge0\) and any integer \(i\), set

\[
p=N-a+i-1,\qquad q=a-i-1,
\qquad i^*=2a-N-i,
\tag{4}
\]

and define an actual degree-zero operator on \(U_a\):

\[
\mathcal T_{a,i}(B_0)
=\sum_{j,k}(B_0)_{kj}(v^j)_p(u_k)_q.
\tag{5}
\]

It is zero when \(i<0\), since its rightmost field would produce a charged state below weight \(h\). For \(w\in U_a\), let

\[
P_w(z)=B_U(w,z)w\qquad(z\in U_a)
\tag{6}
\]

be the actual rank-one base operator. If \(w\in(U_{\mathcal O})_a\), then \(P_w\) preserves that lattice because its form is integral. It is self-adjoint, even when the form is not perfect.

Let \(X_{a,i}(w):H\to(U_{1,0})_{h+i}\) be the complete opposite-field map from [the relative Frobenius reduction](charged-relative-frobenius.md#full-matrix-kernel). The marked version of the two-charged-mode trace identity is

\[
\boxed{
\operatorname{Tr}_H\bigl(X_{a,i}(w)^*X_{a,i}(w)B_0\bigr)
=(-1)^h\operatorname{Tr}_{U_a}
\bigl(P_w r_0\mathcal T_{a,i}(B_0)\bigr).}
\tag{7}
\]

To derive (7), insert the rank-one map into the actual coevaluation. If \(d_\alpha,d^\alpha\) are base Gram duals, then
\(\sum P_wd_\alpha\otimes d^\alpha=w\otimes w\).
The marked unreflected kernel has entries
\((-1)^h\operatorname{Tr}_{U_a}(A^\dagger(v^j)_p(u_k)_q)\)
when its coevaluation is marked by \(A\). Taking \(A=r_0P_w\), and using \(A^\dagger=P_wr_0\), gives the matrix \(X(w)^*X(w)\). Taking its trace against \(B_0\) gives exactly the index order in (5).

Define the chiral-pair difference

\[
\begin{aligned}
\kappa_{a,i}(w;B_0)
={}&\operatorname{Tr}_H(X_{a,i}(w)^*X_{a,i}(w)B_0)\\
&-\operatorname{Tr}_H(X_{a,i}(r_0w)^*X_{a,i}(r_0w)B_0).
\end{aligned}
\tag{8}
\]

Since \(P_{r_0w}=r_0P_wr_0\), cyclicity in (7) proves

\[
\boxed{
\kappa_{a,i}(w;B_0)
=(-1)^h\operatorname{Tr}_{U_a}
\bigl(P_w[r_0,\mathcal T_{a,i}(B_0)]\bigr).}
\tag{9}
\]

Modulo \(2\mathcal O\), this difference equals the sum of the two necklace evaluations. Equation (9) retains the marked reflection commutator; symmetry of the two coevaluation inputs does not imply that it vanishes.

## Operator reciprocity

Define the weighted actual singular state

\[
W_\ell(B_0)=\sum_{j,k}(B_0)_{kj}(v^j)_\ell u_k,
\qquad 0\le\ell\le N-1.
\tag{10}
\]

Its weight is \(N-\ell-1\). Condition (3) implies

\[
\boxed{r_0\mathcal T_{a,i}(B_0)r_0
=\mathcal T_{a,i}(B_0)^\dagger.}
\tag{11}
\]

For the indices, involutivity and (2) give
\(\sigma v^j=\sum_l(F^{-1})_{lj}u_l\) and
\(\sigma u_k=\sum_tF_{tk}v^t\).
The coefficient of \((u_l)_p(v^t)_q\) after reflection is
\((FB_0F^{-1})_{tl}=(B_0)_{lt}\).
This is exactly the adjoint of (5): the two primary adjoint signs cancel and the mode indices \(p,q\) are interchanged under each individual adjoint.

The actual mode commutator therefore lifts the unmarked reciprocity to an operator identity:

\[
\boxed{
\mathcal T_{a,i}(B_0)-r_0\mathcal T_{a,i^*}(B_0)r_0
=\sum_{\ell=0}^{N-1}\binom p\ell o(W_\ell(B_0)).}
\tag{12}
\]

Indeed, the second operator on the left is
\(\sum(B_0)_{kj}(u_k)_q(v^j)_p\), so the difference is the sum of the ordinary commutators of those two actual charged modes. Generalized binomial coefficients are used when \(p<0\); all coefficients remain integers.

Put

\[
\zeta_{a,\ell}(w;B_0)
=(-1)^h\operatorname{Tr}_{U_a}
\bigl(P_w[r_0,o(W_\ell(B_0))]\bigr).
\tag{13}
\]

Taking the commutator with \(r_0\) in (12) gives the marked reciprocity

\[
\boxed{
\kappa_{a,i}(w;B_0)+\kappa_{a,i^*}(w;B_0)
=\sum_{\ell=0}^{N-1}\binom{N-a+i-1}{\ell}
\zeta_{a,\ell}(w;B_0).}
\tag{14}
\]

The sign is a **sum** on the left, unlike the difference in the original unmarked reciprocity. It follows from
\([r_0,r_0Tr_0]=-[r_0,T]\).
If \(i^*<0\), the positive-level partner is literally zero. If \(i^*\ge0\), it remains an actual charged return and is retained in (14).

## Low return cancellation

It is useful to label (10) by its output weight:

\[
\mathscr W_s(B_0)=W_{N-s-1}(B_0),\qquad 0\le s\le N-1.
\tag{15}
\]

The reflected top contraction and ordinary skew symmetry give the exact state identity

\[
\boxed{
r_0\mathscr W_s(B_0)
=\sum_{j=0}^{s}(-1)^{s+j}T^{[j]}
\mathscr W_{s-j}(B_0).}
\tag{16}
\]

The coefficient calculation is the same as in (11), followed by
\((u_k)_\ell v^j=\sum_{j'\ge0}(-1)^{\ell+j'+1}T^{[j']}(v^j)_{\ell+j'}u_k\).
The sum terminates by the nonnegative grading. The vacuum term is
\(\mathscr W_0=(-1)^h\operatorname{Tr}(B_0)\mathbf1\).

In the actual permutation fixed algebra, \(U_1\) is the diagonal copy of \(V_1\), so \(r_0\) fixes it pointwise. Formula (16) and \(T\mathbf1=0\) therefore imply

\[
\mathscr W_1=0,\qquad
r_0\mathscr W_2=\mathscr W_2.
\tag{17}
\]

Consequently the commutator returns of weights zero, one, and two vanish exactly. The first possible one is weight three, where

\[
\begin{aligned}
r_0\mathscr W_3&=-\mathscr W_3+T\mathscr W_2,\\
[r_0,o(\mathscr W_3)]
&=-2\bigl(o(\mathscr W_3)+o(\mathscr W_2)\bigr)r_0.
\end{aligned}
\tag{18}
\]

The second equality uses the actual zero-mode identity \(o(Tv)=-\operatorname{wt}(v)o(v)\). It does not discard the displayed half-return in an arithmetic estimate.

If \(V_1=0\), every state of \(U_3\) occupies one tensor slot, so \(r_0\) also fixes \(U_3\). Equations (16)–(17) then give

\[
2\mathscr W_3=T\mathscr W_2,\qquad
r_0\mathscr W_4=\mathscr W_4.
\tag{19}
\]

The first identity is a characteristic-zero state equality, not permission to divide an integral state by two. The second follows directly by substituting the first into
\(r_0\mathscr W_4=\mathscr W_4-T\mathscr W_3+T^{[2]}\mathscr W_2\).
Thus, in the current-free case, the marked commutator has no singular output below weight five.

## Odd palindromic polynomial

Fix \(a\ge1\), \(w\), and \(B_0\), and put

\[
K_a(y;w,B_0)=\sum_{i\ge0}\kappa_{a,i}(w;B_0)y^i.
\tag{20}
\]

The vacuum commutator in (13) is zero, so the right side of (14), as a polynomial in \(i\), has degree at most \(N-2\). Taking its \((N-1)\)-st finite difference proves

\[
\begin{aligned}
P_a(y)&=(1-y)^{N-1}K_a(y;w,B_0),\\
\deg P_a&\le2a-1,\qquad
P_a(y)=y^{2a-1}P_a(y^{-1}).
\end{aligned}
\tag{21}
\]

For clarity, if \(P_{a,r}=\sum_{j=0}^{N-1}(-1)^j\binom{N-1}{j}\kappa_{a,r-j}\), the reflected finite-difference sum has the opposite sign because \(N-1\) is odd. Thus \(P_{a,r}=P_{a,2a-1-r}\). Negative-index kernels vanish, giving the degree bound.

An odd-degree reciprocal polynomial vanishes at \(-1\). Division by the monic polynomial \(1+y\) is integral, and leaves a reciprocal polynomial of degree \(2a-2\). Hence there are unique coefficients, linear in \(B_0\), such that

\[
\boxed{
K_a(y;w,B_0)
=\frac{1+y}{(1-y)^{N-1}}
\sum_{k=0}^{a-1}H_{a,k}(w;B_0)
y^{a-1-k}(1-y)^{2k}.}
\tag{22}
\]

Every coefficient change is integral in both directions. After monic division, order the displayed basis by its lowest power of \(y\); the lower-half coefficient matrix is triangular with diagonal one. In particular, \(H_{a,k}\) can be obtained from marked kernels only through level \(a-1\), and

\[
\boxed{H_{a,a-1}(w;B_0)=\kappa_{a,0}(w;B_0).}
\tag{23}
\]

The low-return cancellation sharpens (22):

\[
\boxed{
H_{a,0}(w;B_0)=0;\qquad
H_{a,0}(w;B_0)=H_{a,1}(w;B_0)=0
\text{ if }V_1=0.}
\tag{24}
\]

Terms with an index outside \(0\le k<a\) are understood to be absent. For the first claim, (17) lowers the polynomial degree on the right side of (14) to at most \(N-4\), so the pole of \(K_a\) at \(y=1\) has order at most \(N-3\). In (22) this forces the constant coefficient in powers of \((1-y)^2\) to vanish. Equations (19) lower the possible pole to \(N-5\), forcing the first two coefficients to vanish in the current-free case.

No division by two is used to construct (22) or (24). The factor \(1+y\) must remain when reducing modulo two; its value at \(y=1\) is not an invertible scalar.

## Complete chiral-pair convolution

Use the actual matrices \(A^1_{b,l}\) from [positive-level reciprocity](charged-positive-level-reciprocity.md#palindromic-generating-polynomial):

\[
\mathcal R_b(y)
=\frac1{(1-y)^N}\sum_{l=0}^{b}A^1_{b,l}
y^{b-l}(1-y)^{2l}.
\tag{25}
\]

These matrices are self-adjoint for \(F\), since the coefficient changes are integral combinations of the self-adjoint \(\mathcal R_{b,j}\). For \(a+b=N\), combine (22) and (25), using linearity of \(H\) in its last argument. The exact marked first convolution is

\[
\boxed{
\sum_{i+j=N}\kappa_{a,i}(w;\mathcal R_{b,j})
=\sum_{\substack{0\le k<a\\0\le l\le b}}
L_N(k+l)H_{a,k}(w;A^1_{b,l}),}
\tag{26}
\]

where, for \(0\le d\le N-1\),

\[
\boxed{
\begin{aligned}
L_N(d)
&=[y^{d+1}]\frac{1+y}{(1-y)^{2N-1-2d}}\\
&=\binom{2N-d-1}{d+1}+\binom{2N-d-2}{d}\\
&=\frac{2N}{d+1}\binom{2N-d-2}{d}\in\mathbb Z.
\end{aligned}}
\tag{27}
\]

The binomial-sum expression defines the integer without division. The endpoint is \(L_N(N-1)=2\).

These are coefficients of the Lucas polynomial \(\mathsf L_{2N}(z)\), defined by

\[
\mathsf L_0=2,\qquad\mathsf L_1=1,\qquad
\mathsf L_r=\mathsf L_{r-1}+z\mathsf L_{r-2}:
\qquad [z^{d+1}]\mathsf L_{2N}(z)=L_N(d).
\tag{28}
\]

The identity \(\mathsf L_{2r}=\mathsf L_r^2-2(-z)^r\) follows from the recurrence, or from the two roots of \(t^2-t-z\). Write \(N=2^\nu u\), with \(u\) odd. Modulo two,

\[
\mathsf L_{2N}(z)\equiv
\mathsf L_u(z^{2^{\nu+1}}).
\tag{29}
\]

Consequently a surviving first-convolution coefficient must satisfy

\[
\boxed{d+1\equiv0\pmod{2^{\nu+1}}.}
\tag{30}
\]

More precisely, if \(d+1=2^{\nu+1}v\), its residue is
\(\binom{u-v-1}{v}\bmod2\); otherwise it is zero. This is obtained from
\(\mathsf L_u\equiv\mathsf F_u\pmod2\), where the corresponding Fibonacci polynomial has coefficient \(\binom{u-v-1}{v}\).

This is shifted from the support \(k+l\equiv0\pmod{2^{\nu+1}}\) of the unmarked complete first contraction. Since the terminal coefficient in (27) is even, it does not survive the first residue. Formula (27), including that terminal coefficient, is retained at modulus four.

## Actual necklace residue

The [cyclic tensor calculation](cyclic-tensor-frobenius.md) writes the cleared reflection class in the actual necklace basis as

\[
\mathfrak w_a
=\sum_{\{O,r_0O\}\text{ chiral}}
c_O\bigl(\mathfrak f(u_O)+\mathfrak f(r_0u_O)\bigr),
\tag{31}
\]

where \(\mathfrak f(u)=1\otimes\bar u\) denotes the Frobenius generator, \(u_O\in(U_{\mathcal O})_a\), the coefficients are in \(\mathcal O/2\mathcal O\), and reflection-fixed necklaces contribute zero. The clearing factor and seed Gram coefficients in (31) are those of the actual coevaluation; they are not replaced here by a perfect-form normalization.

Retain \(\delta_a\), the original common product conductor \(\delta\), and
\(t_{a,b}=\pi^{\delta-\delta_a-\delta_b}\)
from [the relative Frobenius reduction](charged-relative-frobenius.md#reflection-discriminant-class). Equations (9), (23), and (26) give a concrete form of its reflection residue:

\[
\begin{aligned}
\pi^\delta\Xi\equiv{}&
-\sum_{a+b=N}\bar t_{a,b}
\sum_{\{O,r_0O\}\text{ chiral}}c_O
\sum_{\substack{k<a\\l\le b}}
\overline{L_N(k+l)}\,
\overline{H_{a,k}(u_O;\pi^{\delta_b}A^1_{b,l})}\\
&+\sum_{a+b=2N}\bar t_{a,b}
\sum_{\{O,r_0O\}\text{ chiral}}c_O
\overline{H_{a,a-1}(u_O;\pi^{\delta_b}\mathcal R_{b,0})}
\pmod{2\mathcal O}.
\end{aligned}
\tag{32}
\]

An absent index contributes zero. The first sum can be restricted using (24) and (30). The second term is the actual level-zero marked endpoint, not an independently adjustable scalar. The same necklace representative and its actual mode words occur in both sums.

The canonical permutation module identifies every map \(X_{a,i}(u_O)\) in (8) with a finite word on \(S_n\to S_{n+mi}\), including the specified coordinate operators. Under the finite neutral-module kernel premise used in the relative Frobenius note, \(X(u)^*X(v)\) is integral for integral neutral states. Therefore \(\pi^{\delta_b}A^1_{b,l}\) makes the marked kernels in (32) integral. The integral changes leading to (22) use only levels through \(a-1\); for the first convolution these lie within its original range \(0\le i\le N\). The second endpoint uses only level zero. Thus (32) spends no additional pairing conductor.

If the finite kernel-integrality premise has not been supplied, the identities (7)–(30) still hold over \(K\), but no integral estimate is inferred from the formal adjoint alone. Likewise, passing from (31) back to an exact tensor modulo four retains its integral norm part and the associated half-residue. Equation (32) is a modulo-two class evaluation; it is not permission to discard that norm part in the order-four calculation.

## Selected physical-grade comparison

The simultaneous [single-grade return](charged-single-grade-return.md) gives an actual selected operator on

\[
K=(U_h)\oplus(P^-_h),
\qquad \tau_{\mathrm{rel}}=V+q,
\qquad q=\operatorname{Tr}_K T_{\mathrm{sel}},
\tag{33}
\]

where \(V=(\dim H)(\operatorname{Tr}_{U_h}r_0-1)\) is even. Only the original three-sector maps are needed for \(T_{\mathrm{sel}}\): its neutral block is

\[
T_0=(-1)^h r_0\mathcal T_{h,h}(I_H)-(\dim H)r_0,
\tag{34}
\]

and the other block is the actual return on \(P^-_h\) through \(U_N\). Formula (34) identifies a direct overlap with the marked comparison:

\[
\boxed{
\kappa_{h,h}(w;I_H)
=\operatorname{Tr}_{U_h}\bigl(P_w r_0[r_0,T_0]\bigr).}
\tag{35}
\]

This follows by taking the commutator of (34) with \(r_0\); the scalar reflection term drops. Thus the neutral part of the physical-grade square and the marked necklace defect live in the same actual finite base grade. Equation (35) does not identify their quadratic contractions.

If the original selected return premise gives a conductor \(d\ge0\) for both \(T_{\mathrm{sel}}\) and the full \(\mathcal C,\mathcal R\) matrices, put \(A_{\mathrm{sel}}=\pi^dT_{\mathrm{sel}}\). The elementary characteristic-polynomial identity then gives the exact modulo-four comparison

\[
\boxed{
\pi^{2d}\frac{E_0}{m}
\equiv\operatorname{Tr}_K(A_{\mathrm{sel}}^2)
+\pi^{2d}\Xi
+2\left(e_2(A_{\mathrm{sel}})+\pi^{2d}\Omega\right)
\pmod{4\mathcal O}.}
\tag{36}
\]

Here \(\pi^{2d}(\tau_{\mathrm{rel}}^2-q^2)\in4\mathcal O\) because \(V\) is even and \(\pi^dq\) is integral. The matrix identity is used only on \(K\), without introducing unselected charged blocks or requiring their operator conductors.

A bound only for the composed neutral kernels does not by itself bound the second selected block: the literal path \(P^-_h\to U_N\to P^-_h\) must also satisfy the stated three-sector map premise. A full reflection-stable vertex model supplies that premise at its fixed top conductor; the weaker uniform-in-\(m\) selected-map construction must establish it on the specified path.

There are two different measured normalizations. Formula (32) uses the original product-Gram clearing \(\delta\); formula (36) uses the selected return clearing \(2d\). If \(2d<\delta\), integrality of the complete selected return does not license division of the individual classes in (31). Direct substitution requires a common clearing of the original tensors, or a proved cancellation of their selected poles before reduction. No such cancellation is assumed here.

## Remaining comparison

The formula \(E_0/m=\tau_{\mathrm{rel}}^2+\Xi+2\Omega\) now has a more specific reflection input: actual chiral necklaces, actual marked reflection-odd singular returns beginning at weight three, and the shifted Lucas convolution (32). When \(V_1=0\), the singular commutator begins at weight five. The positive-level partner in (14) and the second endpoint in (32) remain explicit.

The physical-grade expression for \(\tau_{\mathrm{rel}}\) also retains same-charge positive outputs. Its square cannot be identified with (32) merely from the fixed slot of a reflection or from symmetry of the paired slots. Such an identification needs an actual relation between those neutral and same-charge channel evaluations. No such relation is proved here. Equations (35)–(36) supply a selected finite carrier for that comparison, with both normalization scopes stated.

Modulo four, retain \(2\Omega\), the even coefficients in (27), and the norm part of the original coevaluation tensor. The actual stress-square survivor is unaffected. No family divisibility scan, independent audit of unchanged work, or shared status/result edit was made. The universal Lin–Pei proposition remains unresolved.
