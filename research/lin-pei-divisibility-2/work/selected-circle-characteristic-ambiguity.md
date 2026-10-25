# Characteristic ambiguity of actual critical circle boundaries

Research date: 2026-10-25. The [entry](../ENTRY.md) was read in full. This note continues the [selected exterior comparison](selected-exterior-comparison.md) using the actual localized circle channel from [projector localization](projector-holomorphic-relation.md). It gives an exact lattice-sensitive answer to a narrower question: after the first characteristic bit is retained, when can those actual circle boundaries still change the second bit?

Over an unramified dyadic DVR, the answer is precisely when the normalized critical pairing has residual rank at least two. In that case a literal finite sum of integral circle boundaries changes the second bit by one while leaving the first bit unchanged. The result concerns the actual OPE boundary image, rather than a replacement of it by the full matrix algebra. It does not prove that a correction with either value is the one selected by holomorphic sewing.

## The actual boundary order

Retain the odd-\(n\) conformal-line branch, with \(n\ge3\), and the supplied DVR \(R\) above two. Put

\[
P=A_n,\qquad d=\operatorname{rank}_R P,\qquad
\nu=n/12,\qquad T=\mathcal K_n^\circ.
\tag{1}
\]

The previously constructed operator is self-adjoint and satisfies

\[
\det(1-tT)\equiv(1-t)^d\pmod4,
\qquad T\equiv I+aM\pmod4,
\qquad M\text{ nilpotent modulo }4.
\tag{2}
\]

Here \(M=L_{-2}L_2|_P\) and \(a=2n+6n+3\); only the properties in (2) will be used. The full conformal channel proves that the symmetric form

\[
S(x,y)=\nu B(x,y)
\tag{3}
\]

is integral on \(P\). Write \(j_S(y)=S(y,-)\), and define its pairing order

\[
\mathcal J=P\otimes_Rj_S(P)\subseteq\operatorname{End}_R(P).
\tag{4}
\]

This is a specified submodule of actual boundary operators. For each \(x,y\in P\), the integral states \(A_x,A_y^\sharp\) constructed through the common cutoff \(n\) obey

\[
o_n\bigl(C_{0,n-3}(A_x,A_y^\sharp)\bigr)
=x\otimes j_S(y),
\tag{5}
\]

and the displayed circle state has zero action on every preceding grade. Thus every finite sum in (4) has an actual integral circle preimage with no old-grade leakage. These facts are the existing full-channel result; no matrix-saturation premise is added.

In a basis of \(P\), if \(G\) is the Gram matrix of \(S\), then

\[
\mathcal J=\{XG:X\in\operatorname{Mat}_d(R)\}.
\tag{6}
\]

Self-adjointness of \(T\) for \(B\) is equivalent to self-adjointness for \(S\). Consequently the radical of every field reduction of \(S\) is \(T\)-stable. The induced endomorphism on the quotient by that radical is unipotent, by (2).

## The exact selected defect

Let

\[
\mathcal J_0=\{C\in\mathcal J:\operatorname{Tr}C\in2R\}.
\tag{7}
\]

Adding \(C\in\mathcal J_0\) leaves the first characteristic bit unchanged. Newton's identity gives, without dividing in the residue ring,

\[
\begin{aligned}
c_2(T+C)-c_2(T)
&=c_2(C)+\operatorname{Tr}T\operatorname{Tr}C-\operatorname{Tr}(TC),\\
\operatorname{Tr}\bigl((T+C)^2\bigr)-\operatorname{Tr}(T^2)
&=2\operatorname{Tr}(TC)+(\operatorname{Tr}C)^2-2c_2(C).
\end{aligned}
\tag{8}
\]

Define the actual boundary quadratic function

\[
\boxed{\quad
\Theta_T(C)=\operatorname{Tr}(TC)-c_2(C)\pmod{2R},
\qquad C\in\mathcal J_0.
\quad}
\tag{9}
\]

Then (8) gives both the characteristic and normalized phase defects:

\[
\boxed{\quad
c_2(T+C)-c_2(T)=\Theta_T(C)\pmod{2R},
\qquad
\nu\operatorname{Tr}\bigl((T+C)^2\bigr)-\nu\operatorname{Tr}(T^2)
=2\nu\Theta_T(C)\pmod R.
\quad}
\tag{10}
\]

The sign in the first equality is immaterial modulo two. The second equality uses \((\operatorname{Tr}C)^2\in4R\) and \(4\nu\in R^\times\). The original selected value is \(\nu\operatorname{Tr}(T^2)=\nu d\bmod R\), by (2).

The correction is not additive. For \(C,D\in\mathcal J_0\), the same characteristic identity gives

\[
\boxed{\quad
\Theta_T(C+D)-\Theta_T(C)-\Theta_T(D)
=\operatorname{Tr}(CD)\pmod{2R}.
\quad}
\tag{11}
\]

Thus an additive boundary functional cannot generally remove this ambiguity. Formula (11) is an actual crossed contraction of the two pairing channels in (5). It identifies the quadratic compatibility needed on the circle chain, including its mixed term.

For an arbitrary supplied DVR, the exact criterion for invariance under this boundary image is

\[
\Theta_T(\mathcal J_0)=0.
\tag{12}
\]

Two concrete sufficient matrix conditions are

\[
I_2(G)\subseteq2R,
\qquad G(T-I)\in2\operatorname{Mat}_d(R),
\tag{13}
\]

where \(I_2(G)\) is the ideal of all two-by-two minors. Indeed Cauchy–Binet gives \(c_2(XG)\in I_2(G)\), and the second condition gives \(\operatorname{Tr}(TXG)\equiv\operatorname{Tr}(XG)\). For \(C=XG\in\mathcal J_0\), both terms in (9) then vanish. No claim is made that (13) is necessary over a nonreduced ring.

## The exact unramified criterion

Suppose now that \(2R\) is the maximal ideal, and put \(k=R/2R\). No assumption that \(k=\mathbb F_2\), or that it is perfect, is needed. Let

\[
r=\operatorname{rank}_k\overline G,
\qquad
W=\overline P/\operatorname{rad}\overline S.
\tag{14}
\]

The reduction of \(\mathcal J\) is exactly the space of maps \(\overline P\to\overline P\) which kill \(\operatorname{rad}\overline S\). Equivalently, it is \(\operatorname{Hom}_k(W,\overline P)\), with the indicated inclusion in the endomorphism space. The induced \(\overline T_W\) is unipotent.

**Proposition.** The second characteristic bit of \(T\) is unchanged by every actual circle correction \(C\in\mathcal J_0\) if and only if \(r\le1\). If \(r\ge2\), an actual correction can be chosen with \(\operatorname{Tr}C=2\), \(C^2=C\), and

\[
\boxed{\quad
c_2(T+C)-c_2(T)=1\pmod{2R},
\qquad
\nu\operatorname{Tr}\bigl((T+C)^2\bigr)-\nu\operatorname{Tr}(T^2)
=2\nu\pmod R.
\quad}
\tag{15}
\]

For \(r=0\), every boundary operator vanishes after reduction, so the assertion is immediate. For \(r=1\), write a reduced boundary as \(\overline C=x\otimes\ell\), where \(\ell\) spans the annihilator of \(\operatorname{rad}\overline S\). The unipotent action on the one-dimensional quotient is the identity, so \(\ell\overline T=\ell\). Therefore

\[
c_2(\overline C)=0,
\qquad \operatorname{Tr}(\overline T\overline C)
=\ell(\overline T x)=\ell(x)
=\operatorname{Tr}\overline C=0
\tag{16}
\]

for every \(C\in\mathcal J_0\). Equation (9) proves invariance.

For \(r\ge2\), choose a \(\overline T_W\)-stable two-dimensional subspace \(W_2\subseteq W\). Such a subspace exists over \(k\), since a nilpotent endomorphism admits a complete invariant flag over its ground field. Choose a projection \(p:W\to W_2\) and a lift \(s:W_2\to\overline P\) of its inclusion. The endomorphism

\[
e=s\,p\,q:\overline P\longrightarrow\overline P,
\qquad q:\overline P\longrightarrow W,
\tag{17}
\]

has rank two, is idempotent, and lies in the reduced pairing order. Its traces are

\[
\operatorname{Tr}e=0,
\qquad c_2(e)=1,
\qquad
\operatorname{Tr}(\overline T e)
=\operatorname{Tr}(\overline T_W|_{W_2})=0.
\tag{18}
\]

It remains to choose an integral lift which is still an actual boundary and has exactly even trace. A symmetric form over a local dyadic ring splits orthogonally as a unimodular summand \(U\) of rank \(r\) and a summand whose Gram entries lie in the maximal ideal. To see this without a diagonalization assumption, split a unit diagonal entry if one exists; otherwise split the two-by-two block containing a unit off-diagonal entry, whose determinant is a unit; then iterate. The reduction of \(U\) identifies with \(W\).

Lift a basis of \(W\) adapted to \(W_2\) to a basis of \(U\), and let \(C\) be the projection onto its first two basis vectors, extended by zero on the complementary summand of \(P\). Then

\[
C^2=C,\qquad\operatorname{Tr}C=2,\qquad c_2(C)=1,
\qquad C\in\mathcal J.
\tag{19}
\]

The last membership follows because the restricted Gram matrix on \(U\) is invertible over \(R\): every endomorphism supported on \(U\) is a finite sum of its pairing rank-one operators. By (5), this produces the required literal finite circle chain. Its reduction has the properties (18), so \(\operatorname{Tr}(TC)\in2R\). Equations (9)–(10) prove (15).

This argument also proves the corresponding obstruction for a ramified DVR. If the reduction of \(S\) modulo the maximal ideal has rank at least two, the same integral rank-two idempotent has \(\operatorname{Tr}(TC)\) in that maximal ideal. Thus \(\Theta_T(C)=\operatorname{Tr}(TC)-1\) is a unit modulo the maximal ideal, and (10) is a nonzero half-valued defect. The equality to the particular value \(2\nu\) in (15), and the converse based solely on residual rank, are only asserted in the unramified case.

## What the result requires of a selected relation

The two-bit target was designed to survive ordinary trace loss. The proposition shows that retaining the ordinary trace modulo two is still insufficient for the actual localized circle image whenever the normalized pairing has at least two residual directions. The characteristic correction in (15) preserves the first bit and changes the second by precisely the binary carry. In particular, for even \(d\), it changes the entire residual Lin–Pei half-phase.

This is a sharper scope statement than the full-matrix commutator example: the correction is a finite sum of integral VOA circle states, acts only on the critical grade through the cutoff, and uses exactly the rescaled physical pairing available on the conformal-line branch. No canonical dual-state substitution or perfectness of the original form is used.

Conversely, residual normalized pairing rank at most one makes this particular second-bit ambiguity vanish over an unramified DVR. That is a positive descent statement for the specified boundary image. It does not make the selected bit itself zero, and it does not assert that all native collision boundaries belong to this image. Nor is low residual rank an invariant of the complex VOA independent of its integral model.

A successful selected relation must therefore retain additional chain data whose quadratic change is (9), with polarization (11), or establish an appropriate restriction such as (12) on the permitted correction. Freely choosing a trace-preserving circle correction can create or erase the second bit under the proposition's hypothesis; neither choice by itself supplies a holomorphic arithmetic cancellation. The universal Lin–Pei proposition remains unresolved.
