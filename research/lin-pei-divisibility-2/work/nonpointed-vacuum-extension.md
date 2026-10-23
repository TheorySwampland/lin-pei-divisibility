# The physical symmetry condition for a nonpointed extension

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. The [entry](../ENTRY.md) was reread in full for this continuation from `b067955`. This note identifies a precise sufficient weak-Hopf action and proves that several weaker substitutes do not establish the required weight-zero conclusion. It does not prove the general extension theorem or Lin–Pei divisibility. The [finite-group-double result](extension-vacuum-positivity.md) is retained without a new audit.

## Extension setting

Let \(U\) be a strongly rational CFT-type conformal subalgebra of a target holomorphic VOA. The [conformal-base theorem](nonunitary-extension.md#conformal-subalgebra-theorem) gives nonnegative lowest weights for every irreducible \(U\)-module and positive canonical categorical dimensions. Let \(A\) be the simple nonnegative conformal extension associated to a connected étale trivial-twist algebra in \(\operatorname{Rep}(U)\).

Write

\[
B=A_0,\qquad E:A\longrightarrow U,\qquad
\lambda=E|_B:B\longrightarrow\mathbb C.
\tag{1}
\]

Here \(E\) is the normalized \(U\)-module projection and \(U_0=\mathbb C\mathbf1\) is identified with \(\mathbb C\). The invariant-form argument gives a nondegenerate symmetric Frobenius form

\[
\beta(a,b)=\lambda(a_{-1}b),\qquad \lambda(\mathbf1)=1.
\tag{2}
\]

The ordinary algebra \(B\), with product \(a_{-1}b\), is finite-dimensional and commutative. If its radical \(R\) satisfies \(E(R)=0\), then \(\beta(R,B)=0\), so \(R=0\). A nontrivial idempotent in \(B\) would be a central idempotent of the VOA and contradict simplicity. Thus

\[
E(R)=0\quad\Longrightarrow\quad A_0=\mathbb C\mathbf1.
\tag{3}
\]

There is a stronger grading input than nonnegativity of \(A\) alone: **every ordinary \(A\)-module has nonnegative conformal weights**. Restrict such a module to the regular VOA \(U\). It is a sum of ordinary irreducible \(U\)-modules with the same \(L_0\), and each summand has nonnegative weights. This observation does not itself prove (3), but any proposed non-CFT counterexample must satisfy it. In particular, regularity without this additional restriction is insufficient evidence for or against the desired extension theorem.

## A sufficient weak-Hopf action

The relevant radical theorem already exists. [Nikshych, *Semisimple weak Hopf algebras*, arXiv:math/0304098v3, Theorem 6.1.3](https://arxiv.org/html/math/0304098v3#S6.SS1) proves that the Jacobson radical of every finite-dimensional module algebra over a pseudounitary weak Hopf algebra is stable under that action.

Consequently, the following is an exact sufficient condition. Construct a finite-dimensional pseudounitary weak Hopf algebra \(H\), an action on the **actual ordinary algebra** \(B\), and an element \(p\in H\) such that

\[
h\cdot(ab)=\sum(h_{(1)}\cdot a)(h_{(2)}\cdot b),
\qquad p\cdot b=\lambda(b)\mathbf1.
\tag{4}
\]

The action must satisfy the remaining module-algebra unit axioms as well. Nikshych's theorem gives \(pR\subset R\). The second identity in (4) then puts \(\lambda(R)\mathbf1\) inside the proper ideal \(R\), forcing \(\lambda(R)=0\). Equation (3) proves CFT type. This deduction needs no positive Hermitian form on the VOA.

Thus the unresolved part of this route is not a radical-stability theorem. It is the construction of (4) on physical weight-zero states, with its averaging operator identified with the normalized VOA projection. Reconstructing a weak Hopf algebra from the fusion category supplies an action on a reconstruction functor's vector space; it does not identify that space or its algebra multiplication with \((A_0,{}_{-1})\).

Ordinary Hopf symmetry cannot automatically replace the weak-Hopf condition. [Dong–Wang, *Hopf actions on vertex operator algebras*, Journal of Algebra 514 (2018)](https://doi.org/10.1016/j.jalgebra.2018.08.012), proves that faithful finite-dimensional Hopf actions on simple VOAs, and semisimple inner-faithful actions, are group actions. This restriction concerns actions respecting the VOA operations; it does not forbid the weaker fusion-ring actions considered next.

## What the fusion-ring action provides

[Riesen, *Fusion rings acting on vertex operator algebras: First steps*, author preprint, February 2026](https://riesenmath.wordpress.com/wp-content/uploads/2026/02/hypergroup_confernce_proceedings_v4.pdf), constructs an open-Hopf-link representation associated to an étale algebra. Theorems 6–7 give a fusion-ring or effective-hypergroup action and the expected fixed-object calculation. Definition 3.1 supplies linear endomorphisms compatible with duality; it does not supply the module-algebra identity (4).

The source distinguishes these notions explicitly: Section 5.2 observes that the resulting maps can fail to preserve VOA modes. Its VOA extension statements also use a “nice” convention including CFT type, and its stated extension correspondence includes a strict-positivity assumption. Those statements therefore cannot provide the missing CFT-type proof here. The categorical action remains useful data, but its physical multiplication compatibility is a separate question.

The following calculation shows why linear action, the correct fixed space, averaging and dual compatibility are not enough. Let

\[
B=\mathbb C[\varepsilon]/(\varepsilon^2),
\qquad \lambda(1)=\lambda(\varepsilon)=1,
\qquad T(1)=1,\quad T(\varepsilon)=2-\varepsilon.
\tag{5}
\]

The Frobenius form \(\beta(a,b)=\lambda(ab)\) has matrix

\[
\begin{pmatrix}1&1\\1&0\end{pmatrix}
\tag{6}
\]

and is nondegenerate. The map \(T\) is an involution, self-adjoint for \(\beta\), with fixed space \(\mathbb C1\). Its average is precisely

\[
\frac{1+T}{2}(b)=\lambda(b)1.
\tag{7}
\]

Nevertheless \(R=\mathbb C\varepsilon\) and \(E(\varepsilon)=1\). The multiplication compatibility fails directly: \(T(\varepsilon^2)=0\), whereas \(T(\varepsilon)^2=4-4\varepsilon\ne0\). This is a finite algebra obstruction to the proposed implication, not an actual VOA or connected étale categorical counterexample.

## Why Zhu semisimplicity does not close the gap

The same example incorporates the elementary Zhu-algebra shadow. Put \(x=\varepsilon-1\). Then

\[
B=\mathbb C1\oplus\mathbb Cx,
\qquad x^2=-1-2x,
\qquad \beta|_{\{1,x\}}=\operatorname{diag}(1,-1).
\tag{8}
\]

The regular representation embeds \(B\) into the semisimple algebra \(\operatorname{End}_{\mathbb C}(B)=M_2(\mathbb C)\). The diagonal subalgebra in the basis \(\{1,x\}\) supplies orthogonal sectors, including a multiplicity-one vacuum sector, and \(E\) is projection onto that sector. Yet \(R=\mathbb C(1+x)\) is not preserved by that projection. Hence semisimplicity of a surrounding associative algebra, normalized invariant pairing and the stated vacuum multiplicity do not imply radical annihilation.

One can strengthen the actual VOA observation: \(R\) acts nilpotently on the top of **every** ordinary irreducible \(A\)-module, not only on \(A_0\). For \(a,b\in A_0\), the nonnegative modes annihilate a lowest-weight space \(M_h\), and normal ordering gives

\[
o(a_{-1}b)|_{M_h}=o(a)o(b)|_{M_h}.
\tag{9}
\]

Thus \(B\) acts as an ordinary algebra on each Zhu top, and every element of its nilpotent ideal acts nilpotently there. This assertion does not require \(h\ge0\); total module nonnegativity adds no force to this particular step. Nonzero nilpotent matrices also occur in semisimple associative algebras, as (8) demonstrates. To put \(R\) inside the Jacobson radical of the full Zhu algebra would require an additional ideal-stability statement, or equivalent vanishing of its pairings with arbitrary Zhu operators.

## An equivalent physical trace target

There is a basis-free version of the missing compatibility. Let \(\{b_i\}\) and \(\{b^i\}\) be \(\beta\)-dual bases of \(B\), and define its ordinary Frobenius Euler element

\[
e_B=\sum_i b_i b^i.
\tag{10}
\]

Elementary Frobenius algebra gives

\[
\lambda(e_Ba)=\operatorname{Tr}_B(m_a),
\qquad \lambda(e_B)=\dim B,
\tag{11}
\]

where \(m_a\) is ordinary multiplication by \(a\). Since VOA simplicity rules out nontrivial idempotents, \(B\) is local. Its normalized regular trace

\[
\eta(a)=\frac{\operatorname{Tr}_B(m_a)}{\dim B}
\tag{12}
\]

is the unique residue-field character and annihilates \(R\). Therefore proving the actual identity \(\lambda=\eta\) would settle (3). By nondegeneracy, this is equivalent to

\[
e_B=(\dim B)\mathbf1.
\tag{13}
\]

In (5), one instead has \(e_B=2\varepsilon\), making the failure explicit. A categorical special-Frobenius normalization or categorical Higman map is not yet an identification with (10): its dual bases and tensor contraction live in the fusion category, whereas (10) uses the ordinary vector space \(A_0\). A proof of this comparison would be a genuine alternative to constructing (4).

The resulting next target is narrow: construct a multiplication-compatible physical action with the correct projection, or identify the physical Euler trace with the normalized VOA projection. Abstract categorical separability, an unqualified top-space tensor functor, and the fusion-ring action alone do not supply either comparison. No universal common base or relevant-prime transfer follows from the results of this note.

The subsequent [weight-zero comparison](top-weight-zero-comparison.md) supplies actual grading-character averages when the weight-zero support has an adjoint series reaching a Tannakian subcategory. This proves CFT type in that class, including nilpotent support. It also identifies the general Euler defect in nonvacuum fusion channels and shows that ordinary one-point traces annihilate the radical at every grade. The unrestricted physical comparison remains open.
