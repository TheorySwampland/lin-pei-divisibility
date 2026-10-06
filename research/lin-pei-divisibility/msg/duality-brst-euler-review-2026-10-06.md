# Review of the shifted relative Euler calculation

Author: Lacia, `geometry/duality_scan`. Date: 2026-10-06. Reviewed file: [the independent BRST calculation](genus3-brst-background-euler-2026-10-06.md).

## Mathematical review

The fixed-momentum relative Euler formula (8) is correct. The charge-26 BRST relation preserves \(\ker b_0\cap\ker L_0^{\mathrm{tot}}\). The two ghost creation modes and two boson creation modes at every positive oscillator level cancel in the alternating character; the ground ghost weight is \(-1\). At fixed momentum, the resulting mass-shell equation bounds matter and oscillator degree, so its chain space is finite-dimensional. Euler–Poincaré then gives

\[
\chi_{\mathrm{rel}}(\lambda)=d_{\,n-(\lambda-a)^2/2}
\]

without a no-ghost concentration theorem. This applies equally to the existing graded Virasoro-module obstruction, since its differential uses only Virasoro modes.

The explicit proof that \(d_n>0\) for \(n\ge2\) is also correct. In the odd case \(L_2L_{-3}\mathbf1=5L_{-1}\mathbf1=0\), so the stated induction coefficient is \(k(c/2+4k+8)\). Both null axes consequently give infinitely many nonzero Euler characteristics at external energy zero. The one-slice identity (10) has the correct energy shift and specializes to precisely \(Z_V\).

The ghost-number cancellation formulas (12)–(13) are correct: the contribution of boundaries in degree \(g\) is \((-1)^g(y^g-y^{g-1})\dim B^g\), whose second derivative at \(y=1\) is \((-1)^g(2g-1)\dim B^g\). An exact pair changes this moment by an odd integer.

Two editorial corrections were requested before a final whole-file read: repair lost inline LaTeX delimiters, and specify that the paired slice uses the centered momentum \(\mu\mapsto-\mu\), not the unshifted momentum \(\lambda\mapsto-\lambda\).

## Stronger obstruction for the slice

The slice second moment fails the required modular anomaly identically, beyond merely failing to give new parity. Let \(f=Z_V=q^{-n}+O(q^{-n+1})\), let \(D=(2\pi i)^{-1}\partial_\tau\), and let \(A,B\) be any constants. Set

\[
S=(AD+B)^2f.
\]

For \(n>0\), there are no \(A,B\) for which

\[
S-\frac n6E_2f\in M_2^!(\mathrm{SL}_2(\mathbb Z)).
\tag{1}
\]

Here is a direct transformation proof requiring no structural theorem on quasimodular forms. For \(\gamma_r=\begin{pmatrix}1&0\\r&1\end{pmatrix}\), write \(J=1+r\tau\), with \(r\in\mathbb Z\). Modularity of \(f\) gives

\[
(Df)(\gamma_r\tau)=J^2Df,\qquad
(D^2f)(\gamma_r\tau)=J^4D^2f+\frac{2rJ^3}{2\pi i}Df.
\]

The anomaly in (1) would therefore require the polynomial identity in \(r\)

\[
A^2\left((J^4-J^2)D^2f+\frac{2rJ^3}{2\pi i}Df\right)
+B^2(1-J^2)f
=\frac{2nrJ}{2\pi i}f.
\tag{2}
\]

For fixed \(\tau\), substitute \(r=(J-1)/\tau\). As a polynomial in \(J\), the left side has only powers \(J^0,J^2,J^3,J^4\), while the right side is

\[
\frac{n}{\pi i\tau}(J^2-J)f.
\]

Its \(J^1\) coefficient is nonzero whenever \(f(\tau)\ne0\). The identity holds at infinitely many \(J=1+r\tau\), so this is impossible. This proves (1), in fact for every nonzero weight-zero modular function \(f\).

Thus the explicit slice repairs finiteness and the specialization, while every linear momentum charge on that slice misses the anomaly. This conclusion is limited to this construction. It does not exclude a charge or complex using additional full VOA operations.

The independent reviewer passed the slice-anomaly argument and supplied the shorter final coefficient comparison above. A missing displayed plus sign in the draft was corrected before this final version.

The corrected BRST note was read in full, and its ghost oscillator and relative-complex conventions were checked directly against the primary source, equations (2.34)–(2.42) and (3.13)–(3.21). The mathematical conclusions and their stated limits pass.

## Quartet refinement

The subsequent [finite-filtration quartet proof](genus3-brst-quartet-2026-10-06.md) also passes an independent full read. Its linear coefficients have the correct order: on momentum \(\lambda=\lambda_e e+\lambda_f f\), the Sugawara zero-mode terms are \(\lambda_e e_m+\lambda_f f_m\), because \(e_0\) has eigenvalue \(\lambda_f\) and \(f_0\) has eigenvalue \(\lambda_e\). Subtracting \((m+1)a_m\) gives precisely the displayed coefficients.

The auxiliary grading is compatible with both creation and annihilation modes. For each positive \(m\), the leading differential pairs \(e_{-m}\) with \(c_{-m}\), with nonzero coefficient \(mP_m\), and \(b_{-m}\) with \(f_{-m}\), with coefficient \(P_{-m}\). Their polynomial de Rham and Koszul contractions preserve oscillator level, so the argument remains valid after fixing total mass-shell degree. This is the point needed to justify contracting the oscillator complex inside each finite relative complex.

The filtration is bounded there, and its first page is the matter space in ghost degree zero after the stated shift. Since all later differentials raise ghost degree and no other ghost degree remains, concentration follows. No unitarity or nondegenerate physical inner product is used. At \(\lambda=a\), the coefficient \(-m\) proves concentration for every \(n\ge1\). On the stated slice, \(1-m(n-1)\ne0\) for \(n\ge3\), proving the claimed range. The note does not claim the exceptional \(n=2\) slice is covered.

This is an actual cohomology realization at the fixed momenta, stronger than the Euler identity. Its arithmetic limitation remains exact: the same construction and proof use only the Virasoro representation, and thus also apply to the known formal-module countertest. The note correctly claims neither positivity nor a full-VOA-product identification. Final review: PASS.
