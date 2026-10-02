# The extremal commutator spectrum and grade-three realization

Status: conditional on an actual extremal charge-48 VOA in the fixed class. The reviewed primary OPE projection forces an explicit three-eigenvalue commutator operator on \(\Lambda^2P_3\). It is invertible. The original weight-three primary zero modes generate the full orthogonal Lie algebra on \(V_3\), and mixed odd bracket states of weights at most nine realize every skew operator on that grade while killing the preceding grades. A specific mixed state has an integral characteristic polynomial on these four grades. No higher-grade or multiplier arithmetic follows. Independent review passed.

Let \(V_1=0\), \(V_2=\mathbb C\omega\), \(P=P_3\), \(D=42987519\), and \(B\) be the normalized invariant complex bilinear form. Use the [reviewed primary product](extremal-primary-moment.md) and [associativity identity](extremal-primary-associativity.md):

\[
\begin{gathered}
\psi(a,b)=\Pi_P(a_2b),\qquad
Q_a=o(a),\qquad
\psi_a=\psi(a,\cdot),\\
\operatorname{Tr}_P\psi_a\psi_b=K B(a,b),
\qquad K=-\frac{104725}{4},\\
F:\Lambda^2P\longrightarrow P_5,
\qquad F(a\wedge b)=\Pi_{P_5}(a_0b),
\qquad FF^*=41I.
\end{gathered}
\tag{1}
\]

All adjoints below refer to nondegenerate complex bilinear forms, not positive Hermitian forms.

## The orthogonal projection pair

Identify \(\Lambda^2P\) with \(\mathfrak{so}(P,B)\) by

\[
a\wedge b\longmapsto M_{ab},\qquad
M_{ab}(x)=aB(b,x)-bB(a,x).
\]

The exterior-square form is \(-\operatorname{Tr}/2\) under this identification. Define

\[
\beta:\Lambda^2P\to P,\qquad \beta(a\wedge b)=\psi(a,b),
\qquad E=\beta^*\beta,
\qquad G=F^*F.
\tag{2}
\]

Alternation of \(B(\psi(a,b),c)\) gives \(\beta^*a\leftrightarrow-\psi_a\), just as \(F^*p\leftrightarrow-R_p\) for \(R_p=o(p)|_P\). Therefore

\[
\beta\beta^*=\kappa I_P,
\qquad \kappa=-\frac K2=\frac{104725}{8}.
\tag{3}
\]

The mixed primary-three/primary-five trace vanishes by the reviewed modular calculation. It implies \(F\beta^*=0\). Consequently

\[
E^2=\kappa E,\qquad G^2=41G,\qquad EG=GE=0.
\tag{4}
\]

Thus \(E/\kappa\) and \(G/41\) are orthogonal self-adjoint projections. Their images have dimensions \(D\) and \(D_5=8463511703277\), respectively.

## The invertible commutator map

Consider the linear map

\[
\mathcal C:\Lambda^2P\to\mathfrak{so}(P,B),
\qquad \mathcal C(a\wedge b)=[\psi_a,\psi_b].
\tag{5}
\]

Use the exterior-square identification for its codomain. The reviewed identity

\[
R_{F(a,b)}=[\psi_a,\psi_b]
-\frac2{25}\psi_{\psi(a,b)}-\frac38M_{ab}
\]

becomes

\[
\boxed{\mathcal C=\frac38I-\frac2{25}E-G.}
\tag{6}
\]

Equations (4) therefore give the complete spectrum:

| Subspace | Eigenvalue of \(\mathcal C\) | Multiplicity |
| --- | --- | --- |
| \(\operatorname{im}\beta^*\) | \(-8375/8\) | \(42987519\) |
| \(\operatorname{im}F^*\) | \(-325/8\) | \(8463511703277\) |
| \(\ker\beta\cap\ker F\) | \(3/8\) | \(915499818703125\) |

All three eigenvalues are nonzero, so \(\mathcal C\) is invertible. In particular,

\[
\operatorname{span}_{\mathbb C}\{[\psi_a,\psi_b]:a,b\in P\}
=\mathfrak{so}(P,B).
\tag{7}
\]

This is a consequence of the higher OPE constraint, not a Lie identity for \(\psi\). An explicit inverse uses the three projections:

\[
\mathcal C^{-1}
=-\frac8{8375}\frac E\kappa
-\frac8{325}\frac G{41}
+\frac83\left(I-\frac E\kappa-\frac G{41}\right).
\tag{8}
\]

The computed multiplicities are positive integers and sum to \(D(D-1)/2\). Thus this spectral test gives no dimension contradiction to the candidate. It imposes an exact spectrum and full commutator span, without solving the OPE equations.

## Isolating the actual rank-two zero mode

Write \(e=L(-3)\mathbf1\). On \(V_3=\mathbb Ce\perp P\), let \(K_a\) denote the skew operator

\[
K_ae=6a,\qquad K_ab=-\frac{B(a,b)}{16}e.
\tag{9}
\]

The actual primary mode is \(Q_a=K_a+\widehat\psi_a\), where \(\widehat\psi_a\) acts as \(\psi_a\) on \(P\) and kills \(e\).

Let \(\mathcal C_Q(a\wedge b)=[Q_a,Q_b]|_{V_3}\), extended linearly. Its blocks are

\[
\mathcal C_Q(A)e=12\beta(A),\qquad
\Pi_P\mathcal C_Q(A)|_P
=\mathcal C(A)-\frac38A,
\tag{10}
\]

with the same exterior-square identification as above. Insert \(A=\beta^*a\), use (3), and recall \(\beta^*a\leftrightarrow-\psi_a\). Equations (6) and (10) give

\[
H_a:=\frac1{2\kappa}\mathcal C_Q(\beta^*a)
=K_a+\frac1{25}\widehat\psi_a.
\tag{11}
\]

Hence

\[
\boxed{K_a=\frac{25H_a-Q_a}{24}.}
\tag{12}
\]

This formula realizes \(K_a\) by an actual finite VOA state. Choose a complex orthonormal basis \(u_i\) of \(P\), and set

\[
h(a)=\frac1{2\kappa}\sum_{i<j}
B(\psi(u_i,u_j),a)\,u_i[0]u_j,
\qquad
k(a)=\frac{25}{24}h(a)-\frac1{24}a.
\tag{13}
\]

The zero mode of the contraction defining \(h(a)\) is independent of the orthonormal basis; bracket-zero products are antisymmetric only modulo bracket derivatives. Since \(o(u[0]v)=[o(u),o(v)]\), (11)–(12) imply

\[
o(h(a))|_{V_3}=H_a,\qquad
o(k(a))|_{V_3}=K_a.
\tag{14}
\]

The state \(h(a)\) has bracket weight five, while \(k(a)\) is a sum of bracket weights three and five. Their zero modes are skew on every grade by the [bracket-parity theorem](mixed-bracket-moment.md). Grades zero and two are one-dimensional, and grade one is zero, so these zero modes vanish on all three preceding grades.

As a separate check, the ordinary descendant calculation gives

\[
o(L(-2)a)|_{V_3}=24K_a+6\widehat\psi_a.
\]

At \(c=48\), the bracket coordinate change on a weight-three primary is

\[
L[-2]a=L(-2)a+\frac32L(-1)a-\frac34a.
\]

It follows that the alternative state

\[
k'(a)=\frac1{18}L[-2]a-\frac1{24}a
\tag{15}
\]

has the same zero mode \(K_a\) on \(V_3\), and also kills grades zero, one, and two. Equality of \(k(a)\) and \(k'(a)\) as states or on higher grades is not needed or asserted.

## Full finite-grade realization

The operators \(K_a\) lie in the Lie algebra generated by the actual \(Q_a\)'s, by (11)–(12). Direct multiplication gives

\[
[K_a,K_b]|_P=-\frac38M_{ab},\qquad [K_a,K_b]e=0.
\tag{16}
\]

The \(K_a\)'s span all skew blocks between \(\mathbb Ce\) and \(P\), and the \(M_{ab}\)'s span every skew block on \(P\). Therefore

\[
\boxed{\operatorname{Lie}\langle o(P_3)|_{V_3}\rangle
=\mathfrak{so}(V_3,B).}
\tag{17}
\]

Moreover every specified skew operator on \(V_3\) is a linear combination of \(K_a\)'s and their pairwise commutators. Equations (13)–(16) realize it as the zero mode of a finite sum of odd bracket states of weights \(3,5,7,9\). The same state has zero action on grades zero, one, and two. This is an explicit bounded realization on the grade-three truncation; it prescribes nothing on higher grades.

## The available arithmetic and its limit

Choose \(a\in P\) with \(B(a,a)=8/3\), possible over \(\mathbb C\) by nondegeneracy. On \(V_3\), the operator in (9) then has

\[
\chi_{K_a}(X)=X^{D-1}(X^2+1),\qquad
\operatorname{Tr}_{V_3}K_a^2=-2.
\tag{18}
\]

Together with its zero action below grade three, this gives integral characteristic polynomials for the combined mixed state \(k(a)\) on grades zero through three. The original primary \(a\) itself fails the [single-primary norm condition](extremal-primary-moment.md#the-characteristic-polynomial-obstruction), since \(8/3\notin8\mathbb Z\). Thus a concrete mixed state removes that particular obstruction on the stated truncation.

This is not a canonical integral lattice, nor integrality for each bracket-homogeneous summand. It does not give an integral characteristic polynomial on grade four or any later grade. A normalized multiplier matrix can involve additional grades and different combinations of these operators; their arithmetic compatibility remains a separate problem. These finite-dimensional Lie algebras are generated by zero modes of positive-weight states, which are not asserted to be VOA derivations or automorphisms.

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_commutator_spectrum_check.py`. It checks the exterior-square sign conventions on an arbitrary alternating tensor, the exact spectral constants and multiplicities, the actual block identities, the bracket coordinate coefficient, and the characteristic polynomial in (18). The script does not construct an extremal VOA or a tensor satisfying all its OPE constraints.

## Review

An independent reviewer rederived both adjoint signs, the orthogonal projections, the commutator spectrum, and the actual block calculation. The reviewer checked the contraction defining \(h(a)\), its bracket weight, the descendant alternative, full orthogonal Lie closure, and the exact finite-grade characteristic-polynomial claim, then ran the script. No correction was required. The review specifically retained the distinction between finite-grade realization and higher-grade or multiplier arithmetic.
