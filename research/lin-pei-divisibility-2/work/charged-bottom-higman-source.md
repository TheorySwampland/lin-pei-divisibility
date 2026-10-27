# Actual bottom algebra and labelled Higman source

Author derivation, 2026-10-27, batch 45, from synchronized commit \(\mathtt{3e3b2d6}\). The [entry](../ENTRY.md) and current next step were read in full. Every raised neutral path in the complete [\(F_h-X_h\) numerator](charged-neutral-source-reconstruction.md) has an explicit integral neutral state representative. Actual cross-level states represent all matrix units on the selected bottom. Their Higman identity has a finite integer higher-circle source and a specified opposite-charge residual, with exactly the two original dual insertions.

The residual is retained as an actual state. Its zero action on the magnetic truncation is not promoted to an integral relation or a physical permutation-circle witness. The result supplies new state labels and source formulas; it proves no absolute numerator valuation gain.

## Actual action order

Let \(R\) be the characteristic-zero DVR with fraction field \(K\). Use the canonical seed lattice \(S\), neutral tensor lattice \(L=(S^{\otimes m})^{C_m}\subset U\), and selected bottom \(H_R=S_n\), with \(h=nm>0\). The actual charged tops \(P_h^\pm\) are paired by the original invariant form. Let \(u_i\) be the chosen positive basis and \(v^i\) its actual opposite dual. Put \(\epsilon=(-1)^h\), so the top normalization is

\[
v_{2h-1}u=\epsilon B(v,u)\mathbf1,
\qquad B(v^i,u_j)=\delta_{ij}.
\tag{1}
\]

The canonical neutral action \(\rho(b)=o(b)|_H\) and the finite positive Möbius operation \(\mathsf E=e^{L_1}=\sum_jL_1^{[j]}\) are the actual operations from the [neutral reconstruction](charged-neutral-source-reconstruction.md#canonical-seed-and-original-contraction). Inhomogeneous states and their zero modes are split into their actual weight components.

For any nonnegative integer level \(\ell\), use the literal product

\[
a*_\ell b
=\sum_{s=0}^{\ell}(-1)^s\binom{\ell+s}{s}
\operatorname{Res}_z
\frac{(1+z)^{\operatorname{wt}a+\ell}}{z^{\ell+s+1}}Y(a,z)b.
\tag{2}
\]

On the \(U\)-bottom \(H\), \(\rho(a*_0b)=\rho(a)\rho(b)\). Thus

\[
\mathcal B=\rho(L)\subseteq\operatorname{End}_R(H_R)
\tag{3}
\]

is an actual finite free \(R\)-algebra with identity. Finiteness follows because \(R\) is a DVR and the endomorphism module is finite free. Each multiplication in (3) has the integral state representative \(a*_0b\); the statement does not choose an arbitrary multiplication table in an ambient matrix algebra.

The matrix-unit representatives below show that \(\mathcal B_K=\operatorname{End}_K(H_K)\). They need not belong to the canonical lattice \(L\), so this generic statement does not identify \(\mathcal B\) with the full integral matrix algebra.

## Integral raised-path representative

For homogeneous neutral states \(x,y\) of weights \(B,C\), respectively, and an integer \(r\geq0\), define

\[
\boxed{
\mathsf K_r(x,y)=
\begin{cases}
x*_0y,&r=0,\\[1mm]
\displaystyle\sum_{\ell\geq0}
\binom{B+r-1}{\ell}x_\ell y,&r>0.
\end{cases}}
\tag{4}
\]

The sum for \(r>0\) is finite and integral. On the actual bottom,

\[
\boxed{
x_{B+r-1}y_{C-r-1}\big|_H
=\rho\bigl(\mathsf K_r(x,y)\bigr).}
\tag{5}
\]

For \(r>0\), \(x_{B+r-1}\) lowers the \(U\)-level by \(r\) and therefore kills \(H\). Commuting it through the other field gives

\[
[x_{B+r-1},y_{C-r-1}]
=\sum_{\ell\geq0}\binom{B+r-1}{\ell}
(x_\ell y)_{B+C-\ell-2}.
\tag{6}
\]

Each mode on the right is the zero mode of its actual homogeneous output. This proves (5), including the entire raised intermediate path. The case \(r=0\) is the actual bottom product in (2). No projector is inserted between the two fields.

Now let \(b\in L_d\), \(c\in L_a\), and \(t\geq h\). The complete operator \(\mathcal L_{a,t,d}(b,c)\) in [equation (11) of the reconstruction](charged-neutral-source-reconstruction.md#one-internal-neutral-dual) has the integral state representative

\[
\boxed{
\begin{aligned}
\Lambda_{a,t,d}(b,c)
={}&(-1)^t
\sum_{k=0}^{t-h}\sum_{j=0}^{k}\sum_{r=0}^{d}
(-1)^k\binom{a-h+t-j-1}{k-j}\\
&\qquad\cdot
\mathsf K_{t-h-k}
\bigl(L_1^{[r]}b,L_1^{[j]}c\bigr),\\
\rho\bigl(\Lambda_{a,t,d}(b,c)\bigr)
={}&\mathcal L_{a,t,d}(b,c).
\end{aligned}}
\tag{7}
\]

Indeed, the weights of the two inputs in a summand are \(d-r\) and \(a-j\). The two mode indices in the reconstruction are exactly

\[
(d-r)+(t-h-k)-1,\qquad
(a-j)-(t-h-k)-1.
\tag{8}
\]

Thus (5) applies with the nonnegative intermediate level \(t-h-k\). Terms with an excessive divided \(L_1\) power are zero. All mode outputs, including their nonprimary components, remain in (7). The weights of \(\Lambda\) are at most \(a+d\), and \(\Lambda\in L\) for integral \(b,c\). This introduces no new invariant-form dual.

## Actual matrix-unit representative

For homogeneous \(a\), define the cross-level state

\[
\mathsf D_h(a,b)
=\operatorname{Res}_z
\frac{(1+z)^{\operatorname{wt}a+h}}{z^{2h+1}}Y(a,z)b,
\qquad
E(u,v)=\epsilon\mathsf D_h(u,v).
\tag{9}
\]

This is the actual \(D_{h,h}\) of the [relative state witness](circle-relative-state-witness.md#swapped-return-and-its-hasse-defect). Its zero mode on every magnetic grade at most \(h\) is

\[
o(\mathsf D_h(u,v))=u_{-1}v_{2h-1}.
\tag{10}
\]

The right mode lowers weight by \(h\). It therefore vanishes below grade \(h\); at grade \(h\), it can reach the vacuum only from charge \(+1\). Equation (1) then gives

\[
\boxed{
o(E(u,v))\big|_H=u\otimes B(v,-),\qquad
o(E(u,v))=0
\quad\text{on every other magnetic block of grade at most }h.}
\tag{11}
\]

Consequently \(E_{ij}=E(u_i,v^j)\) are literal state representatives of matrix units, and \(\Theta_h=\sum_iE_{ii}\) represents the projector onto this one block. The states in (9) have weights from \(2h\) to \(4h\). Their matrix-unit action does not make their state multiplication defects zero, nor does it establish their canonical tensor integrality.

## Integer two-contour compiler

The following identity gives both the cross-level product and the right transport of a higher circle. Set

\[
\begin{aligned}
\alpha_s&=(-1)^s\binom{h+s}{s},\qquad 0\leq s\leq h,\\
\mathsf G_P(a,b)
&=\operatorname{Res}_z
\frac{(1+z)^{A+h}}{z^{P+1}}Y(a,z)b,\qquad P\geq2h,\\
\mathsf C_{h,q}(a,b)
&=\mathsf G_{2h+q+1}(a,b),\qquad q\geq0,\\
\mathsf C^{[k]}_{h,q}(a,b)
&=\operatorname{Res}_z
\frac{(1+z)^{A+h+k}}{z^{2h+q+2}}Y(a,z)b
=\sum_{e=0}^{k}\binom ke\mathsf C_{h,q-e}(a,b)
\quad(q\geq k).
\end{aligned}
\tag{12}
\]

Here \(A=\operatorname{wt}a\). The last equality is an integer polynomial expansion in the full unsaturated higher-circle presentation.

For homogeneous \(a,b,c\) of weights \(A,B,C\), define actual finite states

\[
\begin{aligned}
\mathsf V^{P}_{s,i}(b,c)
&=\operatorname{Res}_z
(1+z)^{B+P}z^{i-h-s-1}Y(b,z)c,\\
\mathsf Z_i(a,c)
&=\operatorname{Res}_z(1+z)^{A+h}z^iY(a,z)c.
\end{aligned}
\tag{13}
\]

Nonnegative grading gives \(\mathsf V^P_{s,i}=0\) for \(i>B+C+h+s\), and \(\mathsf Z_i=0\) for \(i>A+C-1\). The exact identity is

\[
\boxed{
\begin{aligned}
\mathsf G_P(a,b)*_h c
={}&\sum_{s=0}^{h}\alpha_s
\Bigg[
\sum_{i=0}^{B+C+h+s}\binom{P+i}{i}
\mathsf G_{P+i}\bigl(a,\mathsf V^P_{s,i}(b,c)\bigr)\\
&\quad+(-1)^P
\sum_{i=0}^{A+C-1}\binom{P+i}{i}
\mathsf C^{[P-h]}_{h,P-h+s+i}
\bigl(b,\mathsf Z_i(a,c)\bigr)
\Bigg].
\end{aligned}}
\tag{14}
\]

Every generalized circle on the second line is allowed, because its index minus the extra exponent is \(s+i\geq0\). All coefficients are integers.

For a proof, split \(\mathsf G_P(a,b)\) into actual weight components in its outer star product. The resulting iterate kernel is

\[
\sum_{s=0}^{h}\alpha_s
\operatorname{Res}_y\operatorname{Res}_x
Y(Y(a,x)b,y)c\,
\frac{(1+x+y)^{A+h}(1+y)^{B+P}}
{x^{P+1}y^{h+s+1}}.
\tag{15}
\]

Jacobi changes this into the difference of the two ordered expansions with \(x=z_1-z_2\). The forward expansion of \((z_1-z_2)^{-P-1}\) has coefficient \(\binom{P+i}{i}z_1^{-P-i-1}z_2^i\). The reverse expansion has coefficient \((-1)^{P+1}\binom{P+i}{i}z_1^iz_2^{-P-i-1}\). The Jacobi subtraction changes the reverse sign to \((-1)^P\). Taking the other residue gives exactly (13) and (14). This proof retains every homogeneous component of a fused input and requires no primary assumption.

## Cross-level residual

Put

\[
\begin{aligned}
\mathsf P_h(b,c)
&=\sum_{s=0}^{h}\alpha_s\mathsf V^{2h}_{s,0}(b,c),\\
\mathsf W_h(a,b,c)
&=\sum_{s=0}^{h}\alpha_s
\Bigg[
\sum_{i=1}^{B+C+h+s}\binom{2h+i}{i}
\mathsf C_{h,i-1}\bigl(a,\mathsf V^{2h}_{s,i}(b,c)\bigr)\\
&\hspace{24mm}+
\sum_{i=0}^{A+C-1}\binom{2h+i}{i}
\mathsf C^{[h]}_{h,h+s+i}
\bigl(b,\mathsf Z_i(a,c)\bigr)
\Bigg].
\end{aligned}
\tag{16}
\]

The \(i=0\) forward term of (14) is the only term that is not already a level-\(h\) circle. Therefore

\[
\boxed{
\mathsf D_h(a,b)*_h c
=\mathsf D_h\bigl(a,\mathsf P_h(b,c)\bigr)
+\mathsf W_h(a,b,c).}
\tag{17}
\]

For actual charged tops \(u,x\in P_h^+\), \(v,y\in P_h^-\), define

\[
\boxed{
\Xi_h(v;x,y)
=\mathsf P_h\bigl(v,\mathsf D_h(x,y)\bigr)
-(v_{2h-1}x)_{-1}y.}
\tag{18}
\]

This is a specified state of charge \(-1\). For example, its first term is the finite integer mode sum

\[
\sum_{s=0}^{h}\sum_{j=0}^{3h}\sum_{\ell=0}^{2h}
\alpha_s\binom{3h}{j}\binom{2h}{\ell}
v_{j-h-s-1}\bigl(x_{\ell-2h-1}y\bigr).
\tag{19}
\]

No intermediate state is replaced by the vacuum. Define the actual matrix-unit multiplication defect

\[
R_h(u,v;x,y)
=E(u,v)*_hE(x,y)-B(v,x)E(u,y).
\tag{20}
\]

Equations (1) and (17) give its exact source decomposition:

\[
\boxed{
R_h(u,v;x,y)
=\mathsf D_h\bigl(u,\Xi_h(v;x,y)\bigr)
+\mathsf W_h\bigl(u,v,\mathsf D_h(x,y)\bigr).}
\tag{21}
\]

The second term is a displayed integer full-circle sum. Its final first charges are \(+1\) and \(-1\). Its actual paths require neutral and opposite-charge products, with no charge-two input or additional dual basis.

The first term in (21) has not been shown to be a higher circle. Although \(R_h\) has zero action on the complete magnetic truncation by (11), that fact does not remove \(\Xi_h\) from the unsaturated integral presentation.

## Right circle transport

For a full circle in (12), set \(P=2h+q+1\). Every forward term of (14) is then a circle as well, giving the literal right transport

\[
\boxed{
\begin{aligned}
\mathsf C_{h,q}(a,b)*_h c
={}&\sum_{s=0}^{h}\alpha_s
\Bigg[
\sum_{i=0}^{B+C+h+s}\binom{P+i}{i}
\mathsf C_{h,q+i}\bigl(a,\mathsf V^P_{s,i}(b,c)\bigr)\\
&\quad+(-1)^P
\sum_{i=0}^{A+C-1}\binom{P+i}{i}
\mathsf C^{[P-h]}_{h,P-h+s+i}
\bigl(b,\mathsf Z_i(a,c)\bigr)
\Bigg].
\end{aligned}}
\tag{22}
\]

Formula (12) converts all generalized circles to full circles with nonnegative index. Thus right multiplication of the displayed source \(\mathsf W_h\) has an integer witness, rather than an appeal to an integral ideal theorem. This complements the existing [left-circle transport](charged-higher-associator-source.md#literal-left-product).

## Two-dual Higman residual

For a neutral state \(b\), let

\[
\sigma(b)=e^{L_1}(-1)^{L_0}b,\qquad
b^\vee v=o^-(\sigma(b))v,\qquad
\tau(b)=\operatorname{Tr}_H\rho(b).
\tag{23}
\]

The adjoint formula gives \(B(b^\vee v,u)=B(v,\rho(b)u)\). The positive Möbius operation is finite and integral on each supplied coordinate-stable state. The resulting \(b^\vee v\) is still an actual opposite top of weight \(h\).

Define the one-dual right-action defect and its retained state by

\[
\begin{aligned}
L_{h;b}(u,v)
&=E(u,v)*_h b-E(u,b^\vee v),\\
\Xi_{h;b}(v)
&=\mathsf P_h(v,b)-b^\vee v.
\end{aligned}
\tag{24}
\]

Equation (17) gives

\[
\boxed{
L_{h;b}(u,v)
=\epsilon\left[
\mathsf D_h\bigl(u,\Xi_{h;b}(v)\bigr)
+\mathsf W_h(u,v,b)\right].}
\tag{25}
\]

Keep the indicated left bracketing in the actual Higman state:

\[
\mathscr H_h(b)
=\sum_{i,j}\bigl(E(u_i,v^j)*_h b\bigr)*_hE(u_j,v^i),
\qquad
\Theta_h=\sum_iE(u_i,v^i).
\tag{26}
\]

Its bottom action is \(\rho(\mathscr H_h(b))=\tau(b)I_H\), and it vanishes on all other magnetic blocks of grade at most \(h\). At the state level, there is the exact identity

\[
\boxed{
\mathscr H_h(b)-\tau(b)\Theta_h
=\sum_{i,j}\left[
L_{h;b}(u_i,v^j)*_hE(u_j,v^i)
+R_h(u_i,b^\vee v^j;u_j,v^i)
\right].}
\tag{27}
\]

To prove it, expand the first factor using (24), then apply the definition (20). The scalar term is \(\sum_jB(b^\vee v^j,u_j)=\tau(b)\). No associativity relation or new coevaluation is used.

Substitute (21) and (25) and use \(\epsilon^2=1\). The precise retained residual is

\[
\boxed{
\begin{aligned}
\mathfrak D_h(b)=\sum_{i,j}\Big[
&\mathsf D_h\bigl(u_i,\Xi_{h;b}(v^j)\bigr)
*_h\mathsf D_h(u_j,v^i)\\
&+\mathsf D_h\bigl(u_i,\Xi_h(b^\vee v^j;u_j,v^i)\bigr)
\Big].
\end{aligned}}
\tag{28}
\]

The corresponding explicit circle source is

\[
\begin{aligned}
\mathfrak W_h(b)=\sum_{i,j}\Big[
&\mathsf W_h(u_i,v^j,b)*_h\mathsf D_h(u_j,v^i)\\
&+\mathsf W_h\bigl(u_i,b^\vee v^j,\mathsf D_h(u_j,v^i)\bigr)
\Big],
\end{aligned}
\tag{29}
\]

where the first line is expanded by (12) and the right transport (22). Equations (27)–(29) prove the actual equality

\[
\boxed{
\mathscr H_h(b)-\tau(b)\Theta_h
=\mathfrak D_h(b)+\mathfrak W_h(b).}
\tag{30}
\]

Every final circle in \(\mathfrak W_h(b)\) has opposite-charge inputs, with first charge \(+1\) or \(-1\). The right transport preserves this property because its extra input \(\mathsf D_h(u_j,v^i)\) is neutral. All nonprimary intermediate states remain in the displayed residue formulas.

Supply magnetic lattices \(M_0,M_\pm\) stable under the neutral and opposite-charge state maps used above, and under the positive Möbius operation needed in (23). Suppose \(u_i\in M_+\), \(b\in M_0\), and retain the original clearing scalar \(c=\pi^\delta\) with \(cv^i\in M_-\). Every term of (28)–(30) is multilinear in the same two original dual inputs \(v^i,v^j\). Consequently

\[
\boxed{
c^2\mathfrak W_h(b)\in
\operatorname{span}_R\left\{
\mathsf C_{h,q}(a,d):
(a,d)\in(M_+\times M_-)\cup(M_-\times M_+),\ q\geq0
\right\},\qquad
c^2\mathfrak D_h(b)\in M_0.}
\tag{31}
\]

The dual clearings are distributed to their original inputs before taking any mode. No charge-two Gram, additional inverse pairing, scalar division, or saturation is used. This is a magnetic source statement under the stated maps. It does not identify \(M_0\) with the canonical tensor lattice \(L\).

## Complete numerator in the actual action algebra

Retain the exact coefficients \(p_{a,k},\beta_a,\gamma_a\), the paired internal states \(e=e_{a,O}\), \(f=f_{a,O}\), and the literal adjoint state \(Q_{a,t,d}(f,b)\) of the [complete reconstruction](charged-neutral-source-reconstruction.md#complete-subtraction-before-reconstruction). Define actual neutral states

\[
A=\mathsf Ee,\qquad
B_t=\mathsf E Q_{a,t,d}(f,b),\qquad
C_t=e*_0\Lambda_{a,t,d}(b,f).
\tag{32}
\]

Then the entire two-trace minus single-trace numerator is

\[
\boxed{
\begin{aligned}
\mathcal N_{a,O;d}(b)
={}&\beta_a\sum_{t=h}^{4h}\beta_t p_{a,d-t}
\tau(A)\tau(B_t)\\
&-\gamma_a\epsilon(-1)^a
\sum_{t=h}^{a+3h}p_{a,t-h}p_{h,d-t}\tau(C_t).
\end{aligned}}
\tag{33}
\]

The second line follows from (7), not from inserting a bottom projector into its two fields. The first still contains the action of the literal fused state \(Q\), rather than a product of separately compressed modes.

There is also an exact Higman contraction of its first line:

\[
\boxed{
\tau(A)\tau(B_t)
=\tau\bigl(\mathscr H_h(A)*_0B_t\bigr).}
\tag{34}
\]

This follows from the actual matrix-unit representatives (11), the bottom product (2), and (26). Hence every entry of the complete numerator has a representative in the actual finite action algebra (3), with the state defects of its Higman step specified in (28)–(30).

Equation (34) is an equality of scalar contractions. It does not identify the original state \(F_h-X_h\) with the test-dependent state on its right, and it does not remove either neutral dual in the complete reconstruction. A trace identity alone cannot discard \(\mathfrak D_h(A)\), nor can it turn the charged magnetic circles in \(\mathfrak W_h(A)\) into physical Fourier circles. Both their canonical input costs and their physical return remain part of the required source comparison.

## Exact scope and author check

The formulas prove an integral representative for every raised path in the particular numerator, literal matrix-unit representatives, the finite cross-level residual (21), the right-circle witness (22), and the complete two-original-dual Higman source (30)–(31). The unresolved term is the actual state \(\mathfrak D_h(b)\), not an unspecified kernel class. Its magnetic zero action follows from (11) and (30); no integral or physical relation is inferred from that action.

At the original two-dual normalization, an arithmetic application still needs canonical control and an actual physical full-circle comparison for the retained residual and charged source. The neutral-circle transfer does not directly remove the first-charge \(+1\) and \(-1\) rows in (31). No absolute valuation gain for the complete numerator, or primitive physical relation, has been established here.

The new coefficient check compared (14) directly with the Borcherds iterate expansion on ordered mode words, imposing only their actual nonnegative-weight truncations. All 36 cases passed: \(h=0,1,2,3\), \(P=2h,2h+1,2h+3\), and three weight triples. This simultaneously checks the signs and pole indices of the cross-level and right-circle specializations. The matrix-unit action uses the supplied relative compiler; the new residue derivation, raised-path commutator, and Higman state identities are proved above. No unchanged result or VOA-family divisibility was reaudited.
