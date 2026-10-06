# Rank-eight ternary incidence

This independently counts the maximal totally singular subspaces of the residual split quadratic space \(\mathbb F_3^8\), and their pair incidence after taking inverse images. The count includes both families. It uses only finite linear algebra, with no literature or theta inventory. The Markdown style skill is applied.

## Split quotient

Write a split quadratic space of dimension \(2d\) as

\[
V_d=\mathbb F_3^d\oplus\mathbb F_3^d,\qquad
Q_d(x,y)=x\cdot y.
\]

For every singular line \(\ell\), the quotient \(\ell^\perp/\ell\) is split of dimension \(2d-2\). An explicit coordinate argument verifies this without a classification input. For a nonzero singular vector \((x,y)\), interchange the two summands if necessary to make \(x\ne0\). An isometry \((x,y)\mapsto(Ax,A^{-\mathsf T}y)\) makes \(x=e_1\); singularity then gives \(y_1=0\). Choose a skew-symmetric matrix \(K\) with \(Ke_1=y\). The isometry \((x,y)\mapsto(x,y-Kx)\) sends the vector to \((e_1,0)\). Its line-perpendicular space has \(y_1=0\), and quotienting out the \(x_1\)-coordinate leaves the split form on the remaining pairs.

Iterating this argument shows that for a totally singular \(k\)-space \(T\subset V_d\),

\[
T^\perp/T\cong V_{d-k}.
\tag{1}
\]

Maximal totally singular subspaces of \(V_d\) containing \(T\) correspond bijectively to maximal totally singular subspaces of this quotient.

## Complete count

Let \(M_d\) be the number of maximal totally singular \(d\)-spaces in \(V_d\), with \(M_0=1\). For \(Q_d(x,y)=0\), there are \(3^d\) choices of \(y\) when \(x=0\), and \(3^{d-1}\) choices for each of the \(3^d-1\) nonzero \(x\). Thus

\[
\#\{v\in V_d:Q_d(v)=0\}
=3^d+(3^d-1)3^{d-1}.
\]

After removing zero and dividing by the two nonzero vectors per line, the number of singular lines is

\[
S_d=\frac{(3^d-1)(3^{d-1}+1)}2.
\tag{2}
\]

Each maximal singular \(d\)-space contains \((3^d-1)/2\) lines. By (1), each singular line lies in \(M_{d-1}\) maximal singular subspaces. Counting incident pairs of a line and a maximal subspace gives

\[
M_d\frac{3^d-1}{2}=S_dM_{d-1},
\qquad
\boxed{M_d=(3^{d-1}+1)M_{d-1}.}
\tag{3}
\]

In particular,

\[
M_1=2,\qquad M_2=8,\qquad M_3=80,\qquad M_4=2240.
\tag{4}
\]

The factor two in \(M_1\) counts the two singular axes of a hyperbolic plane. It is retained in every later count, so (4) includes both maximal-subspace families.

For a fixed totally singular \(k\)-space in \(V_4\), let \(N_k\) count the maximal singular four-spaces containing it. Equation (1) gives \(N_k=M_{4-k}\). Consequently

\[
\boxed{N_0=2240,\qquad N_1=80,\qquad N_2=8.}
\tag{5}
\]

As arithmetic checks, \(V_4\) has \(S_4=1120\) singular lines, and each maximal four-space has forty lines:
\(2240\cdot40=1120\cdot80\).
It has \(1120\cdot130/4=36400\) totally singular two-spaces, since \(S_3=130\) and each two-space has four lines. Each maximal four-space contains \(130\) two-spaces, giving the matching identity
\(2240\cdot130=36400\cdot8\).

## Pair incidence of inverse images

Let \(X\) be the ambient quadratic space, let \(R\subset X\) be totally singular, and suppose

\[
R^\perp/R\cong V_4.
\]

Let \(\pi:R^\perp\to R^\perp/R\) be the quotient map, and let

\[
\mathcal H=\{\pi^{-1}(W):W\subset V_4
\text{ maximal totally singular}\}.
\]

These are precisely the maximal totally singular subspaces of \(X\) containing \(R\). The inverse-image correspondence is bijective, so \(|\mathcal H|=2240\). In the previous [stable-subspace calculation](2026-10-06-beta-order-nine-stable-singular.md), the residual action is the identity, and every member of this family is stable under that action.

For \(a,b\in X\), set

\[
\mathcal I(a,b)=
\sum_{H\in\mathcal H}\mathbf1_H(a)\mathbf1_H(b).
\]

If either vector lies outside \(R^\perp\), then no member contains it. Otherwise put
\(T=\operatorname{span}_{\mathbb F_3}(\pi(a),\pi(b))\).
A member \(H=\pi^{-1}(W)\) contains both vectors exactly when \(W\supset T\). A totally singular \(W\) can contain \(T\) exactly when \(T\) is totally singular. Thus

\[
\boxed{
\mathcal I(a,b)=
\begin{cases}
0,&a\notin R^\perp\text{ or }b\notin R^\perp,\\
0,&T\text{ is not totally singular},\\
N_{\dim T},&T\text{ is totally singular}.
\end{cases}}
\tag{6}
\]

Here \(\dim T\) is necessarily zero, one, or two, and the values are exactly (5). In particular, the value is \(2240\) when both vectors belong to \(R\), \(80\) for a nonzero singular residual line, and \(8\) for a residual totally singular two-plane.

In odd characteristic, the total-singularity test in (6) is precisely

\[
\bar Q(\pi(a))=\bar Q(\pi(b))
=\bar{\mathrm b}(\pi(a),\pi(b))=0,
\]

where \(\bar{\mathrm b}\) is the polar form. The condition includes the cases of zero or linearly dependent residual vectors without an extra multiplicity.

## Review

The author independently derived the quotient description, double count, and inverse-image incidence formula. A separate focused reviewer independently obtained the same count and incidence formula, then freshly read this complete saved source and passed the explicit coordinate normalization, all numerical checks, and the inverse-image argument without correction. The author read back the complete note. Final saved-source review: **PASS**. No earlier file was edited.
