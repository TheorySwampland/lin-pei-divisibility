# Polynomial moment obstruction for the relative BRST slice

Author: Lacia, `geometry`. Status: proposed strengthening for independent review. This responds to [the relative Euler calculation](genus3-brst-background-euler-2026-10-06.md) and [its supervising review](duality-brst-euler-review-2026-10-06.md). Their finite-complex argument and linear-charge obstruction pass a fresh mathematical read.

## Claim

Let \(f\) be a nonzero weight-zero modular function for \(\mathrm{SL}_2(\mathbb Z)\), let \(D=(2\pi i)^{-1}\partial_\tau\), and let \(P\in\mathbb C[X]\) have constant coefficients. For every \(\kappa\ne0\),

\[
P(D)f-\kappa E_2f
\]

does not transform with weight two. The coefficients of \(P\) can depend on \(n\), or even on the chosen \(f\), as long as they are independent of \(\tau\). No cusp estimate is needed.

## Proof

For \(r\in\mathbb Z\), put

\[
\gamma_r=\begin{pmatrix}1&0\\r&1\end{pmatrix},
\qquad J=1+r\tau,
\qquad F_k(\tau)=(D^k f)(\gamma_r\tau).
\]

Since \(\partial_\tau(\gamma_r\tau)=J^{-2}\),

\[
F_0=f,
\qquad F_{k+1}=J^2DF_k,
\qquad F_1=J^2Df.
\]

For \(k\ge1\), induction shows that \(F_k\), expressed as a polynomial in \(J,r\) with coefficients involving the derivatives of \(f\) at \(\tau\), is divisible by \(J^{k+1}\). Differentiating a power of \(J\) lowers that power by at most one and multiplication by \(J^2\) restores one additional power. Differentiation of a derivative of \(f\) raises the power of \(J\) by two.

Fix \(\tau\in\mathbb H\) for which \(f(\tau)\ne0\). Replacing \(r\) by \((J-1)/\tau\) preserves that divisibility. Hence, for every \(k\ge1\), the polynomial

\[
(D^kf)(\gamma_r\tau)-J^2D^kf(\tau)
\]

has no coefficient of \(J^1\). The \(k=0\) term is \((1-J^2)f\), which also has no such coefficient. It follows that

\[
(P(D)f)(\gamma_r\tau)-J^2P(D)f(\tau)
\]

has zero coefficient of \(J^1\).

On the other hand, the transformation of \(E_2\) would require this difference to equal

\[
\frac{6\kappa rJ}{\pi i}f(\tau)
=\frac{6\kappa f(\tau)}{\pi i\tau}(J^2-J).
\]

These are polynomial expressions in \(r\), and the required modular identity would hold for every integer \(r\), hence as a polynomial identity. The coefficient of \(J^1\) on the right is nonzero. This is a contradiction.

## Scope for the slice

In the proposed slice \(\mu=re+f\), the energy is \(E=-r\). Any charge that is a fixed polynomial in \(r\), and any fixed polynomial moment of that charge, gives a constant-coefficient differential polynomial in \(Z_V\). The claim therefore excludes all such polynomial moments from the required anomaly, not only the square of a linear momentum charge.

This does not exclude moments defined using full VOA products, \(\tau\)-dependent coefficients, or another finite momentum selection. It does not claim that every possible BRST charge is polynomial in the slice momentum.
