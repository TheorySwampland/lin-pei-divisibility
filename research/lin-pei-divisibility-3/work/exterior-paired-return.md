# The characteristic defect of a paired mode return

Research date: 2026-10-28. A paired row of actual modes has an explicit exterior return whose square-minus-linear trace supplies its Artin–Schreier correction over any dyadic DVR. For a finite sum of rows, there is a concrete presentation-dependent correction operator including every shared-grade polarization. Its corrected defect is twice an explicit integral return sum.

This constructs a correction on the specified mode presentation. It does not show that the correction is a boundary of the actual chiral source or that it descends through relations between presentations. The ordinary circle contact supplies the linear cross-return with a specified shift weight. Its square, its mixed polarizations, and its physical coefficient convolution remain part of the required comparison. Zero-shift commutator rows require a separate contact.

The unit entry was reread in full. The corrected operator \(C=F+4E\), actual circle contact \(\kappa\), and original duals are those of [the characteristic source](graded-characteristic-correction.md) and [the exterior circle relation](dyadic-exterior-correction.md). No field trace or cancellation of a nonunit clearing scalar is used. These are author derivations awaiting independent review.

## The paired row and its exact defect

Let \(\mathscr U_n=\bigoplus_{m=0}^nS_m\), with its original physical grades. The actual corrected Ward-column operator satisfies

\[
C=F+4E,\qquad
F|_{S_n}=fI,\quad F|_{S_m}=0\ (m<n),\qquad
f=n(2n+1).
\tag{1}
\]

For the residual branch \(n\) is odd, hence \(f\) is odd. The integral operator \(E\) retains every descendant and lower-grade contact.

Take actual mode paths

\[
A:Q=S_q\longrightarrow P=S_p,\qquad
B:P\longrightarrow Q,\qquad 0\le q<p\le n.
\tag{2}
\]

Extend them by zero outside their indicated grades. Put

\[
X=AB,\qquad Y=BA,\qquad
t=\operatorname{Tr}_P X=\operatorname{Tr}_QY,\qquad
\mathcal R(A,B)=\operatorname{diag}(X,-Y).
\tag{3}
\]

All traces use the literal dual of the original grade lattice. Under the invariant form these are the original dual-lattice states.

Let \(e_2(Z)=[z^2]\det(1+zZ)\). Rectangular Cauchy–Binet gives \(e_2(X)=e_2(Y)\), so

\[
\boxed{
\operatorname{Tr}\mathcal R=0,\qquad
e_2(\mathcal R)=2e_2(X)-t^2=-\operatorname{Tr}(X^2).
}
\tag{4}
\]

The characteristic descent defect for a trace-zero row is

\[
\mathfrak d_C(\mathcal R)
=e_2(\mathcal R)-\operatorname{Tr}(C\mathcal R).
\tag{5}
\]

Write \(f_m=f\) for \(m=n\), zero otherwise, and \(d_{pq}=f_p-f_q\). For an incoming critical edge \(p=n\), this is \(f\); for an edge entirely below \(n\), it is zero. For any scalar \(\lambda\in R\),

\[
\boxed{
\mathfrak d_C(\lambda\mathcal R)
=2\lambda^2e_2(X)-\lambda^2t^2
-\lambda d_{pq}t
-4\lambda\operatorname{Tr}(E\mathcal R).
}
\tag{6}
\]

Thus an incoming critical row reduces modulo \(2R\) to
\(-(\lambda t)^2-f\lambda t\). A lower-to-lower row instead reduces to \(-(\lambda t)^2\). Those lower rows cannot be replaced by incoming critical ones.

## Why the coefficient ring matters

In \(\bar R=R/2R\), the incoming critical defect is the additive Artin–Schreier expression

\[
\bar t^2+\bar t,
\tag{7}
\]

with \(\bar t\) replaced by \(\lambda\bar t\) when necessary. The equality \(f=1\) in \(\bar R\) does not imply \(\bar t^2=\bar t\). The map \(x\mapsto x^2-x\) is the usual Artin–Schreier map; see [the Stacks Project, Section 59.63](https://stacks.math.columbia.edu/tag/0A3J).

There are two distinct failures of the prime-field shortcut. Over an unramified quadratic extension, a residue element satisfying \(t^2+t+1=0\) has \(t^2+t=1\). Over \(R=\mathbb Z_2[\pi]\), \(\pi^2=2\), the element \(t=\pi\) has \(t^2+t=\pi\ne0\) in \(R/2R\), despite the residue field being \(\mathbb F_2\). These are coefficient-ring calculations, not counterexample VOAs.

Passing to a quotient by all Artin–Schreier values is also unsuitable: the first example would kill the rational unit \(1\), hence the selected rational half-class after division by two. The correction must be realized on the original mode source, rather than enforced by that scalar quotient or a field trace.

## An actual exterior operator supplies the single-row correction

For endomorphisms \(U,V\) on a finite graded lattice, write

\[
\mathfrak X(U,V)(x\wedge y)
=Ux\wedge Vy+Vx\wedge Uy.
\tag{8}
\]

This is the actual cross operation used in the two-copy circle contact. It satisfies
\(d\Gamma(U)d\Gamma(V)=d\Gamma(UV)+\mathfrak X(U,V)\).

With \(A,B\) extended as in (2), define \(T_{A,B}=\mathfrak X(A,B)\). It is supported only on the mixed exterior block \(P\wedge Q\cong P\otimes Q\), of physical total degree \(p+q\), and

\[
T_{A,B}(u\otimes v)=-Av\otimes Bu,\qquad
T_{A,B}^2=X\otimes Y.
\tag{9}
\]

Therefore

\[
\boxed{
\operatorname{Tr}T_{A,B}=-t,\qquad
\operatorname{Tr}T_{A,B}^2=t^2.
}
\tag{10}
\]

These are actual two-mode and four-mode returns with their two physical grades retained. In particular the integral correction on this block is

\[
(\lambda T_{A,B})^2-d\Gamma(F)(\lambda T_{A,B}).
\]

Since \(q<n\), \(d\Gamma(F)\) acts there by \(d_{pq}\). Combining (6) and (10) gives the exact equality

\[
\boxed{
\mathfrak d_C(\lambda\mathcal R)
+\operatorname{Tr}\left(
\lambda^2T_{A,B}^2-\lambda d\Gamma(F)T_{A,B}
\right)
=2\lambda^2e_2(X)
-4\lambda\operatorname{Tr}(E\mathcal R).
}
\tag{11}
\]

Thus the correction works over the full dyadic ring, including ramification. It realizes the Artin–Schreier term by actual exterior mode returns, without identifying Frobenius with the identity.

The factor two between the determinant pairing and the physical antisymmetric tensor pairing remains as recorded in [the exterior mode construction](dyadic-exterior-mode.md). Equation (11) is an integral ordinary trace identity on the specified exterior lattice; it does not normalize away that physical dual factor.

## All shared-grade and two-family cross terms

Let the actual finite row presentation be

\[
\mathcal R_{\mathrm{tot}}=\sum_e\lambda_e\mathcal R_e.
\tag{12}
\]

Keep every edge label, including repeated physical grades and geometric-series multiplicities. Since each row has trace zero, exterior polarization gives

\[
\boxed{
\mathfrak d_C(\mathcal R_{\mathrm{tot}})
=\sum_e\mathfrak d_C(\lambda_e\mathcal R_e)
-\sum_{e<d}\lambda_e\lambda_d
\operatorname{Tr}(\mathcal R_e\mathcal R_d).
}
\tag{13}
\]

The mixed trace is supported on common physical grades. If
\(\mathcal R_e|_{S_m}=\varepsilon_{e,m}Z_{e,m}\), with
\(\varepsilon_{e,p_e}=1\), \(\varepsilon_{e,q_e}=-1\), then

\[
\operatorname{Tr}(\mathcal R_e\mathcal R_d)
=\sum_{m\text{ common}}
\varepsilon_{e,m}\varepsilon_{d,m}
\operatorname{Tr}_{S_m}(Z_{e,m}Z_{d,m}).
\tag{14}
\]

For two rows with the same two endpoints, this is

\[
\operatorname{Tr}_P(A_eB_eA_dB_d)
+\operatorname{Tr}_Q(B_eA_eB_dA_d).
\tag{15}
\]

The two summands need not be equal. If only the critical endpoint is shared, only the first type of trace remains. Distinct endpoint sets give zero. These are complete four-mode paths, with the original grade duals used at closure.

There is an actual exterior cross operator that records each mixed term:

\[
\boxed{
\operatorname{Tr}_{\Lambda^2\mathscr U_n}
\mathfrak X(\mathcal R_e,\mathcal R_d)
=-\operatorname{Tr}_{\mathscr U_n}
(\mathcal R_e\mathcal R_d).
}
\tag{16}
\]

This follows from
\(\operatorname{Tr}\mathfrak X(U,V)=\operatorname{Tr}U\operatorname{Tr}V-\operatorname{Tr}(UV)\) and the zero traces of the two rows. The operator preserves physical total grade because the paired rows are block diagonal.

Set \(T_e=T_{A_e,B_e}\), \(T=\sum_e\lambda_eT_e\). The full correction attached to this presentation is

\[
\boxed{
\mathcal G=
T^2-d\Gamma(F)T
-\sum_{e<d}\lambda_e\lambda_d
\mathfrak X(\mathcal R_e,\mathcal R_d).
}
\tag{17}
\]

Combining (11), (13), and (16) proves

\[
\boxed{
\begin{aligned}
\mathfrak d_C(\mathcal R_{\mathrm{tot}})
+\operatorname{Tr}\mathcal G
={}&2\sum_e\lambda_e^2e_2(X_e)\\
&+2\sum_{e<d}\lambda_e\lambda_d
\operatorname{Tr}(T_eT_d)
-4\operatorname{Tr}(E\mathcal R_{\mathrm{tot}})
\in2R.
\end{aligned}}
\tag{18}
\]

Every term is explicit and integral. If the two exterior cross operators share their mixed block, then

\[
\operatorname{Tr}(T_eT_d)
=\operatorname{Tr}_P(A_eB_d)\,
\operatorname{Tr}_Q(B_eA_d);
\tag{19}
\]

otherwise it is zero. Formula (18) retains these cross terms as well as the distinct single-trace returns in (14).

The correction (17) depends on the selected row presentation. Equations (16)–(18) do not identify it with a chiral boundary or prove compatibility with a change of decomposition. That comparison is the additional source statement needed for descent.

## The actual Ward factorization has two families

The actual Ward factorization used in this batch has, for homogeneous \(u\),

\[
o(\mathcal A(q)u)=L_0U_0+
\sum_{r\ge1}
\frac{
L_{-r}U_{-r}+U_rL_r
-q^r(U_{-r}L_{-r}+L_rU_r)}
{1-q^r},
\tag{20}
\]

where \(U_s=u_{\operatorname{wt}u-1-s}\). Its selected packing is compatible with
\(\mathfrak o_n(\nabla u)=n\mathfrak o_n(u)+W_n(u)\). The term \(n\mathfrak o_n(u)\) is kept separately; \(W_n(u)\) is the trace-zero paired return.

For \(u(q)=\sum_a u_aq^a\), the edge labels in \(W_n(u)\) are
\((a,r,k,\epsilon)\), with \(r\ge1\), \(k\ge0\), and

\[
m=n-a-kr\ge r.
\tag{21}
\]

There are two actual families on \(S_m\oplus S_{m-r}\):

\[
\begin{array}{c|cc}
\epsilon&A:S_{m-r}\to S_m&B:S_m\to S_{m-r}\\
\hline
1&L_{-r}&U^{(a)}_{-r}\\
2&U^{(a)}_r&L_r .
\end{array}
\tag{22}
\]

The upper return occurs with \(q^{kr}\), while the reverse lower return occurs with \(q^{(k+1)r}\). Their selected coefficient is the same because
\(m+a+kr=(m-r)+a+(k+1)r=n\). Thus the geometric-series multiplicities and both families must be retained in (12)–(18).

For example, the two families of one edge share both grades. Their mixed term includes

\[
\operatorname{Tr}_{S_m}
(L_{-r}U_{-r}U_rL_r)
+
\operatorname{Tr}_{S_{m-r}}
(U_{-r}L_{-r}L_rU_r).
\tag{23}
\]

No current, primary, or descendant term is removed from these products. Applying the single-row calculation independently and then omitting (23) would not compute the characteristic defect of the actual Ward sum.

## What the circle contact supplies

The literal two-copy identity is

\[
(\Delta u)\circ(\Delta v)
=\Delta(u\circ v)+\kappa(u,v),
\qquad
\kappa(u,v)=((T_{\mathrm{tr}}+\operatorname{wt}u)u)\otimes v
+v\otimes((T_{\mathrm{tr}}+\operatorname{wt}u)u),
\qquad T_{\mathrm{tr}}=L_{-1}.
\tag{24}
\]

Its zero mode is the complete cross-return sum
\(\sum_{s>0}s(\mathfrak X(U_s,V_{-s})-\mathfrak X(V_s,U_{-s}))\).
Thus it supplies the same kind of actual operator as (9), with specified shift weights.

For the two Ward families in (22), write \(T^{(1)}_{a,r}=\mathfrak X(L_{-r},U^{(a)}_{-r})\) and \(T^{(2)}_{a,r}=\mathfrak X(U^{(a)}_r,L_r)\) for the full exterior cross operators. Their exchange-block compressions are the \(T_e\) from (9). The conformal specialization is

\[
\boxed{
o(\kappa(\omega,u_a))
=\sum_{r>0}r\left(T^{(1)}_{a,r}-T^{(2)}_{a,r}\right),
}
\tag{25}
\]

with the full actions on all physical grade pairs understood. The Ward row uses the sum of the two families with the geometric-series multiplicity. Modulo two, the signs in (25) agree, but the factor \(r\) does not disappear. Even shifts require the actual complete half-trace and coefficient convolution; division by an individual even \(r\) is not available.

There is a useful exact statement about full returns. Suppose an actual operator \(K\) on a finite physical exterior grade has diagonal blocks \(T_\xi\) in its unordered grade-pair decomposition, and put \(T_{\mathrm{diag}}=\bigoplus_\xi T_\xi\). Then

\[
\operatorname{Tr}(K^2)-\operatorname{Tr}(T_{\mathrm{diag}}^2)
=2\sum_{\xi<\eta}
\operatorname{Tr}(K_{\xi\eta}K_{\eta\xi}).
\tag{26}
\]

Every off-diagonal return is retained on the right and occurs with its reverse. If \(d\Gamma(F)\) is diagonal in this decomposition, its trace pairing with \(K\) equals that with \(T_{\mathrm{diag}}\). Therefore an actual circle operator with the required diagonal blocks would supply the square-minus-linear part of (17) modulo two, with the off-diagonal contacts controlled by (26).

This conditional comparison must keep its source and grading. The operator \(T_{A,B}\) for an incoming edge \(S_n\leftrightarrow S_{n-r}\) lies in physical exterior degree \(2n-r\). The unweighted \(\kappa\) trace at physical degree \(2n\) instead exchanges seed grades whose sum is \(2n\). If a coefficient packing or convolution is to identify them, it must retain the two \(q\)-weights and the multiplicity labels in (21)–(22). Also, (26) applies to the full finite module under consideration; compressing away additional grade pairs adds their return contacts.

The mixed exterior term in (17) is separate from the linear circle contact (25). Neither the state identity (24) nor the vanishing of the ordinary trace of a Ward row identifies that mixed correction with an actual residue boundary.

## Zero-shift current rows are different

A genuine zero-shift row on one physical grade is
\(Z=[A_0,B_0]\). It is not the two-block row
\(\operatorname{diag}(A_0B_0,-B_0A_0)\). Since \(\operatorname{Tr}Z=0\),

\[
\boxed{
e_2(Z)
=\operatorname{Tr}(A_0^2B_0^2)
-\operatorname{Tr}(A_0B_0A_0B_0).
}
\tag{27}
\]

On the critical block, the scalar part \(fI\) has zero trace pairing with the commutator. Thus its defect modulo two is (27), with the remaining \(4E\)-pairing retained integrally.

Splitting this grade into two labeled copies and using the paired-row formula would retain only
\(-\operatorname{Tr}(A_0B_0A_0B_0)\) from (4). The missing contact is \(\operatorname{Tr}(A_0^2B_0^2)\). Both copies would have the same physical critical \(F\)-value; assigning zero to one would change the source again.

The circle contact has coefficient \(s\) in degree shift \(s\), so its zero-shift term is zero. It does not automatically supply (27). Zero-shift rows must be included separately in any full presentation-level characteristic descent.

## The clearing scalar and the remaining comparison

The actual holomorphic witness remains
\(\alpha\omega=\sum_i u_i\circ v_i\), with its specified \(\alpha\). The accepted finite exterior return still obeys

\[
e_2(K_{\mathrm{hol}})=\alpha^2n^2\binom D2.
\tag{28}
\]

Nothing in (11) or (18) cancels \(\alpha^2\). More generally, for a fixed \(C\),

\[
\mathfrak d_C(\alpha\mathcal R)
=\alpha^2e_2(\mathcal R)-\alpha\operatorname{Tr}(C\mathcal R);
\tag{29}
\]

the two terms have different homogeneities. Rescaling \(C\) as well gives a common square, but changes the fixed selected operator. These scalars must stay attached to their actual mode and current witnesses.

The positive result is the source-level correction (17) and exact even remainder (18), including the two Ward families and all shared physical grades. It resolves the isolated Artin–Schreier defect by actual exterior returns rather than a coefficient-field shortcut. The remaining requirement is to identify this presentation-dependent correction, its zero-shift analogue, and the physical coefficient convolution with actual chiral relation homotopies while preserving the original dual pairing and selected normalization. No such descent or missing parity vanishing is proved here.
