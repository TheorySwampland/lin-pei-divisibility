# Charged marked Borcherds return

Author derivation, 2026-10-27, batch 43. The [entry](../ENTRY.md) and current next step were read in full. The marked physical square has an actual state-product representative: its reflection defect is the zero mode of a finite Borcherds bracket of the complete neutral Casimir state. Its primitive necklace quotient is the corresponding \(\alpha\)-return, with no division by two. The state is reflection odd modulo an explicit divided-translation Ward relation; its zero-mode operator is exactly reflection odd.

The other marked physical path has a second genuine state-product correction. Reversing \(X^*X\) to \(XX^*\) gives an explicitly reflection-odd Borcherds state containing every Möbius-adjoint component. This correction can be nonzero in an actual rootless lattice target. A marked version of the higher same-charge iterate also shows precisely where a physical top mark and its adjoint travel. Moving such a mark to a neutral source creates higher charged states, so the unmarked higher-coefficient formula does not identify the primitive quotient maps.

These identities retain the original positive-level partner, the complete \(\Xi\), \(\Omega\), and the elementary-symmetric correction. They do not prove that the combined first residue is even or that its secondary return vanishes.

## Complete neutral state on the physical grade

Use the actual magnetic extension and reflection from [the four-top crossing](charged-four-top-crossing.md):

\[
h=nm,\qquad N=2h,\qquad H=P^+_h,\qquad D=\dim H,
\qquad \sigma|_U=r,\qquad \sigma^2=1.
\tag{1}
\]

Let \(u_i\in H\), \(v^i\in P^-_h\) be the original invariant-form dual top bases. They are primary of weight \(h\). For \(0\le s\le N-1\), define the actual neutral states

\[
\boxed{
\Phi_s=(-1)^h\binom{N-1}{s}
\sum_i(v^i)_{N-s-1}u_i,\qquad
\Phi_0=D\mathbf1,\qquad
\Phi=\sum_{s=1}^{N-1}\Phi_s.}
\tag{2}
\]

This is the unshortened neutral part of the state in [the single-grade return](charged-single-grade-return.md#literal-single-grade-ope-state). The Ward subtraction there has zero total trace, but need not have zero marked action; it is not substituted in (2).

The actual charged-mode commutator gives

\[
(-1)^h\sum_i(v^i)_{N-1}(u_i)_{-1}
=D I+o(\Phi)
+(-1)^h\sum_i(u_i)_{-1}(v^i)_{N-1}.
\tag{3}
\]

On \(U_h\), the last term is zero: its rightmost mode lands in \(P^-_0=0\). Therefore the neutral block of the selected operator is exactly

\[
\boxed{
T_0=T_{\mathrm{sel}}|_{U_h}=r\,o(\Phi)|_{U_h}.}
\tag{4}
\]

Every state coefficient in (2) is retained. In particular, (4) is an operator equality on the actual physical grade, not a replacement of its trace by a vacuum coefficient.

## Borcherds state of the marked square

For homogeneous neutral states \(a,b\), with \(a\) of positive weight \(s\), put

\[
\{a,b\}_0
=\sum_{j=0}^{s-1}\binom{s-1}{j}a_jb.
\tag{5}
\]

Extend this operation bilinearly to finite inhomogeneous states, and set a vacuum first input to zero. The ordinary mode commutator is the exact state-product identity

\[
[o(a),o(b)]=o(\{a,b\}_0)
\tag{6}
\]

on every actual module and every physical grade. No ordinary Zhu top-space replacement is used.

Define

\[
\boxed{
\begin{aligned}
\mathfrak J_\Phi
&=\{r\Phi,\Phi\}_0\\
&=\sum_{s,t=1}^{N-1}
\sum_{j=0}^{s-1}\binom{s-1}{j}
(r\Phi_s)_j\Phi_t.
\end{aligned}}
\tag{7}
\]

Its components have weights \(s+t-j-1\), up to \(2N-3\). The expression includes every higher component of the two states in (2), with all its positive-mode products. Combining (4) and (6) proves

\[
\boxed{
T_0^2-rT_0^2r
=[o(r\Phi),o(\Phi)]|_{U_h}
=o(\mathfrak J_\Phi)|_{U_h}.}
\tag{8}
\]

This supplies an actual Borcherds state for the marked square defect from [the preceding marked comparison](charged-marked-square-return.md#actual-marked-placement).

State antisymmetry needs care. For a homogeneous state \(c\) of weight \(d\), define the actual divided-translation Ward state

\[
\mathcal W_k(c)
=T^{[k]}c-(-1)^k\binom{d+k-1}{k}c,
\qquad o(\mathcal W_k(c))=0.
\tag{9}
\]

Here \(\mathcal W_0(c)=0\); the formula also holds for the vacuum. If \(a,b\) have positive weights \(s,t\), skew symmetry gives the exact finite state relation

\[
\boxed{
\{a,b\}_0+\{b,a\}_0
=\sum_{\ell\ge0}(-1)^{\ell+1}
\sum_{j=0}^{\min(t-1,\ell)}
\binom{t-1}{j}\,
\mathcal W_{\ell-j}(a_\ell b).}
\tag{10}
\]

To derive it, substitute
\[
b_j a=\sum_{k\ge0}(-1)^{j+k+1}T^{[k]}a_{j+k}b
\]
into \(\{b,a\}_0\), group by \(\ell=j+k\), and use
\[
\sum_j(-1)^j\binom{t-1}{j}
\binom{s+t-j-2}{\ell-j}
=\binom{s-1}{\ell}.
\]
The last identity is the coefficient of \(x^\ell\) in
\((1+x)^{s+t-2}(1-x/(1+x))^{t-1}\).
All products with negative output weight vanish, so the displayed state sum is finite.

Applying (10) to the components of (7) shows that
\(\mathfrak J_\Phi+r\mathfrak J_\Phi\) is the displayed finite sum of actual Ward states. Thus its zero mode is exactly reflection odd, although the state (7) has not been declared exactly odd or divided by two. When its input states belong to an actual vertex order, divided translations in (9) are integral because \(T^{[k]}c=c_{-k-1}\mathbf1\).

## Primitive return of the state commutator

Retain the canonical necklace maps
\(A_a,\iota_a,\alpha_a,\beta_a\)
from [the primitive quotient](charged-relative-norm-return.md#primitive-necklace-lattice). Their basis definitions give, in addition to the relations already recorded there,

\[
\boxed{\alpha_a(1+r)=\beta_a.}
\tag{11}
\]

Indeed, on a chiral pair \(u_O,u_{rO}\), both sides send either basis vector to \(u_O-u_{rO}\), and both sides vanish on a reflection-fixed necklace.

Since \(r\iota_h=-\iota_h\), equation (8) gives the exact new state-product return

\[
\boxed{
\beta_h T_0^2\iota_h
=\alpha_h\,o(\mathfrak J_\Phi)\,\iota_h.}
\tag{12}
\]

The equality follows from
\[
o(\mathfrak J_\Phi)\iota_h
=(1+r)T_0^2\iota_h
\]
and (11). The right side lands in the reflection-fixed subspace before \(\alpha_h\) is applied. Consequently

\[
\boxed{
\beta_h\,o(\mathfrak J_\Phi)\,\iota_h
=2\alpha_h\,o(\mathfrak J_\Phi)\,\iota_h.}
\tag{13}
\]

The integral \(\alpha_h\)-return in (12), rather than its double in (13), is the actual primitive quotient of the square. Thus reflection oddness does not make its trace even.

The simultaneous [primitive mode cocycle](charged-primitive-mode-cocycle.md#matching-the-physical-commutator) identifies the same state with the secondary transport term. Put \(A=o(\Phi)|_{U_h}\), \(B=rAr\), \(D_+=A+B\), \(D_-=B-A\), and
\[
H_+=\alpha_hD_+-(D_+)_{A_h}\alpha_h.
\]
Its exact identity is
\[
H_+D_-\iota_h
=-2\alpha_h o(\mathfrak J_\Phi)\iota_h
-[(D_+)_{A_h},\alpha_hD_-\iota_h].
\]
Thus its ordinary trace is \(-2\operatorname{Tr}_{A_h}(\alpha_h o(\mathfrak J_\Phi)\iota_h)\). The factor two belongs to the secondary term; this does not divide that term or make the undoubled state return even.

This relation can be inserted into the complete selected identity without dropping other indices. Write \(T_-=T_{\mathrm{sel}}|_{P^-_h}\), and retain the full \(\mathsf A^{\mathrm{rel}},\mathsf C^{\mathrm{rel}}\) of the relative-norm note. Its two coefficient extractions include every original positive level and every second-grade endpoint. The exact identity becomes

\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
={}&\operatorname{Tr}_{U_h}(rT_0^2)
+\operatorname{Tr}_{P^-_h}(T_-^2)
-\operatorname{Tr}_{A_h}
 \bigl(\alpha_h o(\mathfrak J_\Phi)\iota_h\bigr)\\
&-(-1)^h\operatorname{Tr}_{A_*}\mathsf C^{\mathrm{rel}}
+V^2\\
&+2\Bigl(
\Omega+e_2(T_{\mathrm{sel}})
+(-1)^h\operatorname{Tr}_{A_*}\mathsf A^{\mathrm{rel}}
+Vq
+\operatorname{Tr}_{A_h}(\alpha_hT_0^2\iota_h)
\Bigr).
\end{aligned}}
\tag{14}
\]

Here \(q=\operatorname{Tr}T_{\mathrm{sel}}\) and \(V\in2\mathbb Z\) retain their original meaning. To obtain (14), apply the exact necklace compression to \(T_0^2\), and then substitute (12). The new state-product term is present in the complete first residue; its accompanying \(\alpha_hT_0^2\)-return remains in the secondary term.

## Positive-level partner

The zero-mode description (4) uses a genuine lower-weight cutoff. It does not hold without a return term on every other physical grade.

For any original \((a,i)\), put

\[
p=N-a+i-1,\qquad i^*=2a-N-i,
\]
and define the complete neutral state
\[
\begin{aligned}
\Psi_p
&=(-1)^h\sum_{\ell=0}^{N-1}
\binom p\ell\sum_j(v^j)_\ell u_j,\\
\lambda_p&=D\binom p{N-1},\qquad
\Phi_p=\Psi_p-\lambda_p\mathbf1.
\end{aligned}
\tag{15}
\]

Generalized binomial coefficients at negative \(p\) remain integers. Let \(\mathcal T_{a,i}(I)\) be the original two-mode operator. Actual mode reciprocity gives

\[
\boxed{
\begin{aligned}
\mathcal F_{a,i}
&=(-1)^h\mathcal T_{a,i}(I)-\lambda_p I
=o(\Phi_p)+Q_{a,i},\\
Q_{a,i}
&=(-1)^h r\mathcal T_{a,i^*}(I)r.
\end{aligned}}
\tag{16}
\]

The partner is zero only when \(i^*<0\). Set \(Y_{a,i}=r\mathcal F_{a,i}\). Its full square defect is

\[
\boxed{
\begin{aligned}
Y_{a,i}^2-rY_{a,i}^2r
={}&o(\{r\Phi_p,\Phi_p\}_0)
+[o(r\Phi_p),Q_{a,i}]\\
&+[rQ_{a,i}r,o(\Phi_p)]
+[rQ_{a,i}r,Q_{a,i}].
\end{aligned}}
\tag{17}
\]

This is obtained by expanding
\([r\mathcal F_{a,i}r,\mathcal F_{a,i}]\).
At \((a,i)=(h,h)\), \(p=N-1\), \(i^*=-h\), and (17) reduces to (8). At \((a,i)=(N,N)\), the partner is precisely the actual level-zero return
\[
Q_{N,N}=(-1)^h r\mathcal T_{N,0}(I)r
=(-1)^h\sum_j(u_j)_{-1}(v^j)_{N-1}
\quad\text{on }U_N.
\]
Its intermediate space is \(P^-_h\). Thus the same state \(\Phi\) relates the physical \(U_h\) calculation to the \(U_N\) path only with this retained endpoint.

For a self-adjoint top insertion \(B\), the linear version uses
\[
\Psi_p(B)=(-1)^h\sum_{\ell=0}^{N-1}
\binom p\ell\sum_{j,k}B_{kj}(v^j)_\ell u_k,
\qquad
\Theta_p(B)=\Psi_p(B)-r\Psi_p(B).
\]
This state is exactly reflection odd. Applying (11) to the operator reciprocity proves

\[
\boxed{
(-1)^h\bigl(\mathsf C_{a,i}(B)+
\mathsf C_{a,i^*}(B)\bigr)
=\alpha_a o(\Theta_p(B))\iota_a.}
\tag{18}
\]

Inserting \(B=\mathcal R_{N-a,N-i}\) or \(B=\mathcal R_{2N-a,0}\) retains the same higher-state coefficients and every partner in the full relative quotient. When \(i^*\) lies outside a supplied finite map range, (16)–(18) remain rational identities; they do not supply a separate integral bound for that new partner. The original complete combination in (14) keeps its established range and conductor.

## Marked higher same-charge iterate

The higher state coefficients have a separate marked path issue. Let \(D_0\in\operatorname{End}(H)\), with adjoint \(D_0^*\) for the symmetric reflected top form
\(\beta(x,y)=B(x,\sigma y)\). For a weight index \(t\ge0\), define the actual matrix

\[
\bigl(V_t[D_0]\bigr)_{ki}
=(-1)^h\operatorname{Tr}_{H}
\left(D_0\sigma\,o\bigl((\sigma u_i)_{N-t-1}v^k\bigr)\right).
\tag{19}
\]

For \(a\ge0\), define the corresponding neutral path by

\[
\boxed{
\bigl(\mathcal R_a[D_0]\bigr)_{ki}
=(-1)^h\operatorname{Tr}_{U_a}
\left(r(v^k)_{N-a-1}D_0(u_i)_{a-1}\right),}
\tag{20}
\]

and put it equal to zero for \(a<0\). Here \(D_0\) acts on the physical intermediate \(P^+_h\). It does not act on the free coevaluation index \(i\).

The actual Borcherds iterate gives the marked all-weight identity

\[
\boxed{
V_t[D_0]
=\sum_{j=0}^{N-1}(-1)^j\binom{N-t-1}{j}
\left(
\mathcal R_{N-t-j}[D_0]
+(-1)^t\mathcal R_{N-j-1}[D_0^*]
\right).}
\tag{21}
\]

This includes regular same-charge coefficients \(t\ge N\), where the upper binomial argument is negative. The sum remains finite because both neutral intermediate grades are negative beyond the displayed range.

For the proof, put \(s=N-t-1\) and apply the literal iterate
\[
\begin{aligned}
\bigl((\sigma u_i)_s v^k\bigr)_{N-s-2}
=\sum_{j\ge0}(-1)^j\binom sj
\Bigl(&(\sigma u_i)_{s-j}(v^k)_{N-s-2+j}\\
&-(-1)^s(v^k)_{N-2-j}(\sigma u_i)_j\Bigr).
\end{aligned}
\]
In the first ordering, cyclicity moves the mark into \(U_{N-t-j}\) and gives the first path in (21). The second ordering cycles through \(U_{N-j-1}\). Taking its actual bilinear adjoint and then reflecting gives \(D_0^*\), with the second path as written. The two primary signs cancel and \(-(-1)^s=(-1)^t\). No marked map is commuted through a charged field in this argument.

When \(D_0=I_H\), (21) is the unmarked higher-coefficient reduction. A self-adjoint mark has \(D_0^*=D_0\), but its placement in (20) still cannot be replaced by ordinary matrix multiplication \(\mathcal R_aD_0\).

There is a genuine state-product correction to that replacement. Let \(w\in U_s\), \(s>0\), and take \(D_0=o(w)|_H\). Put \(p=N-a-1\), \(q=a-1\). Define

\[
\begin{aligned}
\bigl(\mathcal R_a^{\,w}\bigr)_{ki}
&=(-1)^h\operatorname{Tr}_{U_a}
\left(o(w)\,r(v^k)_p(u_i)_q\right),\\
\bigl(\mathcal E_{a,j}(w)\bigr)_{ki}
&=(-1)^h\operatorname{Tr}_{U_a}
\left(r(v^k)_p(w_j u_i)_{q+s-1-j}\right).
\end{aligned}
\tag{22}
\]

The mode commutator
\[
[o(w),(u_i)_q]
=\sum_{j=0}^{s-1}\binom{s-1}{j}
(w_j u_i)_{q+s-1-j}
\]
and cyclicity prove the exact identity

\[
\boxed{
\mathcal R_a[D_0]-\mathcal R_aD_0
=\mathcal R_a^{\,w}
+\sum_{j=0}^{s-2}\binom{s-1}{j}\mathcal E_{a,j}(w).}
\tag{23}
\]

The omitted \(j=s-1\) summand is exactly \(\mathcal R_aD_0\), which has been moved to the left. Every remaining input \(w_j u_i\) is a charged state of weight
\(h+s-j-1>h\). These are actual raised charged sources, not new free top matrices.

The stress state supplies a direct normalization check and a concrete retained channel. For \(w=\omega\), \(D_0=hI_H\), while \(o(\omega)|_{U_a}=aI\). The \(j=0\) term is
\[
(T u_i)_{q+1}=-(q+1)(u_i)_q=-a(u_i)_q.
\]
Thus the raised-source contribution is exactly \(-a\mathcal R_a\), cancelling the base mark \(a\mathcal R_a\) in (23). The state \(Tu_i\) itself is nonzero for \(u_i\ne0\), since \(L_1Tu_i=2hu_i\). Deleting that raised state would already give the wrong stress relation.

In particular, an anti-necklace input or its quotient map cannot be transported using (21) as though it were the identity mark. It requires its actual intertwining relation, or the corresponding retained corrections such as (23).

## State of the endpoint transposition

For \(w\in U_N\), let \(X(w)=X_{N,0}(w)=o(w)|_H\). Retain the intermediate neutral mark
\[
\Delta P_w=P_w-rP_wr,\qquad P_w(z)=B_U(w,z)w
\]
and the actual opposite-top operator from [the endpoint transfer](charged-marked-square-return.md#transferred-endpoint-mark):
\[
S_-[\Delta P_w]
=(-1)^h\sum_i(v^i)_{N-1}r\,\Delta P_w\,(u_i)_{-1}.
\tag{24}
\]

Its two product orders are

\[
\begin{aligned}
Z_w&=X(w)^*X(w)-X(rw)^*X(rw),\\
G_w&=\sigma S_-[\Delta P_w]\sigma|_H
=X(w)X(w)^*-X(rw)X(rw)^*.
\end{aligned}
\tag{25}
\]

Define the full Möbius adjoint state

\[
\vartheta w=e^{L_1}(-1)^{L_0}w.
\tag{26}
\]

The sum is finite. The invariant-form adjoint, followed by the actual reflection, gives
\[
X(w)^*=o(r\vartheta w)|_H,\qquad
X(rw)^*=o(\vartheta w)|_H.
\]
All \(L_1^{[j]}w\) components in (26) are retained; \(w\) is not assumed primary.

Consequently the endpoint order defect is the zero mode of the explicit actual state

\[
\boxed{
\begin{aligned}
G_w-Z_w&=o(\mathfrak J_w)|_H,\\
\mathfrak J_w
&=\{w,r\vartheta w\}_0-\{rw,\vartheta w\}_0,\qquad
r\mathfrak J_w=-\mathfrak J_w.
\end{aligned}}
\tag{27}
\]

Unlike (7), this state is exactly reflection odd before taking zero modes, because \(r\) commutes with \(L_1,L_0\). Its components have weights up to \(2N-1\), the full retained state horizon of the original fused comparison; no highest allowed component is discarded.

An additional insertion does not erase this commutator. For any actual top matrix \(B_0\),

\[
\begin{aligned}
\operatorname{Tr}_H(B_0\,o(\mathfrak J_w))
={}&\operatorname{Tr}_H
\left(o(w)[o(r\vartheta w),B_0]\right)\\
&-\operatorname{Tr}_H
\left(o(rw)[o(\vartheta w),B_0]\right).
\end{aligned}
\tag{28}
\]

The uninserted trace is zero, but the right side of (28) consists of actual retained marked commutators. Neither self-adjointness of \(B_0\) nor reflection symmetry makes them individually zero.

## Actual nonzero channel

The endpoint state in (27) need not vanish. Use the accepted rootless rank-24 lattice target, whose weight-one space consists of abelian Heisenberg currents, as recorded in [the rootless specialization](irrational-charge-maximal-order.md#scope-of-successive-grade-maximization). Here \(n=1\), \(h=m\), and the charged top is the seed space \(H=V_1\).

Choose orthogonal currents \(x,y\) with
\[
\kappa(x,x)=a\ne0,\qquad
\kappa(y,y)=b\ne0,\qquad
\kappa(x,y)=0,
\]
and let
\[
w_2=B_k(x,y)=\sum_t x^{(t)}y^{(t+k)},\qquad
rw_2=B_k(y,x),\qquad
\zeta=\zeta_m^k.
\tag{29}
\]

Both states are primary of weight two. Put
\(E_x(z)=\kappa(x,z)x\) and \(E_y(z)=\kappa(y,z)y\).
The [actual root formula](charged-low-neutral-return.md#second-grade-zero-level-formula) specializes on \(H=V_1\) to

\[
\begin{aligned}
X(w_2)
&=\frac1m\left(
\zeta^{-1}x\otimes\kappa(y,-)
+\zeta y\otimes\kappa(x,-)\right),\\
X(rw_2)
&=\frac1m\left(
\zeta^{-1}y\otimes\kappa(x,-)
+\zeta x\otimes\kappa(y,-)\right).
\end{aligned}
\tag{30}
\]

All current zero modes vanish here, and the positive first modes give precisely the two displayed rank-one maps. Their actual commutator is

\[
\boxed{
[X(w_2),X(rw_2)]
=\frac{\zeta^{-2}-\zeta^2}{m^2}
\left(bE_x-aE_y\right)\ne0.}
\tag{31}
\]

For example, \(bE_x-aE_y\) takes \(x\) to \(abx\). Also \(\zeta^4\ne1\) for every allowed odd prime \(m>3\). This is an actual state action, not a freely chosen matrix model.

Now raise the state to the required original endpoint weight:

\[
w=T^{[N-2]}w_2\in U_N,\qquad
X(w)=(N-1)X(w_2),\qquad
X(rw)=(N-1)X(rw_2).
\tag{32}
\]

The full Möbius correction is explicit:
\[
\vartheta w
=\sum_{j=0}^{N-2}
\binom{N+1}{j}T^{[N-2-j]}w_2.
\]
It follows from the primary \(L_1\)-action on \(w_2\), and its zero mode is \((N-1)o(w_2)\). Thus no nonprimary term is omitted when (27) gives

\[
\boxed{
o(\mathfrak J_w)|_H
=\frac{2(N-1)^2(\zeta^{-2}-\zeta^2)}{m^2}
\left(bE_x-aE_y\right)\ne0.}
\tag{33}
\]

There is also a literal nonzero self-adjoint insertion. Take
\(z_2=B_k(x,x)\), which is primary and reflection fixed, and put
\(B_0=o(z_2)|_H\). Its action is
\[
B_0=\frac1m\left(
(\zeta^{-1}+\zeta)E_x+
\frac{\zeta a}{(1-\zeta)^2}I_H\right).
\]
Using \(\operatorname{Tr}E_x=a\), \(\operatorname{Tr}E_y=b\), and orthogonality gives

\[
\boxed{
\operatorname{Tr}_H(B_0\,o(\mathfrak J_w))
=\frac{2(N-1)^2}{m^3}
(\zeta^{-2}-\zeta^2)(\zeta^{-1}+\zeta)a^2b
\ne0.}
\tag{34}
\]

The scalar part of \(B_0\) cancels in this trace. The insertion is self-adjoint for the reflected top form because \(z_2\) is even-weight primary and reflection fixed.

Equations (33)–(34) rule out erasing the marked endpoint correction by a general state-commutativity or self-adjoint-insertion argument. They do not assert that the original full \(\mathcal R_{b,j}\) insertion detects this example, nor that the complete primitive quotient trace is nonzero. No character divisibility is being tested here.

## Conductor and complete scope

All identities above are first identities over the fraction field. Under the literal canonical three-sector map premise of the relative-norm note, let \(c=\pi^d\) clear the original selected operators, including both physical paths of \(T_{\mathrm{sel}}\). The neutral lattice is the actual necklace lattice and is \(r\)-stable. Then
\[
cT_0,\quad cT_-
\quad\text{are integral},\qquad
c^2o(\mathfrak J_\Phi)|_{U_h}
=(cT_0)^2-r(cT_0)^2r
\quad\text{is integral}.
\tag{35}
\]

Thus (12)–(14) have the same selected two-dual conductor. This conclusion needs no integral state representative of \(\Phi\) on every magnetic sector. A full reflection-stable magnetic model does give \(c\Phi\) and \(c^2\mathfrak J_\Phi\) as integral states in its own order; transporting that order to the canonical necklace lattice remains a separate comparison.

In (21), an integral self-adjoint physical top mark has the same selected path cost as its unmarked counterpart. For a general mark, its actual adjoint \(D_0^*\) must be bounded as well. The higher charged sources in (23), and any positive partner outside the supplied finite map range in (17)–(18), require their actual mode bounds before individual reductions are made. Bounds only for the traced matrices \(\mathcal C,\mathcal R\) do not supply these marked maps.

The endpoint state (27) is an exact characteristic-zero identity. Its Möbius components are not individually declared integral from the neutral form alone. Arithmetic control can instead use the original adjoint mode words and the selected operator (24). Conjugating that bound by \(\sigma\) requires the corresponding charged lattice comparison; \(\sigma\)-stability is not inferred from the existence of the reflection lift.

Finally, the complete formulas remain
\[
\frac{E_0}{m}=\tau_{\mathrm{rel}}^2+\Xi+2\Omega
\]
and the state-refined version (14). At a valid selected clearing \(c^2\), the even \(V\)-terms disappear modulo four, while \(\Omega\), \(e_2(T_{\mathrm{sel}})\), \(\mathsf A^{\mathrm{rel}}\), and the additional \(\alpha_hT_0^2\)-return in (14) remain. The original Gram clearing \(\pi^\delta\) is not divided inside its separate necklace coefficients.

The new state-product witnesses are (7), (12), (21)–(23), and (27); the actual nonzero channel is (33)–(34). They identify concrete retained commutator and raised-source returns. A relation cancelling their complete selected combination, with its secondary scalar, remains missing. The universal Lin–Pei proposition remains unresolved.

Author readback retained all charged mode indices and both marked adjoint placements. Exact arithmetic checked 576 Ward coefficient identities, 20 complete Möbius sums, and three current-commutator identities with nonunit current norms. No unchanged certificate or character-family calculation was rerun.
