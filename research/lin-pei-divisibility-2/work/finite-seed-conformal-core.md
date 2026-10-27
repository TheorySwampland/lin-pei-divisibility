# Finite seed and conformal core

Research date: 2026-10-27, batch 43, starting from clean synchronized commit `de5b177`. The [entry](../ENTRY.md) and current next step were read in full. A controlled shrinking of finitely many nonconformal strong generators gives a decreasing family of actual normalized fully coordinate-stable orders. This family eventually lies in every supplied candidate model, with an exact finite valuation threshold. No charge grading or full neutral order is required.

The construction preserves the vacuum, original conformal state, and every rational canonical coevaluation. Its intersection is exactly the full conformal coordinate hull. That last statement gives a necessary source condition: a fixed tensor that remains integral in the shrinking primal lattices must already belong to the conformal core. In a grade with a proper rational conformal core, the original unprojected dual-pairing conductor grows under shrinking. Thus shrinking removes finite starting-hull constraints, but an actual subsequent model improvement is still necessary.

## Supplied actual order and finite seed

Let \(R\) be a DVR with fraction field \(F\) and uniformizer \(\pi\). Fix one actual graded normalized fully coordinate-stable order

\[
A\subset V_F,
\qquad A_0=R\mathbf1,
\qquad \omega\in A_2,
\tag{1}
\]

with finite free full conformal grades. Choose finitely many homogeneous positive-weight states

\[
x_1,\ldots,x_s\in A,
\qquad h_i=\operatorname{wt}(x_i)>0,
\tag{2}
\]

such that \(\omega,x_1,\ldots,x_s\) strongly generate the generic VOA. The previously constructed normalized coordinate hull supplies one possible \(A\); clearing finitely many denominators places a chosen generic strong generating family in it without changing generic generation. No integral strong generation of all of \(A\) is assumed.

Let

\[
W=\langle\mathbf1,\omega\rangle_{\mathrm{mode,coordinate}}
\subseteq A
\tag{3}
\]

be the smallest actual full coordinate hull of the original conformal state. It may have a proper generic fiber. Every normalized fully coordinate-stable model of the same target contains this same \(W\).

For each integer \(N\ge0\), define

\[
\boxed{
H_N=
\left\langle
\mathbf1,\omega,
\pi^{Nh_1}x_1,\ldots,\pi^{Nh_s}x_s
\right\rangle_{\mathrm{mode,coordinate}}.}
\tag{4}
\]

All operations in this definition are the actual operations of \(V_F\), including every supplied integral positive and negative coordinate distribution. The conformal vector is never rescaled.

If the starting-hull convention also requires the finite denominator and nonconformal nilpotence bounds from the [rescaled-generator construction](rescaled-strong-generator.md), start this family at an integer \(N\ge N_0\) satisfying those additional finite lower bounds. They remain valid when \(N\) increases. Removing finitely many initial values changes none of the cofinality or intersection conclusions below. This does not make an unscaled conformal primitive witness feasible by rescaling.

## All-height realization of the shrinking family

Since every displayed generator of (4) belongs to \(A\), actual closure gives

\[
W\subseteq H_{N+1}\subseteq H_N\subseteq A.
\tag{5}
\]

Each grade of \(H_N\) is a submodule of the finite free \(A_h\), hence is finite free. After inverting \(\pi\), its generators recover the finite generic strong generating family, so every grade has the full rational span. The vacuum normalization follows from (5), and the original \(\omega\) remains a member. Therefore every \(H_N\) is an actual normalized fully coordinate-stable order, with the same rational VOA and character as \(A\).

There is a useful exact description before any rewriting of state words. An actual word is a finite tree whose leaves are \(\mathbf1,\omega,x_1,\ldots,x_s\), whose binary operations are arbitrary integer modes, and whose unary operations are supplied coordinate distributions or conformal-grade projections. Its nonconformal cost is

\[
e(w)=\sum_{i=1}^{s}h_i\,\#\{\text{occurrences of }x_i\text{ in }w\}.
\tag{6}
\]

Replacing the leaves by those of (4) multiplies the entire word by exactly \(\pi^{Ne(w)}\), because all these operations are linear or bilinear. With \(P_d\) denoting the integral span of the original actual words of cost \(d\),

\[
\boxed{H_N=\sum_{d\ge0}\pi^{Nd}P_d,
\qquad P_0=W.}
\tag{7}
\]

The sum denotes finite sums of states. The \(P_d\) need not be independent, and a state can have expressions of different costs. Such relations do not affect (7). Every original word belongs to \(A\), so (7) immediately gives the uniform state inclusion

\[
\boxed{W\subseteq H_N\subseteq W+\pi^N A.}
\tag{8}
\]

The inequalities \(h_i\ge1\) are all that is needed for the second inclusion. This proof includes mixed products and arbitrary intermediate heights. It does not replace them by a finite internal mode cutoff.

One can package the construction into an actual parameter algebra: take the \(R[t]\)-span in \(A[t]\) of \(t^{e(w)}w\) for all these words. Products add costs and coordinates preserve them, so this span is closed under every actual mode and coordinate operation. Its image under the literal evaluation \(t\mapsto\pi^N\) is exactly \(H_N\). This is an image construction; no flatness or identification with an abstract tensor-product fiber is asserted.

## Exact finite threshold for a candidate model

Let \(L\subset V_F\) be any other actual normalized fully coordinate-stable order with the same vacuum and conformal state. For each finite seed define its content in the corresponding finite lattice grade by

\[
\nu_L(x_i)=\max\{d\in\mathbb Z:x_i\in\pi^dL_{h_i}\}.
\tag{9}
\]

It is the minimum valuation of the coefficients of \(x_i\) in any integral basis of \(L_{h_i}\). Thus it is determined by finite lattice data, independently of the basis. Put

\[
N_L=
\max\left(\{0\}\cup
\left\{\left\lceil\frac{-\nu_L(x_i)}{h_i}\right\rceil:1\le i\le s\right\}\right).
\tag{10}
\]

Then

\[
\boxed{H_N\subseteq L\quad\Longleftrightarrow\quad N\ge N_L.}
\tag{11}
\]

Necessity tests the generators in (4). For sufficiency, the finitely many inequalities \(Nh_i+\nu_L(x_i)\ge0\) put all of them in \(L\), and closure of \(L\) under the actual operations puts their entire hull there. The vacuum and \(\omega\) are already in \(L\). This is an exact finite certificate for an all-height containment; no infinite family of coefficient tests remains after the candidate model is supplied.

For finitely many candidate orders \(L_1,\ldots,L_r\), the common threshold is \(\max_jN_{L_j}\). Thus the same finite shrinking family eventually supplies a common starting hull for all of them. The statement also works after a specified finite valued scalar extension: measure the finitely many seed contents in the candidate order over that extension, and multiply the old exponents by its ramification index. This concerns actual containment of the base-changed hull; the separate behavior of old torsion and source conductors is not inferred from it.

In particular, for any property \(\mathcal P\) of actual models, existence can be written exactly as

\[
\boxed{
\exists L\text{ with }\mathcal P
\quad\Longleftrightarrow\quad
\exists N\ \exists L\supseteq H_N\text{ with }\mathcal P.}
\tag{12}
\]

Examples of \(\mathcal P\) are finite integral full \(C_2\), a specified pairing bound, or an actual unit mixed-field certificate. Equation (12) does not establish any of these properties, nor does it make a particular global selector successful. It shows precisely how an arbitrary finite starting-hull constraint can be removed while retaining the same actual target and conformal normalization.

## The exact conformal intersection

For each conformal grade, \(A_h/W_h\) is a finite \(R\)-module, though it need not be torsion. A finite module over a DVR has zero intersection of all its powers of the maximal ideal. Applying this to (8) gives

\[
\boxed{\bigcap_{N\ge0}(H_N)_h=W_h,
\qquad
\bigcap_{N\ge0}H_N=W.}
\tag{13}
\]

This uses only the elementary decomposition of a finite DVR module into a free part and finite torsion. No completeness assumption or passage through an infinite completed state space is used.

There is a version with additional fixed source states. Suppose finitely many homogeneous \(f_1,\ldots,f_r\in A\) must remain unscaled. Let

\[
C=\langle\mathbf1,\omega,f_1,\ldots,f_r\rangle_{\mathrm{mode,coordinate}}
\tag{14}
\]

and include these states in every generating set (4). The same proof gives

\[
C\subseteq H_N^{C}\subseteq C+\pi^N A,
\qquad
\bigcap_N H_N^{C}=C.
\tag{15}
\]

The finite threshold theorem now applies exactly to candidate models containing \(C\), equivalently containing the specified \(f_j\). Requiring extra unscaled source states therefore retains their full actual generated hull as a genuine model constraint. A fixed bad pin is not removed by rescaling unrelated generators.

## Fixed tensor and canonical source

Fix finitely many conformal grades \(h_1,\ldots,h_r\), and regard all tensor lattices below inside the same rational tensor product. Expansion of (8) gives

\[
\bigotimes_{j=1}^{r}(H_N)_{h_j}
\subseteq
\left(\bigotimes_{j=1}^{r}W_{h_j}\right)
+\pi^N\left(\bigotimes_{j=1}^{r}A_{h_j}\right).
\tag{16}
\]

Every term outside the first tensor product has at least one factor \(\pi^N\). The reverse inclusion of the conformal tensor lattice holds for every \(N\). Applying the same finite-module intersection argument,

\[
\boxed{
\bigcap_N\bigotimes_{j=1}^{r}(H_N)_{h_j}
=\bigotimes_{j=1}^{r}W_{h_j}.}
\tag{17}
\]

Consequently a fixed rational tensor, with a fixed original clearing scalar, cannot remain in these primal tensor lattices for arbitrarily large \(N\) unless that already-cleared tensor belongs to the conformal tensor lattice in (17). The same statement uses \(C\) in the framed construction (15). Applying a later state-product map can introduce cancellations; failure of tensor membership does not by itself decide the contracted selected scalar.

The canonical coevaluation itself is unchanged as a rational source. For the original nondegenerate invariant form on \(V_h\), write

\[
\operatorname{coev}_h
=\sum_i a_i\otimes a^i\in V_h\otimes_FV_h,
\qquad B(a_i,a^j)=\delta_i^j.
\tag{18}
\]

It is independent of the chosen rational basis, and hence of \(N\) and of the integral model. For every full lattice \(L_h\),

\[
\operatorname{coev}_h\in L_h\otimes_RL_h^\#.
\tag{19}
\]

Changing a primal basis changes its dual by the inverse transpose, so the two changes cancel exactly in (18). No additional scalar has been inserted into the original source.

If the required carrier has two primal factors, its arithmetic condition is different. For a fixed scalar \(\xi\in F^\times\), the Gram matrix in an integral basis gives the exact criterion

\[
\boxed{
\xi\operatorname{coev}_h\in L_h\otimes_RL_h
\quad\Longleftrightarrow\quad
\xi L_h^\#\subseteq L_h.}
\tag{20}
\]

Thus the least clearing valuation in that carrier is the actual grade pairing conductor. Preserving the rational tensor in (18) does not authorize replacing the original \(\xi\) by an extra power of \(\pi\) and then claiming the same source normalization.

Every fixed source state or anchor constructed only from \(\mathbf1,\omega\), modes and the supplied coordinate operations belongs to \(W\), so it remains literally unchanged in every \(H_N\). Its invariant norm and the scalar in any original return identity remain unchanged as well.

## Shrinking alone increases the original channel

Suppose that in one finite grade \(h\),

\[
F W_h\subsetneq V_h.
\tag{21}
\]

Choose a nonzero

\[
x\in A_h^\#\cap(FW_h)^\perp,
\qquad
y\in A_h^\#\text{ with }B(x,y)\ne0,
\qquad c=v_\pi B(x,y).
\tag{22}
\]

Such \(x\) exists because the original form is nondegenerate and the subspace in (21) is proper; scaling a rational vector puts it in \(A_h^\#\). The full lattice \(A_h^\#\) then supplies \(y\).

The Gram matrix of this one grade and its finite rational conformal-word span determine a choice of \(x,y,c\) by finite exact linear algebra. Thus the obstruction below has finite actual state data.

For \(z\in(H_N)_h\), write \(z=w+\pi^Na\) using (8). Then

\[
B(\pi^{-N}x,z)=B(x,a)\in R,
\tag{23}
\]

while \(B(x,w)=0\). Therefore \(\pi^{-N}x\in(H_N)_h^\#\). Since \(H_N\subseteq A\), also \(y\in(H_N)_h^\#\). Their actual unprojected pairing is

\[
\boxed{
B(\pi^{-N}x,y)=\pi^{-N}B(x,y),
\qquad
\delta_h(H_N)\ge\max\{0,N-c\}.}
\tag{24}
\]

Here \(\delta_h\) is the largest pairing Smith exponent. This is a pole in the original dual-pairing channel, with both inputs in the actual new dual lattice. It occurs in one fixed conformal grade; it is not produced by a rational projector or a varying-height estimate. If the orthogonal complement in (22) contains two vectors pairing nontrivially, both may be divided by \(\pi^N\), giving the stronger lower bound \(2N-c\).

In the notation of the [original dual-product return theorem](dual-product-return-collapse.md), (24) gives

\[
\mathfrak i(H_N)
\supseteq\pi^{-N}B(x,y)R.
\tag{25}
\]

Any fixed conformal anchor from that theorem stays in \(W\) with the same norm, so its stated fixed-channel comparison applies with no new anchor scaling. At a unit anchor the fixed positive-output ideal has exactly the same growth obstruction. Equations (20), (24) also quantify why a fixed two-primal clearing scalar cannot survive indefinitely in this grade.

Explicitly, for an original fixed nonzero scalar \(\xi\), the inequality \(N>v_\pi(\xi)+c\) makes \(\xi B(\pi^{-N}x,y)\) nonintegral. It therefore excludes both \(\xi(H_N)_h^\#\subseteq(H_N)_h\) and \(\xi\operatorname{coev}_h\in(H_N)_h\otimes_R(H_N)_h\). The scalar \(\xi\) itself has not been changed.

## Consequence for the positive model task

The [unrestricted pinned wild example](unrestricted-wild-global-selector.md) shows why keeping an arbitrary finite starting hull fixed can obstruct the proposed cofinite selection. Equations (4), (11) give an actual way to release that finite constraint: a single decreasing family of finite-generator hulls eventually lies in any supplied good model, while preserving the original target, vacuum and conformal state. This works without conserved scalar charges and without constructing integral neutral projectors.

The finite certificate in (11) certifies containment once a candidate model is supplied; it does not construct that good candidate from generic rationality. The intersection theorem identifies exactly which unscaled source constraints remain. The original rational coevaluation is unchanged, but its integral carrier and pairing conductor must be checked in the chosen final model. In particular (24) prevents treating seed shrinking itself as a conductor improvement.

A positive universal argument must therefore combine this freedom to replace the finite starting hull with an actual model construction or a uniform mixed-product certificate. The existing finite primitive-witness rescaling and mixed-field mechanisms retain their separate full-coordinate and unit-normalization requirements. No new cofinite or bounded-conductor model is asserted for every target, and the universal Lin–Pei proposition remains unresolved.
