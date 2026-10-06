# Audit of the primary algebra simplicity message

PASS on the mathematical content of [the saved message](review-primary-algebra-simplicity-2026-10-06.md). The review read the full message, checked both simplicity arguments, and opened the cited primary sources. No frozen script or normalization certificate was rerun.

## Simplicity

An ideal is invariant under every \(\psi_a\), hence under their commutators. The frozen surjectivity onto \(\mathfrak{so}(P,B)\) makes it an invariant subspace of the natural orthogonal representation, which is irreducible over \(\mathbb C\) in the stated dimension. The product is nonzero. This proves simplicity directly.

The alternate proof also handles degenerate ideals correctly. Invariance of \(B\) makes \(I^\perp\) an ideal. For \(r\in I\cap I^\perp\), the image of \(\psi_r\) lies in the intersection and \(\psi_r\) kills \(I\). Since \(\psi_x\) preserves \(I\), the composition \(\psi_r\psi_x\) maps into \(I\) and kills \(I\), so its square is zero. Its vanishing trace and the nondegenerate scalar trace form force \(r=0\). The resulting orthogonal ideal splitting has zero mixed multiplication; nonzero mixed vectors would contradict injectivity of \(\mathcal C\).

## Malcev statement

The displayed Jacobian identity is the standard Malcev identity with the message's left-associated Jacobian convention. Expanding it and using anticommutativity gives
\[
(xy)(xz)=((xy)z)x+((yz)x)x+((zx)x)y,
\]
which is the defining identity printed on page 227 of the cited paper.

[Ravisankar, §3, Remark 2, printed pages 231–232](https://msp.org/pjm/1972/42-1/pjm-v42-n1-p25-p.pdf#page=6) explicitly gives the seven-dimensional classification for a simple non-Lie Malcev algebra over an algebraically closed field of characteristic zero. Finite dimensionality is assumed throughout that paper. Thus the present complex dimension and previously proved non-Lie conclusion fall exactly within its scope.

The numerical sign in \(\mathcal C-E\) is correct because \(\beta^*a\leftrightarrow-\psi_a\). Its first eigenvalue is
\[
-\frac{8375}{8}-\frac{104725}{8}=-\frac{28275}{2},
\]
and the other two are unchanged. All are nonzero. A skew derivation of \(\psi\) preserves its alternating three-form. If all the displayed operators were derivations, surjectivity of \(\mathcal C-E\) would make that form invariant under the full orthogonal Lie algebra. The rotation argument using a fourth distinct basis index correctly forces every coefficient to vanish. This contradicts the nonzero trace form and is independent of the classification argument.

## Scope and citation precision

Multiplication irreducibility does not imply irreducibility under \(\operatorname{Aut}(V)\). The saved message preserves this distinction and makes no VOA nonexistence claim.

[Tuite–Van, §5.1](https://arxiv.org/html/1401.5229#S5.SS1) explicitly separates exceptional Casimirs from class \(\mathcal S^{2l+2}\). Its Proposition 5.5 also invokes the representation-theoretic reducibility hypothesis discussed immediately before the proposition, used there to select irreducible components; odd primary dimension then gives the irreducibility conclusion in Remark 5.6. For maximum citation precision, the source summary can say “under the extra class hypothesis and its stated representation-theoretic hypotheses.” This does not affect the saved message's conclusion that the required symmetry information has not been obtained.

Minor link correction: printed page 231 is PDF page 6, because the PDF includes a cover. The existing \(\#page=5\) anchor opens printed page 230; the quoted printed page range itself is correct.
