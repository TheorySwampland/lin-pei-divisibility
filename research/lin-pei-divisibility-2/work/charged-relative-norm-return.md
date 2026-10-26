# Charged relative norm return

Author derivation, 2026-10-27, batch 42. The [entry](../ENTRY.md) was reread in full, together with the current next step. The complete reflection term in the charged relative Frobenius formula has an exact compression to primitive anti-necklace states. In an integral necklace basis, that compression is twice one actual return minus a second actual return through a quotient. This construction uses no inverse neutral Gram matrix and no division by two.

Both original coefficient extractions are retained. Combining the compression with the selected physical-grade operator gives one explicit finite operator for the complete first residue, together with its complete secondary term modulo four. The quotient return itself satisfies an operator version of the odd palindromic and Lucas relation. This computes the marked reflection contribution directly at the selected mode conductor; it does not divide the previously Gram-cleared Frobenius class by a possibly nonunit scalar.

The resulting operator is not proved to have even trace. The construction identifies the actual returns that must cancel with the selected square, and preserves the elementary-symmetric correction and every positive charged level.

## Primitive necklace lattice

Let \(R\) be a characteristic-zero DVR above two, with fraction field \(K\) and uniformizer \(\pi\). Use the canonical neutral lattice

\[
U_R=(S^{\otimes m})^{C_m},\qquad h=nm,\qquad N=2h,
\tag{1}
\]

and its homogeneous Smith-necklace basis from [the necklace conductor calculation](charged-necklace-conductor.md). Write \(u_O\) for the orbit sum of a necklace, and \(r=r_0\) for the actual reflection. For each chiral pair \(\{O,rO\}\) in weight \(a\), choose one representative and put

\[
a_O=u_O-u_{rO},\qquad b_O=u_{rO}.
\tag{2}
\]

Together with the reflection-fixed orbit sums, these vectors form an integral basis of \((U_R)_a\). In particular,

\[
A_a=(1-r)(U_R)_a=\bigoplus_{\{O,rO\}\text{ chiral}}Ra_O
\tag{3}
\]

is a primitive sublattice. Let \(F_a\) be the span of the reflection-fixed orbit sums. Define integral maps

\[
\iota_a:A_a\longrightarrow (U_R)_a,\qquad
\alpha_a,\beta_a:(U_R)_a\longrightarrow A_a
\tag{4}
\]

by inclusion and the following values:

\[
\begin{array}{c|ccc}
&u_O&u_{rO}&F_a\\ \hline
\alpha_a&a_O&0&0\\
\beta_a&a_O&a_O&0.
\end{array}
\tag{5}
\]

Thus \(\alpha_a\) selects the \(a_O\)-coordinate in the basis \((a_O,b_O)\), while \(\beta_a\) selects the \(b_O\)-coordinate and identifies it with \(a_O\). The latter factors through the actual free quotient

\[
(U_R)_a/(A_a\oplus F_a)\cong A_a.
\tag{6}
\]

Put \(\rho_a=2\alpha_a-\beta_a\). Directly on the necklace basis,

\[
\boxed{
\iota_a\rho_a=1-r,\qquad
\rho_a\iota_a=2I_{A_a},\qquad
\alpha_a\iota_a=I_{A_a},\qquad
\beta_a\iota_a=0.}
\tag{7}
\]

Also

\[
r\iota_a=-\iota_a,\qquad \beta_a r=\beta_a.
\tag{8}
\]

For any rational endomorphism \(Z\) of \(U_a\), rectangular trace cyclicity now gives the exact identity

\[
\boxed{
\operatorname{Tr}_{U_a}((1-r)Z)
=2\operatorname{Tr}_{A_a}(\alpha_a Z\iota_a)
-\operatorname{Tr}_{A_a}(\beta_a Z\iota_a).}
\tag{9}
\]

No form is inverted in (9). In particular, the factor two is not supplied by the rational projector \((1-r)/2\).

## Actual charged return

Let \(H=P^+_h\), and choose the actual dual top bases \(u_k\in H\), \(v^j\in P^-_h\) used in [positive-level reciprocity](charged-positive-level-reciprocity.md#actual-trace-of-two-charged-modes). For a matrix \(B\in\operatorname{End}_K(H)\), define

\[
\begin{aligned}
p&=N-a+i-1,\qquad q=a-i-1,\\
\mathcal T_{a,i}(B)
&=\sum_{j,k}B_{kj}(v^j)_p(u_k)_q
\in\operatorname{End}_K(U_a).
\end{aligned}
\tag{10}
\]

This is zero for \(i<0\), since its creation map would land below the charged lowest weight. For \(i\ge0\), its literal path is

\[
U_a\xrightarrow{\ (u_k)_q\ }P^+_{h+i}
\xrightarrow{\ (v^j)_p\ }U_a.
\tag{11}
\]

Set

\[
\boxed{
\begin{aligned}
\mathsf A_{a,i}(B)&=\alpha_a\mathcal T_{a,i}(B)\iota_a,\\
\mathsf C_{a,i}(B)&=\beta_a\mathcal T_{a,i}(B)\iota_a.
\end{aligned}}
\tag{12}
\]

These are actual operators on the primitive anti-necklace lattice over \(K\). The second follows the path (11) and then the quotient (6); it is not a new freely chosen matrix. The two-mode trace identity gives

\[
\operatorname{Tr}_H\bigl((\mathcal C_{a,i}-\mathcal R_{a,i})B\bigr)
=(-1)^h\operatorname{Tr}_{U_a}((1-r)\mathcal T_{a,i}(B)).
\tag{13}
\]

Consequently

\[
\boxed{
\operatorname{Tr}_H\bigl((\mathcal C_{a,i}-\mathcal R_{a,i})B\bigr)
=(-1)^h\left(2\operatorname{Tr}\mathsf A_{a,i}(B)
-\operatorname{Tr}\mathsf C_{a,i}(B)\right).}
\tag{14}
\]

The calligraphic \(\mathcal C\) is the original charged matrix; the upright \(\mathsf C\) is the new quotient return on \(A_a\).

Every coefficient in the application \(B=\mathcal R_{b,j}\) is itself a specified mode trace. More explicitly,

\[
\begin{aligned}
\mathcal T_{a,i}(\mathcal R_{b,j})
=(-1)^h\sum_{t,k}
&\operatorname{Tr}_{U_b}
\left(r(v^k)_{N-b+j-1}(u_t)_{b-j-1}\right)\\
&\hspace{12mm}\cdot(v^t)_{N-a+i-1}(u_k)_{a-i-1}.
\end{aligned}
\tag{15}
\]

Thus (12) retains both charged mode pairs of the original quadratic kernel. There is no top projection on an internal charged excursion.

## Complete relative compression

Let \(A_* =\bigoplus_{a=0}^{2N}A_a\). On its summand \(A_a\), define

\[
\boxed{
\begin{aligned}
\mathsf A^{\rm rel}|_{A_a}
&=\mathbf1_{a\le N}\sum_{i=0}^{N}
\mathsf A_{a,i}(\mathcal R_{N-a,N-i})
-\mathsf A_{a,0}(\mathcal R_{2N-a,0}),\\
\mathsf C^{\rm rel}|_{A_a}
&=\mathbf1_{a\le N}\sum_{i=0}^{N}
\mathsf C_{a,i}(\mathcal R_{N-a,N-i})
-\mathsf C_{a,0}(\mathcal R_{2N-a,0}).
\end{aligned}}
\tag{16}
\]

The two terms are exactly the coefficient extractions \([x^Ny^N]\) and \([x^{2N}y^0]\). All indices \(i=0,\ldots,N\) of the first contraction remain. The second uses every \(a=0,\ldots,2N\), including its endpoint terms. Empty anti-necklace lattices simply contribute zero.

With \(\Xi\) as in [the relative Frobenius reduction](charged-relative-frobenius.md), summing (14) proves

\[
\boxed{
\Xi=(-1)^h\left(2\operatorname{Tr}_{A_*}\mathsf A^{\rm rel}
-\operatorname{Tr}_{A_*}\mathsf C^{\rm rel}\right).}
\tag{17}
\]

This is an equality over \(K\) before any conductor estimate. The term \(2\mathsf A^{\rm rel}\) cannot be discarded modulo two until its selected normalization is known to be integral. In particular, (17) does not license dividing a cleared necklace Frobenius class by its original Gram scalar.

If an actual return preserves the anti-necklace lattice, its \(\mathsf C\)-operator vanishes by \(\beta_a\iota_a=0\), and (14) is twice the other actual return. The generally nonzero map through (6) is the precise failure of this integral norm argument. Only its trace is used in (17); separate vanishing of its entries is not asserted or required.

## Operator reciprocity

Suppose \(B\) is self-adjoint for the actual symmetric reflected top form. This holds for \(\mathcal R_{b,j}\) and its integral palindromic coefficients. Let

\[
i^*=2a-N-i,\qquad
W_\ell(B)=\sum_{j,k}B_{kj}(v^j)_\ell u_k.
\tag{18}
\]

The actual charged-mode identity established in [the marked comparison](permutation-relative-trace.md#operator-reciprocity) is

\[
\mathcal T_{a,i}(B)-r\mathcal T_{a,i^*}(B)r
=\sum_{\ell=0}^{N-1}\binom{N-a+i-1}{\ell}o(W_\ell(B)).
\tag{19}
\]

Apply \(\beta_a\) and \(\iota_a\), using (8). This gives the operator identity

\[
\boxed{
\mathsf C_{a,i}(B)+\mathsf C_{a,i^*}(B)
=\sum_{\ell=0}^{N-1}\binom{N-a+i-1}{\ell}
\beta_a o(W_\ell(B))\iota_a.}
\tag{20}
\]

The right side retains every singular return. Its vacuum term is zero because \(\beta_a\iota_a=0\). More generally, a reflection-fixed state has zero quotient return: its zero mode preserves the reflection eigenspace \(A_a\otimes K\), so (12) kills it after the quotient. The actual state relations from the marked comparison therefore remove weights zero, one and two from (20). When \(V_1=0\), they remove weights through four. No division of an integral state by two is used here.

The same finite-difference proof as for the marked scalar now applies in the finite-dimensional operator space \(\operatorname{End}_K(A_a)\). For \(a\ge1\), there are unique operator coefficients \(\mathsf H_{a,k}(B)\), linear in \(B\), such that

\[
\boxed{
\sum_{i\ge0}\mathsf C_{a,i}(B)y^i
=\frac{1+y}{(1-y)^{N-1}}
\sum_{k=0}^{a-1}\mathsf H_{a,k}(B)
y^{a-1-k}(1-y)^{2k}.}
\tag{21}
\]

For completeness, the vanished vacuum lowers the finite-difference order to \(N-1\). Multiplication by \((1-y)^{N-1}\) gives a reciprocal polynomial of degree at most \(2a-1\). Its odd reciprocal degree makes it divisible by the monic polynomial \(1+y\); the remaining coefficient conversion is triangular with diagonal one. Thus (21) uses integral coefficient changes in both directions and only levels through \(a-1\). In particular,

\[
\mathsf H_{a,a-1}(B)=\mathsf C_{a,0}(B),\qquad
\mathsf H_{a,0}(B)=0,
\tag{22}
\]

and \(\mathsf H_{a,1}(B)=0\) as well when \(V_1=0\). An index outside the displayed range is absent.

Write the actual reflected kernel series as

\[
\mathcal R_b(y)=\frac1{(1-y)^N}
\sum_{l=0}^{b}A^1_{b,l}y^{b-l}(1-y)^{2l}.
\tag{23}
\]

For \(a+b=N\), coefficient extraction in (21) and (23) gives the complete operator convolution

\[
\boxed{
\sum_{i+j=N}\mathsf C_{a,i}(\mathcal R_{b,j})
=\sum_{\substack{0\le k<a\\0\le l\le b}}
L_N(k+l)\mathsf H_{a,k}(A^1_{b,l}),}
\tag{24}
\]

where

\[
L_N(d)=\binom{2N-d-1}{d+1}+\binom{2N-d-2}{d},
\qquad 0\le d\le N-1.
\tag{25}
\]

Consequently the full block in (16) has the explicit alternative expression

\[
\boxed{
\begin{aligned}
\mathsf C^{\rm rel}|_{A_a}
={}&\mathbf1_{a\le N}
\sum_{\substack{0\le k<a\\0\le l\le N-a}}
L_N(k+l)\mathsf H_{a,k}(A^1_{N-a,l})\\
&-\mathsf H_{a,a-1}(\mathcal R_{2N-a,0}).
\end{aligned}}
\tag{26}
\]

The last line is the actual level-zero endpoint of the second grade, not an independent correction. Formula (26) is exact, so its even Lucas coefficients, including \(L_N(N-1)=2\), remain at modulus four. If \(N=2^\nu u\) with \(u\) odd, reduction modulo two restricts the first line to

\[
k+l+1\equiv0\pmod{2^{\nu+1}},
\tag{27}
\]

by the Lucas-polynomial identity already proved for (25). The restriction is now on actual quotient-return operators, rather than on Gram-cleared scalar evaluations.

## Complete selected operator

Use the [selected physical-grade operator](charged-single-grade-return.md#selected-two-block-alternative) on

\[
K_0=U_h\oplus P^-_h.
\tag{28}
\]

With \(D=\dim H\), its literal blocks are

\[
\begin{aligned}
T_{\rm sel}|_{U_h}
&=(-1)^h r\sum_j(v^j)_{N-1}(u_j)_{-1}-Dr,\\
T_{\rm sel}|_{P^-_h}
&=(-1)^{h+1}\sum_j(v^j)_{N-1}r(u_j)_{-1}+I.
\end{aligned}
\tag{29}
\]

The intermediate reflection in the second line acts on \(U_N\). The established trace relation is

\[
q=\operatorname{Tr}_{K_0}T_{\rm sel},\qquad
\tau_{\rm rel}=q+V,\qquad
V=D(\operatorname{Tr}_{U_h}r-1)\in2\mathbb Z.
\tag{30}
\]

Substitute (17) and
\(q^2=\operatorname{Tr}(T_{\rm sel}^2)+2e_2(T_{\rm sel})\)
into the complete relative formula
\(E_0/m=\tau_{\rm rel}^2+\Xi+2\Omega\).
On the finite direct sum \(K_0\oplus A_*\), define

\[
\mathsf M=T_{\rm sel}^{2}\oplus
\left(-(-1)^h\mathsf C^{\rm rel}\right).
\tag{31}
\]

This proves the exact combined identity

\[
\boxed{
\frac{E_0}{m}
=\operatorname{Tr}\mathsf M+V^2
+2\left(\Omega+e_2(T_{\rm sel})
+(-1)^h\operatorname{Tr}\mathsf A^{\rm rel}+Vq\right).}
\tag{32}
\]

Every summand of \(\mathsf M\) is specified by (10), (12), (16) and (29). The first block returns on physical grade \(h\); the other blocks return on their original neutral grades. The formula does not identify those different spaces or claim that their quadratic contractions coincide.

Equation (32), rather than an isolated vanishing condition for \(\Xi\), is the complete comparison supplied by the compression. It preserves the entire \(\Omega\), the elementary-symmetric term, the actual norm contribution \(\operatorname{Tr}\mathsf A^{\rm rel}\), and the even vacuum part.

## Selected conductor

Now impose the literal finite three-sector map premise used for (29), and let \(c=\pi^d\) be a common selected clearing scalar. In particular, for the original finite index ranges assume

\[
\begin{aligned}
c(v^j)_{N-a+i-1}(u_k)_{a-i-1}
&\in\operatorname{End}_R((U_R)_a),\\
c\mathcal R_{a,i}&\in\operatorname{End}_R(H_R),\\
cT_{\rm sel}&\in\operatorname{End}_R((K_0)_R).
\end{aligned}
\tag{33}
\]

These are statements about the actual mode maps on the specified lattices. The canonical self-dual three-sector construction supplies them with \(c=1\). A full magnetic model also supplies its own mode bounds, but if its neutral order differs from the canonical necklace lattice in (1), transporting those bounds requires an actual lattice comparison; its old top conductor is not automatically the \(d\) in (33). A bound only for the traces \(\mathcal C,\mathcal R\) does not supply the first or third line. No universal bound on \(d\) for a nonperfect seed is inferred here.

The integral maps (4) add no conductor. Since (12) is linear in \(B\), the two dual top insertions in (15) now give directly

\[
\boxed{
c^2\mathsf A^{\rm rel},\quad c^2\mathsf C^{\rm rel}
\in\operatorname{End}_R(A_*).}
\tag{34}
\]

The original quadratic formula for \(\Omega\) also gives \(c^2\Omega\in R\). Put

\[
\begin{aligned}
A_{\rm sel}&=cT_{\rm sel},\\
\mathsf M_c&=A_{\rm sel}^{2}\oplus
\left(-(-1)^h c^2\mathsf C^{\rm rel}\right),\\
\mathsf S_c&=c^2\Omega+e_2(A_{\rm sel})
+(-1)^h\operatorname{Tr}(c^2\mathsf A^{\rm rel}).
\end{aligned}
\tag{35}
\]

These are an integral endomorphism and an integral scalar. Scaling the exact identity (32) gives

\[
\boxed{
c^2\frac{E_0}{m}
=\operatorname{Tr}\mathsf M_c+(cV)^2
+2\left(\mathsf S_c+cV\operatorname{Tr}A_{\rm sel}\right).}
\tag{36}
\]

Since \(V\) is even, the complete selected-normalization formula is therefore

\[
\boxed{
c^2\frac{E_0}{m}
\equiv\operatorname{Tr}\mathsf M_c+2\mathsf S_c\pmod{4R},
\qquad
c^2\frac{E_0}{m}\equiv\operatorname{Tr}\mathsf M_c\pmod{2R}.}
\tag{37}
\]

In particular, the modulo-two expression is the trace of the actual selected square minus the complete actual quotient return (26), at the same scalar \(c^2\). The calculation remains valid over a ramified DVR: the moduli are \(2R\) and \(4R\), not their replacements by the residue field.

All coefficient changes in (21) and (23) are integral. To evaluate the first line of (26), \(\mathsf H_{a,k}\) uses charged levels through \(a-1\le N-1\), and \(A^1_{b,l}\) uses levels through \(b\le N\). The second line uses only level zero. Thus this alternative expression uses no mode range beyond (33).

The original neutral Gram conductor can exceed \(2d\). Equations (34)–(37) are nevertheless valid under (33), because their integral operators were constructed from literal maps. They do not rescale or divide the separate Frobenius coefficients of the original reflected coevaluation. If (33) has not been established, (17), (26) and (32) remain exact rational identities, but their displayed reductions are not available.

## Orientation and remaining comparison

The representative of a chiral pair affects \(\alpha_a\) and \(\beta_a\), but not the answer. If the orientation is reversed on a set of pairs and \(P\) projects onto those coordinates of \(A_a\), then

\[
\alpha'_a=\alpha_a-P\beta_a,\qquad
\beta'_a=(1-2P)\beta_a.
\tag{38}
\]

Accordingly \(2\mathsf A-\mathsf C\) is unchanged exactly. The change in the trace of \(\mathsf M_c\) is canceled by the change in \(2\mathsf S_c\). Modulo two, \(\mathsf C\) itself is independent of the orientation, since \(\beta_a\equiv-\rho_a\pmod2\) and \(\rho_a\) is characterized intrinsically by \(\iota_a\rho_a=1-r\).

The new finite carrier is (35), with both complete relative returns supplied by (16) or, for \(\mathsf C^{\rm rel}\), by (26). Its first residue asks for cancellation between \(A_{\rm sel}^2\) and the actual anti-necklace-to-quotient return. Modulo four the companion term \(\mathsf S_c\) remains. No argument here makes that combined trace zero or even universally; no stress-square component or positive-level mode word has been removed. The universal Lin–Pei proposition remains unresolved.
