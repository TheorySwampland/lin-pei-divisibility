# The relevant-prime discriminant of a branching lattice

Research date: 2026-10-25. This note continues the [complete rank-six branching relation](klein-branching-relation.md). It determines exactly which additional congruence vectors survive the constant modular deformations available over that pointed base. At two and modulus four, the quotient by the exact local ruling relations is \((\mathbb Z/2)^6\oplus\mathbb Z/4\); at three and modulus three it is \((\mathbb Z/3)^{20}\). The distinguished prime-square direction is a whole-ruling sum. These are necessary conditions on a universal congruence derived from the character data, not proofs of those extra congruences.

The calculation is finite and independent of the central charge and VOA realization. The actual endpoint scope remains a supplied eligible conformal base. No family divisibility scan or independent audit of earlier derivations is involved.

## The full intersection pairing

Retain \(p\in\{2,3\}\), \(D=\Lambda^2\mathbb F_p^4\) with split Pfaffian form, and the maximal singular supports

\[
I_P=P\wedge\mathbb F_p^4,
\qquad J_H=\Lambda^2H,
\qquad v=p^3+p^2+p+1.
\tag{1}
\]

Let \(A=(B\ C)\) be their incidence matrix on the projective singular points of \(D\), and \(R=(B\ {-C})\) the matrix of local ruling relations, as in [the preceding note](klein-branching-relation.md#the-local-relation-and-its-matrix). Write \(H\) for the point-plane incidence matrix of projective three-space, and \(J\) for an all-ones matrix of the indicated size.

The full branching Gram matrix is

\[
M_{L,K}=\langle\mathbf1_L,\mathbf1_K\rangle=|L\cap K|.
\tag{2}
\]

Distinct supports in the same family intersect in a one-dimensional vector space. Opposite-family supports intersect in dimension two when \(P\subset H\), and in the zero space otherwise. Therefore

\[
\boxed{
M=
\begin{pmatrix}
(p^3-p)I_v+pJ_v&(p^2-1)H+J_v\\
(p^2-1)H^{\mathsf T}+J_v&(p^3-p)I_v+pJ_v
\end{pmatrix}
=(p-1)A^{\mathsf T}A+J_{2v}.
}
\tag{3}
\]

The final summand records the zero vector, which occurs in every support. Every nonzero projective singular point has \(p-1\) nonzero vector representatives. Thus (3) retains the full branching pairing, including the vacuum coordinate.

Over \(\mathbb Q\), \(M\) is positive semidefinite and

\[
\ker M=\ker A=\operatorname{im}R^{\mathsf T},
\qquad \operatorname{rank}M=v.
\tag{4}
\]

The zero-coordinate condition in the first equality is automatic from \(Ax=0\): summing its line coordinates gives \((p^2+p+1)\sum_Lx_L=0\). This observation also works at the relevant prime, since the coefficient is a unit there.

## The prime-local elementary divisor

Put \(\mathcal R=\mathbb Z_{(p)}\). The [previous unit-minor certificate](klein-branching-certificate.py) proves that \(\ker A=\operatorname{im}R^{\mathsf T}\) is a direct summand of \(\mathcal R^{2v}\). The symmetric matrix \(M\) consequently induces a full-rank pairing on a free quotient of rank \(v\).

The new [discriminant certificate](branching-discriminant-certificate.py) computes its elementary-divisor valuations over \(\mathcal R\):

\[
\begin{array}{c|c|c|c|c}
p&v&v_p=0&v_p=1&v_p=2\\\hline
2&15&8&6&1\\
3&40&20&19&1
\end{array}
\tag{5}
\]

There are an additional \(v\) zero diagonal entries, corresponding to (4), and no other nonzero entries. The algorithm uses exact rational arithmetic. At each stage it selects an entry of minimal \(p\)-valuation in the remaining block; every elimination ratio therefore belongs to \(\mathcal R\). Row and column interchanges and elementary eliminations have unit determinant over \(\mathcal R\), so the resulting diagonal valuations are a certificate over the stated ring. The script also checks the two formulas for \(M\) in (3) against the explicit projective incidence matrix. It uses only the standard Python library.

For \(e\ge1\), define

\[
\begin{aligned}
\mathscr K_e&=\operatorname{im}\bigl(R^{\mathsf T}\bmod p^e\bigr),\\
\mathscr N_e&=\ker\bigl(M\bmod p^e\bigr)
\subseteq(\mathbb Z/p^e)^{2v}.
\end{aligned}
\tag{6}
\]

The former is the complete module of labelled branching relations modulo \(p^e\), by the preceding theorem. It is contained in the latter. Splitting off that saturated kernel and applying (5) gives

\[
\boxed{
\mathscr N_e/\mathscr K_e
\cong
\begin{cases}
(\mathbb Z/2)^6\oplus\mathbb Z/2^{\min(e,2)},&p=2,\\
(\mathbb Z/3)^{19}\oplus\mathbb Z/3^{\min(e,2)},&p=3.
\end{cases}}
\tag{7}
\]

The displayed decomposition is abstract, not a specified choice of generators for the prime-order summands. For a diagonal factor \(p^a\), its kernel modulo \(p^e\) is the ideal \(p^{\max(e-a,0)}\mathbb Z/p^e\), explaining (7) without replacing a prime-power modulus by the residue field.

## The distinguished whole-ruling direction

Let

\[
w_+=(\mathbf1_v,0),\qquad w_-=(0,\mathbf1_v).
\tag{8}
\]

Their difference is an exact branching relation. Summing all local rows gives

\[
\sum_\ell r_\ell=(p^2+p+1)(w_+-w_-),
\tag{9}
\]

and the multiplier is a unit in \(\mathcal R\). Counting points in a projective plane in (3) gives

\[
\boxed{Mw_+=Mw_-=p^2(p+1)^2\mathbf1_{2v}.}
\tag{10}
\]

The class of \(w_+\) in \(\mathcal R^{2v}/\operatorname{im}R^{\mathsf T}\) is primitive: \(Aw_+=(p+1)\mathbf1_b\) is nonzero modulo \(p\). Therefore, for every \(e\),

\[
p^{\max(e-2,0)}w_+
\tag{11}
\]

defines an element of order \(p^{\min(e,2)}\) in (7). For \(e\ge2\), it generates a direct summand of the unique prime-square type in (7). In this sense the whole-ruling direction is canonical, although a complementary prime-order basis is not.

At two, a hypothetical congruence asserting divisibility by four of the sum of the fifteen endpoint dimensions in one ruling is invisible to every constant branching deformation. This observation does not prove that sum divisible by four. It identifies a possible collective arithmetic target that the simpler deformation obstruction cannot discard. The six additional binary directions in (7) are the rest of that necessary-congruence module, after exact relations and this whole-ruling direction are removed.

## Why this is a necessary congruence condition

Suppose an actual strongly rational conformal base has the split pointed category above, and let \(f\) be its ordinary-character column in the simple-label basis. For any Lagrangian \(L\), its indicator is fixed by the native modular representation: twist is trivial on \(L\), and Fourier transformation sends \(\mathbf1_L\) to \(\mathbf1_{L^\perp}=\mathbf1_L\). Thus

\[
f\longmapsto f+t\mathbf1_L,\qquad t\in\mathbb Z_{\ge0},
\tag{12}
\]

preserves the modular transformation law and nonnegative integral Fourier coefficients. Its added constants have conformal degree \(n>0\), so the vacuum leading term and the CFT-type condition at degree zero are unchanged. These are formal character data, not asserted actual VOA modules, as in [the rank-four argument](lagrangian-ruling-transfer.md#exact-limitation-from-constant-modular-deformation).

The endpoint constant vector changes by the \(L\)-th column of \(tM\). Consequently a universal congruence vector \(c\) inferred solely from these preserved data must satisfy

\[
c^{\mathsf T}M=0\pmod{p^e},
\tag{13}
\]

or \(c\in\mathscr N_e\). Every vector in \(\mathscr K_e\) already gives a labelled branching relation. Equation (7) identifies exactly the additional necessary possibilities left by this deformation test. It neither proves their congruences nor asserts that constant deformations exhaust every formal modular deformation.

This qualification is important: the discriminant controls a limitation of a proof method, and supplies possible collective targets. It is not a new divisibility law for arbitrary endpoint values.

## Rank-three abelian interpretation

There is an explicit interpretation of the distinguished sum when an actual target \(V\) carries a faithful anomaly-free action of

\[
G\cong(\mathbb Z/p)^3
\tag{14}
\]

with one coherent trivialization. Its fixed VOA has the split double labeling \(D=G\oplus G^*\), and every Lagrangian extension is an actual eligible endpoint under the same scope as the [ruling construction](lagrangian-ruling-transfer.md#rank-two-abelian-gauging-interpretation). Let \(S_+\) be the sum of endpoint characters in either one of the two rulings. A nonzero isotropic vector lies in \(p+1\) supports in that ruling, and zero lies in \(v=(p+1)(p^2+1)\). Its branching vector is therefore

\[
u=(p+1)\bigl(\mathbf1_{q=0}+p^2\delta_0\bigr).
\tag{15}
\]

Let \(F_{g,h}\) be the coherently normalized twisted traces. Fourier inversion in the electric label turns (15) into

\[
S_+=(p+1)\left(\frac1p\sum_{g\wedge h=0}F_{g,h}+F_{0,0}\right).
\tag{16}
\]

Every nonzero dependent pair belongs to one of the \(p^2+p+1\) lines \(H\le G\), while the zero pair belongs to every line. Each cyclic gauging has character \(Z_{V_H}=p^{-1}\sum_{g,h\in H}F_{g,h}\). Hence (16) is the exact character identity

\[
\boxed{
S_+=(p+1)\left(
\sum_{\substack{H\le G\\|H|=p}}Z_{V_H}-pZ_V
\right).
}
\tag{17}
\]

The averages are used only to derive an exact equality in characteristic zero; no division by \(p\) is performed after reduction. Every character on the right is an actual endpoint with its prescribed normalization.

Equation (17) expresses the candidate collective prime-square congruence in terms of cyclic endpoints. It does not determine those endpoint values and does not create the action (14) on an arbitrary target. In particular it cannot be combined with (10), which is only deformation invariance, as though (10) already proved divisibility of \(S_+\).

## Remaining arithmetic task

The exact local relation calculus and the prime-local discriminant now separate three distinct facts: labelled branching identities are fully generated by local rulings; constant modular deformations leave the additional finite module (7); and the whole-ruling direction has the actual cyclic-orbifold expression (17). A proof using actual products could target one of those collective directions, but none is forced to vanish by this calculation. Useful bases, actual endpoint control, or a further product-sensitive arithmetic input remain necessary for universal Lin–Pei.
