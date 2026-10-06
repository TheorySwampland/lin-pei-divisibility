# The simple primary algebra and the Malcev obstruction

Status: a bounded additional consequence of the frozen extremal charge-48 OPE identities. The primary product is a simple anticommutative algebra, and it cannot be a Malcev algebra. These conclusions exclude a standard algebraic strengthening of the primary-product ansatz. They do not exclude the hypothetical VOA. No canonical file, earlier calculation, or normalization certificate is changed.

The [resumption](resume-2026-10-06.md), [entry](../ENTRY.md), fixed problem, and frozen intrinsic normalization, primary moment, associativity, commutator spectrum, symmetric-product, quartic-anisotropy, and charge-48 audit notes were read. This message isolates the new algebraic consequence and its precise limitation.

## Frozen input

For the hypothetical strongly rational holomorphic complex VOA with \(c=48\), \(V_1=0\), and \(V_2=\mathbb C\omega\), let

\[
P=P_3,\qquad D=\dim P=42987519,\qquad
\psi(a,b)=\Pi_P(a_2b),\qquad \psi_a(b)=\psi(a,b).
\]

The normalized invariant complex bilinear form \(B\) is nondegenerate on \(P\), and \(B(\psi(a,b),c)\) is alternating. The [reviewed commutator spectrum](../work/extremal-commutator-spectrum.md) proves

\[
\mathcal C:\Lambda^2P\longrightarrow\mathfrak{so}(P,B),\qquad
\mathcal C(a\wedge b)=[\psi_a,\psi_b],
\]

is invertible, with eigenvalues

\[
-\frac{8375}{8},\qquad -\frac{325}{8},\qquad \frac38.
\tag{1}
\]

In particular,

\[
\operatorname{span}_{\mathbb C}\{[\psi_a,\psi_b]:a,b\in P\}
=\mathfrak{so}(P,B).
\tag{2}
\]

The [primary associativity calculation](../work/extremal-primary-associativity.md) already proves that \(\psi\) is not a Lie product.

## Simplicity

**Lemma.** The algebra \((P,\psi)\) has no nonzero proper ideal.

Let \(I\subseteq P\) satisfy \(\psi(P,I)\subseteq I\). Every \(\psi_a\) preserves \(I\), so every commutator \([\psi_a,\psi_b]\) preserves \(I\). Equation (2) says that \(I\) is a submodule of the natural representation of \(\mathfrak{so}(P,B)\). That representation is irreducible over \(\mathbb C\), since \(D\ge3\). Thus \(I=0\) or \(P\). The product is nonzero because its commutator map is invertible. Hence \((P,\psi)\) is simple.

There is also a direct argument that makes explicit why a degenerate ideal cannot evade this conclusion. The frozen trace form is

\[
\operatorname{Tr}_P(\psi_a\psi_b)=K B(a,b),\qquad
K=-\frac{104725}{4}\ne0.
\tag{3}
\]

If \(I\) is an ideal, invariance of \(B\) makes \(I^\perp\) an ideal. For \(r\in R=I\cap I^\perp\), one has \(\psi_r(P)\subseteq R\) and \(\psi_r(I)=0\). The second assertion follows by pairing \(\psi(r,i)\) with \(x\in P\): its pairing is, up to the irrelevant alternating sign, \(B(r,\psi(i,x))=0\). Since \(\psi_x\) preserves \(I\), the operator \(\psi_r\psi_x\) has image in \(I\) and annihilates \(I\). Its square is zero, so its trace is zero. Equation (3) forces \(r=0\). Therefore \(P=I\perp I^\perp\). Mixed products between these ideals vanish. If both ideals were nonzero, nonzero \(a\in I\), \(b\in I^\perp\) would give \([\psi_a,\psi_b]=0\), contradicting injectivity of \(\mathcal C\).

This proves a property of the multiplication itself, with no positive form, compact conjugation, automorphism-class assumption, or integral lattice.

## Malcev failure

A Malcev algebra is an anticommutative algebra satisfying

\[
J(x,y,\psi(x,z))=\psi(J(x,y,z),x),
\quad
J(x,y,z)=\psi(\psi(x,y),z)+\psi(\psi(y,z),x)+\psi(\psi(z,x),y).
\tag{4}
\]

Thus Malcev is a possible weakening of the already excluded Lie identity. It is excluded here as well. Over an algebraically closed field of characteristic zero, a finite-dimensional simple non-Lie Malcev algebra has dimension seven; this is the classification explicitly recalled in [Ravisankar, *On Malcev algebras*, §3, Remark 2, pp. 231–232](https://msp.org/pjm/1972/42-1/pjm-v42-n1-p25-p.pdf#page=6). Simplicity, the frozen non-Lie conclusion, and \(D=42987519\ne7\) therefore prove

\[
\boxed{(P,\psi)\text{ is a simple anticommutative algebra that is not Malcev}.}
\tag{5}
\]

For a numerical cross-check of the usual inner-derivation route, write \(E=\beta^*\beta\), where \(\beta(a\wedge b)=\psi(a,b)\). The frozen convention gives \(\beta^*a\leftrightarrow-\psi_a\). Hence the map

\[
a\wedge b\longmapsto[\psi_a,\psi_b]+\psi_{\psi(a,b)}
\]

is \(\mathcal C-E\). Its eigenvalues on the three frozen summands are

\[
-\frac{28275}{2},\qquad -\frac{325}{8},\qquad \frac38,
\tag{6}
\]

so it is invertible. If one imposes the assertion that all these operators are derivations, every element of \(\mathfrak{so}(P,B)\) must preserve the three-form \(f(a,b,c)=B(\psi(a,b),c)\). That is impossible for a nonzero three-form in dimension \(D>3\): in a \(B\)-orthonormal basis, apply the infinitesimal rotation in the \((i,l)\)-plane to the triple \((e_l,e_j,e_k)\), with \(l\notin\{i,j,k\}\), to force \(f_{ijk}=0\). Thus this precise derivation assertion fails without needing the Malcev classification. It is not an assertion supplied by the VOA zero-mode commutator formula.

## What this does not supply

Simplicity means irreducibility under the algebra generated by the left multiplication operators. It does not identify the representation of \(\operatorname{Aut}(V)\), or turn those left multiplications and commutators into VOA derivations. In particular, it does not fill the automorphism-class gap already recorded in the [charge-48 audit](../work/extremal-charge48-audit.md#the-design-consequence).

The primary source [Tuite–Van, §5.1, Proposition 5.5 and Remark 5.6](https://arxiv.org/html/1401.5229#S5.SS1) obtains the relevant automorphism irreducibility under the extra class-\(\mathcal S^{2l+2}\) hypothesis and its stated representation-theoretic hypothesis. Its preceding paragraph explicitly distinguishes that class property from exceptional quadratic Casimirs. The extremal trace-design identities used here have not established the class hypothesis. Thus neither an irreducible group representation of dimension \(D\) nor prime divisors of an automorphism-group order may be inferred from (5).

The independent [positivity analysis](review-virasoro-positivity-2026-10-06.md) supplies an actual current-free charge-48 counterexample to another tempting strengthening: positive invariant bilinear norm of a selected primary does not make its zero mode skew-adjoint for any positive Hermitian form. Its example is not extremal and does not exclude a compatible compact real form for the hypothetical algebra in (5).

No contradiction follows from being a simple non-Malcev anticommutative complex algebra. A further obstruction would need a new identity forced by actual OPE associativity, a classification applying to exactly the frozen tensor identities, or additional arithmetic structure. None was obtained in this bounded check. The new result can remain a message-level route exclusion unless it is useful in a later argument.

## Review

An independent [whole-message audit](review-primary-algebra-simplicity-audit-2026-10-06.md) passed both simplicity arguments, the Malcev definition and classification input, the \(\mathcal C-E\) spectrum and invariant-three-form argument, and the distinction between multiplication irreducibility and automorphism irreducibility. Its two citation clarifications have been incorporated.
