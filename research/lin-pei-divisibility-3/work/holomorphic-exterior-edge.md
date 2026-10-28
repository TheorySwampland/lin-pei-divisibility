# The holomorphic edge and its full exterior correction

The literal holomorphic coevaluation recursion has an actual paired-current edge \(q_{\mathrm{hol}}\). Appending its original lower-grade creators gives a path with exactly the same endpoints as \(\alpha n h_n\). The difference has a finite two-current reduction with every vacuum-right residue retained.

For the specified original dual-frame presentations, the complete exterior counterterms satisfy an explicit operator comparison. Both paths have the common value \(-(\alpha n)^2I\) on \(\Lambda^2S_n\); their difference is zero there and consists of mixed-grade mode-return and creator terms. The lower creator parity is identified with the actual elliptic state correction through a genuine primal Ward row. This identifies the scope of primal descent without turning a functional-dual creator or its physical antisymmetric cap into a primal mode word.

These are author derivations awaiting independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. The original clearing scalar \(\alpha\), all lower operator labels, the shared vacuum, and the original duals are retained. No nonunit or inherited antisymmetric factor two is canceled.

## The actual paired-current edge

Fix the conformal seed and the literal full-state witness

\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad
h_i=\operatorname{wt}u_i,\qquad k_i=\operatorname{wt}v_i.
\]

Use its energy modes

\[
U_{i,s}=(u_i)_{h_i-1-s},\qquad
V_{i,s}=(v_i)_{k_i-1-s},
\]

and put \(P_r=S_r\), \(P=P_n\), \(D=\operatorname{rank}P\), and

\[
\lambda=\alpha n.
\]

Choose literal dual frames \(u_a,\varphi_a\) of \(P\). For each \(s=1,\ldots,n\), set \(r=n-s\). Define the actual sphere one-chain

\[
\boxed{
\begin{aligned}
q_{\mathrm{hol}}
=\sum_{i,s,a}s\bigl(
&[u_i;h_i-1-s;\varphi_a;V_{i,-s}u_a]\\
-&[v_i;k_i-1-s;\varphi_a;U_{i,-s}u_a]
\bigr).
\end{aligned}
}
\tag{1}
\]

The right endpoint in each term has grade \(r\), and the inserted mode raises it to \(n\). Both the forward mode and the endpoint mode are actual primal seed modes. The literal dual only closes the complete upper coevaluation.

For maps \(A:P_r\to P_n\) and \(B:P_n\to P_r\), the individual paired sum has

\[
d\sum_a[a;\operatorname{index}(A);\varphi_a;Bu_a]
=c_{AB,n}-c_{BA,r}.
\tag{2}
\]

Indeed its second endpoint is
\(\sum_a(\varphi_a\circ A)\otimes Bu_a\), the original coevaluation tensor of \(BA\) on \(P_r\). This re-expression uses the same literal duality. Under the invariant form it retains the complete original VOA adjoints and all their divided-\(L_1\) descendants.

Define the actual lower operator

\[
\boxed{
L_r=(n-r)\sum_i
\left(V_{i,r-n}U_{i,n-r}
-U_{i,r-n}V_{i,n-r}\right)
\in\operatorname{End}_R(P_r).
}
\tag{3}
\]

For any grade-preserving \(A\), write \(c_{A,r}\) for its original coevaluation tensor. The complete coevaluation recursion in [holomorphic-trace-source.md](holomorphic-trace-source.md#the-complete-coevaluation-recursion) gives

\[
\boxed{
dq_{\mathrm{hol}}
=\lambda c_n-\sum_{r=0}^{n-1}c_{L_r,r}.
}
\tag{4}
\]

In particular, with \(\ell_r=\operatorname{Tr}_{P_r}L_r\),

\[
\sum_{r=0}^{n-1}\ell_r=\lambda D.
\tag{5}
\]

Equation (5) is the rectangular trace of (4), not a replacement of its operator labels.

## Appending every original lower creator

Let \(e=c_0\). For an original dual frame \(e_{r,b},\psi_{r,b}\) of \(P_r\), put

\[
h_{L_r}
=\sum_b[L_re_{r,b};-1;\psi_{r,b};\mathbf1],
\qquad
dh_{L_r}=c_{L_r,r}-\ell_r e.
\tag{6}
\]

For \(r=0\), \(L_0=\ell_0I_{S_0}\). Its creator is the actual neutral unit-current cycle

\[
h_{L_0}=\ell_0[\mathbf1;-1;\varphi_0;\mathbf1].
\tag{7}
\]

It is retained even though its endpoint row and exterior counterterm are zero. Its literal two-current filling, when needed, is

\[
d_2\left(
\frac{\ell_0\,\mathbf1\otimes\mathbf1\otimes\varphi_0\otimes\mathbf1}
{z_2(z_1-z_2)}
\right)=h_{L_0}.
\tag{8}
\]

Set

\[
H=\sum_{r=0}^{n-1}h_{L_r},\qquad
g_{\mathrm{hol}}=q_{\mathrm{hol}}+H.
\]

Equations (4)–(6) give the exact endpoint equality

\[
\boxed{
dg_{\mathrm{hol}}
=\lambda(c_n-De)
=d(\lambda h_n).
}
\tag{9}
\]

Thus

\[
z_{\mathrm{hol}}
=q_{\mathrm{hol}}+H-\lambda h_n
\tag{10}
\]

is an actual finite one-cycle. No lower operator has been replaced by its trace before its creator was formed.

## A complete two-current reduction of the comparison cycle

The cycle (10) can be reduced without declaring it a boundary. For an equal-grade zero-chain define the original creator homotopy

\[
\mathfrak h(\varphi\otimes v)=[v;-1;\varphi;\mathbf1].
\]

Then \(\mathfrak h(dq_{\mathrm{hol}})=\lambda h_n-H\), so

\[
z_{\mathrm{hol}}=q_{\mathrm{hol}}-\mathfrak h(dq_{\mathrm{hol}}).
\]

Here are its finite actual residue witnesses. For
\(q=[a;m;\varphi;v]\) with \(m\ge0\), put

\[
\begin{aligned}
B_+(q)&=
\frac{z_1^m}{z_2}\,
a\otimes v\otimes\varphi\otimes\mathbf1,\\
Z_+(q)&=
\sum_{j=0}^{m-1}\binom mj
Q(a_jv,m-j-1;\varphi)
+Q(a,m;\varphi\circ v_{-1}).
\end{aligned}
\]

The full collision and four endpoint residues give

\[
q-\mathfrak h(dq)=d_2B_+(q)+Z_+(q).
\tag{11}
\]

For \(m<0\), put \(a'=T^{[-m-1]}a\) and use the full Hasse relation
\(q=[a';-1;\varphi;v]\). Then

\[
\begin{aligned}
B_-(q)&=
\frac{a'\otimes v\otimes\varphi\otimes\mathbf1}
{z_2(z_1-z_2)},\\
Z_-(q)&=
-\sum_{j\ge1}Q(v,j-1;\varphi\circ a'_{-j-1})\\
&\quad-\sum_{j\ge0}Q(a',j;\varphi\circ v_{-j-2}),
\end{aligned}
\]

and

\[
q-\mathfrak h(dq)=d_2B_-(q)+Z_-(q).
\tag{12}
\]

All sums are finite on the retained dual support. These are the complete residue formulas of [holomorphic-cycle-period.md](holomorphic-cycle-period.md#moving-the-endpoint-state-to-the-vacuum), with the signs of the full sphere differential.

Apply (11) or (12) to every labelled term in (1), with its original sign and coefficient \(s\). This defines explicit finite chains \(B_{\mathrm{hol}}\) and \(Z_{\mathrm{hol}}\) satisfying

\[
\boxed{
z_{\mathrm{hol}}=d_2B_{\mathrm{hol}}+Z_{\mathrm{hol}}.
}
\tag{13}
\]

Every summand of \(Z_{\mathrm{hol}}\) is vacuum-right with nonnegative current index. It has zero endpoint row and zero restricted edge return. Hence its exterior counterterm in the specified presentation is zero. Its actual sphere homology class is not set to zero; the full source retains these cycles and their functional-dual endpoints.

## A rank-one formula for the full counterterm

Use the exterior operator \(\mathfrak X(A,B)\) and the complete counterterm \(\mathcal G_C\) of [quadratic-exterior-descent.md](quadratic-exterior-descent.md), with

\[
C=F+4E,\qquad F=f\pi_n,\qquad f=n(2n+1).
\]

Resolve a nonzero-shift current path into its literal rank-one endpoint generators. Write their coefficients as \(\eta_a\), endpoint rows as \(R_a\), and mixed-grade exterior returns as \(T_a\). Put

\[
R=\sum_a\eta_aR_a,\qquad
T=\sum_a\eta_aT_a,\qquad
\mathcal D=T^2-\sum_a\eta_a^2T_a^2.
\tag{14}
\]

For each rank-one endpoint, the two diagonal return blocks have rank at most one. Consequently

\[
\Lambda^2R_a=-T_a^2.
\]

The full exterior polarization identity
\(\Lambda^2(\sum_a\eta_aR_a)
=\sum_a\eta_a^2\Lambda^2R_a
+\sum_{a<b}\eta_a\eta_b\mathfrak X(R_a,R_b)\)
therefore gives the exact simplification

\[
\boxed{
\mathcal G_C(q)
=-\Lambda^2R-d\Gamma(F)T+\mathcal D.
}
\tag{15}
\]

The term

\[
\mathcal D
=\sum_{a<b}\eta_a\eta_b(T_aT_b+T_bT_a)
\tag{16}
\]

retains every repeated-label and shared-grade return. Equation (15) has not omitted the row polarizations: they are exactly the \(-\Lambda^2R\) term. The neutral creator (7) contributes zero separately.

For two such labelled paths, concatenating their presentations gives

\[
\boxed{
\mathcal G_C(q+q')
=\mathcal G_C(q)+\mathcal G_C(q')
+TT'+T'T-\mathfrak X(R,R').
}
\tag{17}
\]

This is an operator identity on the specified finite exterior source, before taking parity or scalar traces.

## The lower creator correction with its shared vacuum

Let

\[
P_< =\bigoplus_{r=1}^{n-1}P_r,\qquad
L=\bigoplus_{r=1}^{n-1}L_r,\qquad
\tau=\operatorname{Tr}L,
\qquad
\mathcal L=\ell_0\pi_0+L.
\]

Thus \(\operatorname{Tr}\mathcal L=\lambda D\) and
\(\tau+\ell_0=\lambda D\).

For the fixed lower dual frame write

\[
A_{r,b}=L_re_{r,b}\otimes\psi_{r,b},\qquad
M_r=\sum_b\psi_{r,b}(L_re_{r,b})A_{r,b},
\qquad
D_r=L_r^2-M_r.
\tag{18}
\]

The lower creator row is

\[
R_H=L-\tau\pi_0,
\]

and its exterior return is \(-L_r\) on \(S_0\wedge P_r\). Therefore (15) computes its complete operator:

\[
\boxed{
\begin{array}{c|c}
\text{physical exterior block}&\mathcal G_C(H)\\
\hline
S_0\wedge P_r,\ 1\le r<n&D_r+\tau L_r\\
\Lambda^2P_<&-\Lambda^2L\\
\text{all other blocks}&0.
\end{array}
}
\tag{19}
\]

On \(P_r\wedge P_s\), \(r<s<n\), the second row means
\(-L_r\otimes L_s\), so all cross-grade lower labels are present. The coefficient \(\tau\) in the first row comes from their common vacuum. Separate vacuum copies would change it.

The diagonal subtraction \(M_r\) records the chosen original rank-one presentation. Its trace satisfies

\[
\operatorname{Tr}D_r
=2\sum_{b<c}(L_r)_{bc}(L_r)_{cb}.
\]

Put \(S_L=\sum_{r,b<c}(L_r)_{bc}(L_r)_{cb}\). Taking the trace of the entire operator (19) gives

\[
\boxed{
\operatorname{Tr}\mathcal G_C(H)
=\tau\lambda D-e_2(\mathcal L)+2S_L.
}
\tag{20}
\]

The vacuum term \(\ell_0\) has entered through
\(e_2(\mathcal L)=e_2(L)+\ell_0\tau\). Its source creator was retained in (7), even though its individual endpoint row is zero.

## The full operator comparison with the critical creator

Let \(T_{\mathrm{hol}}\) and \(\mathcal D_{\mathrm{hol}}\) be (14) for the actual path (1). After summing its upper dual frame, its block on \(P_n\wedge P_r\) is

\[
T_r
=(n-r)\sum_i
\left[
\mathfrak X(U_{i,n-r},V_{i,r-n})
-\mathfrak X(V_{i,n-r},U_{i,r-n})
\right]_{P_n\wedge P_r}.
\tag{21}
\]

The indicated mixed block uses the actual two mode paths; no full state mode is asserted zero on other grade pairs. Define

\[
\mathcal D_H
=\bigoplus_{r=1}^{n-1}D_r
\quad\text{on }\bigoplus_{r=1}^{n-1}(S_0\wedge P_r),
\]

and zero elsewhere.

The returns of \(q_{\mathrm{hol}}\) occupy the blocks \((n,r)\), \(r<n\), while those of \(H\) occupy \((0,r)\), \(0<r<n\). These are disjoint blocks in this specified counterterm, so their products are zero. Their row polarization is still present:

\[
\boxed{
\mathcal G_C(g_{\mathrm{hol}})
=\mathcal G_C(q_{\mathrm{hol}})
+\mathcal G_C(H)
-\mathfrak X(R_{\mathrm{hol}},R_H),
}
\tag{22}
\]

where

\[
R_{\mathrm{hol}}=\lambda\pi_n-\mathcal L,
\qquad
R_H=L-\tau\pi_0.
\]

For example, the cross term in (22) contributes
\(+\lambda\tau I\) on \(S_0\wedge P_n\),
\((\ell_0-\tau)L_r\) on \(S_0\wedge P_r\),
\(-\lambda I\otimes L_r\) on \(P_n\wedge P_r\), and
\(2\Lambda^2L\) on the complete lower exterior sector. These are the full shared-vacuum and lower-grade polarizations.

By (9), the common endpoint row is

\[
R_*=\lambda(\pi_n-D\pi_0).
\]

For the scaled original critical creator, the exact operator is

\[
\boxed{
\begin{array}{c|c}
\text{block}&\mathcal G_C(\lambda h_n)\\
\hline
S_0\wedge P_n&(\lambda^2D+\lambda f)I\\
\Lambda^2P_n&-\lambda^2I\\
\text{all other blocks}&0.
\end{array}
}
\tag{23}
\]

The quadratic and linear factors of \(\lambda=\alpha n\) have different degrees and are retained.

Using (15) on both paths, the common \(-\Lambda^2R_*\) cancels and gives the full comparison

\[
\boxed{
\begin{aligned}
\Delta\mathcal G
&=\mathcal G_C(g_{\mathrm{hol}})
-\mathcal G_C(\lambda h_n)\\
&=\mathcal D_{\mathrm{hol}}+\mathcal D_H
-f\left(T_{\mathrm{hol}}+\lambda I_{S_0\wedge P_n}\right).
\end{aligned}
}
\tag{24}
\]

In particular each individual counterterm has the value
\(-\lambda^2I\) on \(\Lambda^2P_n\), and their difference is zero there. The difference in (24) is supported on the mixed blocks \(P_n\wedge P_r\) and \(S_0\wedge P_r\). This agreement preserves the selected equal-grade exterior term; it does not annihilate it.

The paired recursion gives
\(\operatorname{Tr}T_{\mathrm{hol}}=-\lambda D\). Thus the linear term in (24) has trace zero. Let

\[
\mathcal K=
\sum_{a<b\text{ in }q_{\mathrm{hol}}}
\eta_a\eta_bT_aT_b
+
\sum_{r,b<c}A_{r,b}A_{r,c}.
\tag{25}
\]

Every term is an actual exterior return on the original labelled source. Equations (16), (18) and (24) give

\[
\boxed{
\operatorname{Tr}\Delta\mathcal G=2\operatorname{Tr}\mathcal K.
}
\tag{26}
\]

The common \(-2ER_*\) contribution to the integral half-source cancels. There is no lower-critical endpoint term, since every original paired edge enters \(n\) from a lower grade. The remaining trace-zero operator is explicitly
\[
\Delta\mathcal G-2\mathcal K
=
\sum_{a<b}\eta_a\eta_b(T_bT_a-T_aT_b)
+\sum_{r,b<c}(A_{r,c}A_{r,b}-A_{r,b}A_{r,c})
-f(T_{\mathrm{hol}}+\lambda I_{S_0\wedge P_n}).
\]
These are commutators of the specified finite exterior transfer operators. They are not automatically commutators of complete physical state currents; identifying them with such currents would require their full mode and off-grade contact terms. The displayed trace-zero operator is not declared a physical chiral boundary.

## What primal Ward descent actually covers

Use the actual refined primal seed of [mixed-characteristic-ward-relation.md](mixed-characteristic-ward-relation.md). The finite witness is fixed in that seed; no further clearing is introduced here.

The aggregate paired path (1) belongs to its primal current-row presentation: both factors in each \(U_sV_{-s}\) or \(V_sU_{-s}\) return are actual primal state modes. The primal theorem therefore gives

\[
e_2(R_{\mathrm{hol}})\in2R,\qquad
\operatorname{Tr}(CR_{\mathrm{hol}})\in2R.
\]

Together with the exact exterior law, this proves

\[
\boxed{\operatorname{Tr}\mathcal G_C(q_{\mathrm{hol}})\in2R.}
\tag{27}
\]

The same actual mode-word theorem gives
\(\ell_r\in2R\) and \(\operatorname{Tr}L_r^2\in2R\). It does not make the original lower dual frames primal.

The creator path \(H\) is different: its endpoint maps
\(L_re_{r,b}\otimes\psi_{r,b}\) contain original literal dual functionals. An actual primal mode word has not been supplied for each such rank-one cap. Hence the primal theorem does not turn (19) into a zero source correction.

The scalar consequences can nevertheless be matched exactly. Taking the trace of (22) retains the cross term
\[
\operatorname{Tr}(R_{\mathrm{hol}}R_H)
=\ell_0\tau-\operatorname{Tr}L^2.
\]
Using (20) and
\(\operatorname{Tr}L^2=\tau^2-2e_2(L)\) gives

\[
\boxed{
\operatorname{Tr}\mathcal G_C(g_{\mathrm{hol}})
=
\operatorname{Tr}\mathcal G_C(q_{\mathrm{hol}})
+e_2(\mathcal L)+2S_L.
}
\tag{28}
\]

Thus the residual lower creator parity is \(e_2(\mathcal L)\), with every vacuum and operator label included in the derivation. Equations (23), (26)–(28) recover the retained coefficient
\[
e_2(\mathcal L)\equiv
\lambda^2\binom D2\pmod{2R},
\]
because \(\lambda D=\sum_r\ell_r\) is even. This retains \(\alpha^2n^2\); it does not cancel \(\alpha^2\).

## The lower operator correction meets the elliptic state correction

The actual elliptic current from [cofinite-holomorphic-transgression.md](cofinite-holomorphic-transgression.md#the-actual-elliptic-circle-row-has-a-retained-correction) has

\[
d\Gamma_\alpha=\alpha\omega+\mathcal R_\alpha(q),
\qquad \mathcal R_\alpha(q)\in qS[[q]].
\]

Keep every singular-product and node correction in that state series, and let

\[
A_\alpha=\mathfrak o_n(\mathcal R_\alpha).
\]

Its packed operator is supported below grade \(n\). The complete primal annular row is

\[
R_{\mathrm{ann}}=\lambda\pi_n+A_\alpha.
\]

Hence

\[
\boxed{
P_\alpha=A_\alpha+\mathcal L
=R_{\mathrm{ann}}-R_{\mathrm{hol}}
}
\tag{29}
\]

is an actual combination of primal paired current rows, with trace zero. No assertion that \(\mathcal L\) itself is the zero mode of a state is needed.

The primal theorem applies both to this row and to its polarization with the actual primal insertion \(A_\alpha\):

\[
e_2(P_\alpha)\in2R,\qquad
\operatorname{Tr}(A_\alpha P_\alpha)\in2R.
\]

The full characteristic polarization is the exact equality

\[
\boxed{
e_2(\mathcal L)-e_2(A_\alpha)
=e_2(P_\alpha)+\operatorname{Tr}(A_\alpha P_\alpha).
}
\tag{30}
\]

Indeed \(A_\alpha-P_\alpha=-\mathcal L\) and
\(\operatorname{Tr}P_\alpha=0\). Both terms on the right are retained actual primal mode-return expressions. Therefore

\[
\boxed{
\operatorname{Tr}\mathcal G_C(H)
\equiv e_2(\mathcal L)
\equiv e_2(A_\alpha)
=Q_n([\mathcal R_\alpha])
\pmod{2R}.
}
\tag{31}
\]

The first congruence uses (20) and the even actual lower traces; it has not discarded the shared vacuum. Equation (31) identifies the mixed creator's evaluated correction with the existing primal elliptic correction. The latter already carries the original holomorphic state correction and the factor \(\alpha^2\). Its disappearance is not inferred from (29).

## The remaining mixed creator and physical cap

Equations (1), (6), (11)–(13), and (24) are finite source formulas. They identify the part controlled by primal descent and the part still using original functional-dual creators.

The scalar trace in (26) does not itself fill the physical exterior correction. In the physical antisymmetric tensor realization, the inherited pairing is twice the determinant pairing. The actual doubled creator primitive from [quadratic-exterior-descent.md](quadratic-exterior-descent.md#a-full-collision-has-an-actual-transfer-and-a-doubled-physical-primitive) can be applied to the trace-zero operator \(\Delta\mathcal G-2\mathcal K\), retaining that factor two. It cannot be divided to obtain an undoubled cap.

Likewise the vacuum-right cycles \(Z_{\mathrm{hol}}\) in (13) and the full off-grade mode paths are still source terms. Restricted block products in (24) are exact for the specified counterterm; they are not statements that the original state modes vanish on other grade pairs. A physical current comparison must keep the off-grade return contacts recorded by the collision construction.

The completed transport is therefore an actual holomorphic edge, its complete lower creator extension, the full quadratic polarization, and the evaluated identification with the primal elliptic correction. Both same-endpoint paths retain the same \(-\alpha^2n^2I\) on \(\Lambda^2S_n\). No undoubled physical filling, cancellation of \(\alpha\), or vanishing of the original Lin–Pei residue is asserted.
