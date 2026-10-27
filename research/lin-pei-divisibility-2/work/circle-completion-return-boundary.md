# Circle completion return boundary

Author derivation, batch 45. The [entry](../ENTRY.md) and current next step were read in full. The [complete transfer state](charged-complete-transfer-state.md) has a literal circle split, but its second coefficient changes the expansion from the circle origin to infinity. This note gives an exact obstruction to descending that change merely by taking the product over state weights.

The obstruction uses one fixed actual state and the vacuum, with integral coefficients and no additional pairing denominator. Its finite boundary has only as many terms as the weight of that state. The boundary has a nonzero bottom return at every cutoff. This is a statement about a proposed completion and return, not a counterexample to the required complete-source cancellation.

## Fixed source

Let \(U_R\) be the prescribed neutral vertex order over the characteristic-zero DVR \(R\), and let \(U=U_R\otimes_R K\). For a homogeneous actual state \(a\in U_d\), \(d>0\), put

\[
a_j=L_{-1}^{[j]}a=a_{-j-1}\mathbf1,\qquad j\geq0,
\]

with \(a_j=0\) for \(j<0\). The same symbol on the right denotes the mode of the original state \(a\); the symbols \(a_j\) on the left will denote its divided descendants below.

Use the full ordinary-circle labels

\[
C_q(a,\mathbf1)
=\operatorname{Res}_w\frac{(1+w)^d}{w^{q+2}}Y(a,w)\mathbf1,
\qquad q\geq0.
\tag{1}
\]

The presentation here retains the index \(q\) as a label. It is the full-circle presentation used in the accepted [relative state identity](circle-relative-state-witness.md), not an assertion that reducing every such label to a generating set with only \(q=0\) has zero arithmetic cost.

Creation from the vacuum gives the literal finite formula

\[
C_q(a,\mathbf1)
=\sum_{k=0}^d\binom dk a_{q+1-k}.
\tag{2}
\]

In particular,

\[
\boxed{
C_{j+d-1}(a,\mathbf1)
=\sum_{\ell=0}^d\binom d\ell a_{j+\ell}.
}
\tag{3}
\]

All sources in (3) use the same pair \((a,\mathbf1)\). If a scalar \(c\in R\) clears its prescribed source, the same \(c\) clears every finite integral linear combination below. No inverse Gram matrix, division by a weight, or new scalar normalization is introduced.

## Finite boundary

For \(M\geq0\), form the actual finite labelled circle sum

\[
S_M(a)
=\sum_{j=0}^M(-1)^j\binom{d+j-1}{j}
C_{j+d-1}(a,\mathbf1).
\tag{4}
\]

Define the integers

\[
q_{M,r}
=\binom{M+d}{M+r}\binom{M+r-1}{M},
\qquad 1\leq r\leq d.
\tag{5}
\]

Then there is an exact finite state identity

\[
\boxed{
S_M(a)
=a+(-1)^M\sum_{r=1}^d q_{M,r}a_{M+r}.
}
\tag{6}
\]

To prove it, multiply the truncated inverse series:

\[
(1+t)^d
\sum_{j=0}^M(-1)^j\binom{d+j-1}{j}t^j
=1+(-1)^M\sum_{r=1}^d q_{M,r}t^{M+r}.
\tag{7}
\]

The coefficients of \(t,\ldots,t^M\) vanish by the binomial theorem. The remaining \(d\) coefficients give (5), equivalently by induction on \(M\); substituting (3) proves (6).

For the actual conformal vector \(\omega_U\), write \(\omega_j=L_{-1}^{[j]}\omega_U\). Its weight is two, so (6) becomes

\[
\boxed{
S_M(\omega_U)
=\omega_U+(-1)^M
\bigl((M+2)\omega_{M+1}+(M+1)\omega_{M+2}\bigr).
}
\tag{8}
\]

The two displayed states are the retained finite-cutoff boundary. Their grades increase; they are not zero states.

## Actual bottom return

Let \(W\) be an actual ordinary \(U\)-module bottom. Translation covariance, with the divided power retained, gives

\[
\boxed{
o_W(a_j)=(-1)^j\binom{d+j-1}{j}o_W(a).
}
\tag{9}
\]

Applying (9) to (2), or multiplying \((1+t)^d(1+t)^{-d}=1\), proves

\[
o_W(C_q(a,\mathbf1))=0
\qquad(q\geq0).
\tag{10}
\]

Thus (6) has the exact returned boundary

\[
\boxed{
o_W\left((-1)^M\sum_{r=1}^d q_{M,r}a_{M+r}\right)
=-o_W(a)
\qquad\text{for every }M.
}
\tag{11}
\]

For a bottom of conformal weight \(\lambda\), the right side of (11) for \(a=\omega_U\) is \(-\lambda I_W\). In the charged setting, the selected nonzero bottom \(H=V_n\) has \(\lambda=h=nm\). The vacuum deck \(V_0\) is always available and has \(\lambda_0=n(m-m^{-1})>0\) for \(m>1\). These are actual ordinary \(U\)-module bottoms, so no faithfulness assertion is involved.

In the stress case the two numerical terms in (11) are

\[
-(M+2)^2+(M+1)(M+3)=-1.
\tag{12}
\]

They cancel to a fixed nonzero return, rather than to a quantity tending to zero. No assertion that \(\lambda\) is an arithmetic unit is needed.

## Completion obstruction

In the product by state weights,

\[
\widehat U_{\mathrm{wt}}=\prod_{j\geq0}U_j,
\tag{13}
\]

the boundary in (6) tends to zero. Consequently

\[
\boxed{
a=\sum_{j\geq0}(-1)^j\binom{d+j-1}{j}
C_{j+d-1}(a,\mathbf1)
}
\tag{14}
\]

is a well-defined weightwise equality. Every output-weight component receives finitely many terms. The coefficients and the original pair source in (14) have the same scalar conductor as in the finite sums.

Equations (10)–(11) prove the precise obstruction. A continuous extension of the bottom return to this completion cannot both agree with its actual values on finite states and annihilate the closure of these circle sums whenever \(o_W(a)\ne0\). Indeed \(S_M(a)\to a\), while every returned \(S_M(a)\) is zero and the returned limit is nonzero. Thus unchanged source cost and coefficientwise graded convergence do not supply algebraic circle descent.

This does not use positivity or a VOA-family calculation. It also does not imply that every completion is unsuitable. The [actual annular topology comparison](annular-circle-tail-topology.md) proves that these same partial sums do not converge in its actual word-state topology and records the boundary introduced by damping. That topology keeps information which the product in (13) forgets.

The fixed labels in (1) are available inside the ordinary part of the physical Fourier-circle source. A finite comparison with retained relative endpoints may still be valid. What (11) excludes is discarding those endpoints merely because their state weights tend to infinity.

## Scope for the complete source

The actual state \(\mathfrak e_m\) in the [complete transfer construction](charged-complete-transfer-state.md) represents the full \(E_0/m\) on the selected bottom and retains both original coefficient placements and its \(P_n\) junction. It is not the primitive \(F_h-X_h\) contraction. The relevant same-source comparison uses the chosen actual word representative of \(\kappa_N=\mu_r(K_N-C_{2N})\), including its energy-dependent continuation.

This note does not evaluate the complete \(\mathfrak e_m\) on another deck, nor infer a nonzero complete defect from the single stress test. It establishes an explicit necessary condition on a proposed completion: the full paired source must cancel the returned boundary before the completed circle sum is promoted to a finite physical relation. The never-below-input branch, second placement, original coevaluations and projector junction remain part of that separate calculation.

For a finite canonical output row, the [combined numerator comparison](charged-neutral-source-reconstruction.md) retains the exact original lattice cost. Equation (14) cannot replace its required finite output row: continuity in state weight neither bounds a returned row nor proves membership in the algebraic labelled-circle image. The finite boundary (6) identifies the missing data in this particular attempted replacement.

Author checks consist of the coefficient proof (7), its stress specialization (8), and the exact returned identity (9)–(12). No unchanged certificate, independent audit or family divisibility scan was added. The universal assertion remains unresolved.
