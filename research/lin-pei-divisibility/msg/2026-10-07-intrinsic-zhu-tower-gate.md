# Intrinsic Zhu tower gate

Status: a bounded negative result for the **unmarked** associative-algebra data of a holomorphic VOA. The complete higher Zhu bimodule tower, including composition, shift quotient, bilinear transpose, and the conformal energy element, can be constructed from any nonnegative graded dimension sequence. Adding it to the established formal Virasoro countermodels therefore does not force Lin–Pei. The common state-to-mode maps and their conformal-weight filtration are deliberately outside the statement. No VOA counterexample or obstruction to using actual OPE information is asserted.

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read. This gate uses holomorphy intrinsically and assumes neither unitarity nor an integral form. It reuses the established [higher Zhu realization](../work/higher-zhu-realization.md) and [formal Virasoro countermodels](../work/modular-route.md).

## Zeroth quotient

For a strongly rational holomorphic VOA of CFT type, the only irreducible Zhu module is the vacuum line, and semisimplicity gives

\[
A_0(V)=\mathbb C.
\]

Its quotient filtration by conformal weight is already exhausted in degree zero, since the vacuum maps to its identity. Consequently the standard map from the \(C_2\)-Poisson algebra is only

\[
R_V=V/C_2(V)\longrightarrow\operatorname{gr}A_0(V)=\mathbb C,
\]

the augmentation that kills every positive weight. It carries no positive-weight rank. A Hochschild calculation on this target cannot recover those discarded dimensions. This does not discard the multiplication of \(R_V\) itself, which is additional information.

## Complete matrix system

Let \(E=\bigoplus_{a\ge0}E_a\) be any graded complex vector space with finite nonnegative dimensions and \(\dim E_0=1\). Set \(E_a=0\) for \(a<0\). For \(r,s\ge0\), put

\[
\mathcal B_{r,s}(E)
=\bigoplus_{\ell=0}^{\min(r,s)}
\operatorname{Hom}_{\mathbb C}(E_{s-\ell},E_{r-\ell}),
\qquad
\mathcal B_r=\mathcal B_{r,r}.
\tag{1}
\]

Thus \(\mathcal B_r=\bigoplus_{a=0}^r\operatorname{End}(E_a)\), omitting zero spaces. The following structures require no condition on the positive dimensions.

For \(X\in\mathcal B_{r,t}\) and \(Y\in\mathcal B_{t,s}\), define

\[
(XY)_\ell=
\begin{cases}
X_\ell Y_\ell,&\ell\le\min(r,s,t),\\
0,&\min(r,s,t)<\ell\le\min(r,s).
\end{cases}
\tag{2}
\]

Matrix composition gives an associative map

\[
\mathcal B_{r,t}\otimes_{\mathcal B_t}\mathcal B_{t,s}
\longrightarrow\mathcal B_{r,s}.
\]

The zero-space convention handles vanishing intermediate grades. These maps need not be surjective. The identities in the diagonal algebras act as identities on every bimodule.

For \(r,s\ge1\), the shift quotient

\[
\pi:\mathcal B_{r,s}\twoheadrightarrow\mathcal B_{r-1,s-1},
\qquad (\pi X)_\ell=X_{\ell+1},
\tag{3}
\]

deletes the top block. It commutes with the products whenever all three indices are shifted. On \(\mathcal B_r\), it is the usual projection deleting \(\operatorname{End}(E_r)\).

Choose a nondegenerate symmetric bilinear form on every \(E_a\). Its transpose gives

\[
X\longmapsto X^*:\mathcal B_{r,s}\longrightarrow\mathcal B_{s,r},
\qquad (XY)^*=Y^*X^*,\qquad X^{**}=X.
\tag{4}
\]

It commutes with (3). The trace functionals on diagonal blocks and the pairings \((X,Y)\mapsto\sum_\ell\operatorname{Tr}(X_\ell Y_\ell)\) obey cyclicity and are nondegenerate between opposite bimodules. A symmetric form exists in every dimension, so this supplies no parity condition.

Finally define

\[
H_r|_{E_{r-\ell}}=(r-\ell)I.
\]

Then \(\pi H_r=H_{r-1}\), \(H_r^*=H_r\), and

\[
H_rX-XH_s=(r-s)X\qquad(X\in\mathcal B_{r,s}).
\tag{5}
\]

The energy relation is independent of every block size.

## Actual VOA identification

[Dong–Jiang, *Bimodules associated to vertex operator algebras*, Theorem 4.16](https://arxiv.org/html/math/0601626v2#S4) identifies the rational VOA bimodules as the direct sum of the corresponding Hom spaces over irreducible modules. Holomorphy leaves exactly (1) with \(E_a=V_a\). Their Proposition 3.3 gives the shift quotient, Proposition 3.2 gives the transpose anti-isomorphism, and Proposition 3.4 with Lemma 4.1 gives the composition maps. This is the full tower version of the diagonal matrix decomposition already source-audited in the [finite-grade note](../work/higher-zhu-realization.md#exact-higher-zhu-input).

To see the compatibility concretely, label a block by the admissible grading shift \(\ell\). Its action is on \(V_{s-\ell}\to V_{r-\ell}\); applying two such actions through level \(t\) is ordinary composition through \(V_{t-\ell}\), or zero if that space vanishes. Decreasing both levels removes the \(\ell=0\) block and reindexes the remainder. Nonzero grades only are retained, so there is no vanishing-grade exception to (1).

For a homogeneous state \(u\) of weight \(h\), the corresponding mode on the \(\ell\)-block is \(u_{h+s-r-1}\). Invariant-form adjointness gives

\[
\left(u_{h+s-r-1}\right)^*
=(-1)^h\sum_{j\ge0}\frac1{j!}
(L(1)^ju)_{h+r-s-j-1}.
\tag{6}
\]

This is the reverse-level mode of \(e^{L(1)}(-1)^{L(0)}u\), proving (4) for the actual bilinear transpose without a Hermitian form. The class of \(\omega\) on a diagonal block is \(L(0)\), giving (5).

These statements identify the tower after forgetting the common vector space of representatives and its maps into the separate quotients. They do not identify the VOA with arbitrary matrix data.

## Formal witness and retained Virasoro action

The [all-order formal obstruction](../work/modular-route.md#all-order-formal-obstruction) supplies a positive integral Virasoro-module decomposition at central charge \(24n\) with character

\[
Z_n=j^n+1,
\qquad [q^0]Z_n\equiv1\pmod{24}.
\]

For \(n\ge2\), its current-free variant \(J^n+1\) does the same with \(E_1=0\). In either case the target fails whenever \(12\nmid n\). Apply (1)–(5) to these graded spaces. This supplies every unmarked tower structure above simultaneously in all levels, rather than merely through a finite cutoff.

The already constructed Virasoro representation is compatible with this system: \(L_0|_{E_a}=aI\). Encode \(L_k:E_a\to E_{a-k}\) on the corresponding Hom blocks. Matrix composition then preserves every Virasoro commutator wherever it is defined, including the central term; absent negative grades are zero. The standard contravariant symmetric forms on the irreducible Virasoro summands supply \(L_k^*=L_{-k}\). Thus retaining the full conformal action does not remove the formal witness. This does not assert such a form for an arbitrary Virasoro representation, or that the formal transpose is induced by a common state-to-mode map.

Even the Hochschild homology of each diagonal algebra adds no restriction: finite sums of full complex matrix algebras have zero positive Hochschild homology, while their degree-zero homology has one dimension per nonzero block. This elementary Morita-invariant datum retains the set of nonzero grades and loses their sizes.

## Missing datum

The restriction is precise. A genuine VOA supplies one common graded state space and maps

\[
\sigma_{r,s}:V\longrightarrow A_{r,s}(V),
\qquad
\sigma_{r,s}(u)_\ell
=u_{\operatorname{wt}(u)+s-r-1}|_{V_{s-\ell}},
\tag{7}
\]

extended linearly over homogeneous components. A single state gives a compatible family of matrices in every level, with vacuum creation, translation, truncation, and mutually local fields. The images \(\sigma_{r,s}(\bigoplus_{a\le h}V_a)\) also retain a conformal-weight filtration that arbitrary choices of matrices do not provide. Neither (7) nor that filtration is constructed for the formal witnesses.

Therefore an intrinsic use of higher Zhu theory must retain and exploit this marked state-to-mode information, or some other genuine OPE structure. Semisimplicity, the number of irreducible modules, the complete unmarked bimodule system, transpose, energy, and cyclic matrix traces alone do not impose the critical congruence. This result does not rule out filtered Zhu, \(C_2\)-multiplication, or local-field arguments.

The subsequent [finite-support zero-mode theorem](../work/finite-support-zero-mode.md) proves a concrete restriction on this common map: its only finite-rank operator is zero. In particular, the compatible finite-grade projectors in the completed matrix tower cannot be represented by single finite states. This is an actual-state obstruction beyond the unmarked comparison above; it makes no assertion about eventual cancellation of traces.

## Review

An independent mathematical and primary-source review passed the block decomposition, coefficient-one product maps, shift quotient, duality, energy relation, vanishing-grade convention, and formal-witness implication. It emphasized that the retained Virasoro action needs the displayed energy grading and a contravariant symmetric form, and that formal transpose must not be described as induced from a state map that has not been constructed. Both qualifications are explicit above. No numerical check is needed for the matrix-system construction, whose identities are exact blockwise compositions. Existing formal-character checks were not repeated.
