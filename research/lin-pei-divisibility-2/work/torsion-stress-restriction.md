# Torsion stress restriction

Research date: 2026-10-23. The first selected stress-tensor current does not turn the canonical trace's low-weight descent obstruction into a nonzero original-row connecting class. Its finite connecting class is killed by two, and is therefore zero above three. An explicit correction uses a nonzero constant sewing coefficient in the enlarged original-row correction module. The complete Virasoro-current restriction and the full class remain unresolved.

The [entry](../ENTRY.md) was read in full. This is an author calculation using the accepted [original-row module](original-row-invariant.md), [normalized trace obstruction](normalized-trace-descent.md), and [periodized current formula](torsion-vacuum-ward.md#the-canonical-selected-ward-chain). No uniqueness theorem for integral or torsion conformal blocks is assumed.

## The conformal-line coefficient module

Work over the coefficient DVR \(S\) above three with \(3\nmid n\), or above two with odd \(n\). Suppose \(V_2=F\omega\), and put

\[
\kappa=12n,
\qquad \nu=n/12,
\qquad \kappa\nu=n^2\in S^\times.
\tag{1}
\]

Retain \(A\subseteq L=L^\#\subseteq U=A^\#\), \(I=A\cap\nu^{-1}U\), \(C=L\cap\nu^{-1}U\), and \(\mathcal Q=U/C\). The accepted conformal-line saturation gives

\[
A_2=S\omega,
\qquad U_2=\kappa^{-1}S\omega,
\qquad B(\omega,\omega)=\kappa.
\tag{2}
\]

Since \(\nu^{-1}U_2=n^{-2}S\omega=A_2\), one has

\[
I_2=C_2=A_2,
\qquad (A/I)_2=0,
\qquad \mathcal Q_2=\kappa^{-1}S\omega/S\omega.
\tag{3}
\]

The original-row correction module is \(H_I=(\nu I+L)/A\). In weight two it equals \(E_2=(\nu A_2+L_2)/A_2\), and in particular contains

\[
h=\nu\omega+A_2\in H_{I,2}.
\tag{4}
\]

The state (4) has positive conformal weight, so it does not alter the prescribed vacuum value. It may be placed in sewing coefficient \(Q^0\). The condition \(H_{I,0}=0\) concerns conformal weight zero and does not prohibit such a constant sewing coefficient.

## The exact first stress relation

Use the weight-two current \(J_2(\omega)\) and its dual input \(x=\omega/\kappa\). The subscript two here is the label weight and input grade; the target central charge is still \(24n\). Since \(L_1\omega=0\), the coordinate correction on this input is the identity. At the retained point \(z=1+u\), the current is

\[
J_2(\omega)
=\left(\frac{(1+u)^4}{u^5}
+Q^2(1+u)^{-1}\right)\omega\,du
\pmod{Q^3}.
\tag{5}
\]

Using \(\omega_j=L_{j-1}\), \(L_0\omega=2\omega\), \(L_1\omega=0\), and \(L_2\omega=\kappa\mathbf1\), its actual state boundary is

\[
d[J_2(\omega);x]
=S_2-Q^2G_2\pmod{Q^3},
\tag{6}
\]

where

\[
S_2=\kappa^{-1}
\left(L_{-6}+4L_{-5}+6L_{-4}+4L_{-3}+L_{-2}\right)\omega,
\tag{7}
\]

\[
G_2=\mathbf1+\kappa^{-1}(2\omega-T\omega).
\tag{8}
\]

All displayed states lie in the actual dual module \(U\). The state \(S_2\) is supported in conformal weights four through eight, while \(G_2-\mathbf1\) is supported in weights two and three. Equations (7)–(8) follow directly by expanding the two coefficients in (5); no lower-grade character coefficient is used.

Let \(\varepsilon(y)=B(y,\nu\mathbf1)\bmod S\), with the coefficient pairing followed by \([Q^2]\). On the generator in (6),

\[
[Q^2]\varepsilon(d[J_2(\omega);x])=-\nu.
\tag{9}
\]

On the other hand, (4), (7), and (8) give

\[
B(S_2,h)=0,
\qquad B(G_2,h)=2\nu\pmod S.
\tag{10}
\]

The first identity is the orthogonality of different conformal weights. The second uses \(B(\omega,\omega)=\kappa\); neither the vacuum term nor the weight-three term contributes.

## A two-torsion bound and an explicit ternary correction

Take the selected finite complex

\[
\mathcal C_1=(A_2\otimes_S\mathcal Q_2)
\otimes_SS[Q]/Q^3,
\qquad
\mathcal C_0=\mathcal Q_{\le8}\otimes_SS[Q]/Q^3,
\tag{11}
\]

with differential (6), and its quotient by \((A/I)_{\le8}\otimes_SS[Q]/Q^3\) in degree zero. Equation (3) makes the degree-one module unchanged by this quotient. The vacuum functional therefore has exactly the finite connecting class described in the original-row note; call its restriction \(\partial_{\mathrm{stress}}\).

Every degree-one input in (11) is an \(S[Q]/Q^3\)-multiple of the displayed generator. Since \(h\) belongs to \(H_I\), its linking functional factors through the degree-zero quotient. Equations (9)–(10), including the vanishing of \(B(S_2,h)\), prove on the entire finite complex that

\[
d^*h=2d^*\varepsilon,
\qquad
\boxed{2\partial_{\mathrm{stress}}=0.}
\tag{12}
\]

Above three, division by two is permitted. The explicit constant sewing correction

\[
\boxed{h(Q)=\tfrac12\nu\omega+A\in\widehat H_I[[Q]]}
\tag{13}
\]

satisfies \(d^*(\varepsilon-h)=0\) on (11), so \(\partial_{\mathrm{stress}}=0\). This correction generally lies outside the smaller midpoint module \(L/A\): self-duality places \(L_2\) halfway between the valuations of \(A_2\) and \(U_2\), while (13) has the valuation of \(\nu A_2\). The enlarged original-row kernel is therefore used essentially.

Above two, (12) gives only a two-torsion bound. Dividing (4) by two is not justified. The possible remaining class can involve the values of the actual higher-weight correction module on \(S_2\); the conformal-line condition alone does not compute those values.

## Scope of the restriction

The normalized characteristic-zero trace has the nonzero weight-two, sewing-degree-two descent class \(\omega/(6n)+A_2\), of exact order three above three. Equations (12)–(13) show that this canonical descent failure is compatible with the vanishing of the first selected stress-current connecting class. It cannot by itself prove that the full original-row class \(\beta_I\) is nonzero.

This calculation does not supply an invariant under every Virasoro-labelled global current. Other currents couple the constant sewing correction to additional conformal weights, and a full invariant must satisfy their simultaneous relations. Nor does it construct a correction for the critical weight-\(n\) coevaluation. It establishes one exact finite restriction and identifies why imposing a zero constant sewing correction would incorrectly strengthen the original problem.
