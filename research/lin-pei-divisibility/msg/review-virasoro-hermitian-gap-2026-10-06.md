# Review of the Virasoro Hermitian gap

The Virasoro-only positive form in `work/virasoro-positivity.md` does not provide a Hermitian adjoint law for primary modes. The frozen primary moment and commutator identities use a complex bilinear adjoint throughout. No conclusion below rules out a compatible positive real form for a hypothetical extremal charge-48 VOA satisfying all its OPE identities.

## The forced block

Normalize the positive Virasoro form \(H\) by \(H(\mathbf1,\mathbf1)=1\). Then \(H(e,e)=96\) for \(e=L(-3)\mathbf1\). Choose \(a\in P_3\) with \(B(a,a)=1\). Virasoro positivity allows any positive multiplicity-space norm \(H(a,a)=t\). But the reviewed identities give

\[
Q_a e=6a,\qquad Q_a a=-e/16.
\]

Therefore

\[
H(Q_a e,a)+H(e,Q_a a)=6(t-1).
\]

Taking \(t\ne1\) preserves every Virasoro adjoint identity and violates skew-adjointness of this primary mode. This proves failure for an arbitrary multiplicity-space choice; it does not exclude making a better choice.

The appropriate stronger datum is a conjugate-linear involution \(\tau:P\to P\) such that \(B(a,\tau b)\) is positive Hermitian and

\[
\tau\psi(a,b)=\psi(\tau a,\tau b).
\]

With \(\tau e=e\), this makes \(Q_a^\dagger=-Q_{\tau a}\) on \(V_3\). Only \(\tau\)-real primaries are then skew-adjoint. Requiring skew-adjointness for every complex primary is impossible, because \(Q_{ia}=iQ_a\).

## Bilinear projection versus positive projection

The commutator note's adjective “orthogonal” refers to \(B\), not \(H\). Even a bilinear self-adjoint idempotent with nonnegative spectrum need not be positive for a preselected Hermitian form. For example, with \(B\) the standard complex bilinear form, put

\[
\beta=(\sqrt2,i),\qquad
\beta\beta^*=1,\qquad
E=\beta^*\beta=
\begin{pmatrix}2&i\sqrt2\\i\sqrt2&-1\end{pmatrix}.
\]

Here \(E^2=E\) and \(E^T=E\), but the standard Hermitian quadratic value on the second coordinate vector is \(-1\). This example can be made real by a different complex orthogonal basis, so it does not address existence of some compatible real form.

Similarly, diagonalizing the frozen \(E,G,\mathcal C\) simultaneously on \(\Lambda^2P\) does not construct a conjugation induced from a positive real form on \(P\) that also preserves \(\psi\). That compatibility is extra information.

## A tensor with no compatible real form

There is also a finite-dimensional obstruction to the existence inference from the negative primary trace form alone. Take \(P=\mathbb C^9\), standard \(B\), and the alternating three-form

\[
\phi=t(e^{123}+e^{456}+e^{789})
+s(e^{147}+e^{258}+e^{369}),
\qquad t^2=i,\quad s^2=1-i.
\]

Define \(B(\psi(a,b),c)=\phi(a,b,c)\) and \(\beta(a\wedge b)=\psi(a,b)\). Distinct displayed triples share at most one index, so the contraction matrix is diagonal, and every index occurs in one \(t\)-triple and one \(s\)-triple. Consequently

\[
\operatorname{Tr}\psi_a\psi_b=-2(t^2+s^2)B(a,b)=-2B(a,b),
\qquad \beta\beta^*=I.
\]

Identify \(\Lambda^2P\cong\mathfrak{so}(P,B)\) using \(a\wedge b\mapsto M_{ab}\) with the convention in the frozen commutator note, and define \(\mathcal C(a\wedge b)=[\psi_a,\psi_b]\). Direct tensor contraction gives

\[
\operatorname{Tr}\mathcal C^2
=9(t^4+4t^2s^2+s^4)
=27+18i.
\]

For clarity, the contraction was independently checked by forming the nine \(9\times9\) matrices \((\psi_{e_a})_{cb}=\phi_{abc}\), then the \(36\times36\) matrix with column \(a\wedge b\) equal to \([\psi_{e_a},\psi_{e_b}]\). Its symbolic squared trace is exactly the displayed polynomial.

If a \(B\)-compatible conjugation made \(\psi\) real, then \(\mathcal C\) would have a real matrix on the induced real exterior square, forcing its squared trace to be real. The displayed nonreal invariant excludes any such real form, in particular a compact positive one. Thus an alternating product, bilinear skewness, a negative scalar trace form, and \(\beta\beta^*=\kappa I\) do not suffice to construct a compatible positive real form.

This example does not satisfy the extremal three-eigenvalue commutator identity. It is a counterexample to the weaker inference, not a counterexample satisfying all the hypothetical VOA's finite OPE constraints. Multiplying the tensor by \(\sqrt{104725/8}\) matches the scalar trace constant in the frozen primary note; it does not repair that missing stronger constraint.

## Check of the actual VOA witness

The parent review supplied a witness in \(V_\Lambda^+\subset V^\natural\), hence also in the actual current-free holomorphic charge-48 VOA \(V^\natural\otimes V^\natural\). It is not extremal. Let \(h_1,\ldots,h_4\) be orthonormal Heisenberg vectors and

\[
b_{ij}=h_i(-2)h_j(-1)\mathbf1-h_i(-1)h_j(-2)\mathbf1,
\quad u=b_{12}/2,\quad v=b_{34}/2.
\]

The two \(L(1)\) terms cancel; all higher positive Virasoro modes vanish by orthogonality. Each summand of \(b_{ij}\) has bilinear norm \(2\), with zero cross pairing, so \(B(b_{ij},b_{ij})=4\). The zero mode is

\[
o(b_{ij})=2\sum_{n>0}n\bigl(h_i(-n)h_j(n)-h_j(-n)h_i(n)\bigr).
\]

Thus \(Q_v\) acts by \(i\) on \(h_3(-1)+ih_4(-1)\) and by \(2i\) on \(w=(h_3(-1)+ih_4(-1))^2\mathbf1\); \(Q_uw=0\). For

\[
a=\sqrt2u+iv
\]

one has \(B(a,a)=1\) but \(Q_aw=-2w\). No positive Hermitian form can make this selected operator skew-adjoint. This is compatible with the ambient VOA having a unitary structure: \(a\) is not real for its compact conjugation. The witness refutes “positive bilinear norm implies a skew primary mode,” not existence of a compact real form.

## Scope

The available results justify neither a Hermitian positivity assertion for arbitrary primary OPE tensors nor a positive norm-square interpretation of their bilinear contractions. Establishing such assertions requires a compatible conjugation or an independent adjoint theorem. Conversely, this review supplies no obstruction to the existence of that datum for an extremal charge-48 VOA satisfying the complete frozen OPE constraints.
