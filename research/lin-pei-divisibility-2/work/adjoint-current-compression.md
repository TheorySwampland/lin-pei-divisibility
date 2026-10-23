# Adjoint compression and the odd quasiprimary remainder

Research date: 2026-10-23. The entry was reread in full for the continuation from `9e0a74f`. This note strengthens [finite current compression](finite-current-compression.md) using the invariant bilinear form. A physical finite representative of a conformal derivation already has a weight-one component with exactly the required scalar anomaly after Möbius decomposition. All even quasiprimary components may then be removed on the tested grades. Consequently, an outer derivation requires representative weight at least \(2N-2s+3\) through grade \(N\), strengthening the earlier slope-one obstruction. This is an author deduction; it does not establish a selected representative meeting the lifting bound.

## Setting

Let \(H=\bigoplus_{n\ge0}H_n\) be a self-contragredient VOA with finite-dimensional grades and nondegenerate invariant bilinear form \(\beta\). Write \(T=L_{-1}\), and use an asterisk for the adjoint relative to \(\beta\). The restriction of \(\beta\) to every \(H_n\) is nondegenerate because \(L_0\) is self-adjoint.

Let \(E\) be a conformal derivation whose infinitesimal action on the form is the scalar \(\chi\):

\[
\beta(Ex,y)+\beta(x,Ey)=\chi\beta(x,y),
\qquad E+E^*=\chi\,\operatorname{id}.
\tag{1}
\]

For a simple self-contragredient \(H\), uniqueness of the invariant form gives this property for every conformal derivation. For the canonical torus derivation \(E_\phi\) in [the joint-charge note](joint-current-charge.md#canonical-charge-torus), the convention there is \(\chi=-\phi(a)\). The argument permits \(\chi=0\).

Suppose a finite state \(f\in H_{\le W}\), \(W\ge1\), physically represents \(E\) through grade \(N\):

\[
o(f)|_{H_{\le N}}=E|_{H_{\le N}}.
\tag{2}
\]

This is equality of actual operators on the stated grades. A higher Zhu congruence alone is not the premise.

Since \(E1=0\), equality on the vacuum makes the weight-zero component of \(f\) zero. The finite Möbius decomposition then gives

\[
A:=o(f)=u_0+\sum_{j=2}^{W}A_j,
\qquad A_j=o(q_j),\quad q_j\in H_j,\quad L_1q_j=0.
\tag{3}
\]

Components that are zero as operators may be omitted.

## The current component already has the correct anomaly

Invariant-form adjoints give

\[
A_j^*=(-1)^jA_j,
\qquad
u_0^*=-u_0-(L_1u)_{-1}.
\tag{4}
\]

The first formula uses quasiprimary states. The second allows an arbitrary \(L_1u\in H_0\), so no scalar-anomaly assumption is built into (3).

Because both sides of (2) preserve each grade, nondegeneracy of the restricted forms also gives

\[
A^*|_{H_{\le N}}=E^*|_{H_{\le N}}.
\tag{5}
\]

Apply (5) to the vacuum. Every positive-weight zero mode annihilates \(1\), while \((L_1u)_{-1}1=L_1u\). Equations (1) and (4) therefore imply the exact state identity

\[
\boxed{\qquad L_1u=-\chi1.\qquad}
\tag{6}
\]

Thus the current component is conformal:

\[
u_0\omega=-\tfrac12T^2L_1u=0,
\qquad u_0+u_0^*=\chi\,\operatorname{id}.
\tag{7}
\]

The current \(u\) has the same form character as \(E\). In the anomalous torus setting this does not yet identify \(u_0\) with \(E\), and does not imply that \(u_0\) has real or integral spectrum.

## Removing the even component

Adding the adjoint of (3) to (3) gives

\[
A+A^*=-(L_1u)_{-1}
+2\sum_{\substack{2\le j\le W\\j\ \mathrm{even}}}A_j.
\tag{8}
\]

On \(H_{\le N}\), the left side is \(\chi\operatorname{id}\). Equation (6) makes the first term on the right exactly \(\chi\operatorname{id}\), on all of \(H\). Hence

\[
\sum_{\substack{2\le j\le W\\j\ \mathrm{even}}}A_j
\Big|_{H_{\le N}}=0.
\tag{9}
\]

Consequently the finite state

\[
f_{\mathrm{odd}}=
u+\sum_{\substack{3\le j\le W\\j\ \mathrm{odd}}}q_j
\tag{10}
\]

still represents \(E\) through grade \(N\), with the same weight bound \(W\). Its remaining error relative to \(E\) is represented entirely by odd quasiprimary zero modes. The individual even operators need not vanish globally; only their sum is being removed on the truncation where (2) holds.

If a conformal torus commutes with \(E\), one can first project \(f\) to torus weight zero. This preserves (2) and \(W\), and the Möbius decomposition respects that projection because the torus commutes with the Virasoro modes. The current \(u\) and all retained \(q_j\) may therefore be chosen torus-invariant. This supplies no additional spectral property of \(u_0\).

## A stronger finite lifting threshold

Suppose homogeneous states of weights at most \(s\) generate \(H\), with the conformal vector included. Take \(s\ge2\). Let

\[
\mathcal C(B)=[T,[L_1,B]]
\tag{11}
\]

be the operator Casimir used in finite current compression. Its eigenvalues on (10) are \(0\) on \(u_0\) and \(-j(j-1)\) on \(A_j\).

If \(S\) is the set of odd indices whose operator \(A_j\) is nonzero, then

\[
P_S(x)=\prod_{j\in S}\left(1+\frac{x}{j(j-1)}\right)
\tag{12}
\]

extracts \(u_0\). Each application of \(\mathcal C\) costs at most one known input grade. The [spectral-support criterion](current-spectral-support.md) therefore gives a current lift whenever

\[
N\ge s+|S|.
\tag{13}
\]

There are at most \(\lfloor(W-1)/2\rfloor\) possible odd indices in (10). Thus a useful weight-only sufficient condition is

\[
\boxed{\quad
N\ge s+\left\lfloor\frac{W-1}{2}\right\rfloor
\quad\Longrightarrow\quad E=u_0\text{ on }H.
\quad}
\tag{14}
\]

Equivalently, \(W\le2N-2s+2\) is sufficient. Equality on the generating states propagates globally because both \(E\) and \(u_0\) are actual derivations.

Using the selected representative complexity \(w_N(E)\) defined in the finite-compression note, every outer conformal derivation therefore satisfies

\[
\boxed{\qquad
w_N(E)\ge2N-2s+3
\qquad(N\ge s).
\qquad}
\tag{15}
\]

This improves the earlier lower bound \(N-s+2\). More precisely, every odd reduced representative of an outer \(E\) must have at least \(N-s+1\) nonzero Casimir spectral components. This counts components after Möbius decomposition, not the number of homogeneous weights in the original state; translation can homogenize a finite positive-weight representative without changing its zero-mode operator or its Casimir support.

## The remaining quantitative gap

The conclusion (6) gives an actual scalar-anomalous current from every physical representative of the anomalous torus direction. It leaves a form-preserving derivation \(E-u_0\), represented locally by the odd remainder in (10). The unresolved issue is whether that remainder can be made sparse enough for (13), or whether \(u_0\) can otherwise be shown to equal the selected integral-spectrum operator.

[Physical coefficient density](physical-density-weight.md) constructs representatives of weight at most \(4N\) for arbitrary graded maps \(U_{\le N}\to H_{\le N}\) from the original self-contragredient CFT-type conformal base. Its separate global construction uses a fixed physical lift of one rank-one operator on \(H_0\) and gives \(w_N(E)\le5N+K\), where \(K\) is independent of \(N\). Thus an outer direction must satisfy

\[
2N-2s+3\le w_N(E)\le5N+K.
\tag{16}
\]

The coefficient estimate is not automatically a \(4N\) estimate for (2) on the whole critical VOA. Even a whole-VOA estimate \(W\le4N\) would leave a factor-of-two gap against (14).

The adjoint argument above is an endomorphism argument on \(H_{\le N}\). Equality only on \(U_{\le N}\) does not identify adjoints on all of \(H_{\le N}\); the improved threshold must not be transferred to an arbitrary coefficient derivation without an additional adjoint-compatible extension argument. The older relative finite-compression threshold remains valid independently.
