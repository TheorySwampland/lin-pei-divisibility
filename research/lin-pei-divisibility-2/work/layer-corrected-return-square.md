# Coherence of the corrected return square

Author derivation, bounded batch 46 from local commit \(\mathtt{ccba9f2}\), 2026-10-27. The [entry](../ENTRY.md) and new next step were reread in full. This is one finite product comparison using the accepted [primary product coherence](layer-primary-product-coherence.md) and the actual [finite Möbius correction](global-finite-mobius-correction.md). No unchanged derivation was reaudited.

The first-root correction has a coherent quadratic correction. Its square and cross terms cancel together from the complete outgoing comparison, leaving the original full-source collision return. The correction's Jacobi Gram is also related to a specified finite lower contact. These are correlated cancellations and identities; no individual return is set to zero and no improvement of the original inverse-Gram valuation is inferred.

## Actual correction and its product

Use the original primary tensor and outer critical tensor
\[
\mathfrak c_P=\sum_i\alpha_i u_i\otimes u_i,
\qquad B(u_i,u_j)=\alpha_i^{-1}\delta_{ij},
\qquad \Omega_n=\sum_\lambda x_\lambda\otimes x^\lambda.
\]
All sectors of the primary inverse Gram, and the original coefficients of \(\Omega_n\), are retained. Write \(r=\dim P_2\), \(D=\dim V_n\), and use the full operators
\[
\boxed{
\begin{aligned}
Q&=\sum_i\alpha_i(u_i)_1^2,&
S&=o\!\left(\sum_i\alpha_i(u_i*u_i)\right),&
R_2&=\sum_i\alpha_i(u_i)_{-1}(u_i)_3,\\
K&=Q-S-R_2-\tfrac r2I,&
H_c&=S+R_2+\tfrac r2I,&
Q&=K+H_c.
\end{aligned}}
\tag{1}
\]
The symbol \(H_c\) denotes the complete collision correction, not the energy operator. The actual \(K\) commutes with both supplied second-root divided directions.

The finite Möbius correction is recalled to fix its actual coefficients. On a horizon containing the old grades through \(n+6\), let \(Z_b=\ker E\cap V_b\), and let \(p_b\) be its original-\(B\) projection. Set
\[
I_{b,m}=T^{[m]},\qquad
J_{b,m}=\binom{m+2b-1}{m}^{-1}p_bE^{[m]},
\qquad A_b=p_bK_bp_b|_{Z_b}.
\]
The corrected operator is
\[
\boxed{
M_h=\sum_{b=1}^{h}I_{b,h-b}A_bJ_{b,h-b},
\qquad M_0=-\tfrac r2I_0.
}
\tag{2}
\]
This is a finite actual mode expression in each grade. It is self-adjoint and intertwines \(E,T\) between retained grades. Its original projection and binomial coefficients are not presumed integral. It also commutes with current zero modes: both \(K\) and every Virasoro projection in (2) do so.

Define the actual first-root correction and the correction of its square by
\[
\boxed{
\mathcal D=K-M,\qquad
\mathcal P=K^2-M^2=M\mathcal D+\mathcal D M+\mathcal D^2.
}
\tag{3}
\]
There is no multiplicativity assumption in (3). The term \(\mathcal D^2\), including every intermediate old-grade component, is required.

The full primary square has a parallel correction:
\[
\boxed{
\begin{aligned}
\mathcal C&=Q^2-M^2\\
&=M(\mathcal D+H_c)+(\mathcal D+H_c)M
+(\mathcal D+H_c)^2,\\
\mathcal C-\mathcal P&=KH_c+H_cK+H_c^2.
\end{aligned}}
\tag{4}
\]
Thus the two corrected squares differ by a specified original-source return. Every occurrence of the finite first-root projector in \(M\) cancels from the last line.

After a common finite clearing of the coefficients in (2), the first-root edge transfer on an actual pairing layer gives
\[
\Delta\operatorname{Tr}_{X}\!\left(XQ^2X\right)
=\Delta\operatorname{Tr}_{X}\!\left(X\mathcal CX\right),
\qquad X=P_1\ \text{or}\ Q_1.
\tag{5}
\]
Here the clearing factor is included on both sides before reduction, and \(\Delta\) compares the two actual endpoint grades of \(T\) or \(T^2\). The full compression \(XQ^2X\), rather than \((XQX)^2\), retains the opposite-block passage. In particular (5) controls the same complete square that occurs in the accepted multi-\(\Theta\) elimination. It does not remove its return-square term or cancel a nonunit clearing factor.

## Correlated outgoing cancellation

For any actual degree-zero family \(X\), define the full outgoing trace difference
\[
\Gamma_h(X)
=\operatorname{Tr}_{V_h}(B_+B_-X_h)
-\operatorname{Tr}_{V_{h+6}}(B_-B_+X_{h+6}),
\qquad B_\pm=L_{\pm2}^{\,3}/3.
\tag{6}
\]
The original coevaluations are used at both endpoints. Their passage through \(B_\pm\) is the actual adjoint/coeval identity, not a choice of a new pairing.

Since \(K^2\) commutes with \(B_\pm\), (3)–(4) give
\[
\boxed{
\begin{aligned}
\Gamma_h(M^2)+\Gamma_h(\mathcal P)&=0,\\
\Gamma_h(Q^2)
&=\Gamma_h(\mathcal C)-\Gamma_h(\mathcal P)\\
&=\Gamma_h(KH_c+H_cK+H_c^2).
\end{aligned}}
\tag{7}
\]
This is an exact cancellation of the complete first-root correction from the outgoing comparison. In particular, \(\mathcal D^2\) and its cross terms are not independent outgoing obstructions. They occur in the prescribed combination \(\mathcal P\), which supplies precisely the outgoing flux of the corrected square \(M^2\).

The final line of (7) contains no finite Möbius-projection denominator. It still contains the original two primary inverse-Gram tensors and the endpoint coevaluations. Its terms \(S\), \(R_2\), and \(rI/2\) have not disappeared. The grade-\(h+6\) return on that final line is also retained. Thus this cancellation prevents an additional correction denominator from entering that comparison; it does not improve the original source conductor.

## Jacobi Gram and the same finite correction

Put \(a_i^-=(u_i)_{-1}\), \(a_i^+=(u_i)_3\). For a self-adjoint degree-zero family \(X\), define
\[
C_{X,i}^\pm=[X,a_i^\pm],
\qquad (C_{X,i}^+)^\dagger=-C_{X,i}^-,
\]
\[
\begin{aligned}
\mathcal E_h(X)
&=2\sum_i\alpha_i\operatorname{Tr}_{V_h}
[X,a_i^-]a_i^+,\\
\mathcal F_h(X)
&=\sum_i\alpha_i\operatorname{Tr}_{V_h}
X C_{X,i}^-a_i^+,\\
\mathcal G_h(X)
&=\sum_i\alpha_i\operatorname{Tr}_{V_h}
(C_{X,i}^+)^\dagger C_{X,i}^+.
\end{aligned}
\tag{8}
\]
Each factor acts in its indicated old grade; for example \(C_{X,i}^+:V_h\to V_{h-2}\). These are actual state-mode words with the original primary dual, not freely chosen Gram matrices.

Leibniz and cyclicity, with the intermediate grade retained, give
\[
\boxed{\mathcal E_h(X^2)=4\mathcal F_h(X)-2\mathcal G_h(X).}
\tag{9}
\]
For example, the difference between
\(\operatorname{Tr}C_{X,i}^-X_{h-2}a_i^+\) and
\(\operatorname{Tr}X_hC_{X,i}^-a_i^+\) is
\(\operatorname{Tr}C_{X,i}^-C_{X,i}^+
=-\operatorname{Tr}(C_{X,i}^+)^\dagger C_{X,i}^+\).
No root-commutation premise on \(X\) is used in (9).

Set
\[
\begin{aligned}
\mathcal B_h(M,\mathcal D)
&=\sum_i\alpha_i\operatorname{Tr}_{V_h}
(C_{M,i}^+)^\dagger C_{\mathcal D,i}^+,\\
\mathcal J_h
&=\sum_i\alpha_i\operatorname{Tr}_{V_h}
\left(
\mathcal D C_{M,i}^-+M C_{\mathcal D,i}^-
+\mathcal D C_{\mathcal D,i}^-
\right)a_i^+ .
\end{aligned}
\tag{10}
\]
Adjoint trace invariance makes the two mixed Gram orientations equal. Subtract (9) for \(M\) from (9) for \(K=M+\mathcal D\). This proves
\[
\boxed{
\mathcal G_h(\mathcal D)+2\mathcal B_h(M,\mathcal D)
=2\mathcal J_h-\tfrac12\mathcal E_h(\mathcal P).
}
\tag{11}
\]
The same quadratic correction \(\mathcal P\) as in the outgoing cancellation appears here.

There is an exact finite contact form for its last term. The fully contracted original Jacobi identity is
\(\sum_i\alpha_i[a_i^+,a_i^-]=2S+rI\). Rectangular cyclicity therefore gives, for every degree-zero \(X\),
\[
\boxed{
\tfrac12\mathcal E_h(X)
=\operatorname{Tr}_{V_h}(X_hR_{2,h})
-\operatorname{Tr}_{V_{h-2}}
\left(X_{h-2}(R_{2,h-2}+2S_{h-2}+rI)\right).
}
\tag{12}
\]
The move to the lower grade is implemented by
\((1\otimes a_i^+)\Omega_h=(a_i^-\otimes1)\Omega_{h-2}\).
It carries the original seam and its dual coefficients through the actual mode map.

Taking \(h=n\) in (11)–(12) yields the requested full critical relation:
\[
\boxed{
\begin{aligned}
\mathcal G_n(\mathcal D)+2\mathcal B_n(M,\mathcal D)
={}&2\mathcal J_n-\operatorname{Tr}_{V_n}(\mathcal P_nR_{2,n})\\
&+\operatorname{Tr}_{V_{n-2}}
\left(\mathcal P_{n-2}(R_{2,n-2}+2S_{n-2}+rI)\right).
\end{aligned}}
\tag{13}
\]
All traces on the first line use the prescribed \(\Omega_n\); the second line is its actual lower-return comparison. Negative old grades are zero. Thus the Jacobi-Gram correction is correlated with the same quadratic correction and its literal lower contact. It cannot be dropped separately from that contact.

The current part of the Jacobi products remains in every \(C_{X,i}^\pm\). Current invariance of \(K,M,\mathcal D\) removes the separate external current commutator, but does not remove these intermediate current states or their full current Casimir. Likewise the term \(rI\) in (12)–(13) is the restored full-rank contact. Its coefficient is not a rank taken on one layer.

## Source scope

Equations (7) and (13) are the single product-coherence comparison. The former cancels the finite first-root correction coefficients from the complete outgoing square. The latter relates the correction's Jacobi Gram to an explicit lower return. Neither equation identifies that retained right side with zero.

The outgoing square uses two copies of the original \(\mathfrak c_P\). The Gram/contact relation (13) uses three: both factors in \(\mathcal P\), or in the quadratic commutator expression, already contain their own complete primary source. The original \(\Omega_n\) remains in all critical terms. At intermediate stages \(M\) retains its finite projection coefficients; only the complete difference in (7) cancels them. No exact-depth coevaluation, omitted deeper sector, or unproved valuation of the actual critical two-point operator replaces these tensors.

Both first-root blocks and their opposite-block paths are included in (5), and (7) keeps both divided-root endpoint traces. Scalar original-character terms still retain their low-depth contribution \(\ell(q^3)\) before any divided normalization. The original \(\kappa_n=(D/12)\omega\) and integer \(D\) are unchanged. No positivity or nondegeneracy of an operator trace form is assumed.

This bounded derivation gives a correlated actual cancellation beyond the single-\(\Theta\) annihilator. A valuation or further cancellation of the remaining original-source contacts in (7), (13), sufficient for the first trace, is still missing. The new derivation was author-read back; no family scan, unchanged audit, shared-summary edit, or git operation was added.
