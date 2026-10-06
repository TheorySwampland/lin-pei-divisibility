# Even defect one with bounded unimodular component

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this result. The Markdown style skill is applied. This note proves the ordinary even order-eight residue under an actual exchanged-factor hypothesis and a rank bound on an actual orthogonal decomposition of its fourvolution lattice \(J\). The new input is a universal modulo-two degree bound for each nonzero lattice coset theta series.

## Result

Let \(L\) be positive definite even unimodular of rank \(24n\), with \(n\) a positive odd integer. Let \(\nu\in O(L)\) have order eight, and let

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in(L^\nu)\otimes\mathbb Q,
\]

have actual order eight and type zero, with \(\widehat\nu\) a standard lift. Put

\[
K=L^\nu\ne0,\quad N=L\cap\ker(\nu+1),\quad
r=\operatorname{rank}K,\quad F=L^{\nu^2},\quad Q=L^{\nu^4}.
\]

Assume that \(K\) and \(N\) both have full bilinear pairing content eight, that

\[
e=\log_2|Q^*/Q|-4r=0,
\]

that the scalar fourth-twisted defect is \(D_4=1\), and that \(K/\sqrt8\) is even. These are the complete hypotheses of the [ordinary even residue theorem](order-eight-even-fourth-residue.md). They give \(F=2P_F\), with \(P_F\) even unimodular, and an induced involution \(\sigma\) on \(P_F\).

Assume additionally the global isometry

\[
(P_F,\sigma)\cong(P_0\perp P_0,\mathrm{swap}),
\tag{1}
\]

where \(P_0\) is positive definite even unimodular of rank \(r\). Set

\[
A=L\cap\ker(\nu^2+1),\qquad
J=A+2A^*,\qquad m=n-r/4.
\]

The established structure makes \(J\) even unimodular of rank \(24m\), with \(\iota=\nu|_J\) satisfying \(\iota^2=-1\); \(m\) is positive odd and \(r<12m\).

Suppose that \(J\) has an actual orthogonal decomposition

\[
J=J_1\perp\cdots\perp J_\ell,\qquad
d_i=\operatorname{rank}J_i>0,\qquad
d_{\max}=\max_i d_i,
\tag{2}
\]

where each \(J_i\) is even unimodular, and that

\[
\boxed{r+d_{\max}<24m.}
\tag{3}
\]

Then the actual canonical orbifold satisfies

\[
\boxed{12\mid\dim\left(V_L^{\operatorname{orb}(g)}\right)_n.}
\tag{4}
\]

In particular, (3) holds whenever \(d_{\max}\le12m\), half the rank of \(J\). The decomposition in (2) need not be preserved by \(\iota\), and the actual finite coupling need not respect it.

## Integral coset polynomial

Use the established weight-two forms

\[
B(\tau)=\vartheta_2(2\tau)^4/16,\qquad
C(\tau)=\vartheta_3(2\tau)^4-8B(\tau),
\]

with \(B=q+O(q^3)\) odd in \(q\), and \(C=1+O(q^2)\) even in \(q\), where \(q=e^{2\pi i\tau}\). Both are integral, and \(C\equiv1\pmod8\).

Let \(X\) be positive definite even unimodular of rank \(d=8k>0\). For \(a\in X/2X\), put

\[
\theta^X_a(\tau)=\sum_{x\in a+2X}q^{x^2/2},
\qquad q_X(a)=a^2/2\pmod2.
\]

The [coset modularity argument](niemeier-coset-parity.md#scalar-modularity) applies in this rank as well: the components \(\theta^X_a(\tau/2)\) for \(\sqrt2X\) have \(T\)-eigenvalue \((-1)^{q_X(a)}\) and finite Fourier \(S\)-transform with factor \(2^{-d/2}\). Their signature phase is \((-i)^{d/2}=1\). Thus \(\Gamma(2)\) acts trivially, rescaling gives \(\theta^X_a\in M_{d/2}(\Gamma_0(4))\), and the theta transformations give holomorphy at every cusp.

The \(2k+1\) monomials

\[
C^{2k-j}B^j,\qquad 0\le j\le2k,
\tag{5}
\]

form a basis. Their leading terms are \(q^j\). Since \([\mathrm{SL}_2(\mathbb Z):\Gamma_0(4)]=6\), the valence bound says that a nonzero holomorphic form of weight \(4k\) has order at infinity at most \(2k\). Subtracting a combination of (5) to cancel degrees zero through \(2k\) proves spanning.

Successive extraction of leading coefficients also proves a saturation statement: an integral \(q\)-series in this space has integral coefficients in (5), and coefficientwise divisibility by any integer is equivalent to divisibility of all those basis coefficients. In particular, a congruence at fixed weight may be read as a homogeneous polynomial congruence in \(C,B\).

For \(a\ne0\), antipodal pairing makes \(\theta^X_a/2\) integral, with zero constant term, and only indices \(j\equiv q_X(a)\pmod2\) occur in (5). For the zero class, \(\theta^X_0=\Theta_X(4\tau)\in1+2q\mathbb Z[[q]]\). Since \(C^{2k}\equiv1\pmod2\), saturation gives

\[
\boxed{\theta^X_0\equiv C^{2k}\pmod2}
\tag{6}
\]

as a polynomial congruence in the fixed weight-\(4k\) basis.

## Universal cusp degree bound

For \(a\ne0\), write \(\beta_a=\theta^X_a/2\). Direct Poisson summation for \(2X\) gives

\[
\mathcal R_a(\tau):=2^{d+1}(\beta_a|_{d/2}S)(\tau)
=\sum_{y\in X}(-1)^{(a,y)}
q'^{\,y^2/2}
\in1+2q'\mathbb Z[[q']],
\qquad q'=e^{2\pi i\tau/4}.
\tag{7}
\]

The factor \(2^{-d}\) is the reciprocal covolume of \(2X\), its dual is \(X/2\), and the extra factor two in (7) comes from \(\beta_a\). The constant is one; every nonzero vector is paired with its antipode with the same sign.

Set \(K_0=C^2-64B^2\), \(C'=C(\tau/4)\), \(B'=B(\tau/4)\), and

\[
W=C'-8B',\qquad V=C'+24B',\qquad
z=\frac{B'(C'+8B')}{W^2}.
\]

The exact [cusp transformations](order-eight-even-rank-eight.md#integral-basis-at-the-cusp) are

\[
C|_2S=-V/8,\qquad B|_2S=-W/64,\qquad
K_0|_4S=B'(C'+8B').
\tag{8}
\]

The series \(W,V\) are integral units congruent to one modulo eight, and \(z=q'+O(q'^2)\) has integral compositional inverse.

If \(q_X(a)=0\), use the integral basis

\[
\beta_a=\sum_{j=1}^{k}c_jB^{2j}K_0^{k-j}.
\]

The transition from (5) is unit triangular, with off-diagonal coefficients divisible by \(64\). Equations (7)–(8) give

\[
\frac{\mathcal R_a}{W^{2k}}
=\sum_{t=0}^{k-1}d_tz^t,\qquad
d_t=2^{12t-4k+1}c_{k-t}.
\tag{9}
\]

The coefficients \(d_t\) are initially rational. The integral unit division and integral coordinate inversion, applied to (7), prove \(d_0=1\) and \(d_t\in2\mathbb Z\) for \(t>0\). At \(t=0\), (9) forces \(c_k=2^{4k-1}\), which is even. For \(t>0\), an odd \(c_{k-t}\) is possible only if \(12t-4k+1\ge1\), equivalently \(t\ge\lceil k/3\rceil\). Consequently the modulo-two \(B\)-degree is at most \(2\lfloor2k/3\rfloor\).

If \(q_X(a)=1\), use instead

\[
\beta_a=\sum_{j=0}^{k-1}c_jCB^{2j+1}K_0^{k-1-j}.
\]

The corresponding computation is

\[
\frac{\mathcal R_a}{VW^{2k-1}}
=\sum_{t=0}^{k-1}d_tz^t,\qquad
d_t=2^{12t-4k+4}c_{k-1-t}.
\tag{10}
\]

Again \(d_0=1\) and \(d_t\) is even for \(t>0\). The constant gives \(c_{k-1}=2^{4k-4}\), which is even when \(k>1\). For positive \(t\), an odd original coefficient requires \(12t-4k+4\ge1\). Since \(k,t\) are integers, this is again \(t\ge\lceil k/3\rceil\). The resulting degree bound is \(2\lfloor2k/3\rfloor-1\) for \(k>1\). When \(k=1\), the constant-index exception gives \(\beta_a=CB\), of degree one.

Modulo two, \(K_0\equiv C^2\), so these are degree bounds in the original homogeneous basis. In both parities, including the exceptional rank-eight case,

\[
\boxed{\deg_B\left(\theta^X_a/2\bmod2\right)
\le\left\lfloor\frac d6\right\rfloor\qquad(a\ne0).}
\tag{11}
\]

The zero polynomial satisfies every stated upper bound. No fourvolution or lattice decomposition is used in this single-coset lemma.

## Component filtration

The actual equivariant coupling supplied by the ordinary residue and (1) has

\[
J/2J=E_1\perp E_2\perp H,\qquad
f:(P_0/2P_0)^2\xrightarrow{\sim}E_1\perp E_2,
\]

and exact dual graph

\[
Q^*=\{(x/2,y/2):x\in P_0^2,\ y\in J,\ \bar y=f(\bar x)\}.
\]

The [general exchanged-factor reduction](../msg/2026-10-06-dyadic-general-swap-weighted-gate.md) defines the integral weighted form

\[
\beta=\frac14\sum_{a\ne0}
\theta^{P_0}_a\,\vartheta_{J,f(a,0)}
=\sum_{a\ne0}\frac{\theta^{P_0}_a}{2}
\frac{\vartheta_{J,f(a,0)}}2.
\tag{12}
\]

It has weight \(r/2+12m\), positive even exponent support, and an integral homogeneous expansion

\[
\beta=\sum_{\substack{2\le j\le r/4+6m\\j\ {\rm even}}}
b_j C^{r/4+6m-j}B^j.
\]

The frozen reduction proves

\[
\mathcal D:=\operatorname{CT}\!
\left[\eta^{-24m}(\Theta_{Q^*}-\Theta_J)\right]\in8\mathbb Z,
\qquad
\mathcal D/8\equiv b_{4m}\pmod2.
\tag{13}
\]

It uses weighted fourvolution orbits for the two nonzero factor labels and \(r<12m\) to eliminate the pure critical contribution. No uniformity among nonzero coset theta series is assumed.

For a fixed \(a\ne0\), decompose its full label \(f(a,0)\) as \((a_1,\ldots,a_\ell)\) under (2). At least one \(a_i\) is nonzero because \(f\) is injective. If exactly \(s\) are nonzero, the exact factorization is

\[
\frac{\vartheta_{J,f(a,0)}}2
=2^{s-1}
\prod_{a_i\ne0}\frac{\theta^{J_i}_{a_i}}2
\prod_{a_i=0}\theta^{J_i}_0.
\tag{14}
\]

For \(s\ge2\), this is zero modulo two, also in the integral homogeneous basis. For \(s=1\), with nonzero component in \(J_i\), equations (6) and (11) show that the corresponding term of (12) has \(B\)-degree at most

\[
\left\lfloor\frac r6\right\rfloor
+\left\lfloor\frac{d_i}6\right\rfloor
\le\frac{r+d_{\max}}6<4m.
\tag{15}
\]

All zero components contribute only powers of \(C\) modulo two. Every term has the same total homogeneous degree \(r/4+6m\), so the component calculation proves \(b_{4m}\equiv0\pmod2\). Equation (13) gives \(16\mid\mathcal D\).

Only the orthogonal theta factorization uses (2). In particular no invariance of the individual components under \(\iota\), and no compatibility of their labels with \(E_1,E_2,H\), was required.

## Return to the actual orbifold

Let \(L_c\) be the [completed companion](order-eight-even-companion.md). It retains \(Q,A,J\), the fixed shift, and the hypotheses of the ordinary residue theorem. For an ordinary even unimodular lattice \(X\) of rank \(24\ell\), write \(C_X=\operatorname{CT}(E_2\Theta_X/\eta^{24\ell})\). Each \(C_X\) is divisible by \(24\).

The [exact dual-theta identity](../msg/2026-10-06-arithmetic-even-dual-theta-gate.md) gives \(C_{L_c}+C_J\equiv-\mathcal D\pmod{16}\). Thus \(16\mid\mathcal D\) implies \(48\mid C_{L_c}+C_J\). The ordinary residue theorem applied to the actual companion implies \(12\mid\dim(V_{L_c}^{\operatorname{orb}(g_c)})_n\). The completed-companion comparison gives equality of the two critical dimensions modulo twelve. This proves (4) for the original orbifold.

The strict inequality \(r<12m\) used above follows from the two rank-\(r\) finite factors in \(J/2J\): \(r\le12m\), while \(8\mid r\) and odd \(m\) exclude equality. Hence \(d_{\max}\le12m\) indeed implies (3).

## Niemeier consequence and scope

If \(J\) is an orthogonal sum of rank-twenty-four positive definite even unimodular lattices, including possible Leech factors, then \(d_{\max}=24\). For every actual odd \(m\ge3\), one has \(24\le12m\), so (4) holds for every positive even unimodular paired factor \(P_0\) allowed by the actual hypotheses. The remaining value \(m=1\) forces \(r=8\), because \(0<r<12\) and \(8\mid r\); the already proved [fixed-rank-eight theorem](order-eight-even-rank-eight.md) supplies (4) in that case. Consequently this Niemeier-component family is closed for every allowed \(m\), with that boundary case using the separate frozen theorem.

In particular, for \((P_F,\sigma)\cong(D_{16}^{+}\perp D_{16}^{+},\mathrm{swap})\), one has \(r=16\) and every allowed \(m\) is odd and at least three. The entire subfamily with \(J\) a sum of Niemeier lattices therefore satisfies the desired divisor. This conclusion holds for every actual finite coupling and every actual fourvolution meeting the hypotheses, irrespective of its action on the displayed components.

No decomposition of an arbitrary \(J\) or paired decomposition of an arbitrary \(P_F\) is asserted. The [unrestricted D16 cusp gate](../msg/geometry-d16-pair-cusp-gate-2026-10-06.md) remains a correct reduction; its extra singular parity is closed here only under the additional component bound.

## Review

The full candidate, frozen general reduction, and actual residue-to-companion chain were read before assembly. The [complete author read](../msg/geometry-component-degree-author-review-2026-10-06.md), [independent whole-file review](../msg/triangle-component-degree-whole-review-2026-10-06.md), and [research-lead review](../msg/root-component-degree-review-2026-10-06.md) passed all fifteen numbered formulas and the entire actual theorem without a mathematical correction. The [universal cusp-degree proof](../msg/duality-component-coset-degree-review-2026-10-06.md) passed its separate independent saved-file audit, and the [actual-scope review](../msg/nodal-component-degree-actual-scope-review-2026-10-06.md) verified the complete companion return and boundary case. The author read every saved review in full. Only this status paragraph changed after those gates; the theorem is now frozen for promotion within its stated scope.
