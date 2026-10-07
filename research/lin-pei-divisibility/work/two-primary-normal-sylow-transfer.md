# Two-primary normal Sylow transfer

Status: proved; complete author readback and the sole independent complete root review both passed without correction. The note is frozen. This note reuses the actual normal-subgroup transfer construction of [inner-normal-sylow-transfer.md](inner-normal-sylow-transfer.md), with the prime changed only in the concluding arithmetic. The intermediate Sylow magnetic extension is constructed explicitly below.

## Result

Let \(n\ge1\), let \(B=V_{D_{24n}^{+}}\), and put

\[
A_n=2^{\max(0,\,2-v_2(n))}.
\tag{1}
\]

Let \(G\le\operatorname{Aut}(B)\) be any finite subgroup of the full automorphism group, assume \(U=B^G\) is strongly rational in the [fixed problem's convention](../input/problem.md), and suppose \(P\triangleleft G\) is a normal Sylow-two subgroup. Every actual strongly rational holomorphic conformal extension \(W\) of \(U\) satisfies

\[
\boxed{A_n\mid\dim W_n.}
\tag{2}
\]

More precisely, if the full \(G\)-anomaly is trivialized coherently by \(t\) and \(W_G\) is a supplied actual strongly rational holomorphic magnetic extension for \(t\), the magnetic extension \(W_P\) for \(t|_P\) exists, and

\[
\boxed{[G:P]\dim(W_G)_n\equiv\dim(W_P)_n\pmod4.}
\tag{3}
\]

If \(3\nmid|G|\), every \(W\) in (2) also has \(3\mid\dim W_n\), for every \(n\), and hence \(3A_n\mid\dim W_n\). If \(G\) has both a normal Sylow-two subgroup and a normal Sylow-three subgroup, every such \(W\) satisfies the full Lin–Pei target

\[
\boxed{12\mid n\dim W_n.}
\tag{4}
\]

The same full target holds under the preceding condition \(3\nmid|G|\). Strong rationality of \(B^G\) remains an explicit premise for a general nonsolvable group. No full-anomaly assumption on \(G\) is imposed in (2) or (4).

## Compact reduction and positivity

The frozen [full automorphism lemma](semispin-full-automorphism.md#finite-compact-conjugacy) conjugates the whole finite group into the faithful compact inner group of \(B\). Its actual-conjugation transport preserves the chosen twisted fields, coherent magnetic multiplication and grading. For an arbitrary supplied extension, replace its marked inclusion \(i: B^G\hookrightarrow W\) by \(i\circ a^{-1}:B^{aGa^{-1}}\hookrightarrow W\), keeping the same endpoint VOA. Thus it suffices to work with a compact inner action.

We will use positivity before constructing \(W_P\). The frozen [inner-orbifold module theorem](../msg/geometry-inner-orbifold-module-energy-2026-10-07.md#conjugation-and-exhaustion) applies to any finite compact inner group whose fixed algebra is strongly rational. Its proof conjugates each individual element to a toral shift, with actual twisted conformal operator

\[
L_0^{s}=N_{\mathrm{osc}}+\frac{\lVert\alpha+s\rVert^2}{2},
\qquad \alpha\in D_{24n}^{+}.
\tag{5}
\]

For a nonidentity automorphism, \(s\notin D_{24n}^{+}\), so the shifted lattice has strictly positive minimum norm. Every irreducible fixed-point module occurs in one of these twisted restrictions. In the identity sector only the vacuum module contains the unique weight-zero vector. Consequently every irreducible \(U\)-module other than \(U\) has strictly positive conformal weight. This argument needs neither an existing magnetic extension nor simultaneous toral conjugacy. It also applies to the subgroup fixed algebras used below once their strong rationality is known.

## Existence of the Sylow extension

First assume the magnetic hypotheses of (3), and put \(Q=G/P\). Fix the supplied coherent trivialization \(t\). By the [finite-group elliptic theorem's ribbon argument](finite-group-elliptic-congruence.md#ribbon-normalization), the actual electric endpoint \(B\) and magnetic endpoint \(W_G\) identify

\[
\operatorname{Rep}(U)\simeq\mathcal Z(\operatorname{Vec}_G)
\tag{6}
\]

with its standard ribbon structure. In particular this identification does not assume existence of \(W_P\).

Use exactly the algebras and algebra maps in [the frozen normal-subgroup construction, (4)–(6)](inner-normal-sylow-transfer.md#compatible-extension-algebra):

\[
\mathcal M=\mathbb C[G],\qquad
\mathcal K=\mathbb C[P],\qquad
\mathcal L=\operatorname{Fun}(Q)\otimes\mathbb C[P],
\qquad
\mathcal K\hookrightarrow\mathcal M,\mathcal L.
\tag{7}
\]

The degree of \(\delta_q\otimes e_p\) is \(p\), the action is \(g(\delta_q\otimes e_p)=\delta_{\bar gq}\otimes e_{gpg^{-1}}\), and multiplication is pointwise in \(q\) and the group product in \(p\). The second map sends \(e_p\) to \(\sum_q\delta_q\otimes e_p\). Normality is the only group-theoretic hypothesis needed for these formulas; neither group is required to be abelian.

The frozen calculation makes \(\mathcal L\) a commutative separable algebra of identity twist. Its degree-one invariant subspace is the line of constant functions, so it is connected. It is also simple as an algebra object. Indeed, a nonzero graded \(G\)-stable ideal has a nonzero homogeneous component in some fiber; multiplication by that fiber's idempotent isolates a multiple of \(e_p\). Multiplying by \(e_{p^{-1}}\) gives the fiber unit, and the transitive \(G\)-action then gives all fiber units and the full algebra.

The extension argument of [the frozen lattice existence theorem](lattice-odd-group-existence.md#extension-and-holomorphicity) now applies without its odd-order ribbon step: identity actual twist has already been proved using (6). Identity twist, positivity above and connectedness give the nonnegative integral grading and unique vacuum required by Huang–Kirillov–Lepowsky Theorem 3.2. It reconstructs \(\mathcal L\) as a conformal VOA extension of \(U\). Its simplicity follows from the algebra-ideal argument, and CMSY Theorem 4.10 makes it strongly rational.

To identify this extension, the electric subalgebra \(\operatorname{Fun}(Q)\subset\mathcal L\) is the actual \(B^P\)-extension of \(U\). The identity-coset fiber after this electric condensation is \(\mathbb C[P]\), with multiplication and conjugation action in the gauge \(t|_P\). These are exactly the marked algebra and fiber identifications of [the common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md#residual-magnetic-normalization), reused in the frozen normal-subgroup proof. Thus the reconstructed VOA is the required magnetic extension \(W_P\) over \(B^P\), with its specified coherent choice.

For holomorphicity, the same condensation identifies its local module category with the local \(\mathbb C[P]\)-modules in \(\mathcal Z(\operatorname{Vec}_P)\). The explicit computation in [the lattice existence theorem, (16)–(18)](lattice-odd-group-existence.md#extension-and-holomorphicity) makes this category \(\operatorname{Vec}\): a module is determined by its identity-degree fiber and its \(P\)-representation, and locality forces that representation to be trivial. That calculation uses no odd-order hypothesis. HKL Theorem 3.4 identifies these local modules with the actual VOA modules. Hence \(W_P\) is holomorphic of central charge \(24n\). This proves the required existence from the supplied \(W_G\), rather than assuming that an abstract character sum is an extension.

## Actual quotient and arithmetic

The remaining VOA construction is precisely [the frozen normal-subgroup proof, (7)–(9)](inner-normal-sylow-transfer.md#actual-quotient-action-and-transfer). The algebra \(\mathcal K\) gives an actual strongly rational common intermediate VOA \(T\) in \(W_G\) and \(W_P\). Condensation gives

\[
\operatorname{Rep}(T)\simeq\mathcal Z(\operatorname{Vec}_Q),
\qquad
\overline{\mathcal L}=\operatorname{Fun}(Q),
\qquad
\overline{\mathcal M}=\mathbb C[Q].
\tag{8}
\]

Right translations on \(\operatorname{Fun}(Q)\) give a faithful actual \(Q\)-action on \(W_P\), with fixed VOA \(T\) and trivial anomaly. The specified \(W_G\) is its magnetic extension in the same coherent gauge. The frozen proof establishes these assertions from the actual algebra maps and their quotient, including the trivial quotient associator; its argument never uses that the original Sylow prime was three.

Here \(|Q|=[G:P]\) is odd, so the modulo-four part of the [finite-group elliptic congruence](finite-group-elliptic-congruence.md#result) gives (3). The frozen [two-primary inner character theorem](two-primary-inner-character.md#result) applies to the now constructed \(W_P\), giving \(A_n\mid\dim(W_P)_n\). Because \(A_n\mid4\) and \(|Q|\) is odd, (3) implies \(A_n\mid\dim(W_G)_n\). This includes \(P=1\), when \(W_P=B\).

## Arbitrary extension and the factor three

For an arbitrary actual holomorphic extension \(W\) of \(U\), the frozen [finite-group classification and common-base theorem](../msg/literature-nonpointed-transfer-gate-2026-10-07.md) supplies a subgroup \(H\le G\), an actual inclusion \(B^H\subset W\), and a coherent trivialization of the restricted anomaly making \(W\) the associated magnetic \(H\)-extension. The theorem also gives strong rationality of \(B^H\) as a finite conformal extension of \(U\).

Since \(P\triangleleft G\) is Sylow-two,

\[
S=H\cap P\triangleleft H,
\qquad H/S\hookrightarrow G/P,
\tag{9}
\]

so \(S\) is a normal Sylow-two subgroup of \(H\). Apply the preceding construction and congruence to this actual \(H\)-presentation, with multiplier \([H:S]\). This proves (2), without requiring triviality of the full \(G\)-anomaly.

If \(3\nmid|G|\), then \(3\nmid|H|\). The modulo-three elliptic congruence applies directly to \(B\) and this magnetic \(H\)-extension. Since the lattice theorem gives \(24\mid\dim B_n\), it follows that \(3\mid\dim W_n\) for every \(n\).

Alternatively, suppose \(G\) also has a normal Sylow-three subgroup. The frozen [normal-Sylow-three theorem](inner-normal-sylow-transfer.md#arbitrary-holomorphic-extension), after the same compact conjugation, gives \(3\mid\dim W_n\) whenever \(3\nmid n\). Together with (2) this proves (4); when \(3\mid n\), the factor three required in \(12\mid n\dim W_n\) is already supplied by \(n\).

This establishes the stated mixed-order scope. It does not cover arbitrary finite groups with nonnormal Sylow-two subgroup, arbitrary lattice seeds, or arbitrary holomorphic VOAs without a supplied fixed-base presentation.

## Review

The frozen two-primary character, compact-conjugacy, positivity, common-base, normal-subgroup transfer, and elliptic congruence results are used within their proved scopes. The author read the complete saved note and all nine displays, checking the full-automorphism reduction, positivity before extension, identity actual twist, fiberwise simplicity, actual Sylow magnetic identification and holomorphicity, quotient action, arbitrary-extension subgroup reduction, and both factor-three conclusions. This readback passed. A source-scope check confirmed that the reused local-module calculation has no odd-order dependence. The sole independent complete root review also passed without correction, checking the entire saved proof and all nine displays against the frozen normal-subgroup construction, including the explicit algebra action and grading, positivity before reconstruction, local-module holomorphicity, subgroup reduction, and both factor-three conclusions. The note is frozen. No canonical result or index is changed by this note.
