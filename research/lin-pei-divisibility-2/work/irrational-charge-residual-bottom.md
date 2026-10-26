# Irrational charge and residual bottom

Research date: 2026-10-27, continuing from `5d22ba2`. The [entry](../ENTRY.md) was reread in full. The companion [irrational-charge construction](irrational-charge-maximal-order.md) supplies a maximal normalized fully coordinate-stable order in the actual target \(V_{E_8^{\oplus3}}\). Its pairing conductor is exactly one uniformizer. This note constructs explicit residual subquotients of its dual quotient with unbounded **absolute** bottom weights. For a root-coordinate choice, those bottoms are exactly \(\lceil k^2/4\rceil\), \(k\ne0\).

Consequently maximality does not imply the [weak absolute-bottom bound](bounded-bottom-overorder.md#exact-residual-hypothesis), even when the full pairing conductor is uniformly one. The actual linear level-zero coordinate span and the special-fiber full \(C_2\)-quotient are infinite. No primitive polynomial identity of the [whole-series certificate](formal-coordinate-bottom-certificate.md) can hold for this maximal model. The standard good selfdual lattice order exists in the **same** generic target, so this does not obstruct good-model existence or provide a counterexample to Lin–Pei.

## The supplied charge order

Let \(\Lambda=E_8^{\oplus3}\), and let \(R\) be the coefficient DVR used in the companion construction, with uniformizer \(\pi\), fraction field \(F\), and residue field \(k\) of characteristic \(p\). Write its standard selfdual fully coordinate-stable lattice VOA order as

\[
L=\bigoplus_{\gamma\in\Lambda}L_\gamma.
\tag{1}
\]

The charge sector \(L_\gamma\) has first conformal weight \((\gamma,\gamma)/2\), with primitive ground state \(e^\gamma\). Vertex products add charges, coordinate operations preserve charge, and the invariant pairing identifies \(L_\gamma\) with the actual graded dual of \(L_{-\gamma}\).

Choose a surjective integral functional \(\ell:\Lambda\to\mathbb Z\), and set

\[
\lambda(\gamma)=\sqrt2\,\ell(\gamma),\qquad
a_\gamma=\lceil\lambda(\gamma)\rceil,\qquad
b_\gamma=\lfloor\lambda(\gamma)\rfloor,\qquad
\beta_\gamma=\lambda(\gamma)-b_\gamma\in[0,1).
\tag{2}
\]

The irrational real number only chooses integer exponents; it is not adjoined to the VOA coefficient field. The companion proves that

\[
A=\bigoplus_{\gamma\in\Lambda}\pi^{a_\gamma}L_\gamma
\tag{3}
\]

is an actual maximal normalized fully coordinate-stable vertex order, retaining the original conformal vector. Its actual dual is

\[
U=A^\#
=\bigoplus_{\gamma\in\Lambda}\pi^{b_\gamma}L_\gamma.
\tag{4}
\]

These facts, including maximality against mixed-charge enlargements, are inputs from that construction and are not re-proved here. The same construction places a legitimate finite-seed full coordinate hull inside \(A\).

Put \(D=U/A\). Equations (2)–(4) give

\[
\pi U\subseteq A,\qquad
D_\gamma=
\begin{cases}
0,&\ell(\gamma)=0,\\
\pi^{b_\gamma}L_\gamma/\pi^{b_\gamma+1}L_\gamma
\cong L_\gamma/\pi L_\gamma,&\ell(\gamma)\ne0.
\end{cases}
\tag{5}
\]

The latter case is nonzero. Thus

\[
\boxed{\operatorname{Ann}_R(D)=\pi R.}
\tag{6}
\]

Both \(A\) and \(U\) are compatible integral \(A\)-module lattices. Since \(\pi U\subseteq A\), the residual module \(D\) is the quotient

\[
D=(U/\pi U)/(A/\pi U).
\tag{7}
\]

It therefore belongs to the exact residual subquotient category \(\mathcal C_A\) of the bounded-bottom theorem. Its grades are finite-dimensional. Its grading and coordinate action are inherited from the original VOA; no relative grading shift is introduced.

## The fractional charge filtration

For \(0\le t\le1\), define graded subspaces of \(D\) by

\[
D_{<t}=\bigoplus_{0<\beta_\gamma<t}D_\gamma,
\qquad
D_{\le t}=\bigoplus_{0<\beta_\gamma\le t}D_\gamma.
\tag{8}
\]

**Proposition.** Both spaces in (8) are coordinate-stable \(A\)-submodules of \(D\).

Coordinates preserve every charge summand, so it remains to check all actual modes. Take an old state of charge \(\eta\) and an input class of charge \(\gamma\), where \(\beta=\beta_\gamma>0\). Write \(\alpha=\beta_\eta\). The standard lattice products give

\[
(\pi^{a_\eta}L_\eta)_j
(\pi^{b_\gamma}L_\gamma)
\subseteq
\pi^{a_\eta+b_\gamma}L_{\eta+\gamma}
\qquad(j\in\mathbb Z),
\tag{9}
\]

where the middle juxtaposition means the mode product of the two displayed lattices. Equivalently, without that shorthand,

\[
x_j u\in\pi^{a_\eta+b_\gamma}L_{\eta+\gamma}
\quad\text{for }x\in\pi^{a_\eta}L_\eta,
\ u\in\pi^{b_\gamma}L_\gamma.
\tag{10}
\]

If \(\alpha=0\), then \(a_\eta=b_\eta\), and the target has fractional part \(\beta\). Thus the action preserves the filtration index.

If \(\alpha>0\), comparison with the dual lattice exponent at the output gives

\[
a_\eta+b_\gamma-b_{\eta+\gamma}
=1-\lfloor\alpha+\beta\rfloor.
\tag{11}
\]

When \(\alpha+\beta<1\), the exponent in (11) is one, so the result lies in \(A_{\eta+\gamma}\) and is zero in \(D\). When \(\alpha+\beta=1\), the output has fractional part zero and its quotient summand is again zero. Only \(\alpha+\beta>1\) can contribute. In that case

\[
\boxed{\beta_{\eta+\gamma}=\alpha+\beta-1<\beta.}
\tag{12}
\]

Every nonzero action therefore preserves or decreases the positive fractional index. This proves the proposition for both the strict and weak cutoffs. The argument applies to every mode, with no restriction on its sign or on intermediate conformal weight.

## An explicit residual layer for every nonzero integer

For an integer \(r\ne0\), put

\[
\beta_r=\{\sqrt2\,r\}\in(0,1),\qquad
G_r=D_{\le\beta_r}/D_{<\beta_r}.
\tag{13}
\]

Irrationality gives

\[
\beta_\gamma=\beta_r
\iff\ell(\gamma)=r.
\tag{14}
\]

Consequently \(G_r\) is the actual residual subquotient

\[
\boxed{
G_r\cong\bigoplus_{\ell(\gamma)=r}L_\gamma/\pi L_\gamma
}
\tag{15}
\]

as a graded vector space, with its induced \(A\)-module and coordinate actions. The sectors of \(A\) with nonzero \(\ell\)-charge act by zero on this layer, since (12) is strict for them whenever their action survives. The charge-kernel sectors preserve the layer. The direct sum (15) is finite-dimensional in every conformal grade.

The absolute bottom is exactly

\[
\boxed{
h_r=\min_{\ell(\gamma)=r}\frac{(\gamma,\gamma)}2.
}
\tag{16}
\]

The minimum exists because \(\ell\) is surjective and \(\Lambda\) is positive definite. The primitive exponential ground states in (5) attain it, and no oscillator state occurs below its charge ground weight.

Since \(\Lambda\) is unimodular, write \(\ell(\gamma)=(v,\gamma)\) for a primitive nonzero \(v\in\Lambda\). Cauchy–Schwarz gives

\[
h_r\ge\frac{r^2}{2(v,v)}.
\tag{17}
\]

If \(\rho\in\Lambda\) satisfies \(\ell(\rho)=1\), the state of charge \(r\rho\) gives \(h_r\le r^2(\rho,\rho)/2\). In particular these actual absolute bottoms tend to infinity as \(|r|\to\infty\).

There is an exact simple specialization. Choose a root \(\alpha\in E_8\subset\Lambda\), and a root \(\rho\) with

\[
(\alpha,\alpha)=(\rho,\rho)=2,\qquad
(\alpha,\rho)=1,
\qquad \ell(\gamma)=(\alpha,\gamma).
\tag{18}
\]

For example, take \(\alpha=e_1-e_2\) and \(\rho=e_1-e_3\) in \(D_8\subset E_8\). Thus (18) gives a permissible surjective functional in the companion construction. Formula (17) and the integrality of conformal weights give \(h_r\ge\lceil r^2/4\rceil\). For even \(r\), the charge \((r/2)\alpha\) attains that value. For odd \(r\), the charge

\[
\gamma_r=\frac{r-1}{2}\alpha+\rho
\tag{19}
\]

has \(\ell(\gamma_r)=r\) and \((\gamma_r,\gamma_r)/2=(r^2+3)/4\). Hence

\[
\boxed{\operatorname{bot}(G_r)=\left\lceil\frac{r^2}{4}\right\rceil
\qquad(r\in\mathbb Z\setminus\{0\}).}
\tag{20}
\]

These are modules over the full order \(A\), not merely Virasoro modules. They lie in \(\mathcal C_A\) by (7), (8), and (13), and their absolute weights are read by the inherited scaling coordinates. Thus (20) directly disproves the weak bottom hypothesis for this maximal order.

One may also obtain simple objects in the graded coordinate-compatible category at unbounded bottoms. Generate a submodule of \(G_r\) from a nonzero vector in its bottom grade, and quotient by a maximal proper graded coordinate-stable submodule. Such a maximal submodule exists by Zorn's lemma because the cyclic generator cannot enter a union of proper submodules. The quotient retains a nonzero vector in that same bottom grade and has no proper nonzero graded coordinate-stable submodule. Simplicity here is in this specified graded category; ungraded simplicity is not claimed or needed.

## Infinite coordinate span and full C2 quotient

Let \(E_m\in A\) be the fixed-coordinate states from the [coordinate-module theorem](cofinite-coordinate-module.md#a-coordinate-state-reading-the-absolute-weight), and let

\[
Q_A=A/O^{\mathrm{pres}}_0(A),\qquad
\mathscr E_A=\operatorname{span}_k\{[E_m]:m\ge0\}
\subseteq Q_A\otimes_R k.
\tag{21}
\]

On the bottom of \(G_r\), their actual zero modes are

\[
o(E_m)=\binom{h_r}{m}I.
\tag{22}
\]

Choose any finite list of distinct weights from the unbounded set \(\{h_r\}\). Binomial digit interpolation gives integral linear combinations of the \(E_m\) whose bottom actions on that list are the separate coordinate projections. Their classes in \(Q_A\otimes k\) are therefore linearly independent: applying a putative relation to the chosen bottom spaces kills every coefficient in turn. Since the finite list can be arbitrarily large,

\[
\boxed{\dim_k\mathscr E_A=\infty.}
\tag{23}
\]

For the root-coordinate choice (18), the actual digit classes \([E_{p^j}]\), \(j\ge1\), are themselves linearly independent. Indeed, the odd-index bottoms are \(h_{2s+1}=s^2+s+1\). For any precision \(p^N\), these values with \(s\equiv0\pmod p\) meet every residue class congruent to one modulo \(p\). To lift a solution by one digit, replace \(s\) by \(s+cp^N\); the change modulo \(p^{N+1}\) is \(cp^N(2s+1)\), and \(2s+1\equiv1\pmod p\) is a unit. Thus all higher digits can be prescribed. Since \(\binom{h}{p^j}\bmod p\) is the \(j\)-th digit of \(h\), applying any finite relation among the \([E_{p^j}]\) to these actual bottom spaces and varying one digit at a time kills each coefficient. This gives explicit independent coordinate classes, not only an unspecified sequence of their linear combinations.

The [actual coordinate-image theorem](coordinate-stabilizer-zhu.md#coordinate-multiplier-and-actual-spectrum) identifies the coordinate image in \(Q_A\otimes_R k\) with \(\operatorname{LC}(S_A,k)\) for a closed subset \(S_A\subseteq\mathbb Z_p\), at both two and three. The actual bottom characters above put every \(h_r\) in \(S_A\). Their digit lifting makes the odd-index bottoms dense in \(1+p\mathbb Z_p\), so closedness gives \(1+p\mathbb Z_p\subseteq S_A\) for \(p=2,3\). This inclusion holds directly in the actual linear presentation, without a native-associativity or completion hypothesis; the [formal spectrum classification](formal-coordinate-spectrum.md#actual-coordinate-algebra) uses this same coordinate image.

This uses the actual linear presentation and works at both two and three without native associativity. Its conformal-weight associated graded is a quotient of the full negative-product quotient after reduction, because every \(a_{-j}b\), \(j\ge2\), is the leading term of an actual generalized circle with coefficient one. A finite-dimensional special-fiber full \(C_2\)-quotient would therefore make \(Q_A\otimes k\), and hence \(\mathscr E_A\), finite-dimensional. Thus

\[
\boxed{\dim_k\bigl((A/C_2(A))\otimes_R k\bigr)=\infty.}
\tag{24}
\]

The conclusion concerns the full relation space of \(A\), including all mixed-charge negative products. No rational projection to a Heisenberg or Virasoro summand is used.

Likewise, no nonzero primitive polynomial \(F(t,Y)\in R[t,Y]\) can give a coefficientwise relation \(F(t,Z(t))=0\) modulo \(O^{\mathrm{pres}}_0(A)+\pi A\), with the bracketed state products of the [formal certificate](formal-coordinate-bottom-certificate.md). Applying it to the bottoms (20) would give

\[
\overline F(t,(1+t)^{h_r})=0
\tag{25}
\]

for infinitely many distinct rational functions \((1+t)^{h_r}\in k(t)\), contradicting the finite degree in \(Y\). The same applies to its finite polynomial matrix certificate. Thus maximality cannot universally supply those sufficient identities for every maximal order.

## Model selection remains distinct

The standard lattice order \(L\) in (1) is itself normalized, fully coordinate-stable, selfdual, and cofinite. Selfduality makes it maximal: every normalized overorder is contained in \(L^\#=L\). It is a good model of exactly the same generic target as \(A\).

The two maximal orders are incomparable. For any \(\rho\) with \(\ell(\rho)=1\),

\[
A_\rho=\pi^2L_\rho\subsetneq L_\rho,
\qquad
A_{-\rho}=\pi^{-1}L_{-\rho}\supsetneq L_{-\rho}.
\tag{26}
\]

The companion places a finite generic strong-generator seed set, with its original conformal vector, inside \(A\) after scaling the finitely many nonconformal seeds. These seeds can first be chosen in \(L\), and then multiplied only by nonnegative powers of \(\pi\) to enter \(A\). Their full coordinate hull \(H\) therefore lies in \(A\cap L\), since both orders contain the seeds and are coordinate-stable. Thus the bad and good maximal orders can be overorders of the **same** legitimate starting hull. Restricting (15) to \(H\) retains their original coordinate action and absolute weights; the same subquotients of the compatible \(H\)-lattices \(U\) and \(A\) lie in its residual category.

The separate [rational-slope approximation](rational-charge-model-approximation.md) further constructs good maximal orders agreeing with \(A\) on any prescribed finite weight block. That result strengthens the distinction between finite block information and global model selection.

The new counterexample is therefore to automatic implications about an integral model: maximality, even together with the exact uniform conductor (6), does not force the weak residual bottom bound, finite coordinate span, or full \(C_2\)-finiteness. It does not disprove existence of a good order for an arbitrary target. In this target the good order \(L\) is already available, and its Lin–Pei divisibility is not in question. A universal model argument must supply a selection principle stronger than choosing an arbitrary maximal normalized coordinate order.
