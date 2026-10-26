# Word-source cap and cup

Research date: 2026-10-27. This note examines canonical ways to enlarge the actual word sources in [positive coupon selection](positive-coupon-selection.md). It proves exact finite trace density from the vacuum projector, but shows that the resulting basis-free cap–cup map has Gram operator \(M\otimes M\), where \(M=AA^t\) is the original word-source Gram operator. Exterior determinants and block cap–cup closure also retain its generalized zero-spectral obstruction. A separate actual Virasoro construction gives positive scalar embeddings in every target, while preserving the same obstruction.

These are author deductions for the existing target class. They do not prove that a required actual Gram operator is singular, and do not rule out source reweighting by additional OPE tensors or slotwise contractions. The purpose is to distinguish a proved finite density statement from a canonical selection of a nondegenerate allowed source.

## Actual word evaluation

Let \(V\) be a simple self-contragredient VOA of CFT type, with normalized invariant symmetric bilinear form \(B\). Choose \(d\geq2\) and

\[
 E=\bigoplus_{1\leq h\leq d}V_h
 \tag{1}
\]

strongly generating \(V\), and let

\[
 H=\bigoplus_{0\leq h\leq N}V_h,\qquad N\geq d.
 \tag{2}
\]

All target VOAs permit these choices. The restriction of \(B\) to \(H\) is nondegenerate.

Take all negative-word types of total conformal weight at most \(N\), with letters in \(E\):

\[
 e^1_{(-m_1)}\cdots e^\ell_{(-m_\ell)}\mathbf1,
 \qquad m_i\geq1.
 \tag{3}
\]

There are finitely many such types because each letter raises weight by at least one. Let \(P\) be the direct sum of their tensor-product source spaces, including the empty word, and let

\[
 A:P\longrightarrow H
 \tag{4}
\]

be actual evaluation. Strong generation makes \(A\) surjective. Give \(P\) the tensor-product bilinear form induced by \(B\), using the same positive reference real forms as in the preceding coupon construction. The relevant complex bilinear Gram operator is

\[
 M=AA^t\in\operatorname{End}(H).
 \tag{5}
\]

Surjectivity in (4) is used below, but no invertibility of (5) is inferred from it.

## Vacuum density

The actual vacuum projection on \(H\) is the polynomial

\[
 P_0=\prod_{j=1}^{N}\left(1-\frac{L_0}{j}\right)
 =\mathbf1\,B(\mathbf1,\cdot).
 \tag{6}
\]

For a negative word with output \(u\), let \(T_u\) denote its product of compressed mode operators on \(H\). All intermediate weights of its application to the vacuum lie between \(0\) and \(N\), so

\[
 T_u\mathbf1=u.
 \tag{7}
\]

The bilinear transpose of each creation mode is again a finite sum of actual modes. For \(e\) of weight \(h\),

\[
 \bigl(e_{(-m)}\bigr)^t
 =
 (-1)^h\sum_{j\geq0}\frac1{j!}
 (L_1^j e)_{(2h+m-j-2)}.
 \tag{8}
\]

Every term in (8) lowers conformal weight by \(h+m-1>0\). Because \(E\) contains whole grades and \(L_1V_1=0\), its nonzero state labels \(L_1^j e\) remain in \(E\). Compression and transpose commute since \(H\) is a sum of mutually orthogonal grades.

**Proposition 1.** The actual compressed \(E\)-mode algebra on \(H\) is \(\operatorname{End}(H)\). More explicitly, for any two negative-word outputs \(u,v\),

\[
 T_uP_0T_v^t
 =
 u\,B(v,\cdot).
 \tag{9}
\]

**Proof.** For \(w\in H\), invariance and (6)–(7) give

\[
 T_uP_0T_v^t w
 =T_u\mathbf1\,B(\mathbf1,T_v^tw)
 =u\,B(T_v\mathbf1,w)
 =u\,B(v,w).
 \tag{10}
\]

Negative-word outputs span \(H\), and \(B\) is nondegenerate. Hence the operators on the right of (9) span all rank-one operators, and therefore all of \(\operatorname{End}(H)\). Equation (6) lies in the same compressed mode algebra because \(L_0=\omega_{(1)}\) and \(\omega\in E\). \(\square\)

This is finite trace density proved by literal vacuum cap and cup operations; no abstract density theorem or completion is needed.

For example, choose negative-word outputs \(w_1,\ldots,w_D\) forming a basis of \(H\), where \(D=\dim H\). Their state Gram matrix

\[
 G_{ij}=B(w_i,w_j)
 \tag{11}
\]

is invertible. The raw rank-one operators \(X_{ij}=w_iB(w_j,\cdot)\) have trace pairing

\[
 \operatorname{Tr}_H(X_{ij}X_{k\ell})
 =G_{jk}G_{\ell i},
 \tag{12}
\]

which is nondegenerate. Using \(G^{-1}\) produces actual matrix units.

The choice of the basis words in (11) also chooses their individual generator inputs. The determinant of their Gram matrix is a scalar contraction in that marked data. This proves existence of a finite nondegenerate trace frame, but does not express its selection as a rational covariant of the unmarked original OPE tensors.

## Density Gram

Keep every allowed word input open instead of selecting a basis. The corresponding canonical cap–cup density map is

\[
 \begin{aligned}
 \Psi:P\otimes P&\longrightarrow\operatorname{End}(H),\\
 \Psi(p\otimes q)(w)&=A(p)B(A(q),w).
 \end{aligned}
 \tag{13}
\]

Equip \(\operatorname{End}(H)\) with the bilinear extension of its positive reference Hilbert–Schmidt form,

\[
 \langle X,Y\rangle_{\mathrm{HS}}
 =\operatorname{Tr}_H(X^tY).
 \tag{14}
\]

The identification \(H\otimes H\to\operatorname{End}(H)\), \(u\otimes v\mapsto uB(v,\cdot)\), is an isometry for these bilinear forms.

**Proposition 2.** The actual map \(\Psi\) is surjective, and its Gram operator is

\[
 \Psi\Psi^t=M\otimes M.
 \tag{15}
\]

In particular,

\[
 \det(\Psi\Psi^t)=\det(M)^{2D}.
 \tag{16}
\]

**Proof.** Under the displayed identification, \(\Psi=A\otimes A\). Its surjectivity follows from that of \(A\), and (15) follows by taking the tensor-product transpose. The determinant formula is the standard determinant of a tensor product of two \(D\times D\) matrices. \(\square\)

Thus the basis-free density construction does not repair a singular \(M\). A nondegenerate trace frame exists by (11)–(12), while the Gram of the canonical full source retains precisely the difficulty that source selection was intended to remove.

The trace form \(\operatorname{Tr}(XY)\) in (12) and the form \(\operatorname{Tr}(X^tY)\) in (14) should also remain distinct. The former establishes algebraic trace density. The latter is the bilinear polynomial corresponding to the reference positive real tensor form and hence is the one relevant to the Reynolds-square cone.

## Block closure obstruction

There is a general diagrammatic limitation on using a single evaluation map to repair itself.

For this paragraph only, treat \(P\) and \(Q\) as two whole orthogonal vector spaces, and let \(A:P\to Q\). Consider morphisms built from

* \(A\) and its bilinear transpose;
* identities, permutations, and the evaluation and coevaluation for the whole spaces \(P,Q\);
* tensor products, composition, finite direct sums, and real linear combinations.

Allow a new source to be a finite direct sum of tensor powers of \(P\), and let \(\widetilde A\) be any map from that source to \(Q\) constructed in this way. Exterior source powers are included by applying antisymmetrizers.

**Proposition 3.** Put \(M=AA^t\). Then

\[
 \widetilde A\widetilde A^t=p(M),
 \qquad p(0)=0,
 \tag{17}
\]

where the coefficients of \(p\) are polynomials in dimension factors and the traces \(\operatorname{Tr}(M^j)\). The generalized zero-eigenspace of \(M\) therefore remains a zero-spectral subspace for \(\widetilde A\widetilde A^t\).

**Proof.** Every coupon in this restricted diagram class has two incident edges. A fully expanded diagram is consequently a disjoint union of paths and cycles. Glue a diagram for \(\widetilde A\) to a transposed diagram along all source edges.

There is one remaining path between the two external \(Q\) edges. Since the original source has only \(P\) edges, this path crosses \(A\) at least once on each side. After cancelling consecutive caps and cups, its contribution is \(M^j\) for some \(j\geq1\). Every closed component contributes a dimension or a trace of a power of \(M\); positive powers of \(A^tA\) and \(AA^t\) have the same trace. Summing the diagrams proves (17).

On the generalized zero-eigenspace, \(M\) is nilpotent. Any polynomial in \(M\) with zero constant term is again nilpotent there. \(\square\)

Let \(P_*(M)\) denote the nonzero-spectral projector used in [the selected inverse](positive-coupon-selection.md#selected-spectral-inverse). If

\[
 (1-P_*(M))F\ne0,
 \tag{18}
\]

then no enlargement covered by Proposition 3 makes its selected inverse solve the required lifting equation. Its new nonzero-spectral projector still vanishes on the component in (18). In particular, \(\det M=0\) cannot become a nonzero determinant by such an enlargement.

The scope restriction is essential. An actual word source is usually \(P=\bigotimes_iE_{h_i}\). Rewiring or inserting an OPE map in its individual \(E_{h_i}\) slots supplies additional endomorphisms of \(P\), and is not restricted to the block diagram class above. Such operations can produce \(ACA^t\) with \(C\) not polynomial in \(A^tA\). Proposition 3 leaves that route open.

## Exterior determinant

Suppose \(\dim Q=m\), and form

\[
 \bigwedge\nolimits^m A:
 \bigwedge\nolimits^mP\longrightarrow
 \bigwedge\nolimits^mQ.
 \tag{19}
\]

Its codomain is one-dimensional. The exact cap–cup contraction is

\[
 \left(\bigwedge\nolimits^mA\right)
 \left(\bigwedge\nolimits^mA\right)^t
 =
 \det(AA^t).
 \tag{20}
\]

Surjectivity of \(A\) says that the Plücker vector in (19) is nonzero. It does not say that its bilinear self-contraction (20) is nonzero. Thus passing to the top exterior power does not, by itself, choose a nonisotropic source minor.

More generally, the full contraction of \(\bigwedge^r A\) is

\[
 \operatorname{Tr}\!\left(\bigwedge\nolimits^r M\right)
 =e_r(M).
 \tag{21}
\]

These are the characteristic coefficients already used in the spectral inverse. They detect nonzero eigenvalues with their multiplicities, while retaining the possible discrepancy between \(\operatorname{rank}A\) and the nonzero spectral rank of \(M\).

## Actual Virasoro excursion

There is an independently positive scalar cap–cup identity in every target. Fix a grade \(h\), take \(r>h\) with \(r\geq2\), and set

\[
 C=L_{-r}:V_h\longrightarrow V_{h+r}.
 \tag{22}
\]

The invariant form gives \(C^t=L_r\). Since \(L_rV_h=0\),

\[
 C^tC
 =
 L_rL_{-r}|_{V_h}
 =
 \left(2rh+\frac c{12}(r^3-r)\right)I_{V_h}
 =\alpha_{h,r}I_{V_h}.
 \tag{23}
\]

For the target central charges \(c=24n>0\), the scalar \(\alpha_{h,r}\) is positive. In particular, \(C\) is injective and its image is nondegenerate for \(B\).

Nevertheless, if \(A:P\to V_h\) is a word evaluation, then

\[
 (CA)^t(CA)=\alpha_{h,r}A^tA,\qquad
 C^t(CA)=\alpha_{h,r}A.
 \tag{24}
\]

Moreover, on the orthogonal decomposition

\[
 V_{h+r}=\operatorname{im}C\oplus\ker C^t,
 \tag{25}
\]

the target Gram of \(CA\) acts as

\[
 (CA)(CA)^t
 \simeq \alpha_{h,r}M\oplus0.
 \tag{26}
\]

Thus the positive scalar return in (23) scales the nonzero spectrum of the original word Gram and preserves its generalized zero-spectral part. Returning to the original grade merely rescales the original evaluation. Finite direct sums of such excursions give the same limitation.

This statement concerns the particular scalar Virasoro excursions (22). It does not exclude mixed OPE excursions whose returned operator is non-scalar.

## Remaining source choice

The actual vacuum map proves full finite trace density, and the actual Virasoro relation supplies positive scalar embeddings. The displayed identities show why neither statement alone produces the needed nondegenerate unmarked word source:

| Construction | Exact Gram effect | What remains |
| --- | --- | --- |
| Vacuum rank-one density | \(M\mapsto M\otimes M\) | A nondegenerate source summand must still be selected. |
| Block cap and cup closure | \(M\mapsto p(M)\), \(p(0)=0\) | The generalized zero-spectral component survives. |
| Exterior contraction | \(M\mapsto e_r(M)\) | A nonzero Plücker vector may have zero bilinear norm. |
| Scalar Virasoro excursion | \(M\mapsto\alpha M\oplus0\) | The old spectral defect is unchanged. |

The remaining constructive option is additional actual multiplication acting on source slots, or another covariant rule that selects a nondegenerate summand. Such a rule must preserve the negative-word, \(C_2\), or Zhu-circle type of its evaluation map. No universal identity \(P_*F=F\), original OPE reflection positivity, or Lin–Pei divisibility conclusion is established here.
