# Charged marked square return

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) and current next step were read in full. The two central charged matrices and the selected physical-grade operator are partial traces of one explicit actual mode operator. An integral partial interchange on its exterior square compares their quadratic traces. Polarizing this identity gives a marked comparison: the chiral necklace evaluator with the relative central insertion equals a reflected selected-square evaluator plus one explicit exterior-square return.

The exterior term retains the opposite charged top. Its mixed block contains the actual level-zero endpoint matrix with coefficient one. Thus the unmarked factor of two does not extend automatically to the marked comparison. The complete fused states, every positive-level paired return, the original \(\Xi\), and the secondary \(\Omega+e_2\) are retained below. All identities precede any comparison of the original tensor conductor with the selected mode conductor.

## Actual relative operator

Use the notation of [the selected single-grade return](charged-single-grade-return.md#selected-two-block-alternative):

\[
h=nm,\qquad N=2h,\qquad
H=P^+_h,\qquad D=\dim H,\qquad
K=U_h\oplus P^-_h.
\tag{1}
\]

Let \(u_k\in H\) and \(v^j\in P^-_h\) be the original invariant-form dual top bases. Put \(p=N-1\). Define operators on the two actual tensor spaces by their \(H\)-matrix blocks:

\[
\boxed{
\begin{aligned}
(\mathscr L_+)_{jk}
&=(-1)^h r_0(v^j)_p(u_k)_{-1}
&&\text{on }U_h,\\
(\mathscr L_-)_{jk}
&=(-1)^h(v^j)_p r_0(u_k)_{-1}
&&\text{on }P^-_h.
\end{aligned}}
\tag{2}
\]

The reflection in the second line acts on the actual neutral intermediate grade \(U_N\). These are the specified paths
\(U_h\to P^+_N\to U_h\) and
\(P^-_h\to U_N\to P^-_h\).
Neither definition uses a neutral dual basis or a same-charge intermediate sector.

Write

\[
R_+=\mathcal R_{h,h},\qquad
R_-=\mathcal R_{N,0},\qquad
M=R_+-R_-,
\qquad
S_\pm=\operatorname{Tr}_H\mathscr L_\pm.
\tag{3}
\]

Their other partial traces are exactly

\[
\boxed{
\operatorname{Tr}_{U_h}\mathscr L_+=R_+,\qquad
\operatorname{Tr}_{P^-_h}\mathscr L_-=R_-.}
\tag{4}
\]

The first equality is the original two-mode trace. For every \(j,k\), the second follows from finite-dimensional cyclicity and the actual bilinear adjoint:

\[
\begin{aligned}
\operatorname{Tr}_{P^-_h}(v^j)_p r_0(u_k)_{-1}
&=\operatorname{Tr}_{U_N}r_0(u_k)_{-1}(v^j)_p\\
&=\operatorname{Tr}_{U_N}r_0(v^j)_{-1}(u_k)_p.
\end{aligned}
\tag{5}
\]

The two primary adjoint signs cancel. This proves the matrix identity in (4), including its marked index order; it is stronger than equality of the uninserted traces.

On \(W=H\otimes K\), put

\[
\mathscr L=\mathscr L_+\oplus(-\mathscr L_-),\qquad
S=\operatorname{Tr}_H\mathscr L=S_+\oplus(-S_-).
\tag{6}
\]

Then

\[
\operatorname{Tr}_K\mathscr L=M,\qquad
\operatorname{Tr}_K S=\operatorname{Tr}_H M=\tau_{\mathrm{rel}}.
\tag{7}
\]

The selected operator is obtained by the explicit vacuum correction

\[
\boxed{
J_{\mathrm{vac}}=D r_0\oplus(-I_{P^-_h}),\qquad
S=T_{\mathrm{sel}}+J_{\mathrm{vac}}.}
\tag{8}
\]

Thus \(\operatorname{Tr}J_{\mathrm{vac}}=V=D(\operatorname{Tr}_{U_h}r_0-1)\), and \(\operatorname{Tr}T_{\mathrm{sel}}=q\). The accepted character calculation in the single-grade note gives \(V\in2\mathbb Z\). No parity is needed for (2)–(8).

## Integral partial interchange

For finite free spaces \(H,K\), let \(s_H\) exchange only the two \(H\) factors of
\((H\otimes K)^{\otimes2}\), and let \(s_K\) exchange only the two \(K\) factors. Their product is the full interchange \(s_W\). Since \(s_H\) preserves the symmetric-tensor kernel of the exterior quotient, it induces the integral involution

\[
\boxed{
\iota_H\bigl((a\otimes x)\wedge(b\otimes y)\bigr)
=(b\otimes x)\wedge(a\otimes y)
\quad\text{on }\bigwedge\nolimits^2(H\otimes K).}
\tag{9}
\]

This construction uses the exterior quotient itself, not either rational projector \((1\pm s_W)/2\).

For an arbitrary operator \(L\) on \(H\otimes K\), write
\(R_L=\operatorname{Tr}_K L\) and \(S_L=\operatorname{Tr}_H L\).
The exact quadratic comparison is

\[
\boxed{
\operatorname{Tr}_H(R_L^2)-\operatorname{Tr}_K(S_L^2)
=2\operatorname{Tr}_{\wedge^2(H\otimes K)}
\left(\iota_H\bigwedge\nolimits^2L\right).}
\tag{10}
\]

Indeed,
\(\operatorname{Tr}(s_H(L\otimes L))=\operatorname{Tr}_H(R_L^2)\)
and
\(\operatorname{Tr}(s_K(L\otimes L))=\operatorname{Tr}_K(S_L^2)\).
Their difference is the trace of
\((1-s_W)s_H(L\otimes L)\).
Over the fraction field it is twice the exterior trace in (10). Both sides are integral polynomial expressions in the entries of \(L\), so this is the displayed exact identity on every characteristic-zero lattice. In particular, if \(cL\) is integral, multiplication of (10) by \(c^2\) makes its right side
\(2\operatorname{Tr}(\iota_H\wedge^2(cL))\), with no additional pairing conductor.

For the actual operator (6), define

\[
\mathcal E
=\operatorname{Tr}_{\wedge^2W}
\left(\iota_H\bigwedge\nolimits^2\mathscr L\right).
\tag{11}
\]

Equation (10) gives the mode-word comparison

\[
\boxed{
\operatorname{Tr}_H(M^2)
=\operatorname{Tr}_K(S^2)+2\mathcal E.}
\tag{12}
\]

Each entry of \(\wedge^2\mathscr L\) is a two-by-two minor of the actual two-mode matrix in (2), so \(\mathcal E\) is an explicit four-charged return. It is not an additional inverse-form contraction.

The actual opposite-top terms can also be displayed separately. With
\(W_+=H\otimes U_h\), \(W_-=H\otimes P^-_h\), put
\(\mathcal E_\pm=\operatorname{Tr}_{\wedge^2W_\pm}(\iota_H\wedge^2\mathscr L_\pm)\).
The integral decomposition
\(\wedge^2W=\wedge^2W_+\oplus(W_+\otimes W_-)\oplus\wedge^2W_-\)
then gives

\[
\boxed{\mathcal E=\mathcal E_++\mathcal E_-
-\operatorname{Tr}_H(R_+R_-).}
\tag{13}
\]

The middle term has the indicated minus sign because the second block of \(\mathscr L\) is \(-\mathscr L_-\).

## Actual marked placement

For any original index \((a,i)\), define the analogous matrix of actual base operators

\[
(\mathscr L_{a,i})_{jk}
=(-1)^h r_0(v^j)_{N-a+i-1}(u_k)_{a-i-1}
\quad\text{on }U_a.
\tag{14}
\]

Thus \(\operatorname{Tr}_{U_a}\mathscr L_{a,i}=\mathcal R_{a,i}\).
For an integral neutral state \(w\), retain the rank-one map
\(P_w(z)=B_U(w,z)w\).
The marked identity in [the necklace comparison](permutation-relative-trace.md#actual-marked-kernel) has the exact tensor-operator form

\[
\begin{aligned}
\operatorname{Tr}_H\left(X_{a,i}(w)^*X_{a,i}(w)B_0\right)
&=\operatorname{Tr}_{H\otimes U_a}
\left((B_0\otimes P_w)\mathscr L_{a,i}\right),\\
\kappa_{a,i}(w;B_0)
&=\operatorname{Tr}_{H\otimes U_a}
\left((B_0\otimes\Delta P_w)\mathscr L_{a,i}\right),
\end{aligned}
\tag{15}
\]

where

\[
\Delta P_w=P_w-r_0P_wr_0.
\tag{16}
\]

For the original application \(B_0\) is self-adjoint for the reflected top form. Formula (15) fixes which tensor factor is marked. Transposing the two coevaluation entries does not move that mark to the other partial trace.

There is an exact marked version of (10). For an operator \(A\) on \(K\), define its exterior derivation by

\[
\mathfrak d(1_H\otimes A)(\xi\wedge\eta)
=(1_H\otimes A)\xi\wedge\eta
+\xi\wedge(1_H\otimes A)\eta.
\tag{17}
\]

Polarization of (10), or the same two partial-interchange traces with one marked factor, gives

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{H\otimes K}
\left((R_L\otimes A)L\right)
={}&\operatorname{Tr}_K(A S_L^2)\\
&+\operatorname{Tr}_{\wedge^2(H\otimes K)}
\left(\iota_H\,\mathfrak d(1_H\otimes A)
\bigwedge\nolimits^2L\right).
\end{aligned}}
\tag{18}
\]

For the coefficient calculation, the term linear in \(t\) in
\(\wedge^2(L+t(1_H\otimes A)L)\) is exactly
\(\mathfrak d(1_H\otimes A)\wedge^2L\).
This is an integral expression, with no division by two. When \(A=I_K\), its derivation is \(2I\), recovering (10). A general mark has no such scalar factor.

Apply (18) to (6), and extend \(\Delta P_w\) by zero on \(P^-_h\), for \(w\in U_h\). The left side is exactly
\(\kappa_{h,h}(w;R_+-R_-)\).
The neutral block of \(S\) is \(S_+=T_0+D r_0\), where \(T_0=T_{\mathrm{sel}}|_{U_h}\). Its vacuum cross terms cancel in the reflected difference:

\[
S_+^2-r_0S_+^2r_0=T_0^2-r_0T_0^2r_0.
\tag{19}
\]

Consequently the actual central marked comparison is

\[
\boxed{
\begin{aligned}
\kappa_{h,h}(w;R_+-R_-)
={}&\operatorname{Tr}_{U_h}
\left(P_w(T_0^2-r_0T_0^2r_0)\right)\\
&+\mathcal E_w,\\
\mathcal E_w
={}&\operatorname{Tr}_{\wedge^2W}
\left(\iota_H\,\mathfrak d(1_H\otimes\Delta P_w)
\bigwedge\nolimits^2\mathscr L\right).
\end{aligned}}
\tag{20}
\]

This compares an actual chiral necklace evaluator with an actual selected-square evaluator. The opposite-top block remains in the exterior term, even though the mark is supported on \(U_h\).

More precisely, its \(\wedge^2W_-\) part is zero, while its mixed \(W_+\otimes W_-\) part is

\[
\boxed{
\mathcal E_w\big|_{\mathrm{mixed}}
=-\operatorname{Tr}_{H\otimes U_h}
\left((R_-\otimes\Delta P_w)\mathscr L_+\right)
=-\kappa_{h,h}(w;R_-).}
\tag{21}
\]

Here the exterior derivation acts only on the \(W_+\) factor. It gives one marked term, not two. The same actual endpoint matrix therefore reappears when one tries to replace the marked partial trace by the selected square. This cross pairing is created by the relative square; it is not being relabeled as a summand of either original coefficient extraction. No vanishing or parity of the cross pairing is inferred.

Equivalently, cancelling that cross pairing on the two sides of (20) gives the direct central first-convolution formula

\[
\boxed{
\begin{aligned}
\kappa_{h,h}(w;R_+)
={}&\operatorname{Tr}_{U_h}
\left(P_w(T_0^2-r_0T_0^2r_0)\right)\\
&+\operatorname{Tr}_{\wedge^2W_+}
\left(\iota_H\,\mathfrak d(1_H\otimes\Delta P_w)
\bigwedge\nolimits^2\mathscr L_+\right).
\end{aligned}}
\tag{21a}
\]

Unlike the cross pairing in (21), this is precisely the marked central index pair \((h,h),(h,h)\) in the first convolution.

## Transferred endpoint mark

The second central index pair is \((N,0),(N,0)\). Its source state belongs to \(U_N\), so its mark cannot be placed on the external \(U_h\) block of (20). For a self-adjoint operator \(A\) on \(U_N\), define instead

\[
\boxed{
(\mathscr L_-[A])_{jk}
=(-1)^h(v^j)_p r_0 A(u_k)_{-1}
\quad\text{on }P^-_h,\qquad
S_-[A]=\operatorname{Tr}_H\mathscr L_-[A].}
\tag{21b}
\]

The same adjoint and cyclicity calculation as (5), with the mark retained, gives

\[
\operatorname{Tr}_{U_N}
\left(A(\mathscr L_{N,0})_{jk}\right)
=\operatorname{Tr}_{P^-_h}(\mathscr L_-[A])_{jk}.
\tag{21c}
\]

Thus the mark remains on the intermediate neutral grade \(U_N\). There is no asserted operator on the opposite top that can be pulled through the creation map.

For \(w\in U_N\), take \(A=\Delta P_w\). Polarizing (10) for the two actual operators \(\mathscr L_-\) and \(\mathscr L_-[A]\) gives the exact endpoint comparison

\[
\boxed{
\begin{aligned}
\kappa_{N,0}(w;R_-)
={}&\operatorname{Tr}_{P^-_h}\left(S_-S_-[\Delta P_w]\right)\\
&+\operatorname{Tr}_{\wedge^2W_-}
\left(\iota_H\,\operatorname{Pol}_2
(\mathscr L_-,\mathscr L_-[\Delta P_w])\right),
\end{aligned}}
\tag{21d}
\]

where
\[
\operatorname{Pol}_2(L,L')=[t]\bigwedge\nolimits^2(L+tL'),\qquad
\operatorname{Pol}_2(L,L')(\xi\wedge\eta)
=L\xi\wedge L'\eta+L'\xi\wedge L\eta.
\]
In particular, if \(c\) clears both actual mode operators, \(c^2\) clears this correction. The selected opposite block is \(I-S_-\), so (21d) is an explicit mixed product with that block, retaining the transferred mark.

The latter mark has a literal finite rank-one formula. For \(x\in P^-_h\),

\[
\boxed{
\begin{aligned}
S_-[\Delta P_w]x
=\sum_i\bigl(&
(v^i)_p(r_0w)\,B((u_i)_p w,x)\\
&-(v^i)_p w\,B((u_i)_p(r_0w),x)\bigr).
\end{aligned}}
\tag{21e}
\]

The primary adjoint sign in \(B(w,(u_i)_{-1}x)\) cancels the prefactor \((-1)^h\) in (21b). Every vector on the right is an actual charged top return.

This also specifies the product order under transposition. Let \(X(w)=X_{N,0}(w)\) on \(H\), and use the actual reflection lift \(\sigma:P^-_h\to H\) over the fraction field. Since \(\sigma v^i\) is the dual basis of \(u_i\) for the symmetric reflected top form, (21e) gives

\[
\boxed{
\sigma S_-[\Delta P_w]\sigma\big|_H
=X(w)X(w)^*-X(r_0w)X(r_0w)^*.}
\tag{21f}
\]

The original marked kernel in (15) has the order \(X(w)^*X(w)-X(r_0w)^*X(r_0w)\). Formula (21f) reverses that order; it does not commute the two factors. No preservation of a chosen charged lattice by \(\sigma\) is required for the identity, and none is inferred from it.

## Complete fused comparison

Let \(\mathcal U_N,\mathcal V_N,\Xi,\Omega\) remain exactly the full paired sums and secondary expression from [the relative Frobenius reduction](charged-relative-frobenius.md#exact-square-and-secondary-term). In particular, \(\mathcal U_N\) retains every distinct pair with \(a+b=N,\ i+j=N\); \(\mathcal V_N\) retains every level-zero pair with \(a+b=2N\). Write

\[
\mathcal Q_{\mathrm{sel}}=\operatorname{Tr}_K(T_{\mathrm{sel}}^2).
\tag{22}
\]

The complete reflected square convolution is

\[
\begin{aligned}
\mathfrak e_N\operatorname{Tr}_H\mathcal R^2
&=\operatorname{Tr}_H(M^2)
+2\operatorname{Tr}_H(R_-M)
+2(\mathcal U_N-\mathcal V_N)\\
&=\operatorname{Tr}_K(S^2)
+2\bigl(\mathcal E+\operatorname{Tr}_H(R_-M)
+\mathcal U_N-\mathcal V_N\bigr).
\end{aligned}
\tag{23}
\]

Thus (12) has been inserted into the full original comparison, rather than replacing that comparison by its central summand.

Define the explicit secondary operator expression

\[
\begin{aligned}
\mathcal B={}&\mathcal U_N-\mathcal V_N
+\operatorname{Tr}_H(R_-M)+\mathcal E\\
&+\operatorname{Tr}_K(T_{\mathrm{sel}}J_{\mathrm{vac}})
-e_2(J_{\mathrm{vac}}).
\end{aligned}
\tag{24}
\]

Using \(S=T_{\mathrm{sel}}+J_{\mathrm{vac}}\) and
\(\operatorname{Tr}(J_{\mathrm{vac}}^2)
=V^2-2e_2(J_{\mathrm{vac}})\), equations (23) and the complete charge-averaged state identity give

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{(U\otimes U)_N}
\left(r\,o(Z_0)\right)
-\operatorname{Tr}_{\mathcal M_N}
\left(r\,o(Z_2)\right)\\
&\hspace{1cm}
=\frac{E_0}{m}
=\mathcal Q_{\mathrm{sel}}+\Xi+V^2+2\mathcal B.
\end{aligned}}
\tag{25}
\]

The \(Z_0,Z_2\) are the complete actual fused states of [the charge-averaged return](charged-average-state-return.md#actual-fused-states), including all positive neutral and same-charge components. Equation (25) does not replace either state by its vacuum part. It places their entire trace difference in the same comparison as (20).

The secondary term is exactly the required one:

\[
\boxed{
\mathcal B=\Omega+e_2(T_{\mathrm{sel}})+Vq.}
\tag{26}
\]

For a direct check, (10) gives
\(\mathcal E=e_2(S)-e_2(M)\).
The defining formula for \(\Omega\) gives

\[
\mathcal U_N-\mathcal V_N+\operatorname{Tr}_H(R_-M)
=\Omega+e_2(M).
\tag{27}
\]

Finally,
\[
e_2(S)
=e_2(T_{\mathrm{sel}})+e_2(J_{\mathrm{vac}})
+qV-\operatorname{Tr}(T_{\mathrm{sel}}J_{\mathrm{vac}}),
\]
which proves (26). In particular, the exterior correction is not permission to replace one quadratic trace while holding its elementary-symmetric correction fixed.

## Selected conductor and remaining return

Suppose the actual three-sector maps in both paths (2) preserve the specified lattices, the neutral forms are integral and their lattices are \(r_0\)-stable, \(u_k\) are integral, and \(c v^j\) are integral for a common \(c=\pi^d\), \(d\ge0\). Then

\[
c\mathscr L_\pm,\quad c\mathscr L,\quad cS,\quad
cT_{\mathrm{sel}}
\quad\text{are integral operators.}
\tag{28}
\]

This is an assertion about the literal creation and annihilation maps. A bound only for the neutral composed kernels or their traces does not supply (28), particularly on the opposite-top path.

The partial interchanges, exterior quotient, \(J_{\mathrm{vac}}\), and \(P_w\) for integral \(w\) are integral without further inversion. The inserted mark in (21b) is integral on its neutral intermediate lattice, so \(c\mathscr L_-[\Delta P_w]\) is integral under the same two-path premise. Hence \(c^2\mathcal E\), \(c^2\mathcal E_w\), and both sides of (20) and (21d) after multiplication by \(c^2\) are integral. If \(c\) also clears the complete original \(\mathcal C,\mathcal R\) matrices in the retained finite range, \(c^2\) clears every quadratic expression in (23)–(27). Since \(V\) is even and \(cq\) is integral, (25) gives

\[
\boxed{
c^2\frac{E_0}{m}
\equiv c^2\left(
\mathcal Q_{\mathrm{sel}}+\Xi
+2\Omega+2e_2(T_{\mathrm{sel}})
\right)\pmod{4R}.}
\tag{29}
\]

The full magnetic model is sufficient for these premises and for integrality of the individual fused-state actions after their original top clearing. Under the weaker selected map premise, (25) is still the exact scalar comparison over the fraction field, while (28) controls only the displayed selected operators. Individual actions of \(Z_0,Z_2\) on other magnetic blocks have not been declared integral.

The original necklace formula uses its product-Gram clearing \(\pi^\delta\). Equations (15), (20), and (25) compare its actual mode evaluators with the selected square before any reduction from \(\delta\) to \(2d\). They do not divide the individual cleared necklace tensors. Such a change still requires cancellation in the complete selected tensor evaluation, or a common clearing scalar that is valid for both presentations.

An author calculation checked 80 quadratic, marked, or polarized partial-interchange identities and 32 selected marked or secondary identities with exact integer matrices, including noncommuting inputs. These checks concern the new operator formulas, not VOA families or unchanged results.

The new comparison is the actual partial-trace operator (2), its integral exterior-square identity (12), the marked selected-square formula (20), and the actual transferred endpoint (21d)–(21f). The full mixed-channel problem remains in the marked exterior return together with the other original coefficient pairs and the secondary term (26). No arithmetic cancellation of their complete sum, nor the universal Lin–Pei proposition, is claimed.
