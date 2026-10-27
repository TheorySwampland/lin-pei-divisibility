# Finite mode carrier for the complete vacuum source

Author derivation, 2026-10-27, bounded batch 46, from local commit `ccba9f2`. The [entry](../ENTRY.md) and updated next step were reread. The complete physical-vacuum value of \(F_h-X_h\), including its common singular kernel, admits an actual finite module conductor bound using only the original charged top fields. The required module grades are at most \(22h+1\), in only the two sectors \(U_{1,-n}\) and \(U_{2,-n}\). A finite mode compiler preserves the alternating order of the four original fields. The bound is twice the cost of their actual two-step return, with exactly the original two dual insertions.

This gives a new sufficient module premise for integrality at the original clearing. It does not establish that premise universally, reconstruct the state in the canonical neutral order, or replace the physical square by the primitive Ward square.

## Actual finite module window

Keep the notation and actual grading-twisted magnetic module of [the complete vacuum source](charged-vacuum-complete-source.md). Thus

\[
h=nm,\qquad \beta=n/m,\qquad b=-n\pmod m,
\qquad V_0=K\mathbf1\subset U_{1,b},
\qquad \operatorname{wt}\mathbf1=h-\beta.
\tag{1}
\]

The original magnetic top fields are \(u_i\in P^+_h\), \(v^i\in P^-_h\), with their original duality and fixed clearing \(c=\pi^\delta\). Define

\[
\widehat v^i=cv^i,\qquad B=22h+1.
\tag{2}
\]

All fields below are fields of the existing actual module. No new intertwining operator or intermediate pairing is chosen.

Take the two finite lattices

\[
\mathcal M_a(B)\subset
\bigoplus_{0\le\lambda\le B}(U_{a,b})_\lambda,
\qquad a=1,2.
\tag{3}
\]

They have the canonical permutation-twisted seed lattices, selected by the actual seed-grade congruence. Concretely, \(\mathcal M_1(B)\) uses the grades \(S_{mj}\) at weights \(h-\beta+j\), and \(\mathcal M_2(B)\) uses \(S_{m-n+mj}\) at weights \(h+1-2\beta+j\), retaining those weights at most \(B\). The unit cyclic idempotents preserve these lattices. In \(\mathcal M_1(B)\), the bottom line is the fixed \(R\mathbf1\). Their embeddings into the actual grading-twisted magnetic module, and the field normalizations in (2), are retained. If a common valued field for the finite matrix coefficients is required, use it with the original valuation normalization.

These lattices have the already supplied integral neutral action. Their stability under the charged fields (2) is not assumed. It is the finite datum measured below.

## Integral mode compiler

The following elementary twisted-Borcherds consequence supplies the bound. Let \(a,b\) be actual homogeneous state labels of weights \(A,E\), let the first label have mode phase \(\alpha\in[0,1)\cap\mathbb Z[1/m]\), and consider
\((a_jb)_q\) from input weights at most an integer \(C\) to output weights at most an integer \(D\). Put

\[
p=A+C+\alpha.
\tag{4}
\]

On those input grades there is a finite exact expansion

\[
\boxed{
(a_jb)_q
=\sum_{k=0}^{A+E-j-1}\binom{-p}{k}
\sum_{i\ge0}(-1)^i\binom{j+k}{i}
a_{p+j+k-i}\,b_{q-k-p+i}.}
\tag{5}
\]

An empty sum is zero. The inner sum truncates on each input by nonnegative grading. Every coefficient lies in \(\mathbb Z[1/m]\), so the compiler costs no nonunit scalar at the primes under consideration.

To prove (5), first apply twisted Borcherds to
\(\sum_{l\ge0}\binom pl(a_{j+l}b)_{q-l}\).
Its reverse ordering has a rightmost \(a_{p+i}\), which lowers conformal weight by \(C+\alpha+i+1>C\), and vanishes. Invert the triangular left sum with the coefficients of \((1+z)^{-p}\). The actual state truncation \(a_sb=0\) for \(s\ge A+E\) gives the displayed finite range of \(k\).

If the input and output weights are \(\lambda,\mu\), the intermediate weight in a surviving term is

\[
\mu+C+\alpha+j+k+1-i
<D+C+A+E+1.
\tag{6}
\]

Thus the compiler controls the actual intermediate module grade. It does not infer a field bound from a zero-mode bound, and it does not insert a selected-grade projector.

## Entire four-top source

Apply (5) recursively to the actual mode trees of

\[
\theta_h=(-1)^h\sum_i v^i*_h u_i,
\qquad F_h=\theta_h*_h\theta_h,
\qquad X_h=\sum_{i,j}v^i*_h(K_{ij}*_h u_j).
\tag{7}
\]

Retain every homogeneous component. The [complete fractional return](charged-contracted-fractional-star-return.md) supplies the existing state-weight bounds \(\operatorname{wt}\theta_h\le4h\), \(\operatorname{wt}K_{ij}\le2h-1\), and \(\operatorname{wt}(K_{ij}*_h u_j)\le5h-1\). Formula (6) gives the following sufficient actual module bounds.

| Compiled operation | Input/output cutoffs | Sum of input-state weights | Sufficient intermediate bound |
| --- | --- | --- | --- |
| Outer product in \(F_h\) | \(h,h\) | \(8h\) | \(10h+1\) |
| Either two-top factor inside \(F_h\) | \(h,10h+1\), in either order | \(2h\) | \(13h+2\) |
| Outer product in \(X_h\) | \(h,h\) | \(6h-1\) | \(8h\) |
| Inner \(K_{ij}*_h u_j\) | \(h,8h\) | \(3h-1\) | \(12h\) |
| The two original fields inside \(K_{ij}\) | \(12h,8h\) | \(2h\) | \(22h+1\) |

Every zero mode of the entire \(F_h-X_h\) on \(V_0\) is therefore an integral linear combination of actual four-field words in this window. More precisely, (5) retains the order of its two input labels, because its reverse ordering was killed before expansion. Both trees in (7) consequently give the alternating original order

\[
\boxed{(v^i)_{r_1}(u_i)_{r_2}(v^j)_{r_3}(u_j)_{r_4},
\qquad 1\longrightarrow2\longrightarrow1\longrightarrow2\longrightarrow1.}
\tag{7a}
\]

The arrows list the actual application order from right to left. For \(X_h\), the middle two fields are exactly the two fields of \(K_{ij}\). Each word contains precisely the original two dual insertions. After multiplying by \(c^2\), its negative fields are the \(\widehat v^j\) in (2).

The common singular terms require no larger window. In the vacuum formula they are

\[
Z_0=\sum_{i,j<2h}\sigma_j(v^i)_ju_i,
\qquad
Z_{X,0}=\sum_{i,e,j<h+e}\sigma_j(v^i)_jT_{i,e},
\quad T_{i,e}=\left(\sum_lK_{il}*_h u_l\right)_{[e]}.
\tag{8}
\]

Their coefficients \(\sigma_j\) are integral tame binomial coefficients. Compile each entire singular output by (5). The first expression uses grades below \(4h+1\) and the two-field order \(v^iu_i\); the second has the same three successive bounds \(8h,12h,22h+1\) and the same alternating order (7a) as \(X_h\). Thus the regular inner components in \(T_{i,e}\), all nonprimary outputs, and the complete common singular kernel are covered by the same carrier. The dyadic surviving two-mode path and its inserted \(K_{ij}\) return have this order as well.

The actual flux is always \(1\) or \(2\). In particular the carrier does not require a separate estimate of the reordered quartet through \(U_{3,b}\). Its complete correlated expression is estimated before that commutator reordering. No charge-two state field or charge-two inverse Gram matrix has been introduced.

## Actual edge conductor

Choose signed integers \(d_+\), \(d_-\) bounding the actual finite matrix maps

\[
\begin{aligned}
(u_i)_r\mathcal M_1(B)&\subseteq
\pi^{-d_+}\mathcal M_2(B),\\
(\widehat v^i)_r\mathcal M_2(B)&\subseteq
\pi^{-d_-}\mathcal M_1(B),
\end{aligned}
\tag{9}
\]

whenever both the input and output grades belong to the window. There are finitely many such maps: their mode index is determined by the input/output grades and the fixed field weight \(h\). A negative value of \(d\) records actual divisibility. The best value is obtained from the entries of these actual generator matrices; it is not the neutral output Smith depth.

Put

\[
r=d_++d_-.
\tag{10}
\]

\[
\boxed{\text{Every word in (7a) maps }R\mathbf1
\text{ into }\pi^{-2r}R\mathbf1.}
\tag{11}
\]

This follows by using each of the two actual edge estimates (9) twice, in its displayed order. A word containing a zero map contributes zero.

The complete actual conductor estimate is

\[
\boxed{
c^2\ell_0(F_h-X_h)\in\pi^{-2r}R.}
\tag{12}
\]

All compiler and singular-kernel coefficients are integral. Summing the complete source proves (12). Its original two coevaluations have been cleared exactly once each, through (2); no further scalar is hidden in the argument.

The same estimate covers every term of the complete squared-path/singular-kernel formula after its products are expanded. In particular a one-dual quantity such as \(c\ell_0(Z_0)\) lies in \(\pi^{-r}R\), and its square is covered by (11). The nested and singular two-dual quantities use the alternating four-step paths themselves. Thus (12) does not discard an uncontrolled singular summand while estimating the surviving dyadic path.

Consequently the concrete finite premise

\[
\boxed{r=d_++d_-\le0}
\tag{13}
\]

is sufficient for the entire vacuum value to be integral at the original \(c^2\); \(r\le-1\) supplies a factor of \(\pi^2\). The stronger premise that both families in (9) are integral implies (13), but is not required. Positive cost in one direction can be compensated by actual divisibility in the reverse direction. This is a premise about finitely many original generator maps on actual modules, rather than a rephrasing of the raw canonical-state coefficient bound.

## Fixed normalization and remaining input

The estimate gives an actual integral carrier whenever (13) holds. Replace only the intermediate lattice by \(\mathcal M'_2=\pi^s\mathcal M_2\), leaving the entire \(\mathcal M_1\), including its vacuum normalization, fixed. The transported edge bounds are

\[
d'_+=d_++s,\qquad d'_-=d_--s,
\qquad d'_++d'_-=r.
\tag{14}
\]

Taking \(s=d_-\) makes \(d'_-=0\) and \(d'_+=r\le0\). Thus both families of original charged fields preserve the two actual lattices in the finite window. Their supplied integral neutral actions are unchanged by this scalar rescaling. Conversely a homothety making both best edge bounds nonpositive must have \(r\le0\). A positive return cost cannot be erased merely by rescaling the intermediate sector. This construction retains the original top fields and their original coevaluation; it changes only the finite intermediate carrier.

Canonical tame permutation twisting supplies the lattices (3) and their neutral action. It does not currently supply (9) with return cost (13) for the charged intertwining fields between these two sectors. A magnetic state lattice, or a bound only for its selected zero-mode matrices, does not fill that gap. The new result is the finite actual carrier, the explicit conductor estimate (12), and the sufficient generator-module premise (13). No universal bound on \(r\), absolute canonical-state normalization, or surviving unit detector is asserted. A separately reordered quartet through \(U_{3,b}\) still needs its own bound if its terms are estimated separately; the present result controls the complete correlated expression before that reordering.

The statement concerns the complete primitive state \(F_h-X_h\). Applying it to a reflected returned state requires its actual orientation correction and the corresponding field maps; it does not identify the two twisted conventions. The two physical square states, their positive partners and the full secondary and exterior contributions remain in the [physical comparison](charged-physical-ward-comparison.md).

The author check verifies the new compiler and grade bounds in (4)–(6), the mode-tree bounds, the retained alternating field order, and the constructive conductor comparison. No unchanged coefficient certificate, model audit or VOA-family calculation is rerun.
