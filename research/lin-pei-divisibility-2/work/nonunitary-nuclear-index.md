# Nonunitary nuclear completion and the selected index

Research date: 2026-10-27. The [entry](../ENTRY.md), pinned problem and input guide were read in full. The full strongly rational holomorphic complex VOA class is retained. The existing [relative index class](relative-index-class.md), [finite eta realization](net-relative-pairing.md) and [integral cyclic cycle](integral-derived-sewing.md) are inputs, without a new audit.

This note constructs an actual nuclear completion of the nonunitary Wightman state domain and identifies a concrete failure of an attempted comparison with Hilbert trace ideals. Even for an actual target, an auxiliary Hilbert norm compatible with its invariant bilinear form can make the first translation field unbounded after every positive-width annulus, while the annuli themselves remain trace class. Thus nuclearity of the state topology, boundedness of the bilinear form and scalar sewing convergence do not by themselves establish the desired operator-ideal comparison.

The selected arithmetic class also has an ordinary Fredholm-determinant representative with a zero at the critical energy. Its twelfth-root obstruction is exactly the original eta phase. This is a precise remaining root problem, not a proof of its vanishing. Neither the adverse Hilbert completion nor the undamped-cap limitation below excludes a better completion or an OPE-compatible renormalized construction.

## An actual nuclear state completion

Let \(V\) be a target and choose a countable quasiprimary generating set \(S\). Such a choice is available from the positive-energy Möbius decomposition; finite-dimensional grades make the union countable. Write \(\mathcal F=\{Y(s,-):s\in S\}\). The actual smeared-field construction of [Carpi–Raymond–Tanimoto–Tener, arXiv:2409.08454v2, Theorem 3.11](https://arxiv.org/html/2409.08454v2#S3.SS1) gives

\[
V\subset\mathcal D\subset\prod_{m\geq0}V_m,
\qquad
\mathcal D=\operatorname{span}\{
Y(s_1,f_1)\cdots Y(s_k,f_k)\mathbf1\}.
\tag{1}
\]

Give \(\mathcal D\) the \(\mathcal F\)-strong topology of their Definition 2.5: the finest locally convex topology making all smeared-field word maps continuous. Their Lemmas 2.7–2.8 make this topology Hausdorff and each fixed smeared field continuous. These statements require no Hermitian form.

**Proposition.** The space \(\mathcal D\) is nuclear. Its Hausdorff completion \(\widehat{\mathcal D}\) is a complete nuclear locally convex space, and every fixed smeared generator extends continuously to it.

**Proof.** For a word \(w=(s_1,\ldots,s_k)\) in \(S\), put

\[
E_w=C^\infty(S^1)^{\otimes_\pi k},
\qquad
E=\bigoplus_{w\in S^*}E_w,
\tag{2}
\]

where the projective tensor products are initially **uncompleted**. This convention is required because \(\mathcal D\) need not be complete. Vacuum-word evaluation gives a surjection \(Q:E\to\mathcal D\).

Its quotient topology is exactly the \(\mathcal F\)-strong topology. Indeed, vacuum words are among the defining maps. Conversely, every \(\Phi\in\mathcal D\) is a finite sum of vacuum words with fixed test functions. A word acting on \(\Phi\) is therefore a finite sum of longer vacuum-word maps, precomposed with the continuous map that inserts those fixed test functions. Thus the vacuum maps already generate the full final topology.

The space \(C^\infty(S^1)\) is nuclear, as follows from its Fourier Sobolev seminorms and the summability of \(\sum_{j\in\mathbb Z}(1+j^2)^{-1}\). Finite projective tensor products, countable locally convex direct sums, Hausdorff quotients and completion preserve nuclearity. These permanence statements apply to the incomplete tensor products in (2); see [Grothendieck, Bourbaki exposé 69, §2.1 and §2.2, Theorem 5](https://numdam.org/item/SB_1951-1954__2__193_0.pdf). Since the quotient is Hausdorff, \(\ker Q\) is closed. The assertions follow, with fixed smeared fields extended by continuity. ∎

The invariant symmetric bilinear form \(B\) on \(V\) extends to a jointly continuous invariant form on \(\mathcal D\) by [Carpi–Raymond–Tanimoto–Tener, Definition 4.2 and Theorem 4.3](https://arxiv.org/html/2409.08454v2#S4), and then continuously to the completion. Nondegeneracy on the completion is not asserted here. In particular, the proposition supplies actual OPE operations on a nuclear state topology without constructing a positive invariant form.

Nuclearity of a locally convex **space** does not assert that each of its continuous endomorphisms is a nuclear **operator**. The proposition does not identify a trace of its annulus action with \(Z_V\), or supply a trace-class cap in the same completed tensor category.

## The precise existing sewing scope

[Huang I, arXiv:math/9808022v1, Theorem 1.8](https://arxiv.org/abs/math/9808022) constructs a complete locally convex state completion for a finitely generated grading-restricted vertex algebra. [Huang II, arXiv:math/0010326v1, Theorems 2.6, 3.5 and 4.2](https://arxiv.org/abs/math/0010326) supplies continuous annulus operations, multiplication and the genus-zero determinant-twisted operad action. These theorem statements do not supply Hilbert trace ideals or an undamped coevaluation.

Higher-genus scalar convergence is already available. [Gui–Zhang II, arXiv:2411.07707v3, Definitions 4.1–4.5 and Theorem 4.9](https://arxiv.org/pdf/2411.07707v3) uses the formal graded coevaluation and proves convergence for each fixed external state, uniformly on compact parameter sets. [Gui–Zhang III, arXiv:2503.23995v3, Theorem 3.7](https://arxiv.org/html/2503.23995v3#S3.SS2) identifies sewn conformal blocks with a coend in \(\mathrm{Vect}\). These are actual all-genus OPE statements; they do not state a Schatten-norm estimate on a chosen state-space completion.

There is also genuine nonunitary analytic continuation of local products. [Tener, arXiv:2506.10625v2, Theorem A = Theorem 3.10](https://arxiv.org/html/2506.10625v2#S3) proves imaginary Möbius continuation without an invariant form. Its Theorem B and KMS corollary additionally assume a nondegenerate invariant Hermitian form and PCT. They do not supply Hilbert functional calculus for a VOA with only its symmetric bilinear form.

Thus the missing input is not the existence of local nonunitary fields or higher-genus scalar sewing. It is a comparison that transports the actual field operations into an appropriate trace/index theory and cancels the selected integral anomaly.

## An exact operator-ideal criterion

Choose a \(B\)-orthonormal basis in each grade and declare their union orthonormal for an auxiliary Hilbert space \(\mathcal H\). The resulting positive Hermitian form need not be invariant under the VOA. In these coordinates

\[
B(x,y)=\sum_i x_i y_i
\tag{3}
\]

is bounded, and \(L_0\) is a nonnegative self-adjoint operator with its original grading. For \(t>0\),

\[
C_t=\sum_{m,i}e^{-tm}e_{m,i}\otimes e_{m,i}
\in\mathcal H\widehat\otimes_\pi\mathcal H,
\qquad
\|C_t\|_\pi=\sum_m d_m e^{-tm},
\quad d_m=\dim V_m.
\tag{4}
\]

Under contraction with (3), this tensor is the trace-class operator \(e^{-tL_0}\). The equality of norms follows from the isometric identification with trace-class operators and their singular values.

Let \(A\) be an actual homogeneous mode of energy shift \(s\), and let \(A_m:V_m\to V_{m+s}\) be its finite matrix. Its finite-energy action is closable: its Hilbert adjoint contains the algebraic direct sum of the transposed conjugate finite blocks. The maximal block closure of \(Ae^{-tL_0}\) is trace class exactly when

\[
\boxed{\quad
\sum_{m\geq0}e^{-tm}\|A_m\|_1<\infty.
\quad}
\tag{5}
\]

Equivalently, the formal inserted tensor \((A\otimes1)C_t\) belongs to the projective Hilbert tensor product exactly under (5). Its Hilbert tensor norm is finite exactly when

\[
\sum_m e^{-2tm}\|A_m\|_{\mathrm{HS}}^2<\infty.
\tag{6}
\]

These follow because distinct input and output grades are orthogonal, so the singular values are the union of those of the weighted finite blocks. They are exact tests for the proposed completion, with no OPE terms discarded. In particular, convergence of \(\sum_m d_m e^{-tm}\) is not the estimate (5).

## A failure using the actual translation field

**Proposition.** Every target admits a \(B\)-compatible Hilbert completion as above in which \(L_{-1}e^{-tL_0}\) is unbounded for every \(t>0\). The annuli in (4) remain trace class, and the underlying VOA and all its scalar conformal blocks are unchanged.

**Proof.** Put \(c=24n\). Two actual quasiprimary states are

\[
u=\omega,
\qquad
v=L_{-2}^2\mathbf1-\frac35L_{-4}\mathbf1.
\tag{7}
\]

The Virasoro commutator gives

\[
B(u,u)=\frac c2,
\quad L_1v=0,
\quad B(v,v)=\frac{c(5c+22)}{10}\ne0.
\tag{8}
\]

For a normalized quasiprimary \(a\) of weight \(h>0\), its translation tower has

\[
B(L_{-1}^ka,L_{-1}^ka)=k!(2h)_k,
\qquad
L_{-1}a_m=\sqrt{(m-h+1)(m+h)}\,a_{m+1},
\tag{9}
\]

where \(a_m\) is the normalized descendant of weight \(m\). The two towers of (7) are \(B\)-orthogonal: move the excess \(L_{-1}\)'s to \(L_1\)'s on the higher-weight quasiprimary. Thus for every \(m\geq4\) they form a nondegenerate two-dimensional subspace \(U_m\subset V_m\), and the translation matrix between these subspaces is

\[
D_m=\operatorname{diag}\left(
\sqrt{(m-1)(m+2)},
\sqrt{(m-3)(m+4)}
\right).
\tag{10}
\]

Extend these bases to \(B\)-orthonormal bases of the full grades. On \(U_m\), change basis by the identity for odd \(m\), and for even \(m\) by

\[
O(m^2)=
\begin{pmatrix}
\cosh(m^2)&i\sinh(m^2)\\
-i\sinh(m^2)&\cosh(m^2)
\end{pmatrix}.
\tag{11}
\]

Since \(O(a)^tO(a)=I\), these are still \(B\)-orthonormal bases. Their ordinary operator norms satisfy \(\|O(a)\|=\|O(a)^{-1}\|=e^a\). Declare the new bases orthonormal in \(\mathcal H\).

For odd \(m\geq5\), the new translation matrix on \(U_m\to U_{m+1}\) is \(O((m+1)^2)^{-1}D_m\), so

\[
\|L_{-1}|_{V_m}\|
\geq e^{(m+1)^2}\sqrt{(m-3)(m+4)}.
\tag{12}
\]

Multiplication by \(e^{-tm}\) cannot bound this subsequence. Equations (3)–(4) still hold in the new bases. All changes concern the auxiliary Hilbert norm; the actual state-field map, bilinear pairing and scalar sewing identities have not been altered. ∎

The same argument defeats damping on both sides by any fixed positive widths. It disproves an automatic passage from bilinear-compatible Hilbertization and scalar convergence to trace-class field insertions. It does not disprove the existence of a suitable Hilbert norm or another operator ideal. In particular it does not assert that the nuclear Wightman completion above embeds continuously into this deliberately adverse Hilbert space.

There is a sharper incompatibility with the actual Wightman domain. Include \(\omega\) in \(S\) and choose a smooth test function whose coefficients multiplying \(L_{-m}\mathbf1\) are \(e^{-m}\). Its actual smeared vacuum state is

\[
\Phi=\sum_{m\geq2}e^{-m}L_{-m}\mathbf1\in\mathcal D.
\tag{12a}
\]

The test function is smooth because its Fourier coefficients decay exponentially. Since

\[
L_{-1}^{m-2}\omega=(m-2)!L_{-m}\mathbf1,
\qquad
B(L_{-m}\mathbf1,L_{-m}\mathbf1)=\frac c{12}(m^3-m),
\tag{12b}
\]

its grade-\(m\) vector is in the first tower. On the even grades the new norm is at least

\[
\|e^{-m}L_{-m}\mathbf1\|_{\mathcal H}
\geq\frac{e^{m^2-m}}{\sqrt2}
\sqrt{\frac c{12}(m^3-m)}.
\tag{12c}
\]

Consequently \(\Phi\notin\mathcal H\). Inside the common algebraic product \(\prod_mV_m\), even the uncompleted actual Wightman domain fails to be contained in this Hilbert completion. This identifies a concrete state that a purported grade-preserving analytic comparison would have to transport.

## The energy determinant and its critical root

For any of the Hilbert completions above, define the actual trace-class operator and Fredholm determinant

\[
K_t=e^{-t(L_0-n)},
\qquad
F_t(z)=\det(1-zK_t)
=\prod_{m\geq0}(1-ze^{-t(m-n)})^{d_m}.
\tag{13}
\]

The product converges locally uniformly in \(z\). Around \(z=1\), choose a disk containing no other spectral zero. Then

\[
F_t(z)=(1-z)^{d_n}G_t(z),
\qquad G_t(1)\ne0.
\tag{14}
\]

**Proposition.** There is a single-valued holomorphic function \(R_t\) on this disk with \(R_t^{12}=F_t^n\) if and only if \(12\mid nd_n\).

**Proof.** The order of the zero on the right is \(nd_n\), which must be divisible by twelve. Conversely, if \(nd_n=12k\), take a holomorphic logarithm of the nonvanishing factor \(G_t\) on the disk and set \(R_t=(1-z)^k\exp((n/12)\log G_t)\). ∎

The local root on a slit disk has monodromy

\[
\exp\left(\frac1{12}\oint d\log F_t^n\right)
=\exp\left(2\pi i\frac{nd_n}{12}\right)
=\exp\bigl(2\pi i\chi_V(b_n)\bigr).
\tag{15}
\]

The last equality uses the already constructed finite eta character. Ordinary argument-principle integrality gives only

\[
\frac1{2\pi i}\oint d\log F_t^n=nd_n\in\mathbb Z.
\tag{16}
\]

It does not divide this integer by twelve. Local roots away from the zero in (14) always exist and do not address (15). Multiplication by a holomorphic unit near the critical zero cannot change its order or remove this obstruction.

This determinant retains the selected grade exactly and is independent of the artificial grade norms. But \(z\) is an auxiliary spectral variable, not a sewing parameter already identified by the conformal-block theorems. Constructing an OPE-derived twelfth-power identity or compatible root through the critical zero would be the required new operation. Equation (15) alone merely realizes the existing fractional class again.

## The limit of elementary energy regularization

Two universal analytic facts delimit shortcuts through (13). Modular inversion and the vacuum give, as \(t\downarrow0\),

\[
\operatorname{Tr}e^{-tL_0}
=e^{-nt}Z_V\left(\frac{it}{2\pi}\right)
=\exp\left(\frac{4\pi^2n}{t}-nt\right)
\left(1+O(e^{-4\pi^2/t})\right).
\tag{17}
\]

First, \(C_t\) cannot converge in projective Hilbert tensor norm to an undamped coevaluation. Such a tensor would induce the identity on \(\mathcal H\), which is not trace class. This is an obstruction to that particular limit, including in unitary examples; it is not an obstruction to every renormalized or positive-width index construction.

Second, \(1+L_0\) has no trace-class negative power. If \(\sum_m d_m(1+m)^{-p}<\infty\) for some \(p>0\), the bound \(e^{-tm}(1+m)^p\leq C_pt^{-p}\) would contradict (17). Thus its ordinary spectral-zeta series has no half-plane of convergence. Heat/\(\theta\)-summability remains available, as does the Fredholm determinant (13); conventional spectral-zeta continuation cannot simply be invoked from an initial trace-class half-plane.

## Remaining comparison

The nonunitary nuclear domain in (1)–(2) uses actual local fields. The adverse completion in (7)–(12) pinpoints why attaching a trace-class annulus to an arbitrary bilinear Hilbert completion does not transport those fields into the same trace ideal. All-genus scalar sewing does not state the missing estimate (5). These are distinct from the earlier integral-model discriminant and source-denominator obstructions.

Even after a successful operator-ideal comparison, a further integral operation is required: a root through the selected zero (14), or an equivalent OPE-compatible cancellation of \(\chi_V(b_n)\). The existing cyclic source and its nonzero-mode return defects must be transported; replacing them by a scalar local logarithm or deleting the critical zero loses the required normalization. No such operation has been obtained here, and the universal Lin–Pei proposition remains unresolved.
