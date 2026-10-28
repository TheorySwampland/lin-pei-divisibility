# Parity of the actual exterior return

Research date: 2026-10-28. The complete exterior half-contact is even for any two integral quasiprimary inputs. This follows from their original invariant-form adjoints and controls the actual divided trace, rather than inferring its parity from the evenness of its double. The stress/quasiprimary case is included.

There is a second positive relation: the full labelled operator attached to the literal holomorphic circle witness has even characteristic Ward defect when \(D\) is even. Passing to its physical grade blocks and merging repeated labels leaves an explicit four-mode return. Only pairs of odd shifts can contribute to its parity.

Neither result settles the universal target. General witness inputs retain Möbius descendants, the surviving physical four-mode returns are not known to cancel, and the clearing scalar cannot be divided away. Indeed, on the current-free branch every integral literal circle witness has even clearing scalar.

The unit [ENTRY.md](../ENTRY.md) was reread in full for the ninth batch. The eighth-batch constructions are adopted as inputs. All formulas preserve the original duals, physical grades and pairing factor two. These are author derivations awaiting independent review. The companion [paired-return construction](exterior-paired-return.md) supplies the complete exterior operator correcting finite paired Ward rows.

## The exact half-contact

Use the conformal seed \(S\) over a dyadic DVR \(R\), with original invariant form \(B\), and let \(P=S_n\), \(D=\operatorname{rank}P\). For homogeneous \(u\in S_h\), \(v\in S_k\), write
\[
U_s=u_{h-1-s},\qquad V_s=v_{k-1-s}.
\tag{1}
\]
These modes raise physical grade by \(s\). The actual two-copy circle contact is
\[
\kappa(u,v)=((T+h)u)\otimes v+v\otimes((T+h)u),
\qquad T=L_{-1}.
\]
The accepted [exterior trace formula](dyadic-exterior-correction.md#exact-trace-of-the-exterior-contact) gives the integral scalar
\[
\boxed{
\mathcal Q_n(u,v)
=-\frac12\operatorname{Tr}_{(\Lambda^2S)_{2n}}o(\kappa(u,v))
=\sum_{j=1}^{n}j\,
\operatorname{Tr}_{S_{n-j}}
(V_{-2j}U_{2j}-U_{-2j}V_{2j}).}
\tag{2}
\]
The half in (2) is justified by its exact complete return formula. It is not applied separately to arbitrary physical matrix coefficients.

## Quasiprimary inputs have an even half-contact

Assume \(L_1u=L_1v=0\). The original VOA adjoint identity gives
\[
U_s^\dagger=(-1)^hU_{-s},\qquad
V_s^\dagger=(-1)^kV_{-s}.
\tag{3}
\]
It holds over the generic fiber and retains the original form; no perfect seed is needed. Transposition preserves ordinary trace on each finite grade, so
\[
\operatorname{Tr}_{S_{n-j}}(V_{-2j}U_{2j})
=(-1)^{h+k}
\operatorname{Tr}_{S_{n-j}}(U_{-2j}V_{2j}).
\tag{4}
\]
Every product on the right is an integral endomorphism of its displayed seed grade. Therefore
\[
\boxed{
\mathcal Q_n(u,v)
=\bigl((-1)^{h+k}-1\bigr)
\sum_{j=1}^{n}j\,
\operatorname{Tr}_{S_{n-j}}(U_{-2j}V_{2j})
\in2R.}
\tag{5}
\]
It is exactly zero if \(h+k\) is even. In particular, for an integral quasiprimary \(u\) of weight \(h\),
\[
\mathcal Q_n(\omega,u)
=\bigl((-1)^h-1\bigr)
\sum_{j=1}^{n}j\,
\operatorname{Tr}_{S_{n-j}}(L_{2j}U_{2j})
\in2R.
\tag{6}
\]
This proves that the corresponding unhalved exterior contact trace belongs to \(4R\). It is valid over ramified \(R\), without a field trace or a Frobenius identification.

The physical antisymmetric pairing remains twice the determinant pairing, as in [the exterior mode construction](dyadic-exterior-mode.md). Formula (5) concerns the literal ordinary trace of the complete mode product; it does not replace that pairing by its half.

For general homogeneous inputs, (3) is replaced by
\[
U_s^\dagger=(-1)^h
\sum_{a\ge0}(L_1^{[a]}u)_{h-1+s-a}.
\tag{7}
\]
The additional descendant terms cannot be omitted. A rational quasiprimary decomposition does not give an integral parity reduction unless its denominators and actual source operations have been controlled. Thus (5) is a proved cancellation on its stated source, not a claim about every integral circle witness.

## A full labelled holomorphic row has even characteristic defect

Retain the literal state witness
\[
\alpha\omega=\sum_i u_i\circ v_i,\qquad0\ne\alpha\in R.
\tag{8}
\]
Its complete zero-mode relation on \(P\) is
\[
\alpha n I_P
=\sum_{i=1}^N\sum_{s=1}^{n}
s(U_{i,s}V_{i,-s}-V_{i,s}U_{i,-s}).
\tag{9}
\]
Index its two signed families by \(\ell\). Write
\[
A_\ell:S_{r_\ell}\longrightarrow P,\qquad
B_\ell:P\longrightarrow S_{r_\ell},\qquad
r_\ell=n-s_\ell,\qquad
\lambda_\ell=\pm s_\ell,
\]
with \((A_\ell,B_\ell)=(U_{i,s},V_{i,-s})\) or
\((V_{i,s},U_{i,-s})\), respectively.

Keep the labels:
\[
Q=\bigoplus_\ell S_{r_\ell},\qquad
U|_{Q_\ell}=\lambda_\ell A_\ell,\qquad
V=(B_\ell)_\ell,\qquad
UV=X=\alpha nI_P,\qquad K=VU.
\tag{10}
\]
Every block
\[
K_{\ell k}=\lambda_kB_\ell A_k
\tag{11}
\]
is an actual lower-grade mode path, including paths between different physical grades. The source is the original mixed coevaluation with its labels; no lower block is discarded.

For a trace-zero operator \(R_0\), use the characteristic Ward defect
\[
\delta_C(R_0)=e_2(R_0)-\operatorname{Tr}(CR_0).
\tag{12}
\]
The corrected critical column has \(C=F+4E\), with \(F=fI_P\) on the critical block, \(f=n(2n+1)\), and zero on lower blocks. On the labelled module use the same actual lower blocks on each corresponding copy; denote the resulting operator by \(\widetilde C=\widetilde F+4\widetilde E\).

Put
\[
R_{\mathrm{full}}=\operatorname{diag}(X,-K)
\quad\text{on }P\oplus Q.
\]
Rectangular trace cyclicity gives
\[
\operatorname{Tr}R_{\mathrm{full}}=0,\qquad
\operatorname{Tr}K^2=\operatorname{Tr}X^2,\qquad
e_2(R_{\mathrm{full}})=-\operatorname{Tr}X^2.
\]
Hence the exact defect is
\[
\boxed{
\delta_{\widetilde C}(R_{\mathrm{full}})
=-\alpha nD(\alpha n+f)
-4\operatorname{Tr}(\widetilde E R_{\mathrm{full}}).}
\tag{13}
\]
If \(D\) is even, this lies in \(2R\). This is a genuine parity statement for the full labelled holomorphic transfer, with \(\alpha\) intact. It does not divide \(\alpha\), and it does not identify the mixed-grade operator \(K\) with a physical zero-mode block.

## Physical projection leaves a specified four-mode contact

The physical transfer row merges labels with the same source grade:
\[
Y_r=\sum_{\ell:r_\ell=r}\lambda_\ell B_\ell A_\ell,
\qquad
R_{\mathrm{phys}}
=X\ \oplus\!\bigoplus_{r<n}(-Y_r).
\tag{14}
\]
It is an actual sphere Ward boundary. For an edge with \(A_\ell=(a_\ell)_{m_\ell}\), its source is
\[
\lambda_\ell\sum_i
[a_\ell;m_\ell;\varphi_i;B_\ell u_i],
\]
whose two endpoint terms are precisely the upper \(A_\ell B_\ell\) block and the negative lower \(B_\ell A_\ell\) block. Thus the physical row is not an arbitrary trace-zero matrix.

The \(C\)-weighted trace is unchanged when the labels in (10) are merged:
\[
\operatorname{Tr}(C R_{\mathrm{phys}})
=\operatorname{Tr}(\widetilde C R_{\mathrm{full}}).
\tag{15}
\]
The second characteristic coefficient has the exact difference
\[
\boxed{
\delta_C(R_{\mathrm{phys}})
=\delta_{\widetilde C}(R_{\mathrm{full}})
+\mathcal J,}
\tag{16}
\]
where the integral four-mode sum is
\[
\boxed{
\begin{aligned}
\mathcal J=\sum_{\ell<k}\lambda_\ell\lambda_k
\Bigl(
&\operatorname{Tr}_P(A_\ell B_\ell A_kB_k)\\
&-\mathbf1_{r_\ell=r_k}
\operatorname{Tr}_{S_{r_\ell}}
(B_\ell A_\ell B_kA_k)
\Bigr).
\end{aligned}}
\tag{17}
\]
To prove this, compare
\(\operatorname{Tr}K^2\) with \(\sum_r\operatorname{Tr}Y_r^2\).
Their diagonal-label terms agree. Each off-diagonal label pair occurs twice by trace cyclicity, giving (17) without dividing an unproved even scalar. The first term retains cross-grade paths; the second retains the contact from merging repeated labels at the same physical grade.

On \(D\) even, (13) therefore proves
\[
\boxed{\delta_C(R_{\mathrm{phys}})\equiv\mathcal J\pmod{2R}.}
\tag{18}
\]
Only pairs with both \(s_\ell,s_k\) odd can contribute, because \(\lambda_\ell=\pm s_\ell\). If \(n\) is odd, their lower physical grades \(r_\ell,r_k\) are even. This identifies a smaller, explicit collection of original four-mode returns. No argument here sets their parity to zero.

The half-contact in (2) and the four-mode contact (17) are different observations. The former uses even shifts \(2j\) through grades \(n-j,n+j\); the latter arises from physical projection and label merging of the critical holomorphic row. Relating them requires the actual commutator and exterior correction, not an identification based solely on their desired scalar value.

## The actual quadratic exterior correction to paired rows

The companion [paired-return note](exterior-paired-return.md) constructs a further genuine mode operation. For a positive-degree pair \(A:Q\to P\), \(B:P\to Q\), let
\[
R=\operatorname{diag}(AB,-BA)
\]
and let \(T=C(A,B)\) act on the mixed exterior block. It has
\[
\operatorname{Tr}T=-\operatorname{Tr}(AB),\qquad
T^2=AB\otimes BA.
\]
For a full finite paired-row presentation \(R_{\mathrm{tot}}=\sum_\ell\lambda_\ell R_\ell\), the actual exterior operator
\[
G=T_{\mathrm{tot}}^2-d\Gamma(F)T_{\mathrm{tot}}
-\sum_{\ell<k}\lambda_\ell\lambda_k C(R_\ell,R_k),
\qquad
T_{\mathrm{tot}}=\sum_\ell\lambda_\ell T_\ell,
\]
satisfies the integral identity
\[
\boxed{
\begin{aligned}
\delta_C(R_{\mathrm{tot}})+\operatorname{Tr}G
={}&2\sum_\ell\lambda_\ell^2e_2(A_\ell B_\ell)\\
&+2\sum_{\ell<k}\lambda_\ell\lambda_k
\operatorname{Tr}(T_\ell T_k)
-4\operatorname{Tr}(E R_{\mathrm{tot}}).
\end{aligned}}
\tag{19}
\]
Thus it corrects the paired-row defect modulo two over every dyadic DVR. The cross terms are real exterior and four-mode operations, with the original physical grade labels retained.

The ordinary circle contact supplies the linear \(T\)-part with its mode-shift weight. It does not automatically supply \(G\), its mixed exterior term, or a descent through all current relations. Zero-shift commutators are separate: their defect contains
\[
e_2([A,B])=\operatorname{Tr}(A^2B^2)-\operatorname{Tr}(ABAB).
\tag{20}
\]
Splitting one physical grade into two labelled copies would omit the first term unless its comparison contact is restored.

The [characteristic Ward analysis](characteristic-ward-descent.md#even-primary-mode-return-descent) proves an additional positive cancellation for its actual Virasoro connection rows with even-weight primary inputs. Its ordinary Virasoro word theorem also kills instances of (2) and (17) whose retained mode expansions are integral ordinary Virasoro words; this does not include an arbitrary divided Virasoro overorder without its normalization. These are partial parity results. Odd-primary, general Möbius-descendant, and mixed strong-generator return terms remain.

## An even clearing is unavoidable when currents vanish

There is a general source restriction on (8) when \(V_1=0\):
\[
\boxed{\alpha\in2R.}
\tag{21}
\]
For homogeneous \(u\in S_h\), \(v\in S_k\), the components of
\(u\circ v\) have weights \(h+k-j+1\), \(0\le j\le h\), hence minimum \(k+1\). If \(k\ge2\), none has weight two. There are no \(k=1\) states on this branch. For \(v\) a scalar vacuum, the exact creation formula is
\[
u\circ\mathbf1=Tu+hu.
\]
Its weight-two component can only come from \(u\in S_2\), and equals \(2u\). Taking the weight-two component of (8) therefore gives
\[
\alpha\omega\in2S_2.
\]
The proven saturation \(S_2\cap K\omega=R\omega\) implies \(\alpha/2\in R\), proving (21).

Accordingly the accepted exterior identity
\(e_2(K)=\alpha^2n^2\binom D2\) cannot detect the residual parity on the entire current-free branch without a further divided or Bockstein comparison. Multiplying a physical grading coherence by \(\alpha/2\) is integral, but does not divide the full holomorphic witness, its descendants, or its four-mode returns by two. No such division is made here.

## Remaining parity

The complete half-contact is now proved even on the quasiprimary pair source (5). The full labelled holomorphic transfer also has even characteristic defect (13). Their remaining physical comparison is the explicit four-mode sum (17), together with the descendant terms in (7) and the separate zero-shift contact (20).

The companion correction (19) realizes the required additional quadratic operator, but its compatibility with all chiral relations has not been proved. A universal argument still has to control these surviving actual returns while preserving the split vacuum coefficient \(-2n\binom D2\), the physical pairing factor two, and the nonunit clearing. No proof of that final cancellation or full-scope counterexample has been obtained.
