# Ramified charge source growth

Research date: 2026-10-27, continuing from synchronized commit `3e3b2d6`. The [entry](../ENTRY.md) and current next step were read in full. The finite-seed order with finite ordinary \(C_2\) in the [ramified construction](ramified-finite-seed-coordinate-obstruction.md) has an unbounded original dual-pairing conductor. The same explicit poles remain after taking its least full coordinate hull. This follows from exact one-dimensional charge-ground lattices; no projection to the Virasoro summand or change of the invariant form is used.

The charge-ground components of the two primal orders are equal. Thus the calculation separates the unbounded dual conductor from the still unresolved boundedness of the relative quotient \(H/M\).

## Actual finite seed

Retain the DVR and target of the companion construction:

\[
R=\mathbb Z_3[\varpi],\qquad \varpi^6=3,\qquad
F=\mathbb Q_3(\varpi),\qquad
\Lambda=E_8^{\oplus3}.
\tag{1}
\]

Let \(L\) be the accepted normalized self-dual standard lattice order in \(V_{\Lambda,F}\), with its original conformal vector \(\omega\) and invariant form \(B\). Choose the finite integral strong generators in the companion construction to be charge homogeneous:

\[
\omega,x_1,\ldots,x_t,\qquad
\operatorname{wt}(x_i)=h_i>0,\qquad
\operatorname{ch}(x_i)=\gamma_i\in\Lambda.
\tag{2}
\]

Fix a root \(\alpha\in\Lambda\), so \((\alpha,\alpha)=2\), and include \(e^\alpha,e^{-\alpha}\) among the \(x_i\). Adding these two integral states preserves finiteness of the chosen strong generating set and all conclusions of the companion construction. Their weights are one. No claim that the root fields alone strongly generate the entire integral order is needed.

Use the actual rescaled strong span and its least full coordinate hull:

\[
\begin{aligned}
M&=\operatorname{span}_R
\{\text{negative-mode words in }\omega,
\varpi^{h_1}x_1,\ldots,\varpi^{h_t}x_t\},\\
H&=H(M).
\end{aligned}
\tag{3}
\]

The companion proves that \(M\) is mode closed, positive-coordinate stable, Hasse stable, and integrally \(C_2\)-cofinite, whereas \(H\) has an infinite special-fiber full \(C_2\)-quotient. Both are actual graded orders satisfying

\[
M\subseteq H\subseteq L.
\tag{4}
\]

Only the literal construction (2)–(4) is needed for the source calculation below.

## Charge cost

Set

\[
\ell_\alpha(\gamma)=\frac{(\gamma,\alpha)}2.
\tag{5}
\]

The standard charge grading has minimum weight \((\gamma,\gamma)/2\) in charge \(\gamma\). Cauchy's inequality therefore gives, for every seed in (2),

\[
|\ell_\alpha(\gamma_i)|
\le \sqrt{\frac{(\gamma_i,\gamma_i)}2}
\le\sqrt{h_i}\le h_i.
\tag{6}
\]

The last inequality uses the positive integer weight. The functional in (5) may take half-integral values; its value on \(n\alpha\) is exactly \(n\).

An actual word in the unscaled seeds has cost

\[
e(w)=\sum_i h_i\,
\#\{\text{occurrences of }x_i\text{ in }w\}.
\tag{7}
\]

Occurrences of \(\mathbf1\) and \(\omega\) have cost zero. Allow arbitrary integer modes, the supplied coordinate distributions, and conformal-grade projections in the word. Modes add charge; the conformal coordinate operations preserve charge. Replacing every \(x_i\) by \(\varpi^{h_i}x_i\) multiplies the evaluated word by exactly \(\varpi^{e(w)}\). Since the unscaled seeds and all operations preserve \(L\), every original evaluated word belongs to \(L\).

For a charge-homogeneous word of charge \(\gamma\), (6) and the triangle inequality imply

\[
e(w)\ge |\ell_\alpha(\gamma)|.
\tag{8}
\]

The least full hull \(H\) is spanned by these rescaled actual words: equivalently, one may use its accepted negative-coordinate orbit-span description and expand each original \(M\)-state into strong words. All sums are finite for each state. Thus, with subscripts denoting conformal weight and charge,

\[
\boxed{
M_{h,\gamma}\subseteq H_{h,\gamma}
\subseteq
\varpi^{\lceil|\ell_\alpha(\gamma)|\rceil}L_{h,\gamma}.
}
\tag{9}
\]

This is an actual lattice inclusion, including every intermediate mode and every coordinate coefficient. Cancellation between word expressions cannot decrease the indicated common \(\varpi\)-divisibility in \(L_{h,\gamma}\). Charge-homogeneous generators and charge-preserving operations also show that both orders split as direct sums of their charge components.

## Exact charge ground

The ground of charge \(n\alpha\) has weight \(n^2\), and its standard lattice is

\[
L_{n^2,n\alpha}=R e^{n\alpha}.
\tag{10}
\]

For \(n\ge1\), the actual lattice operator product gives

\[
Y(e^\alpha,z)e^{(n-1)\alpha}
=\varepsilon_n z^{2(n-1)}
S_\alpha(z)e^{n\alpha},
\qquad \varepsilon_n\in\{1,-1\},
\qquad S_\alpha(0)=1.
\tag{11}
\]

Taking its lowest Laurent coefficient and inducting from the seed \(\varpi e^\alpha\in M\) gives the literal strong-word relation

\[
(\varpi e^\alpha)_{-2n+1}
\bigl(\varpi^{n-1}e^{(n-1)\alpha}\bigr)
=\varepsilon_n\varpi^n e^{n\alpha}\in M.
\tag{12}
\]

The same argument uses \(-\alpha\). The charge bound (9), (10), and (12) now give exact equality:

\[
\boxed{
M_{n^2,\pm n\alpha}
=H_{n^2,\pm n\alpha}
=\varpi^nR e^{\pm n\alpha}
\qquad(n\ge1).
}
\tag{13}
\]

The equality concerns the individual charge-ground lines, not the whole conformal grade \(n^2\).

## Original dual and source

The original normalized form pairs distinct charges only when their sum is zero, and

\[
B(e^{n\alpha},e^{-n\alpha})=\epsilon_n\in R^\times.
\tag{14}
\]

There are no oscillator states of charge \(\pm n\alpha\) at weight \(n^2\). Consequently (13) determines exact lines in the full graded duals, including their pairing against every other state of that conformal grade:

\[
\boxed{
(M_{n^2})^\#\cap F e^{\pm n\alpha}
=(H_{n^2})^\#\cap F e^{\pm n\alpha}
=\varpi^{-n}R e^{\pm n\alpha}.
}
\tag{15}
\]

In particular, the same original rational vectors

\[
u_n=\varpi^{-n}e^{n\alpha},\qquad
v_n=\varpi^{-n}e^{-n\alpha}
\tag{16}
\]

are actual old-dual and new-dual inputs. Their unprojected return is

\[
\boxed{
B(u_n,v_n)=\epsilon_n\varpi^{-2n}.
}
\tag{17}
\]

Define the original full dual-pairing module and grade conductor by

\[
\begin{aligned}
\mathfrak i(X)&=\operatorname{span}_R B(X^\#,X^\#)\subseteq F,\\
\delta_h(X)&=\min\{d\ge0:\varpi^d(X_h)^\#\subseteq X_h\}.
\end{aligned}
\tag{18}
\]

The increasing poles in (17) prove

\[
\boxed{
\mathfrak i(M)=\mathfrak i(H)=F,
\qquad
\delta_{n^2}(M)\ge2n,
\qquad
\delta_{n^2}(H)\ge2n.
}
\tag{19}
\]

The equality with \(F\) is an equality of \(R\)-submodules: every element of the fraction field has finite valuation, and the module contains \(\varpi^{-2n}R\) for every \(n\). No uniform exponent clears either dual into its primal order. Thus ordinary integral \(C_2\)-cofiniteness of \(M\), even with finite strong generation and the supplied positive coaction, does not give the uniform dual bound used in a bounded saturation certificate.

The canonical coevaluation remains the original rational tensor. In weight \(h=n^2\), the two charge-ground lines form an orthogonal block, whose coevaluation summand is

\[
C_h^{(\pm n\alpha)}
=\epsilon_n^{-1}
\bigl(e^{n\alpha}\otimes e^{-n\alpha}
+e^{-n\alpha}\otimes e^{n\alpha}\bigr).
\tag{20}
\]

In either primal basis \(\varpi^ne^{n\alpha},\varpi^ne^{-n\alpha}\), its nonzero coefficients have valuation \(-2n\). The charge decomposition is an integral direct sum, so terms in other charge blocks cannot cancel these tensor coefficients. The clearing cost in the two primal factors is therefore exactly \(2n\) on this block and at least \(2n\) for the full \(C_h\), in agreement with the [canonical source formula](residual-divided-product-quotient.md#pairing-and-original-source).

For any fixed nonzero original scalar \(\xi\in F\), choosing \(2n>v_\varpi(\xi)\) makes \(\xi B(u_n,v_n)\) nonintegral and makes \(\xi C_{n^2}\) fail membership in both \(M_{n^2}^{\otimes2}\) and \(H_{n^2}^{\otimes2}\). The scalar \(\xi\), form \(B\), and rational tensor have not been changed.

## Relative hull distinction

Strong spanning gives the separate grade estimate

\[
\varpi^hL_h\subseteq M_h\subseteq H_h\subseteq L_h.
\tag{21}
\]

Indeed, every unscaled negative-mode strong word of weight \(h\) has cost at most \(h\), so multiplication by \(\varpi^h\) puts that word in the rescaled span. Hence \(\varpi^hH_h\subseteq M_h\) in every individual grade.

Neither (19) nor (21) decides whether one exponent works for all the inclusions \(\varpi^dH_h\subseteq M_h\). In fact, (13) shows that the particular charge-ground components used to prove (19) have zero relative quotient \(H/M\). Their dual conductor grows because both primal ground lines are small in the fixed self-dual \(L\), not because coordinate closure enlarges those lines. A claim that \(H/M\) is unbounded would require a different state calculation. The [residual bottom consequence](model-residual-bottom-counterexample.md) instead uses these same exact dual and primal lines to construct actual residual submodules with unbounded bottom weights.

The good containing order \(L\) remains available. The result is an exact obstruction for the original source on the specified finite-seed model and its least coordinate hull, not a failure of existence of a good model for this target or a counterexample to Lin–Pei.

## Author check

The proof uses the exact charge-ground OPE coefficient (12), the one-dimensional standard charge ground, and charge orthogonality for the unchanged invariant form. The cost estimate includes arbitrary actual mode trees and the full coordinate action. No computation on a bounded list of grades, projection to a conformal component, uniform replacement of (21), or recheck of the accepted lattice cofiniteness theorem is used.
