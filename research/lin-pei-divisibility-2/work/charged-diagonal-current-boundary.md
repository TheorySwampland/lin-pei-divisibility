# Charged diagonal-current boundary

Author derivation, batch 45, from synchronized commit \(3e3b2d6\). The [entry](../ENTRY.md) and current next step were reread. The first exterior-current source now has explicit Fourier-circle labels for every individual seed-mode loop, an exact tensor-state decomposition with its omitted high-mode source retained, and a finite affine normal form for each diagonal current kernel. Transporting the actual \(B_{\rm eff}\) insertion through a current produces a specified finite tuple of singular Fourier states.

There is also a new current Ward relation with coefficient one on the current-Casimir insertion. Its other terms are actual charged states of weight \(h+1\), and its primitive quotient has the explicit secondary half supplied by \(H_P\). Both original coefficient extractions occur in this relation. The first and secondary parts cancel together.

These are additional source relations for the complete comparison, not a proof that the original unmarked source is a boundary. The complete tuple below retains both selected squares, every complementary source grade, \(\Omega\), \(e_2\), the current \(\mathcal R_{1,0}\), and the original positive partners. Its state and matrix conductor statements are kept separate.

## Actual current circle

Work over the original characteristic-zero DVR \(R\), with its tame cyclotomic extension understood. Put \(h=nm\), \(N=2h\), \(\epsilon=(-1)^h\), and identify the original top \(H=P^+_h\) with \(V_n\). The original auxiliary prime satisfies \(m>\max(2n,3)\). Write \(J=V_1\), \(r_J=\dim J\), and
\[
[x,y]=x_0y,\qquad \kappa(x,y)=-B_V(x,y),\qquad
[x_p,y_q]=[x,y]_{p+q}+p\kappa(x,y)\delta_{p,-q}.
\tag{1}
\]
These are the original conventions of the [low-neutral calculation](charged-low-neutral-return.md#normalization). Use \(\kappa\)-dual current bases \(x_i,x^i\). Changing from \(B_V\) to \(\kappa\) changes each current dual by a sign and leaves the exterior coevaluation \(\Gamma_{\wedge^2J}\) unchanged.

Let \(\jmath(x)=\sum_t x^{(t)}\), and choose the Fourier convention
\[
\jmath_r(x)=\sum_t\zeta_m^{rt}x^{(t)},\qquad
\bigl(\jmath_{\bar k}(x)\bigr)^g_{k/m}=x_k.
\]
The second identity fixes the mode convention. Set
\[
B_d(x,y)=\sum_t x^{(t)}y^{(t+d)},\qquad
w_d(x,y)=B_d(x,y)-B_d(y,x),
\]
with one representative of each nonzero distance modulo sign when \(w_d\) is used. Write \(M=(m-1)/2\). For \(1\le\ell\le M\), define the literal neutral state
\[
\boxed{
\begin{aligned}
\mathscr Q_\ell(x,y)
={}&\jmath(x)*\jmath(y)
+\sum_{d=1}^{m-1}(\zeta_m^{d\ell}-1)B_d(x,y)\\
&-\frac{\ell}{m}\jmath([x,y])
-\frac{\ell(m-\ell)}{2m}\kappa(x,y)\mathbf1.
\end{aligned}}
\tag{2}
\]
Here \(*\) is the ordinary Zhu product in \(U\), applied componentwise when necessary. Formula (2) includes its vacuum term. Its coefficients are integral at two and three: \(m\) is a unit, and \(\ell(m-\ell)\) is even.

This is exactly a Fourier-current circle:
\[
\boxed{
\mathscr Q_\ell(x,y)
=\operatorname{Res}_z\frac{(1+z)^{1-\ell/m}}z
Y\bigl(\jmath_{m-\ell}(x),z\bigr)\jmath_\ell(y).}
\tag{3}
\]
The residue uses only the \((-1)\)-, \(0\)-, and \(1\)-products of the two weight-one Fourier states: the ordinary \((-1)\)-product, \(\jmath([x,y])\), and \(m\kappa(x,y)\mathbf1\). The \((-1)\)-product is
\(\jmath(x_{-1}y)+\sum_{d\ne0}\zeta_m^{d\ell}B_d(x,y)\).
Expanding the numerator proves (3), including the sign and coefficient of its vacuum term.

The [actual two-current root formula](charged-low-neutral-return.md#second-grade-zero-level-formula) gives its complete selected action. For a Laurent coefficient with \(|t|\le n\), finite Fourier summation gives
\[
\begin{aligned}
\sum_{\zeta\ne1}(\zeta^\ell-1)\zeta^t
&=m\delta_{t,-\ell}-m\delta_{t,0},\\
\sum_{\zeta\ne1}(\zeta^\ell-1)\frac{\zeta}{1-\zeta}
&=\ell,\\
\sum_{\zeta\ne1}(\zeta^\ell-1)\frac{\zeta}{(1-\zeta)^2}
&=\frac{\ell(m-\ell)}2.
\end{aligned}
\tag{4}
\]
The first line uses \(\ell+n<m\). For the second line, expand
\((\zeta^\ell-1)/(1-\zeta)=-\sum_{a=0}^{\ell-1}\zeta^a\).
For the third, the difference between the \(\ell\) and \(\ell-1\) sums is
\(-\sum_{\zeta\ne1}\zeta^\ell/(1-\zeta)=(m+1)/2-\ell\).
Thus no infinite evaluation or inverse current pairing is used. Substitution in the root formula proves
\[
\boxed{
o_g(\mathscr Q_\ell(x,y))|_{V_s}
=x_{-\ell}y_\ell|_{V_s}
\quad(0\le s\le n).}
\tag{5}
\]
When \(\ell>s\), the right side is zero. A Fourier circle can therefore have a nonzero lower-deck return on the selected \(V_n\); (3) alone does not permit deleting (2).

Define alternating states
\[
\boxed{
\begin{aligned}
\mathscr W_0(x\wedge y)&=\jmath([x,y]),\\
\mathscr W_\ell(x\wedge y)
&=\mathscr Q_\ell(x,y)-\mathscr Q_\ell(y,x)
-(T+1)\jmath([x,y]).
\end{aligned}}
\tag{6}
\]
The last term is the actual translation Ward state of a current. The current skew identity
\(\jmath(x)*\jmath(y)-\jmath(y)*\jmath(x)=(T+2)\jmath([x,y])\)
makes (6) an equality of actual states. In particular,
\[
\begin{aligned}
\mathscr W_\ell(x\wedge y)
&=\left(1-\frac{2\ell}{m}\right)\jmath([x,y])
-\sum_{d\bmod\pm}
(\zeta_m^{-d\ell}-\zeta_m^{d\ell})w_d(x,y),\\
o_g(\mathscr W_\ell(a))|_{V_s}&=A_\ell(a)|_{V_s},\\
A_0(x\wedge y)&=[x,y]_0,\qquad
A_\ell(x\wedge y)=x_{-\ell}y_\ell-y_{-\ell}x_\ell.
\end{aligned}
\tag{7}
\]
Every \(\mathscr W_\ell(a)\) is integral for integral exterior input \(a\). It has weights at most two. Formula (6), rather than an unstated quotient identification, is the circle/Ward label supplied to a finite source calculation.

## Exact current state and retained tail

Using the original exterior coevaluation, put
\[
\mathscr K_{rs}
=\sum_{\Gamma_{\wedge^2J}=\sum a\otimes b}
\mathscr W_r(a)*\mathscr W_s(b),\qquad
\mathfrak g_2
=\frac1m\sum_{d\bmod\pm}\sum_{\Gamma_{\wedge^2J}}
w_d(a)*w_d(b).
\tag{8}
\]
The action of \(\mathfrak g_2\) on \(H\) is the original \(G_2\). The full Fourier inversion, with \(1\le\ell\le M\), gives the actual state identity
\[
m\,w_d(a)
=\frac{1+\zeta_m^d}{1-\zeta_m^d}\mathscr W_0(a)
+\sum_{\ell=1}^{M}
(\zeta_m^{-d\ell}-\zeta_m^{d\ell})\mathscr W_\ell(a).
\]
This follows from (7), the sine orthogonality matrix, and the mixed root coefficient already evaluated in [the nonvacuum comparison](charged-nonvacuum-crossing.md#fixed-seed-current-sum). It is an equality before applying a zero mode.

There is a useful exact state symmetry:
\[
\boxed{\mathscr K_{0\ell}=\mathscr K_{\ell0}.}
\tag{9}
\]
For a diagonal current \(a\), every \(a_jw_d(x,y)\) with \(j\ge1\) is zero. At \(j=1\), the four single-current contractions cancel in the orbit sum; higher indices have no output. Consequently
\(a*w_d-w_d*a=(T+3)a_0w_d\).
For two currents the corresponding formula is \((T+2)a_0b\).
The exterior tensor
\(\sum_{\Gamma_{\wedge^2J}}\operatorname{br}(a)\cdot b\)
is zero: it is the alternating tensor of the self-adjoint adjoint-Casimir endomorphism of \(J\).
Equivariance of \(w_d\) now proves (9) separately in its weight-two and weight-three components.

Let \(s_m=-(m-1)(m-2)/6\). Define
\[
\boxed{
\begin{aligned}
\mathfrak d_m
&=\frac1{m^3}\left(s_m\mathscr K_{00}
-m\sum_{\ell=1}^{n}\mathscr K_{\ell\ell}\right),\\
\mathfrak h_m
&=\frac1{m^3}\sum_{\ell=1}^{n}(m-2\ell)\mathscr K_{0\ell},\\
\mathfrak t_{>n}
&=\frac1{m^3}\sum_{\ell=n+1}^{M}
\left(2(m-2\ell)\mathscr K_{0\ell}
-m\mathscr K_{\ell\ell}\right).
\end{aligned}}
\tag{10}
\]
The root coefficients used here are the accepted ones; the new assertion is their placement in the actual state carrier, including its tail:
\[
\boxed{
\mathfrak g_2=\mathfrak d_m+2\mathfrak h_m+\mathfrak t_{>n},\qquad
o_g(\mathfrak d_m)|_H=D_m,\quad
o_g(\mathfrak h_m)|_H=H_m,\quad
o_g(\mathfrak t_{>n})|_{V_s}=0\ (s\le n).}
\tag{11}
\]
The last equality follows from (5)–(7) and the ordinary Zhu action on every \(U\)-bottom \(V_s\), \(s<m\). The tail is not declared the zero state. It has the explicit products of circle/Ward labels (6). Any reduction of those products in a proposed integral circle presentation must retain its actual closure relations.

The states \(\mathfrak d_m,\mathfrak t_{>n}\) have weights at most four, and \(\mathfrak h_m\) has weights at most three. If \(\gamma\) is the original exterior-current coevaluation conductor, all three are cleared by \(\pi^\gamma\). Thus this state construction preserves the sharper exterior conductor; it does not replace it by two copies of the largest current exponent.

Use the actual compiled tensor family from [the complete transfer state](charged-complete-transfer-state.md), and define
\[
\boxed{
\mathfrak Z
=\sum_{i=0}^{N}f_i\mathcal B^1_{N-2,N-i}
-\mathcal B^1_{2N-2,0},\qquad
f_i=[y^i]\frac{1+y}{(1-y)^{N-3}},\qquad
Z_s=o_g(\mathfrak Z)|_{V_s}.}
\tag{12}
\]
Then \(Z_n=B_{\rm eff}\), and every \(Z_s\), \(s<m\), is the specified continuation on that deck bottom, with the original \(N=2nm\) kept fixed. The source has weights at most \(4N-4\). Multiplying (11) by \(\mathfrak Z\) on the right is an exact state relation of weights at most \(4N\). This supplies actual current-source labels for both the first term and its mixed secondary half.

## Finite diagonal return

For \(1\le\ell\le n\), retain the actual seed maps
\[
\begin{aligned}
S_\ell&=\sum_i(x_i)_{-\ell}(x^i)_\ell,\\
P_\ell^-&=\sum_i(x_i)_{-\ell}(x^i)_{-\ell},\qquad
P_\ell^+=\sum_i(x_i)_\ell(x^i)_\ell,\\
\mathcal B_q&=\sum_{\Gamma_{\wedge^2J}=\sum a\otimes b}
\operatorname{br}(a)_{-q}\operatorname{br}(b)_q,\qquad q\ge0,\\
K_{rs}&=\sum_{\Gamma_{\wedge^2J}}A_r(a)A_s(b).
\end{aligned}
\tag{13}
\]
The two maps in \(P_\ell^-P_\ell^+\) pass through \(V_{n-2\ell}\), and \(\mathcal B_{2\ell}\) passes through the same grade. They are zero when that grade is negative. There is no top projector inside these paths.

The new diagonal identity is
\[
\boxed{
K_{\ell\ell}
=P_\ell^-P_\ell^+-S_\ell^2
-\ell(r_J-2)S_\ell+\mathcal B_{2\ell}.}
\tag{14}
\]
For a direct normal-order proof, set
\[
\begin{aligned}
L_\ell&=\sum_{i,j}(x_i)_{-\ell}[x_j,x^i]_0(x^j)_\ell,\\
N_\ell&=\sum_{i,j}(x_i)_{-\ell}(x_j)_{-\ell}
(x^i)_\ell(x^j)_\ell,\\
\widetilde N_\ell&=\sum_{i,j}(x_i)_{-\ell}(x_j)_{-\ell}
(x^j)_\ell(x^i)_\ell.
\end{aligned}
\]
The affine commutator (1) gives, in their original order,
\[
\begin{aligned}
K_{\ell\ell}
&=P_\ell^-P_\ell^+-\widetilde N_\ell
+L_\ell-\ell(r_J-1)S_\ell,\\
S_\ell^2&=N_\ell-L_\ell+\ell S_\ell,\\
\widetilde N_\ell&=N_\ell-\mathcal B_{2\ell}.
\end{aligned}
\tag{15}
\]
For the last line, antisymmetrize the two negative modes; their commutator is the bracket mode at \(-2\ell\). This uses the original exterior tensor, not an additional inverse form. Equations (15) prove (14), including its bracket return. Dropping that last return would make the normal-order identity false for a general current algebra.

The actual current-zero Casimir is
\[
\boxed{
C_0=\sum_i(x_i)_0(x^i)_0=m\mathcal R_{1,0},\qquad
\mathcal B_0=K_{00}.}
\tag{16}
\]
The first equality uses \(\kappa=-B_V\), the factor \(m\) in the diagonal-current pairing, and the original current kernel. It retains exactly the weight-one correction from the nonvacuum comparison.

There is a second finite identity. On each seed grade, write
\[
S_\ell[C_0]
=\sum_i(x_i)_{-\ell}\,C_0|_{V_{s-\ell}}\,(x^i)_\ell.
\]
Then
\[
\boxed{
K_{0\ell}=K_{\ell0},\qquad
\Delta_\ell:=S_\ell[C_0]-C_0S_\ell
=2(K_{0\ell}-\mathcal B_\ell).}
\tag{17}
\]
To see the coefficient, put \(Qx=\sum_i[x_i,[x^i,x]]\).
Invariance of \(\kappa\) gives
\(\sum_i(Qx_i)_{-\ell}(x^i)_\ell=-2\mathcal B_\ell\).
Commuting \(C_0\) past the first negative mode of \(S_\ell\) gives
\[
C_0S_\ell-S_\ell[C_0]
=-2K_{0\ell}-\sum_i(Qx_i)_{-\ell}(x^i)_\ell.
\]
This is (17). Commuting the bracket zero mode in \(K_{0\ell}\) past its two other modes gives two opposite \(Q\)-returns, proving its first equality. The specified half of \(\Delta_\ell\) is \(K_{0\ell}-\mathcal B_\ell\); no unspecified even scalar is divided.

The separate products \(S_\ell^2\) and \(P_\ell^-P_\ell^+\) can require twice the largest current Smith exponent. Formula (14) is therefore supplied as a collected row with its original exterior normalization. It is not a termwise integrality assertion at the sharper \(\gamma\).

## Actual mark transport

The complete source \(\mathfrak Z\) in (12) is invariant under every diagonal current zero mode:
\[
\boxed{
\jmath(x)_0\mathfrak Z=0,\qquad [x_0,Z_s]=0.}
\tag{18}
\]
Indeed, diagonal current zero modes commute with the weight projections, the divided Möbius operators, and neutral reflection. They act as derivations on the products in the compiled transfer. Each original coevaluation is invariant. This proves the state equality before taking a selected trace.

Positive or negative seed modes do not have the same property. Write \(\mathfrak Z_{[w]}\) for its homogeneous component. For \(k=\pm\ell\), \(1\le\ell\le n\), the actual twisted commutator is
\[
\boxed{
\begin{aligned}
\mathcal E_k(x;\mathfrak Z)|_{V_s}
&:=x_kZ_s-Z_{s-k}x_k\\
&=\sum_{w=1}^{4N-4}\sum_{j=0}^{w-1}
\binom{k/m}{j}
\bigl(\jmath_{\bar k}(x)_j\mathfrak Z_{[w]}\bigr)^g_
{\,w-j-1+k/m}\big|_{V_s}.
\end{aligned}}
\tag{19}
\]
Only grades used by the displayed paths are asserted. The mode rule is the twisted Borcherds commutator, with the convention fixed above; see [Dong–Li–Mason, Lemma 4.1(ii)](https://arxiv.org/html/q-alg/9509005#S4). The output at \(j=w\) would be a weight-zero state of nonzero Fourier charge and is zero. Thus (19) retains every nonzero singular output and is finite. Its coefficients are integral at the arithmetic primes.

For extraction, each actual output record in (19) is the tuple
\[
\boxed{
\left(k,\ s,\ w,\ j;\,
\jmath_{\bar k}(x)_j\mathfrak Z_{[w]},
\ w-j,
\ w-j-1+k/m,
\binom{k/m}{j}\right).}
\tag{20}
\]
The fields after the semicolon specify the actual state, its weight, its twisted mode, and its coefficient. For the lowering path take \((k,s)=(\ell,n)\); for the raising path take \((k,s)=(-\ell,n-\ell)\). No auxiliary top matrix replaces a source in this tuple.

Rectangular cyclicity in (17) now gives the marked two-grade boundary
\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{V_n}(\Delta_\ell Z_n)
={}&\operatorname{Tr}_{V_{n-\ell}}
\bigl(C_0(S_\ell+\ell r_JI)Z_{n-\ell}\bigr)\\
&-\operatorname{Tr}_{V_n}(C_0S_\ell Z_n)\\
&-\operatorname{Tr}_{V_{n-\ell}}
\left(C_0\sum_i(x^i)_\ell
\mathcal E_{-\ell}(x_i;\mathfrak Z)\right).
\end{aligned}}
\tag{21}
\]
The lower-grade endpoint comes from
\(\sum_i(x^i)_\ell(x_i)_{-\ell}=S_\ell+\ell r_JI\).
The final line has the minus sign because
\(Z_n(x_i)_{-\ell}=(x_i)_{-\ell}Z_{n-\ell}
-\mathcal E_{-\ell}(x_i;\mathfrak Z)\).
This proves (21) without commuting the original insertion through a current. Both endpoints and the full tuple (20) remain.

## Raised charged source and primitive norm

The same current structure supplies a genuine marked mode relation on every original neutral grade. Define the actual neutral state and positive-mode operator
\[
\boxed{
\mathfrak c=\sum_i\jmath(x_i)_{-1}\jmath(x^i),\qquad
P_a=\sum_{k=1}^{a}\sum_i
\jmath(x_i)_{-k}\jmath(x^i)_k\big|_{U_a}.}
\tag{22}
\]
Normal ordering gives
\[
o(\mathfrak c)|_{U_a}=C_a^{(0)}+2P_a,\qquad
C_a^{(0)}=\sum_i\jmath(x_i)_0\jmath(x^i)_0.
\]
On either charged top, the positive integer current modes vanish. Hence \(o(\mathfrak c)|_H=C_0\). Also, for an actual charged top state \(u\),
\[
\boxed{
\mathfrak c_0u=2\,\mathfrak q(u),\qquad
\mathfrak q(u)=\sum_i\jmath(x_i)_{-1}(x^i)_0u
\quad\text{of weight }h+1.}
\tag{23}
\]
The two surviving terms in the normal-ordered mode are the \((-1,0)\) and \((0,-1)\) terms. Thus the half in (23) is a specified raised charged state. It is not set to zero and is not a free top label.

For each original index, retain
\[
p=N-a+i-1,\qquad q=a-i-1,\qquad
\mathcal T_{a,i}(B)=\sum_{j,k}B_{kj}(v^j)_p(u_k)_q.
\]
Define the actual raised-source return
\[
\boxed{
\begin{aligned}
\mathcal E_{a,i}^{\,\mathfrak q}(B)
=\sum_{j,k}B_{kj}\Bigl(
&(\mathfrak q(v^j))_{p+1}(u_k)_q\\
&+(v^j)_p(\mathfrak q(u_k))_{q+1}
\Bigr).
\end{aligned}}
\tag{24}
\]
Both paths still visit \(P^+_{h+i}\). Raising the source weight and its mode index together does not replace that intermediate grade by its top.

For each original \(B=\mathcal R_{b,j}\), and for \(B=Z_n\), current covariance gives \([x_0,B]=0\). The complete actual relation is
\[
\boxed{
[P_a,\mathcal T_{a,i}(B)]
=\mathcal T_{a,i}(C_0B)+
\mathcal E_{a,i}^{\,\mathfrak q}(B).}
\tag{25}
\]
Apply the VOA commutator with \(\mathfrak c_1=o(\mathfrak c)\) to both charged fields. Its top actions give
\(\mathcal T(C_0B+BC_0)=2\mathcal T(C_0B)\).
Equation (23) gives twice (24). Current covariance also gives
\([C_a^{(0)},\mathcal T(B)]=0\).
Comparison with (22) proves (25) over the characteristic-zero field. Every operator and every raised source in the resulting equality was specified before canceling the common scalar two.

The maps \(P_a\) commute with reflection. Retain the original primitive maps \(\alpha_a,\beta_a,\iota_a\), and define
\[
H_{P_a}=\alpha_aP_a-(P_a)_{A_a}\alpha_a.
\]
The full primitive transport, including its actual cocycle, is
\[
\boxed{
\begin{aligned}
[(P_a)_{A_a},\mathsf C_{a,i}(B)]
={}&\mathsf C_{a,i}(C_0B)
+\beta_a\mathcal E_{a,i}^{\,\mathfrak q}(B)\iota_a
-2H_{P_a}\mathcal T_{a,i}(B)\iota_a,\\
[(P_a)_{A_a},\mathsf A_{a,i}(B)]
={}&\mathsf A_{a,i}(C_0B)
+\alpha_a\mathcal E_{a,i}^{\,\mathfrak q}(B)\iota_a
-H_{P_a}\mathcal T_{a,i}(B)\iota_a.
\end{aligned}}
\tag{26}
\]
These are the \(\beta\)- and \(\alpha\)-transport rules, respectively. They are not obtained by treating the primitive projection as a mode intertwiner.

For any displayed family \(F\), use the complete original extraction
\[
\operatorname{Rel}_a(F)
=\mathbf1_{a\le N}\sum_{i=0}^{N}
F_{a,i}(\mathcal R_{N-a,N-i})
-F_{a,0}(\mathcal R_{2N-a,0}),
\qquad 0\le a\le2N.
\tag{27}
\]
Let \(\mathsf C^{C_0,\rm rel},\mathsf A^{C_0,\rm rel}\) denote the first terms on the right of (26), let \(\mathsf E_\beta^{\rm rel},\mathsf E_\alpha^{\rm rel}\) denote the second terms, and let \(\mathsf H_P^{\rm rel}\) denote the final return before its scalar coefficient. Equations (26)–(27) prove
\[
\boxed{
\begin{aligned}
\operatorname{Tr}(\mathsf C^{C_0,\rm rel}
+\mathsf E_\beta^{\rm rel})
&=2\operatorname{Tr}\mathsf H_P^{\rm rel},\\
\operatorname{Tr}(\mathsf A^{C_0,\rm rel}
+\mathsf E_\alpha^{\rm rel})
&=\operatorname{Tr}\mathsf H_P^{\rm rel}.
\end{aligned}}
\tag{28}
\]
Thus the complete relative first/secondary boundary cancels exactly:
\[
\boxed{
-\epsilon\operatorname{Tr}(\mathsf C^{C_0,\rm rel}
+\mathsf E_\beta^{\rm rel})
+2\epsilon\operatorname{Tr}(\mathsf A^{C_0,\rm rel}
+\mathsf E_\alpha^{\rm rel})=0.}
\tag{29}
\]
All positive partners and both original extractions occur in (29). The explicit half in its first line is retained by its second line. This is a genuine labelled relation that may be added to the complete original source. It does not identify that source with this boundary: the inserted mark is the actual \(C_0=m\mathcal R_{1,0}\), and no inverse of \(C_0\) is available or used.

## Complete extraction tuple

Keep the original \(\mathsf M^{(2)},\mathsf S^{(2)}\) and their first-source folding. Let
\(\mathsf M_{\ne2}=T_{\rm sel}^2\oplus(-\epsilon\mathsf C^{\rm rel}|_{A_{\ne2}})\), and let
\[
\mathsf R_2=\mathsf A^{\rm rel}|_{A_2}
-\mathsf A_{2,0}(Z_n),\qquad
\mathsf S^{(2)}
=\Omega+e_2(T_{\rm sel})
+\epsilon\operatorname{Tr}
\bigl(\mathsf A^{\rm rel}|_{A_{\ne2}}+\mathsf R_2\bigr).
\]
The exact complete scalar is
\[
\boxed{
\begin{aligned}
\frac{E_0}{m}
={}&\operatorname{Tr}\mathsf M_{\ne2}
+\operatorname{Tr}_{V_n}o_g(\mathfrak d_m*\mathfrak Z)
+V^2\\
&+2\left(
\mathsf S^{(2)}
+\operatorname{Tr}_{V_n}o_g(\mathfrak h_m*\mathfrak Z)
+Vq\right),
\qquad q=\operatorname{Tr}T_{\rm sel}.
\end{aligned}}
\tag{30}
\]
Here \(V\in2\mathbb Z\) is unchanged. At the state level, the first-source row in (30) is
\((\mathfrak d_m+2\mathfrak h_m+\mathfrak t_{>n})*\mathfrak Z\);
its tail has not been declared zero in the source carrier.

A finite presentation can retain the following combined tuple. The coefficient is part of each record, and every row is multiplied by the original \(c^2\) before a selected modulo-four claim.

| Actual carrier or source | Retained output | Coefficient |
| --- | --- | --- |
| \(U_h\) and \(P^-_h\) | The selected states \(F_0,F_-\), with their original physical grade marks | \(1,1\) |
| Each \(A_a,\ a\ne2\) | \(\mathsf C^{\rm rel}|_{A_a}\), with the two-mode state labels and both sums (27) | \(-\epsilon\) |
| Canonical neutral tensor state | \(\mathfrak d_m*\mathfrak Z\) | \(1\) |
| Canonical neutral tensor state | \(\mathfrak h_m*\mathfrak Z\) | \(2\) |
| Canonical neutral tensor state | \(\mathfrak t_{>n}*\mathfrak Z\), retaining (6) before source reduction | \(1\), with zero selected action |
| Original paired matrix and exterior carrier | The full \(\Omega\) | \(2\) |
| \(\wedge^2(U_h\oplus P^-_h)\) | \(\wedge^2T_{\rm sel}\), whose trace is \(e_2(T_{\rm sel})\) | \(2\) |
| Each \(A_a,\ a\ne2\), and \(A_2\) | \(\mathsf A^{\rm rel}|_{A_a}\) and \(\mathsf R_2\) | \(2\epsilon\) |
| Original vacuum and selected trace | \(V^2\) and \(Vq\) | \(1,2\) |

For clarity, the \(\Omega\)-row is the actual combination
\[
\Omega
=\mathcal U_N-\mathcal V_N-e_2(\mathcal R_{h,h})
+e_2(\mathcal R_{N,0})
+\operatorname{Tr}(\mathcal R_{N,0})\,\tau_{\rm rel},
\tag{31}
\]
where \(\mathcal U_N,\mathcal V_N\) are the paired complete contractions in [the relative Frobenius identity](charged-relative-frobenius.md#exact-square-and-secondary-term). It is not an unspecified error term.

The new relation columns to append to this tuple are (3), (6), the exact source relation (11), the collected affine row (14), the marked output records (20)–(21), and the complete norm row (29). For (14), the individual normal-ordered words, not merely their scalar traces, are the labels. For (29), the charged inputs \(\mathfrak q(u)\) and \(\mathfrak q(v)\) remain at weight \(h+1\).

No selected square was transported in deriving these new relations. If that row is subsequently compressed or reversed, the already supplied physical correction
\[
T_0^2-rT_0^2r=o(\mathfrak J_\Phi)|_{U_h},\qquad
\beta_hT_0^2\iota_h
=\alpha_h o(\mathfrak J_\Phi)\iota_h
\]
remains its actual primitive return. The latter is not discarded because its double is a \(\beta\)-return. Likewise, transporting any neutral mode through a primitive row retains its \(H_D\) term; (26) is the explicit instance used here. The opposite selected square and the full exterior rows are untouched.

## Original conductor and remaining comparison

Let \(\delta_1\) be the largest current Smith exponent. For \(\operatorname{rank}J\ge2\), \(\gamma\) is the sum of the two largest exponents; when the exterior rank is zero the entire first anti-necklace current source is zero. The source labels \(\mathfrak d_m,\mathfrak h_m,\mathfrak t_{>n}\) are cleared by \(\pi^\gamma\). If \(\delta_Z\) is the actual canonical coefficient conductor of the compiled state \(\mathfrak Z\), then
\[
\boxed{
\pi^{\gamma+\delta_Z}
(\mathfrak d_m*\mathfrak Z),\quad
\pi^{\gamma+\delta_Z}
(\mathfrak h_m*\mathfrak Z),\quad
\pi^{\gamma+\delta_Z}
(\mathfrak t_{>n}*\mathfrak Z)
\ \text{are integral canonical states}.}
\tag{32}
\]
The current singular outputs in (19) preserve the supplied \(\delta_Z\) before the later current-dual contractions. This does not establish \(\delta_Z\le d\) from the selected matrix bound \(cZ_n\in\operatorname{End}_R(H_R)\), \(c=\pi^d\).

At the matrix level, the earlier bound remains
\[
\pi^\gamma c\,\operatorname{Tr}(D_mZ_n),\qquad
\pi^\gamma c\,\operatorname{Tr}(H_mZ_n)\in R.
\]
It need not be available at \(c^2\). The unexpanded exterior row has conductor \(\gamma\); separate \(S_\ell^2\), pair creation, or two-Casimir endpoint terms in (14) and (21) can require \(2\delta_1\). Their cancellation is kept before valuations.

The new primitive norm has a separate safe combined bound. The operators \(\pi^{\delta_1}P_a\) and their primitive cocycles are integral. If the original selected premise makes \(c^2\mathcal T_{a,i}(\mathcal R_{b,j})\) integral over the required finite range, then (28) supplies
\[
\boxed{
\pi^{\delta_1}c^2
\operatorname{Tr}(\mathsf C^{C_0,\rm rel}
+\mathsf E_\beta^{\rm rel})
=2\pi^{\delta_1}c^2\operatorname{Tr}\mathsf H_P^{\rm rel}
\in2R.}
\tag{33}
\]
The displayed half is integral from the actual compositions. This is a bound for the combined return; separate raised-state estimates still need their actual state maps. The scalar \(\pi^{\delta_1}\) is not divided to claim the same statement at \(c^2\).

The finite source task is now concrete: compare the whole tuple attached to (30), with the exact additional rows above, in one supplied relation presentation and at its original coefficient normalization. The current Ward row controls a Casimir-marked source; the affine diagonal row retains pair creation and bracket endpoints; the Fourier transport retains the singular outputs of the original \(\mathfrak Z\). None identifies the complete unmarked tuple with a sum of these boundaries. No parity of \(\operatorname{Tr}\mathsf M_c+2\mathsf S_c\), and no universal Lin–Pei divisibility statement, is proved here.

The author checks are the explicit finite Fourier evaluation (4), the three affine normal-order steps (15), the two marked endpoint signs in (21), and the full charged/primitive transport (23)–(29). No unchanged result, VOA-family divisibility, or additional audit was rerun.
