# Retained channel unit certificate

Author derivation, 2026-10-27, bounded batch 46, from local commit `ccba9f2`. The [entry](../ENTRY.md) and current next step were read in full. This note gives one sufficient finite certificate for a specified actual source in the **same selected model**. Nonconformal OPE columns must fill the complete integral residue left after the literal Virasoro relation columns, including the torsion directions that rational PBW projection discards. A unit minor at the parameter origin then reconstructs a whole-series witness without a new scalar denominator.

The finite uniform carrier is an additional input. Neither finite ordinary \(C_2\) nor a successful calculation in one weight supplies it. No residual-length implication for an arbitrary chosen model is used.

## Actual retained source interface

Let \(M\) be the newly selected normalized vertex order over a DVR \(R\), with uniformizer \(\pi\). Fix the original pairing, original label tensors, dual legs, and denominator clearings.

The [Virasoro reduction](positive-virasoro-source-reduction.md) gives, over the fraction field, an explicit relation-word projector \(\mathsf C_N\), its complement \(\mathsf R_N\), and retained channels
\[
\operatorname{im}\mathsf R_N
=
\bigoplus_{r+2k=N}\mathcal T_{r,k}\mathcal P_r.
\tag{1}
\]
Its retained Gram is \(\sigma_{r,k}\), and its PBW inverses have the displayed nonunit denominators. The class of \(\mathcal T_{r,k}q\) is \([\omega]^k[q]\).

Use literal integral relation columns in what follows. If a rational PBW formula must first be cleared, retain that clearing in the column and its original source record. Do not replace its image by its saturation.

Actual additional columns have the form
\[
a_n b,\qquad n\le-2,
\tag{2}
\]
with their specified labels in \(M\). For the full \(C_2\) convention, (2) is already a relation; conversion to a single \((-2)\)-product is unnecessary. The [primary OPE compiler](positive-primary-ope-source.md) computes their complete coupled rational coordinates on (1). In its notation the \((r,k)\)-entry is
\[
\frac{\gamma_{p,q,r,k}}{\sigma_{r,k}}\,
\mathsf P_r a_{p+q-r-1}b.
\tag{3}
\]
Formula (3) is an interface for identifying the surviving channels, not an integral basis change. All components of the same original pair remain one column. When only an original label submap into \(\mathcal P_p\otimes\mathcal P_q\) is allowed, retain that submap; do not enlarge it to the full primary tensor product.

## Finite uniform data

Take
\[
\mathscr B=R[t,D(t)^{-1}],\qquad D(0)\in R^\times.
\tag{4}
\]
Supply a finite free carrier \(E=\mathscr B^d\), evaluated in actual formal state families. Supply exact finite formulas for actual relation families and their literal coordinate matrices
\[
B:\mathscr B^a\longrightarrow E,\qquad
A:\mathscr B^b\longrightarrow E.
\tag{5}
\]
Here \(B\) consists of the selected integral PBW relation columns, and \(A\) consists of the additional nonconformal OPE columns. Every coefficient of every evaluated column has an actual full-\(C_2(M)\) witness. The formulas must cover the entire parameter series.

The displayed matrix identities are required to hold in this carrier. Any relation among its formal state families used in the proof must itself have an explicit column. An unspecified rational dependence cannot replace such data.

Retain the finite original source record in
\[
J/\Pi J,\qquad J=\mathscr B^c,\qquad
\Pi=\operatorname{diag}(\pi^{d_1},\ldots,\pi^{d_c}),
\tag{6}
\]
where every \(d_i\) is its fixed original clearing. Let \(S_B,S_A\) be the actual source values of the columns. Form
\[
\widehat B=
\begin{pmatrix}B&0\\S_B&\Pi\end{pmatrix},
\qquad
\widehat A=
\begin{pmatrix}A\\S_A\end{pmatrix},
\qquad
\widehat E=E\oplus J.
\tag{7}
\]
For an exact free source record, omit its \(\Pi\)-column. The auxiliary columns in (7) alter only a chosen free representative of the same source class; they add no state relation.

If the allowed tuples satisfy exact linear constraints, one may instead supply a finite free subcarrier of \(E\oplus J\) through which every column and target factors, and apply the same test there. This retains the full tuple through its specified inclusion; it does not discard a source row. The unrestricted carrier below is a convenient sufficient test, not a requirement to realize impossible source values.

## The residue condition and reconstruction

Evaluate at \(t=0\), then reduce modulo \(\pi\). Define the complete residue of the PBW presentation
\[
W=
\widehat E_k/
\operatorname{im}\overline{\widehat B(0)}.
\tag{8}
\]

**Unit criterion.** Suppose the actual nonconformal columns induce a surjection
\[
\boxed{
\overline{\widehat A(0)}:k^b\twoheadrightarrow W.
}
\tag{9}
\]
Then every supplied target tuple \(\widehat h=(h,\sigma)\in\widehat E\) has a finite uniform relation witness with its prescribed original source class.

Indeed, (9) says that
\[
C(t)=[\,\widehat B(t)\ \widehat A(t)\,]
\tag{10}
\]
has full row rank after reducing at \((\pi,t)\). Choose a square maximal column minor \(C_I(t)\) with
\[
\Delta(0)=\det C_I(0)\in R^\times.
\tag{11}
\]
Let \(\iota_I\) insert its coefficients into the full column space. The exact formula
\[
\boxed{
w(t)=
\iota_I\,
\frac{\operatorname{adj}C_I(t)}{\Delta(t)}
\,\widehat h(t)
}
\tag{12}
\]
satisfies \(C(t)w(t)=\widehat h(t)\).

Both \(D(t)\) and \(\Delta(t)\) have unit constant coefficients. Their inverses are integral formal series, so (12) has coefficients in \(R[[t]]\) and is a finite formula over \(\mathscr B[\Delta(t)^{-1}]\). Reading its two rows gives
\[
h=B w_B+A w_A,\qquad
S_Bw_B+S_Aw_A+\Pi z=\sigma.
\tag{13}
\]
The first equality is the actual whole-series relation; the second retains the original source class. Every parameter coefficient uses a finite convolution of the supplied relation witnesses. This is parameter-series inversion of a unit, with no \(\pi\)-adic completion of states.

In particular, if \(h\) represents \(H-\pi P_0\), then
\[
H\in\mathcal C_2(M)[[t]]+\pi M[[t]]
\tag{14}
\]
with the supplied source record. If \(H\) was already cleared by an original factor \(\pi^e\), that same factor remains; (12) introduces no additional scalar clearing.

Condition (9) is deliberately sufficient for the entire supplied carrier. A particular target can have a witness even when (9) fails. Such failure excludes this universal unit-minor certificate, not every possible source-specific relation.

## The torsion missed by rational projection

For the unmarked fixed-weight matrix \(B(0)\), let its nonzero Smith exponents be
\[
\nu_1,\ldots,\nu_s\ge0,\qquad \operatorname{rank}_F B(0)=s.
\]
Then
\[
\boxed{
\dim_k\operatorname{coker}\overline{B(0)}
=(d-s)+\#\{i:\nu_i>0\}.
}
\tag{15}
\]
The first term is the rational retained-channel dimension when \(B\) spans the displayed PBW word space. The second term consists of actual integral relation directions that disappear under the rational projector. The augmented matrix in (7) additionally retains the prescribed source torsion.

Thus a nonconformal matrix that is surjective on (1) can still fail (9). For example,
\[
B=\begin{pmatrix}\pi\\0\end{pmatrix},
\qquad
A=\begin{pmatrix}0\\1\end{pmatrix}
\tag{16}
\]
fills the rational retained line but leaves a nonzero residue in the first coordinate. The full combined determinant is \(\pi\). Testing (8), rather than only (1), detects that loss.

One can instead begin with rational PBW projection and an explicit nonunit witness. Then the [augmented source Bockstein criterion](ramified-source-bockstein-certificate.md#retaining-the-original-source-record) must lift its reduced source cycles before that factor can be removed. The unit criterion (9) handles the torsion directly in the original integral matrix, without first making that division.

Nonzero determinant over \(F(t)\) is insufficient for a uniform conductor. For instance \((\pi+t)^{-1}\) has coefficient denominators of unbounded depth. If a chosen minor instead has the exact factorization
\[
\Delta(t)=\pi^u\delta(t),\qquad
\delta(t)\in\mathscr B,\qquad\delta(0)\in R^\times,
\tag{17}
\]
then its adjugate gives a witness for \(\pi^u\widehat h\). The added scalar cost is explicitly \(u\); its removal requires further source data.

## Model and original-source scope

All state-label memberships, old-dual inclusions and literal source values in (5)–(7) must hold for the **same** newly chosen \(M\). They can be imposed together with the [joint finite feasibility condition](model-source-joint-feasibility.md). A unit minor obtained after changing a dual basis, dropping a source row or saturating a PBW image is not (9).

A relation in \(M\) also does not automatically become a relation in an earlier order \(A_0\). If
\[
A_0\subseteq M,\qquad \pi^sM\subseteq A_0,
\tag{18}
\]
then scaling both actual input labels gives the separate return cost
\[
\pi^{2s}\mathcal C_2(M)\subseteq\mathcal C_2(A_0).
\tag{19}
\]
If an old dual leg must first be sent from \(A_0^\#\) into \(M^\#\), its \(\pi^s\) scaling is a separate recorded input cost, one per such leg. The unit reconstruction does not cancel these costs or an original Gram clearing.

For one fixed weight, all matrices above are finite ordinary matrices. For a selected whole source, the supplied finite families must reconstruct every required coefficient. A claim about the entire full-\(C_2\) quotient requires coverage of every retained channel at every height. The unit-minor argument supplies no missing uniform carrier and no automatic such coverage.

The compact new certificate is therefore (9) on the literal integral, source-augmented PBW residue. Its proof is the explicit adjugate formula (12); the rational Schur coordinates locate the nonconformal channel problem, while the full residue matrix retains the arithmetic information needed to solve it.
