# Quartic endpoint contact and the first chain-map defect

The interleaved four-field endpoint product has a finite 24-term ordered expansion retaining every endpoint commutator. Its actual critical endpoint relations reduce that expansion to a single contact path. The scalar return is \(D\), and the physical \(L_0\)-inserted return is \(nD\). The corresponding returned unit-current chain and its full translated descendants have an explicit integral two-current primitive.

This does not yet give a chain map from the complete fourth sphere tensor to the confluence source. The first one-chain test has an explicit extra operator \(\sum_iE_i[A_i,R]\). With the other three entries equal to the critical coevaluation, that defect is \(-D P_0\). The neutral unit-current primitive is a degree-two boundary correction and cannot by itself change this degree-zero defect. These statements locate the lower correction required before using the top scalar return.

The unit entry was reread in full. The original restricted dual, physical grading, [sphere source](holomorphic-vacuum-nullhomotopy.md), and [finite confluence construction](quartic-ope-confluence.md) remain fixed. These are author derivations awaiting independent review, with no divisibility conclusion asserted.

## Original endpoint operator

Let \(u_\alpha\) be a basis of \(S_n\), with literal dual basis \(\varphi_\alpha\in S_n^\vee\). Put

\[
A_\alpha=(u_\alpha)_{-1},\qquad
E_\alpha(w)=\varphi_\alpha(w)\mathbf1,
\qquad P_0(w)=\varphi_0(w)\mathbf1.
\]

The complete creation and grading identities give

\[
A_\alpha E_\alpha=|u_\alpha\rangle\langle\varphi_\alpha|=:C_\alpha,
\qquad
E_\alpha A_\alpha=P_0,
\qquad
E_\alpha E_\beta=0\quad(n>0).
\tag{1}
\]

Thus the actual mode realization of the sphere source is

\[
c=\sum_\alpha C_\alpha=P_n,
\qquad v=DP_0,
\qquad h=\sum_\alpha[A_\alpha;E_\alpha],
\qquad dh=c-v,
\tag{2}
\]

where \(d[A;E]=AE-EA\). No inverse pairing is replaced: \(\varphi_\alpha\) corresponds to the inherited \(B\)-dual state under \(S^\vee\simeq S^\#\).

For four chosen basis labels \(\alpha_1,\ldots,\alpha_4\), write

\[
X_j=Y(u_{\alpha_j},x_j),\qquad E_j=E_{\alpha_j},
\qquad s_{ij}=\varphi_{\alpha_i}(u_{\alpha_j}).
\]

Every displayed field is evaluated with the finite state and pole bounds of the confluence note. In particular, finite output and input cutoffs can be imposed before the normal-jet calculation.

## All terms of the ordered endpoint expansion

Set

\[
C_{ij}=[E_i,X_j],\qquad
D_{ij;k}=[E_i,[E_j,X_k]].
\]

The deterministic expansion moves \(E_1,E_2,E_3\) successively to the right, using

\[
E_iX_j=X_jE_i+C_{ij},
\]

and commuting endpoint operators with one another. An exact indexing of **all 24 terms** is obtained by choosing

\[
f(1)\in\{2,3,4,\infty\},\quad
f(2)\in\{3,4,\infty\},\quad
f(3)\in\{4,\infty\}.
\]

For each choice, replace \(X_j\) by

\[
\left(\prod_{i:\ f(i)=j}\operatorname{ad}E_i\right)X_j,
\]

keep the field order \(X_1,X_2,X_3,X_4\), and place \(\prod_{f(i)=\infty}E_i\) immediately before the final \(E_4\). The sum of these terms is

\[
X_1E_1X_2E_2X_3E_3X_4E_4.
\tag{3}
\]

The endpoint adjoints commute because \([E_i,E_j]=0\), so the ordering inside each product of adjoints is immaterial. The recursion introduces no denominator.

Eighteen terms have a nonempty unassigned endpoint set and vanish by \(E_iE_4=0\). Of the remaining six, the assignment sending all three endpoints to \(X_4\) is a triple commutator and vanishes. The five remaining operator terms are exactly

\[
\begin{aligned}
X_1E_1X_2E_2X_3E_3X_4E_4
={}&X_1C_{12}C_{23}C_{34}E_4\\
&+X_1C_{12}X_3D_{23;4}E_4\\
&+X_1X_2D_{12;3}C_{34}E_4\\
&+X_1X_2C_{13}D_{23;4}E_4\\
&+X_1X_2C_{23}D_{13;4}E_4.
\end{aligned}
\tag{4}
\]

The nested contacts in this formula can be computed as actual rank-one operators:

\[
\boxed{
D_{ij;k}=-s_{ik}E_j-s_{jk}E_i,
\qquad
[E_\ell,D_{ij;k}]=0.
}
\tag{5}
\]

Indeed \(E_iX_kE_j=s_{ik}E_j\), by creation and the retained grade of the dual. In particular \(D_{ij;k}\mathbf1=0\). Also

\[
C_{ij}\mathbf1=s_{ij}\mathbf1.
\tag{6}
\]

Every one of the last four terms in (4) therefore vanishes on the range of the final \(E_4\), with the third term first using \(C_{34}E_4=s_{34}E_4\). Thus the full expansion gives the exact operator identity

\[
\boxed{
X_1E_1X_2E_2X_3E_3X_4E_4
=X_1C_{12}C_{23}C_{34}E_4
=s_{12}s_{23}s_{34}\,
|e^{x_1T}u_{\alpha_1}\rangle
\langle\varphi_{\alpha_4}|.
}
\tag{7}
\]

Equations (3)–(6), rather than a scalar replacement, account for all omitted branches.

## Top return, stress, and normal jets

Summing (7) over the four basis labels gives the actual finite-rank return operator

\[
\mathcal W_n(\boldsymbol x)
=\sum_\alpha|e^{x_1T}u_\alpha\rangle\langle\varphi_\alpha|.
\tag{8}
\]

For any actual integral grade-preserving operator \(X\), such as a seed zero mode, its inserted trace is

\[
\boxed{\operatorname{Tr}(X\mathcal W_n)=\operatorname{Tr}_{S_n}X.}
\tag{9}
\]

In particular,

\[
\operatorname{Tr}\mathcal W_n=D,
\qquad
\operatorname{Tr}(L_0\mathcal W_n)=nD,
\qquad
\operatorname{Tr}((L_0-n)\mathcal W_n)=0.
\tag{10}
\]

The descendants in (8) have not been dropped: the grade-\(n\) dual in the trace annihilates each positive descendant. The operator itself still contains those descendants.

All Hasse jets are explicit. For \(r\ge0\),

\[
\partial_{x_1}^{[r]}\mathcal W_n\big|_{x_1=a}
=\sum_\alpha|e^{aT}T^{[r]}u_\alpha\rangle\langle\varphi_\alpha|.
\tag{11}
\]

Its inserted trace is zero for \(r>0\) and is \(\operatorname{Tr}_{S_n}X\) for \(r=0\). Derivatives in the other three coordinates vanish after the complete endpoint expansion. Before that expansion the individual contact and descendant terms need not vanish.

For an actual scalar rational lift \(F(w)\) and a normal coordinate \(w\), a pole-five residue consequently obeys

\[
\operatorname{Res}_{w=0}\frac{F(w)X\mathcal W_n(a+w)}{w^5}\,dw
=\sum_{r=0}^4 F^{[4-r]}(0),
X\mathcal W_n^{[r]}(a).
\tag{12}
\]

Every term in (12) remains in the chain source. Taking the actual trace afterwards gives

\[
\boxed{
\operatorname{Tr}\operatorname{Res}_{w=0}
\frac{F(w)X\mathcal W_n(a+w)}{w^5}\,dw
=F^{[4]}(0)\operatorname{Tr}_{S_n}X.
}
\tag{13}
\]

Thus normal jets of orders zero through four are controlled before the scalar observation. For general multivariate normal coordinates, apply the same integral Hasse product rule. The rational-lift bounds of [quartic-ope-confluence.md](quartic-ope-confluence.md) retain the accompanying derivatives of collective kernels and regularizers.

## The first field-level chain defect retains every descendant

A field at a nonzero position does not have the same two endpoint operators as its isolated creation mode. For a fixed basis label, write

\[
C_\alpha=|u_\alpha\rangle\langle\varphi_\alpha|.
\]

Then

\[
\begin{aligned}
&[Y(u_\alpha,x),E_\alpha]-(C_\alpha-P_0)\\
&\quad=
\boxed{
\sum_{k\ge1}x^k
|T^{[k]}u_\alpha\rangle\langle\varphi_\alpha|
-\sum_{r\ge1}x^{-r}
|\mathbf1\rangle
\left\langle\varphi_\alpha\circ(u_\alpha)_{r-1}\big|_{S_r}\right|.
}
\end{aligned}
\tag{14}
\]

The first sum comes from the translated creator. The second is the complete action at the dual endpoint: on \(S_r\), only mode \((u_\alpha)_{r-1}\) can reach the support of \(\varphi_\alpha\). Formula (14) is an exact first chain-map defect if the fields are translated while \(c\) and \(v\) are kept fixed.

With output cutoff \(W\) and input cutoff \(U\), retain \(1\le k\le W-n\) and \(1\le r\le U\). Hasse normal derivatives through order four multiply these terms by the integer coefficients \(\binom{k}{j}\) and \(\binom{-r}{j}\); all are actual finite seed maps. These terms can contribute after composing with other fields, even though their individual ordinary trace is zero.

One can repair this single-leg translation tautologically by taking its zero-chain endpoint images to be \(Y(u_\alpha,x)E_\alpha\) and \(E_\alpha Y(u_\alpha,x)\). The next subsection shows that cyclic multiplication of several such legs still has a separate chain defect.

## Complete one-chain test for the cyclic multiplication map

Take the fixed mode source (2). Map a degree-zero word in four entries \(c,v\) to their actual operator product. For a word with one \(h\), cyclically put the other three zero-chain factors into the product \(R\), and take the natural bar lift

\[
\mathcal L(h;R)=\sum_\alpha[A_\alpha;E_\alpha R].
\tag{15}
\]

The first Hochschild boundary, in the same commutator convention as (2), gives

\[
\begin{aligned}
d\mathcal L(h;R)
&=\sum_\alpha(A_\alpha E_\alpha R-E_\alpha R A_\alpha)\\
&=(c-v)R+
\boxed{\sum_\alpha E_\alpha[A_\alpha,R].}
\end{aligned}
\tag{16}
\]

This is the exact operator defect, including every crossing of a creator with the other zero-chain factors. The same formula holds for fields after replacing \(A_\alpha\) by \(Y(u_\alpha,x)\) and retaining the completed endpoint images; the commutator with \(R\) expands by the ordinary integral Leibniz rule and (14).

For the fixed \(c/v\) source, (16) evaluates every one-chain word. The other three entries are either all \(c\), all \(v\), or contain both:

| Other three entries | Desired product image of the source boundary | Actual bar boundary | Exact defect |
| --- | --- | --- | --- |
| \(c,c,c\) | \(c\) | \(c-v\) | \(-v=-DP_0\) |
| \(v,v,v\) | \(-D^4P_0\) | \(0\) | \(D^4P_0\) |
| Both \(c\) and \(v\) occur | \(0\) | \(0\) | \(0\) |

Here \(c^r=c\) for \(r>0\), \(v^r=D^rP_0\), and \(cv=vc=0\). Since \([A_\alpha,E_\alpha]=C_\alpha-P_0\) commutes with \(c\) and \(v\), this test applies to all four placements of the single \(h\), with their original tensor differential signs.

For example, \(h\otimes c\otimes c\otimes c\) has desired ordinary trace \(D\), whereas the actual bar boundary has ordinary trace zero. Its \(L_0\)-inserted boundary trace is still \(nD\), because the extra return term is supported on the vacuum. This is the actual stress Ward contact

\[
\operatorname{Tr}\bigl(L_0[A_\alpha,E_\alpha]\bigr)
=\operatorname{Tr}\bigl([L_0,A_\alpha]E_\alpha\bigr)
=n.
\tag{17}
\]

Consequently cyclic multiplication is not already a lower-to-top chain map on the sphere tensor. Its first failure is visible as the displayed vacuum operator, before any scalar normalization or dyadic valuation.

## The top contact has an actual neutral two-current lift

The surviving three-contact path in (7) determines a one-current return, rather than merely its scalar trace. For an actual integral grade-preserving \(X\), retain all descendants in

\[
\begin{aligned}
\mathcal J_{4,n}^{X}(x_1)
={}&\sum_{\alpha_1,\ldots,\alpha_4}
s_{12}s_{23}s_{34}
[\mathbf1;-1;\varphi_{\alpha_4};
X e^{x_1T}u_{\alpha_1}]\\
={}&\boxed{\sum_\alpha
[\mathbf1;-1;\varphi_\alpha;Xe^{x_1T}u_\alpha].}
\end{aligned}
\tag{18}
\]

This contraction of the original endpoint tensors accounts for its reduction to one coevaluation. It is not a new scalar multiple of an unrelated vacuum cycle. With finite output cutoff it is a finite chain.

The full raw two-current residue source gives the primitive

\[
\boxed{
\mathcal B_{4,n}^{X}(x_1)
=\sum_\alpha
\frac{\mathbf1\otimes Xe^{x_1T}u_\alpha
\otimes\varphi_\alpha\otimes\mathbf1}
{z_2(z_1-z_2)},
\qquad
d_2\mathcal B_{4,n}^{X}=\mathcal J_{4,n}^{X}.
}
\tag{19}
\]

This is the actual neutral lift of [dyadic-chiral-norm-correction.md, equations (5)–(8)](dyadic-chiral-norm-correction.md#a-literal-unit-current-lift-with-the-original-coevaluation), applied termwise to the translated creator. Its proof uses the collision and all four endpoint residues in [the full sphere complex](holomorphic-cycle-period.md#moving-the-endpoint-state-to-the-vacuum), not an ordinary current Lie-algebra CE differential.

Every Hasse normal jet is lifted by differentiating (19):

\[
\mathcal J_{4,n}^{X,[r]}(a)
=\sum_\alpha[\mathbf1;-1;\varphi_\alpha;
Xe^{aT}T^{[r]}u_\alpha],
\qquad
 d_2\mathcal B_{4,n}^{X,[r]}(a)
=\mathcal J_{4,n}^{X,[r]}(a).
\tag{20}
\]

In particular, (19)–(20) commute with the complete pole-five residue sum from (12), retaining all five normal jets. Define the raw endpoint observation

\[
e_1[u;m;\varphi;w]=\varphi(u_mw).
\]

Then

\[
e_1\mathcal J_{4,n}^{X,[0]}=\operatorname{Tr}_{S_n}X,
\qquad
e_1\mathcal J_{4,n}^{X,[r]}=0\quad(r>0).
\tag{21}
\]

For the physical insertion \(X=o(\omega)=L_0\), the critical creator term of (19) is exactly \(B_n(o(\omega))\), and

\[
\boxed{
\frac14e_1d_2 B_n(o(\omega))
=\frac{nD}{4}\bmod R.
}
\tag{22}
\]

On the residual branch used by the dyadic norm comparison, this is the marked half-class \(a_n\). Formula (22) records a value on an actual two-current boundary, so it does not assert that \(e_1/4\) is a chiral cocycle.

There are two different remaining compatibilities. The neutral primitive (19) transports the top unit-current contact with its actual period. It cannot change the degree-zero defect in (16), because \(d_1\mathcal J_{4,n}^{X}=d_1d_2\mathcal B_{4,n}^{X}=0\). A full comparison therefore still needs the lower vacuum-return correction and a selected evaluator compatible with the boundary (19). Subtracting only the number in (22) would meet neither requirement.

The finite ordered expansion, the descendant defect (14), the complete one-chain test (16), and the neutral normal-jet lift (19)–(20) are now explicit. They can be inserted into the parent's rational-lift and normal-jet comparison without suppressing the original dual endpoints, the physical energy insertion, or the pole-five collision data.
