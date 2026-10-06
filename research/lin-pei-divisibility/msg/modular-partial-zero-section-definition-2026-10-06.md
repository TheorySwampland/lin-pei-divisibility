# Partial zero section defining the intrinsic phase

Status: **superseded normalization**. The actual partial-zero-section definition below is retained, but its phase comparison inherits an extra intersection term from the initial proposal. The [corrected global candidate](modular-global-phase-proof-candidate-2026-10-06.md) keeps the derivative-normalized factor $i\theta_1/\eta^3$ and removes that extra term. See the [normalization correction](modular-zero-frame-normalization-correction-2026-10-06.md) before using this historical note.

This sharpens the candidate [intrinsic frame](modular-intrinsic-fixed-frame-2026-10-06.md). No inversion or construction of an abstract real Thom line is actually necessary.

Let $U_\sigma(\rho_D,\ell)\in E^r(BD^{\rho_D})$ be the sigma Thom class for the one fixed global Spin/String bundle. At a holonomy pair, write $H=\langle g,h\rangle$ and restrict this bundle and its Thom class to $BH$. The underlying real representation splits canonically as

\[
\rho_D|_H=F\oplus N,
\]

where $F$ is the trivial-coordinate subspace and $N$ is its coordinate complement. Give $F$ its original ordered real coordinate basis; write $f=\dim_\mathbb R F$. The zero section of $N$ gives an actual map of Thom spaces

\[
i:BH^F\longrightarrow BH^{F\oplus N}.
\]

The frame of $F$ gives $BH^F\cong\Sigma^f BH_+$. Consequently

\[
\boxed{\Phi_{g,h}(\rho_D,\ell)
=\Xi_{g,h}\bigl(i^*(U_\sigma(\rho_D|_H,\ell|_{BH}))\bigr)
\in E^{r-f}(\mathrm{character\ ring})}
\tag{1}
\]

is canonically defined. The character point for $H$ is the usual map $(C_2)^2\to H$. This construction is pullback of the actual Thom class along a partial zero section, followed by the explicit real suspension framing. The only zero-section maps applied are in the nontrivial part. In a complex description they have invertible HKR Euler factors, so (1) is nonzero.

There is therefore no separate Thom-line transport assertion to assume: two complex descriptions that identify the same underlying real Spin/String bundle pull the same class $U_\sigma$ to the same framed Thom space. Their computed values agree by Thom-class naturality, not by scalar Euler naturality. A complex orientation on the trivial subspace may differ from its fixed real suspension frame; that discrepancy is exactly the determinant of the corresponding real basis change and must be included.

The rest of the proposed construction is unchanged. The theta magnitude of (1) uses the nontrivial blocks and the normalized derivative on the fixed block. Its phase is intrinsic. In paired coordinates the residual $i^{q_{01}}$ equals $(-1)^{|\beta u|/4}$; subtracting this exponent gives the passed complex $k$ on all pairs. Permuting coordinates changes the real suspension frame only by $(-1)^{q_\pi(\beta u)}$. Matching complex structures by plane reversals contributes the corresponding coordinate-functional gauge, removed by comparing to the fixed real frame.

On a rank-four subgroup, the resulting local expression is therefore $k(t+\beta,t+u)+q_\pi(\beta u)+\eta_\gamma(\beta,u)$ in the original coordinates, with the explicit permutation and plane-reversal gauges. The quadratic correction changes the paired row polarization and overlap correction to the original ordered Clifford ones; $\eta_\gamma$ is bilinear and obeys $\eta_\gamma(v,t+v)=0$. Thus it does not affect those identities. This is the precise finite calculation being submitted for review.
