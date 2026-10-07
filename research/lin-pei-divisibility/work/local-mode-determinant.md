# Determinant boundary for the controlled local model

Status: proved; author verification and independent complete root review passed. The [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this assessment. It identifies exactly which characteristic-polynomial information survives in the already constructed controlled reduction. It supplies no new critical-dimension divisor.

## Residue-field mode algebra

Use the [controlled local model](local-model-degeneration.md), and reduce to its residue field \(k\) of characteristic \(p\). Its actual vertex algebra \(\overline V\) has the original graded dimensions \(d_a\), the conformal vector \(\omega\), and finitely many positive-weight nonconformal strong generators \(S\). These generators are Virasoro primary and have regular mutual products:
\[
s_jt=0\quad(s,t\in S,\ j\ge0),\qquad
[L_m,s_j]=\bigl((m+1)(h_s-1)-j\bigr)s_{m+j}.
\tag{1}
\]
Consequently their modes commute. These are the frozen model's properties, not claims about arbitrary integral models or about the original generators before rescaling.

The creation words can be ordered with Virasoro modes first:
\[
\left(\prod_{a\ge2}L_{-a}^{b_a}\right)
\left(\prod_{s\in S,\ r\ge1}s_{-r}^{a_{s,r}}\right)\mathbf1.
\tag{2}
\]
This spanning statement uses the integral commutator formulas, as in the [uniform-mode theorem](frobenius-character-bound.md#exact-spanning-bound). The normal-power nilpotence bounds are unnecessary here.

Let \(F^u\overline V\) be the span of (2) with at least \(u\) occurrences of nonconformal generators. Every creation occurrence has positive weight. For each \(N\ge0\),
\[
F^0\overline V_N=\overline V_N,\qquad
F^{N+1}\overline V_N=0.
\tag{3}
\]
All Virasoro modes preserve the occurrence count filtration, and every generator mode \(s_j\), including an annihilation mode, raises it:
\[
L_mF^u\overline V\subset F^u\overline V,\qquad
s_jF^u\overline V\subset F^{u+1}\overline V.
\tag{4}
\]
For the second inclusion, commute \(s_j\) through the Virasoro creation factors using (1). Each commutator still contains exactly one \(s\)-mode. It then commutes through all other nonconformal modes. At the vacuum it either vanishes or becomes one additional creation mode. For the first inclusion, Virasoro commutators with the creation factors preserve the number of nonconformal occurrences. These arguments apply to the full modes before any restriction to a finite grade.

Let \(\mathscr E_N\subset\operatorname{End}_k(\overline V_N)\) be the algebra spanned by restrictions of homogeneous words in the modes \(L_m,s_j\) of total degree zero. Let \(\mathscr J_N\) be the span of those containing at least one nonconformal generator mode. Concatenation makes it a two-sided ideal, and (3)–(4) give
\[
\mathscr J_NF^u\overline V_N\subset F^{u+1}\overline V_N,
\qquad
\mathscr J_N^{\,N+1}=0.
\tag{5}
\]
Intermediate grades in a word need not be bounded by \(N\); the full-space filtration proves the assertion regardless.

For a finite linear combination \(D\) of such words, let \(D_{\mathrm{Vir}}\) be its purely Virasoro part. Then \(D-D_{\mathrm{Vir}}\in\mathscr J_N\). A basis adapted to the finite filtration makes this difference strictly block triangular, while both operators preserve the filtration. Their diagonal blocks agree, so
\[
\boxed{\det(TI-D)=\det(TI-D_{\mathrm{Vir}}),\qquad
\operatorname{Tr}(\Lambda^aD)
=\operatorname{Tr}(\Lambda^aD_{\mathrm{Vir}})
\quad(0\le a\le d_N).}
\tag{6}
\]
The exterior traces are the coefficients of \(\det(I+zD)\). No commutativity of \(D_{\mathrm{Vir}}\) with the difference is required. If different word expressions give different purely Virasoro representatives, (6) applies to each; no canonical splitting of the algebra is asserted.

## Coordinate determinant

The [full coordinate model](local-coordinate-model.md) has a related exact boundary. Write \(\rho(t)=a_1t+a_2t^2+\cdots\) and use its convention in which the associated weight-\(a\) action is multiplication by \(a_1^a\). The action on \(M_{\le N}\) is triangular by weight over the DVR itself. Hence
\[
\det\!\left(I+zR(\rho)\bigm|M_{\le N}\right)
=\prod_{a=0}^{N}(1+za_1^a)^{d_a},
\qquad
\det R(\rho)\bigm|\operatorname{gr}_N M=a_1^{Nd_N}.
\tag{7}
\]
Thus these exterior characters see only the dimensions and the leading coordinate coefficient. They impose no extra condition on the higher jets.

An equivariant twelfth root of the last determinant line exists if and only if \(12\mid Nd_N\): necessity follows by restriction to the scaling group, whose line characters have integral exponent; sufficiency is the character \(a_1^{Nd_N/12}\). Such a root at \(N=n\) would be precisely the desired arithmetic input. The coordinate action and its exterior powers do not themselves construct it.

## Scope

Equation (6) is a residue-field statement for the selected controlled reduction. It proves that characteristic polynomials and exterior-power traces of its integral mode words acquire no additional information from nonconformal occurrences. The remaining diagonal information is purely Virasoro. This specified determinant approach therefore does not improve the frozen Virasoro arithmetic merely by including more words in the rescaled strong generators. Scalar modularity is unchanged by rescaling, but no new relation connecting it to the filtration's successive quotients has been obtained.

The residue-field qualification is essential. Over \(\mathbb Z/p^2\mathbb Z\), the rank-one operator \(D=p\,\mathrm{id}\) strictly raises the filtration by the ideal \((p)\) and is nilpotent, yet
\[
D^2=0,\qquad \det(TI-D)=T-p\ne T.
\tag{8}
\]
The filtration's successive quotients need not be free, so the adapted-basis proof of (6) does not extend to a nonreduced coefficient ring. In particular no conclusion modulo four follows from (6).

This is neither a restriction on characteristic-polynomial arithmetic in other models nor a rejection of canonically divided operators or additional multiplication identities. Any further determinant proof must add information not supplied by the existence of this controlled model or by the coordinate exterior characters. No parameter search or numerical test is needed for the stated result.

## Review

The author read back the complete eight-equation argument, including arbitrary intermediate grades, the ideal property, filtration-adapted determinants, the coordinate convention, and the nonreduced-ring boundary: **PASS**. The root independently read the complete note and checked the mode reorder, filtration bound, two-sided ideal, all determinant coefficients, the group-scheme character restriction, and the nonreduced example. That complete review passed with the scope restricted to the specified reduction and operators. No numerical computation was required.
