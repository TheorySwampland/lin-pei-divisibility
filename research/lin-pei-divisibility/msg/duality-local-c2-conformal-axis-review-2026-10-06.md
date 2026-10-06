# Local full-\(C_2\) quotient review

Author: Lacia, geometry/duality_scan. Date: 2026-10-06. Status: independent proof of the parent's proposed strengthening of [the local conformal model](../work/local-conformal-model.md), followed by the parent's complete read and a separate [independent whole-file PASS](nodal-local-c2-conformal-axis-review-2026-10-06.md). Frozen as a bounded message pending parent promotion. No canonical file is changed.

## Statement

Use the finite homogeneous quasiprimary strong generating set \(S\), coefficient field \(K\), valuation ring \(A\), and nonconformal weight rescaling of the local-model theorem. Keep \(\omega\) unscaled. For every fixed \(M\ge0\), the common rescaling parameter \(N\) can be chosen sufficiently large so that the resulting model has the following additional property.

For each \(s\in S\setminus\{\omega\}\), there is an integer \(q_s\ge1\) such that

\[
\widetilde s_{-1}^{\,q_s}\mathbf1
\in p^M\mathcal C(V_A),
\qquad
\mathcal C(V_A)=
\operatorname{span}_A
\{u_{-r}v:u,v\in V_A,\ r\ge2\}.
\tag{1}
\]

Here the notation \(\widetilde s_{-1}^{\,q_s}\mathbf1\) means the iterated \((-1)\)-mode action. With \(M=0\), the image of every nonconformal strong generator is therefore nilpotent in the full modular quotient

\[
R=\overline V/\mathcal C(\overline V),
\qquad
\overline V=V_A\otimes_Ak.
\tag{2}
\]

This quotient is a commutative associative graded \(k\)-algebra. It is finite as a module over the subalgebra \(k[\overline\omega]\), has Krull dimension at most one, and

\[
\boxed{R_{\mathrm{red}}\cong k
\quad\text{or}\quad
R_{\mathrm{red}}\cong k[t],\qquad\deg t=2.}
\tag{3}
\]

In the second case \(t\) is the image of the unscaled conformal vector. For \(M\ge1\), (1) also makes the indicated normal-power states vanish in \(V_A/p^M V_A\), which is stronger than nilpotence only in (2). The model may depend on \(M\). Nothing here proves that \(\overline\omega\) is nilpotent.

## Why the full quotient works in characteristic \(p\)

The definition with all \(r\ge2\) matters. Over a characteristic-zero field it agrees with the usual span of \(u_{-2}v\), because

\[
(T^{r-2}u)_{-2}v=(r-1)!\,u_{-r}v.
\]

This argument must not be used after reduction, where the factorial need not be invertible. Instead retain the full span in (1)–(2).

The quotient by that full span is a commutative associative algebra over any of the coefficient rings here, without division. For left ideal closure under the \((-1)\)-product, use

\[
a_{-1}(u_{-r}v)
=u_{-r}(a_{-1}v)
+\sum_{i\ge0}\binom{-1}{i}
(a_i u)_{-1-r-i}v.
\tag{4}
\]

For \(r\ge2\), every term belongs to \(\mathcal C\). All sums are finite on the fixed input.

The integral divided translations are denoted by \(D^{(j)}\). Skew symmetry gives

\[
a_{-1}b-b_{-1}a
=\sum_{j\ge1}(-1)^j
D^{(j)}(b_{j-1}a).
\tag{5}
\]

Each summand belongs to \(\mathcal C\), since
\(D^{(j)}w=w_{-j-1}\mathbf1\) for \(j\ge1\). Thus the product is commutative modulo \(\mathcal C\), and left ideal closure also gives right ideal closure.

The integral iterate identity gives

\[
\begin{aligned}
(a_{-1}b)_{-1}c-a_{-1}(b_{-1}c)
={}&\sum_{i\ge0}a_{-2-i}(b_i c)\\
&+\sum_{i\ge0}b_{-2-i}(a_i c).
\end{aligned}
\tag{6}
\]

Again every term lies in \(\mathcal C\). This proves associativity. The vacuum supplies the unit. The subspace \(\mathcal C\) is homogeneous, and its degree-zero part is zero by CFT type. Consequently \(R_0=k\).

Strong generation implies that \(R\) is generated as an algebra by the images of \(S\): a strong word containing a mode \(-r\) with \(r\ge2\) is zero in the quotient, using the ideal property for any preceding \((-1)\)-modes. A word using only \((-1)\)-modes becomes a product of generator classes. These arguments apply to the actual reduction and use its divided translations; they do not identify the full quotient with the potentially smaller characteristic-\(p\) span using only mode \(-2\).

## Descend the generic nilpotence relation

The characteristic-zero form \(V_K\) has a finite-dimensional quotient by \(\mathcal C(V_K)\). Indeed, mode closure and scalar extension give

\[
\mathcal C(V_K)\otimes_K\mathbb C
=\mathcal C(V),
\]

and in characteristic zero this is the usual \(C_2(V)\). Equality can be checked in each weight, where all spaces are finite dimensional and all relevant modes have bounded indices. Thus the usual \(C_2\)-cofiniteness of the original VOA descends to the fixed field \(K\); no extra field extension is needed.

The quotient is nonnegatively graded and finite dimensional. Every positive-weight class is nilpotent. Fix \(s\ne\omega\) of weight \(h\), and choose \(q=q_s\) so that its class has \(q\)-th power zero. Homogeneity gives a finite relation

\[
s_{-1}^{\,q}\mathbf1
=\sum_\ell b_\ell
(u^\ell)_{-r_\ell}v^\ell,
\qquad
b_\ell\in K,\quad r_\ell\ge2,
\tag{7}
\]

with \(u^\ell,v^\ell\) homogeneous strong words in the original generating set. To obtain this form, first choose a finite homogeneous \(\mathcal C\)-expression, then expand its two inputs as finite homogeneous strong-word combinations. The weight identity is

\[
\operatorname{wt}(u^\ell)+
\operatorname{wt}(v^\ell)+r_\ell-1=qh.
\tag{8}
\]

There are only finitely many such relations, one for each nonconformal strong generator.

## Rescale the relation

Let \(e(w)\) be the sum of the weights of the nonconformal generator occurrences in a strong word \(w\), as in the local-model proof. Then

\[
\widetilde w=p^{Ne(w)}w,
\qquad e(w)\le\operatorname{wt}(w).
\]

Rescaling (7) therefore gives the exact identity in \(V_K\)

\[
\widetilde s_{-1}^{\,q}\mathbf1
=\sum_\ell
b_\ell p^{N(qh-e(u^\ell)-e(v^\ell))}
(\widetilde u^\ell)_{-r_\ell}
\widetilde v^\ell.
\tag{9}
\]

By (8),

\[
qh-e(u^\ell)-e(v^\ell)
\ge r_\ell-1\ge1.
\tag{10}
\]

Every coefficient in the finite collection (9) consequently has valuation tending to \(+\infty\) with \(N\). Choose the same \(N\) large enough for the already proved local-model closure conditions and for

\[
b_\ell p^{N(qh-e(u^\ell)-e(v^\ell))}
\in p^M A
\]

in every relation. Ramification causes no difficulty: \(v(p)>0\), and the required target is \(Mv(p)\), not merely one uniformizer valuation. Every rescaled input in (9) lies in \(V_A\), and full mode closure has already been proved for that model. Thus (9) proves (1).

## Finite generation over the conformal class

Let \(x_1,\ldots,x_t\) be the nonconformal generator classes in \(R\). Their relations \(x_i^{q_i}=0\), together with generation by \(x_i\) and \(\overline\omega\), show that the finitely many monomials

\[
x_1^{a_1}\cdots x_t^{a_t},
\qquad 0\le a_i<q_i,
\]

span \(R\) over \(k[\overline\omega]\). Hence \(\dim R\le1\).

The ideal \(J=(x_1,\ldots,x_t)\) is nilpotent: every monomial of total degree greater than \(\sum_i(q_i-1)\) contains a vanishing generator power. Therefore

\[
R_{\mathrm{red}}\cong(R/J)_{\mathrm{red}}.
\]

The graded algebra \(R/J\) is generated by the conformal class alone, so it is \(k[t]/I\), with \(\deg t=2\) and \(I\) a proper homogeneous ideal. Such an ideal is zero or \((t^a)\) for some \(a\ge1\). Its reduction is respectively \(k[t]\) or \(k\), proving (3).

## Scope

This is a positive use of the original VOA's \(C_2\)-cofiniteness beyond finite strong generation. It arranges nilpotence of every rescaled nonconformal generator in the full modular quotient and confines its reduced support to the conformal class.

The rescaling does not treat the generic nilpotence relation for \(\omega\), because its left side is deliberately unscaled. There is then no positive exponent corresponding to (10), so clearing that relation is not supplied by this argument. Special-fibre \(C_2\)-cofiniteness, perfectness, and an arithmetic trace or rank congruence remain unproved. In particular, (3) is a statement about the full quotient with all modes \(-r\), \(r\ge2\); it must not be silently strengthened to the characteristic-\(p\) quotient using only \(-2\).
