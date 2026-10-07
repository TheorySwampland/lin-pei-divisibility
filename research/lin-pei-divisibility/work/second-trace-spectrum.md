# Second trace spectrum

Status: proved and frozen; author verification and sole independent complete root review passed. The entire quasiprimary weight-two spectrum need not be integral at two or three, even for actual strongly rational holomorphic VOAs satisfying Lin–Pei. The counterexamples do not refute integrality of the distinguished conformal eigenvalue.

## Operator and conformal eigenvalue

Let \(V\) satisfy the [fixed problem](../input/problem.md), with central charge \(24n\), and normalize its invariant symmetric form by \(B(\mathbf1,\mathbf1)=1\). Put

\[
Q_2=\ker(L_1:V_2\longrightarrow V_1),\qquad d_n=\dim V_n.
\]

Since \(L_1V_1=0\), the identity \(L_1Ta=2a\) for \(a\in V_1\), where \(T=L_{-1}\), gives the orthogonal decomposition

\[
V_2=Q_2\oplus TV_1,\qquad B(Ta,Tb)=2B(a,b).
\tag{1}
\]

Thus \(B|_{Q_2}\) is nondegenerate. Define the basis-independent second-trace operator \(R_n:Q_2\to Q_2\) by

\[
\boxed{B(R_nx,y)=\operatorname{Tr}_{V_n}(x_1y_1)
\qquad(x,y\in Q_2).}
\tag{2}
\]

It is self-adjoint for \(B\). The [critical trace identity](../msg/weight-two-perfect-model-obstruction-2026-10-07.md#trace-identity), together with \(\omega_1|_{V_n}=nI\), gives

\[
\boxed{R_n\omega=\frac{n d_n}{12}\omega.}
\tag{3}
\]

Consequently integrality of the entire spectrum at two and three would imply the desired arithmetic for this rational eigenvalue. That stronger premise is false.

## Actual example

The existence theorem in [van Ekeren–Lam–Möller–Shimakura, §1](https://arxiv.org/html/2005.12248v2#S1) realizes every affine structure in the paper's Table 2 by a strongly rational holomorphic VOA of central charge 24. Its §2 defines strong rationality exactly as in the fixed problem. The two entries needed here are [Table 2, D1f and C4](https://arxiv.org/html/2005.12248v2#A1.T2):

| Affine structure of \(V_1\) | \(d_1\) | Selected factor | Eigenvalue of \(R_1|_{Q_2}\) |
| --- | ---: | --- | ---: |
| \(A_{1,4}^{12}\) | 36 | \(A_{1,4}\) | \(3/2\) |
| \(A_{8,3}A_{2,1}^{2}\) | 96 | \(A_{8,3}\) | \(4/3\) |

The eigenvalues will be derived below. Both examples have \(n=1\) and satisfy \(12\mid d_1\). Their conformal eigenvalues in (3) are respectively 3 and 8.

Let \(U=\langle V_1\rangle\). The same source's [§2](https://arxiv.org/html/2005.12248v2#S2) identifies \(U\) with the tensor product of the simple positive-integer-level affine vacuum VOAs in the displayed affine structure, with the conformal vector of \(V\). Its normalized invariant form is the restriction of \(B\), hence is nondegenerate on each grade. The source instead normalizes its VOA form by vacuum norm \(-1\); our convention has the opposite sign.

## Affine calculation

In the selected \(A_{r,k}\) factor, take \(r=1\) or \(8\). Use the normalized Lie algebra form \((a,b)=\operatorname{tr}(ab)\) on \(\mathfrak{sl}_{r+1}\), so long roots have square length two. Choose the highest-root matrices

\[
E=e_{1,r+1},\qquad F=e_{r+1,1},\qquad H=[E,F].
\]

Thus \((E,F)=1\), \([H,E]=2E\), \([H,F]=-2F\), and the affine relations give \(E_1F=k\mathbf1\). Our invariant form satisfies \(B(E,F)=-k\). Set

\[
x=E_{-1}^2\mathbf1,\qquad y=F_{-1}^2\mathbf1.
\tag{4}
\]

Both states are quasiprimary: \([L_1,E_{-1}]=E_0\) and \([E_0,E_{-1}]=0\), and similarly for \(F\). The affine commutator gives

\[
E_1y=2(k-1)F,\qquad E_1^2y=2k(k-1)\mathbf1.
\]

Since \((E_{-1})^*=-E_1\), the two signs cancel, yielding

\[
\boxed{B(x,y)=2k(k-1).}
\tag{5}
\]

In particular, \(x\ne0\) at the levels used here. Normal ordering gives

\[
x_1=E_0^2+2\sum_{m>0}E_{-m}E_m.
\tag{6}
\]

On the current space of the selected factor, this becomes

\[
x_1a=[E,[E,a]]+2k(E,a)E.
\]

For the displayed matrix \(E\), one has \(E^2=0\) and \(EaE=a_{r+1,1}E=(E,a)E\). Therefore

\[
\boxed{x_1a=2(k-1)(E,a)E.}
\tag{7}
\]

This also verifies that no other highest-root string contributes in the \(A_8\) case. The operator kills every other simple ideal of \(V_1\), since the ideals commute and are orthogonal. Similarly, \(y_1a=2(k-1)(F,a)F\) on the selected ideal and vanishes on the others. Hence \(x_1y_1\) is rank one on \(V_1\), with its sole nonzero eigenvalue \(4(k-1)^2\):

\[
\boxed{\operatorname{Tr}_{V_1}(x_1y_1)=4(k-1)^2.}
\tag{8}
\]

## Full operator block

A ratio of the pairings in (5) and (8) alone would not prove that \(x\) is an eigenvector of the full operator. The affine orthogonal complement and multiplicity must also be controlled.

Put \(W=U_2^\perp\subset V_2\). Since \(TV_1\subset U_2\), equation (1) implies \(W\subset Q_2\), and nondegeneracy gives

\[
Q_2=(U_2\cap Q_2)\oplus W
\tag{9}
\]

orthogonally. For \(z\in W\) and \(a,b\in V_1\), skew symmetry gives \(z_1a=a_1z\): its possible extra term is the translation of a weight-zero state, hence vanishes. Invariant adjointness then gives

\[
B(z_1a,b)=-B(z,a_{-1}b)=0,
\tag{10}
\]

because \(a_{-1}b\in U_2\). Thus \(z_1|_{V_1}=0\). By (2), \(R_1\) kills \(W\) and preserves \(U_2\cap Q_2\).

The current zero modes preserve \(Q_2\), and invariance of \(B\) and cyclicity of trace in (2) show that \(R_1\) commutes with their \(V_1\)-action. Inside \(U_2\), the irreducible current representation of highest weight \(2\theta\) for the selected factor, trivial under all other factors, occurs exactly once. Indeed, the degree-two affine vacuum space is a quotient of the sum of derivative currents, symmetric quadratic currents in each factor, and products of currents from two different factors. Only the selected factor's symmetric square can contain this representation; its highest-weight space is the line spanned by \(E_{-1}^2\mathbf1\). Equation (5) shows that this line survives the affine quotient. Since \(x\in Q_2\) and current zero modes commute with \(L_1\), its entire irreducible representation lies in \(Q_2\).

Schur's lemma now applies within the preserved affine block, regardless of any additional isomorphic representations in \(W\). Equations (5) and (8) prove the full eigenvector identity

\[
\boxed{R_1x=\frac{2(k-1)}k\,x.}
\tag{11}
\]

At \(k=4\) this is \(3/2\), which is not integral at two; at \(k=3\) it is \(4/3\), which is not integral at three. A rational number with negative valuation cannot be a root of a monic polynomial whose coefficients are integral at that prime. Thus the proposed entire-\(Q_2\) characteristic-polynomial integrality fails at both relevant primes.

The conformal eigenvalues remain integral in both actual examples. The counterexamples exclude the stronger spectral premise and do not decide the universal integrality of \(n d_n/12\).

## Review

The author read back the complete saved argument and checked both source entries, the form convention, the two affine mode calculations, the matrix identity for \(A_8\), and the full-block multiplicity argument. A focused calculation check independently confirmed the \(A_{1,4}\) eigenvalue and the absence of mixing. The sole independent complete root review checked the saved note and the primary source's existence theorem, both table entries, exact VOA class, and opposite form normalization. It also verified the normal-order modes, pairing and rank-one trace, zero action of \(U_2^\perp\), nondegenerate quasiprimary splitting, and unique \(2\theta\) affine block. The complete review passed without correction. The result is frozen; no broader spectral survey is claimed.
