# Realizing the original trace on the cofinite residual source

The original evaluator on the cofinite quotient has an actual representation-theoretic realization. Over the residue field it is the graded trace of a locally grade-finite sum of genuine quotient modules. One construction uses the positive central-mode filtration; a stronger construction uses the perfect Gram/Jantzen module layers, which already factor through the first restricted conformal quotient. At any prescribed low range, the full original mode-word operators agree literally with those of the quotient's regular module, including words whose intermediate grades leave that range.

The central ideal lies in the original form radical, but further quotienting by the entire radical does not preserve the original trace automatically. The perfect quotient can discard nonvacuum modules which still carry the selected value. The distinction persists even though the perfect quotient is simple and full-\(C_2\)-cofinite.

These are tenth-batch author derivations awaiting independent review. The full [entry](../ENTRY.md) was reread. The toral positivity theorem is an accepted input and is not reviewed here. No Lin–Pei divisibility is proved.

## The original coefficient module

Let \(R\) be the conformal DVR seed ring, \(\varpi\) its uniformizer, \(k=R/\varpi R\), and \(p\in\{2,3\}\) its residue characteristic. The integral seed \(S\) has finite free physical grades, normalized invariant form \(B\), all original modes and divided Möbius operators. Put \(V_0=S\otimes_R k\).

The accepted [restricted conformal construction](restricted-conformal-tail.md) supplies
\[
c_2=(L_{-2}^2-L_{-4})\mathbf1\pmod2,
\qquad
c_3=L_{-2}^3\mathbf1\pmod3.
\]
For a chosen \(M\), write
\[
a=(c_p)_{-1}^M\mathbf1,
\qquad d=2pM,
\qquad
I=\operatorname{span}\{a_{-r}u:r\ge1\},
\qquad B_M=V_0/I.
\tag{1}
\]
The state \(a\) is positive-weight, central and full-coordinate primary. Its field is regular, every mode commutes with every original state mode, and \(I\) begins in degree \(d\). The quotient is a genuine full-\(C_2\)-cofinite vertex algebra.

The same central-state assertions hold over \(R/pR\), even after ramification. Where a proof below uses vector-space filtration traces or perfect residue forms, that proof is explicitly restricted to \(k\). The finite associative trace construction works over the nonreduced ring as well.

## Every low closed word is an actual quotient operator

Fix \(N<d\). The quotient map identifies
\[
(B_M)_m=(V_0)_m\qquad(0\le m\le N).
\tag{2}
\]
It intertwines every state mode, so it intertwines every finite word of modes. If the word starts and ends in the range (2), its complete original matrix agrees with its matrix in the regular \(B_M\)-module. Intermediate grades are not projected away: one applies the whole word first, then uses the quotient isomorphism at its final grade.

Equivalently, a word containing a mode of an \(I\)-state lands in \(I\) at that point, stays in \(I\) under subsequent modes, and is zero if its final grade is at most \(N\). Thus
\[
\boxed{
\text{all original finite mode paths with endpoints below }d
\text{ factor literally through }B_M.
}
\tag{3}
\]
This is an operator identity, stronger than equality of a few scalar coefficients. It does not define a truncated VOA action by discarding intermediate returns. The finite-image realization is developed in the coordinated Azumaya branch.

## An actual quotient module for all original grades

Over \(k\), define commuting central creation operators
\[
z_j=a_{-j-1}=(T^{[j]}a)_{-1},\qquad j\ge0.
\]
Let \(\mathfrak a\) be the ideal they generate in their actual commutative operator algebra on \(V_0\), and set
\[
F^rV_0=\mathfrak a^rV_0
=\operatorname{span}\{z_{j_1}\cdots z_{j_r}u\},
\qquad F^0V_0=V_0.
\tag{4}
\]
This is not an unspecified power of a vertex ideal: (4) fixes the actual operators. It has
\[
F^1V_0=I,
\qquad (F^rV_0)_m=0\quad(m<rd).
\tag{5}
\]
Centrality makes every \(F^r\) stable under every seed mode. Hasse translation preserves the filtration by its product rule and the divided translation of the central generators.

The action of \(I\) raises this filtration. More explicitly, regularity and centrality give the full mode identity
\[
(a_{-s}u)_m
=\sum_{j\ge s-1}\binom{j}{s-1}
a_{-j-1}u_{m+j-s+1}.
\tag{6}
\]
The sum is finite on any given input. Every term contains one additional central creation factor, so
\[
I_mF^rV_0\subset F^{r+1}V_0
\quad\text{for every state mode.}
\tag{7}
\]
Consequently
\[
G^r=F^rV_0/F^{r+1}V_0
\]
is an actual graded \(B_M\)-module. The direct sum
\[
\boxed{\mathcal G_M=\bigoplus_{r\ge0}G^r}
\tag{8}
\]
has finite-dimensional physical grades: only \(r\le m/d\) contributes in grade \(m\). Thus it is a genuine graded module, not a replacement of a character by a formal scalar series.

For every original closed mode word \(W\), filtration additivity gives
\[
\boxed{
\operatorname{Tr}_{(V_0)_m}W
=\sum_{r\ge0}\operatorname{Tr}_{G^r_m}\overline W.
}
\tag{9}
\]
In particular,
\[
\mathsf Z_{V_0}(u;q)
=\operatorname{Tr}_{\mathcal G_M}
o(\bar u)q^{\mathrm{physical\ grade}},
\qquad
\operatorname{ch}_{\mathcal G_M}=P(q)\pmod\varpi.
\tag{10}
\]
The trace uses the physical integer grading. In characteristic \(p\), distinct physical grades may have the same \(L_0\)-eigenvalue, so (10) is not a claim of finite-dimensional eigenspaces for the ungraded operator \(L_0\).

The degree-zero filtration factor is the regular quotient module \(G^0=B_M\). The higher factors are the exact additional channels needed to recover the original character. They are not declared to vanish, to be semisimple, or to form a finite generating family in all weights.

## Perfect modules from the original Gram filtration

There is a stronger residue-field realization using the original invariant form. The child note [residual form and trace obstruction](residual-form-trace-obstruction.md) constructs, in every grade,
\[
S_m^{[r]}=\{v\in S_m:B(v,S_m)\subset\varpi^rR\},
\qquad
\mathcal F^r_m=(S_m^{[r]}+\varpi S_m)/\varpi S_m,
\]
and the actual layers
\[
J^r=\mathcal F^r/\mathcal F^{r+1}.
\tag{11}
\]
Integral adjoints preserve the filtration under all seed modes and divided translations. The form \(\varpi^{-r}B\) induces a perfect graded invariant form on \(J^r\); its grade multiplicity is the number of original Gram elementary divisors of valuation exactly \(r\).

The nonnegative modes of \(c_p\) vanish on \(V_0\), hence on \(J^r\). Its primary opposite-mode formula and the perfect layer pairing then force its negative modes to vanish too. Therefore every layer is a genuine module for \(B_1\), and hence for \(B_M\). One obtains
\[
\boxed{
\mathsf Z_{V_0}(u;q)
=\sum_{r\ge0}\operatorname{Tr}_{J^r}
o(\bar u)q^{\mathrm{physical\ grade}}.
}
\tag{12}
\]
The same identity holds for all closed mode words, coefficientwise finitely. This is an ordinary trace realization on perfect self-dual **modules** for a cofinite residual vertex algebra. It does not put a VOA product on \(\bigoplus_rJ^r\), identify their forms with the original physical sewing cap, or prove full positive-coordinate stability of the Gram filtration. Higher positive-coordinate adjoints would require integral divided negative operators, which are not an input here.

In particular, the higher layers cannot be discarded merely because the zeroth layer is a perfect quotient. Their physical characters and operator traces are part of the original evaluator.

The child also gives a quantitative original-form bound. If \(e=v_\varpi(p)\), each negative integral \(C_p\)-mode has adjoint carrying \(S\) into \(pS\). Therefore every mode of an \(I_M\)-state raises the residual Gram filtration by at least \(eM\). If \(\delta_m\) is the largest original Gram valuation in grade \(m\), its complete closed-word image is zero on that grade once
\[
eM>\delta_m.
\tag{12a}
\]
This is a second exact finite-block criterion, independent of the simpler physical bound \(m<2pM\). It retains the actual Gram conductor rather than replacing it by a perfect-seed premise.

## Finite associative pseudotraces over nonreduced coefficients

Let now \(A=R/pR\), or another Artinian coefficient quotient on which the chosen positive central state and ideal exist. Work with actual degree-zero mode words and retain all intermediate grades. For a fixed \(N\), let \(\Gamma_N\) be their finite image algebra on \(\bigoplus_{m\le N}S_m\otimes A\). It is block diagonal by physical grade. Define the actual symmetric functionals
\[
\tau_m(X)=\operatorname{Tr}_{S_m\otimes A}X_m.
\tag{13}
\]
Let \(J_{I,N}\) be the image ideal generated by degree-zero words containing an \(I\)-state mode. Then every \(\tau_m\) annihilates \(J_{I,N}\), including when \(N\ge d\).

The central filtration also makes this an actual nilpotent ideal:
\[
J_{I,N}^{\,r}=0\qquad(rd>N).
\tag{13a}
\]
Each factor raises the number of central creation factors, and a grade at most \(N\) cannot contain \(r\) factors of minimum weight \(d\). This conclusion does not require the filtration subquotients to be projective over \(A\).

To prove this, expand the \(I\)-insertion by (6). Move its central creation factor through the remaining original word. A resulting summand is a commuting product \(XY\) with degree shifts \(D>0\) and \(-D\). Rectangular trace cyclicity gives
\[
\operatorname{Tr}_{S_m}XY
=\operatorname{Tr}_{S_{m-D}}YX
=\operatorname{Tr}_{S_{m-D}}XY.
\tag{14}
\]
Iteration reaches a negative grade and yields zero. This proof works over the nonreduced ring \(A\); it does not use the false assertion that every nilpotent matrix over \(A\) has zero trace.

Thus the finite algebra
\[
E_{M,N}=\Gamma_N/J_{I,N}
\tag{15}
\]
is an actual quotient of the degree-zero mode-word algebra of \(B_M\), with the original graded symmetric functionals \(\bar\tau_m\). Its regular right module is projective of rank one over itself. The projective-module pseudotrace attached to \(\bar\tau_m\) obeys
\[
\boxed{\operatorname{ptr}_{\bar\tau_m}(L_x)=\bar\tau_m(x).}
\tag{16}
\]
Equation (16) follows directly from the free basis \(1\). It is the finite associative pseudotrace construction described in [Arike, arXiv:1001.2696](https://arxiv.org/abs/1001.2696); the displayed rank-one formula itself works over the coefficient ring \(A\).

This keeps an actual finite operator algebra and its original matrix traces. It is not a characteristic-zero VOA pseudotrace theorem, a claim that the regular module in (15) extends to a full graded \(B_M\)-module, or a new integrality principle. For \(N<d\), the ideal acts literally by zero and the stronger ordinary finite-block realization (3) applies.

The central filtration realization (8) over a nonreduced ring need not have projective subquotient grades. Hence one cannot simply assign ordinary matrix traces to those subquotients and reuse vector-space trace additivity. Formulas (13)–(16) provide the finite trace realization which is justified without that additional flatness.

## The perfect quotient and the missing trace condition

Return to the residue field \(k\). Let \(\mathcal R\) be the radical of the original residual invariant form. The accepted central construction gives \(I\subset\mathcal R\), and the exact form calculation is
\[
\operatorname{rad}(B_M)=\mathcal R/I,
\qquad
B_M/\operatorname{rad}(B_M)=V_0/\mathcal R.
\tag{17}
\]
The last vertex algebra is independent of \(M\). The child proves it is simple, has perfect grade pairings, and is already a full-\(C_2\)-cofinite quotient of \(B_1\). These are vertex-algebra conclusions; rationality and holomorphicity after reduction do not follow.

Full positive-coordinate descent through the entire form radical is also not asserted. Its mode and divided-Möbius stability follow from the accepted integral adjoints; the higher negative divided operators needed for arbitrary coordinate adjoints are a separate premise.

The original trace need not factor through this perfect quotient. For example, if \(\omega\in\mathcal R\), its zero mode on the original grade \(m\) is still
\[
o(\omega)|_{(V_0)_m}=mI.
\tag{18}
\]
When \(m\) is a local unit, the image ideal generated by this radical state contains the identity of the actual grade image algebra. Killing it while preserving all original closed-word traces would require that entire graded trace functional to vanish, not just that the original bilinear form be degenerate.

There is an exact finite representation criterion. Let \(E_m\) be the actual degree-zero mode image on \((V_0)_m\), and extend scalars to an algebraic closure of \(k\). Write the semisimple quotient as \(\bigoplus_i\operatorname{Mat}_{d_i}(\bar k)\), and let \(r_i\) be the composition multiplicities of those simple modules in the original grade. Then
\[
\tau_m=\sum_i(r_i\bmod p)\operatorname{tr}_{d_i}
\quad\text{on }E_m/\operatorname{Jac}(E_m).
\tag{18a}
\]
Its trace-pairing radical is exactly the inverse image of the blocks with \(r_i\equiv0\pmod p\). Consequently an actual image ideal can be removed without changing all closed-word traces precisely when each semisimple block it meets has multiplicity divisible by \(p\). The central ideal image in (13a) meets no such nonzero semisimple block. The entire Gram-radical image need not have that property.

If (18) makes that image ideal all of \(E_m\), trace-preserving removal would require every \(r_i\equiv0\pmod p\). This is stronger than the selected scalar equation \(m\sum_i r_i d_i=0\). The child derives (18a) from the actual matrix image; no arbitrary matrix algebra is substituted for the VOA source.

The child also records an accepted actual boundary: the existing central-charge-forty-eight example has \(\dim V_1=248\). With its allowed weighted conformal seed scaled at three, \(\omega\) lies in the residual form radical but its original grade-one trace is \(248\equiv2\pmod3\). Thus full-radical trace annihilation is a false universal strengthening, even though that VOA's selected critical coefficient satisfies Lin–Pei. No new family check is used.

In the Jantzen realization, \(J^0=V_0/\mathcal R\), while the higher \(J^r\) are the missing trace channels. In particular, if \(\omega\in\mathcal R\) and \(p\nmid n\), the zeroth layer has no grade-\(n\) part, because its conformal zero mode is zero. Thus
\[
D\pmod\varpi=\sum_{r\ge1}\dim_kJ^r_n,
\qquad
nD\pmod\varpi
=\sum_{r\ge1}\operatorname{Tr}_{J^r_n}L_0.
\tag{19}
\]
The selected value is located in actual nonvacuum quotient modules. Perfectness of each of those module forms does not make the sum zero.

The [original cap comparison](residual-cap-primitivity.md) shows the separate normalization cost explicitly. A stress block of valuation \(s=v_\varpi(12)\), with \(n\) a local unit, has perfect Jantzen norm \(\varpi^{-s}12n\), whereas the original two-dual cap still contains the factor \(\varpi^{-s}\) and equals \(nD^2/12\). Module perfectness is therefore not a replacement for the original physical pairing.

## The remaining holomorphic input

These constructions explain how the original evaluator can live on a cofinite residual source without becoming the source's character or factoring through its perfect quotient. The preserved low blocks, full original mode paths, higher Jantzen modules and exact physical form costs remain part of the realization.

No new congruence is attributed to cofiniteness or pseudotraces alone. The characteristic-\(p\) restricted Virasoro source already has a cofinite conformal quotient, and its complete divided trace equations are compatible with arbitrary formal integral spectra, as the accepted [restricted conformal calculation](restricted-conformal-tail.md#complete-ward-trace-and-its-arithmetic-limit) records. A selected vanishing theorem needs additional full holomorphic or mixed-characteristic state relations controlling the actual residual modules in (19), with their original scalar normalization. Generic holomorphic rank one, perfect quotienting, or a trace-kernel quotient of a finite algebra does not supply that relation.
