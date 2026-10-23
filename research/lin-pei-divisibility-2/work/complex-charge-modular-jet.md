# Complex charge and a finite modular jet

Research date: 2026-10-23. The entry was reread in full. This is a function-theoretic limitation on finite-moment attacks on the complex-charge case of [the centered-current theorem](background-current-jacobi.md). For every fixed Taylor cutoff, the construction below has a nonzero anomaly, positive integral graded multiplicities, bounded complex charges, and a local Frobenius ground algebra, yet satisfies all centered Jacobi modular identities through that cutoff. It is not a countermodel to the full modular identity and is not a VOA construction. The result is an author deduction; no separate review is claimed.

## Construction

Fix a nonnegative integer \(N\), choose \(M>N\) divisible by four, and let \(r\in\mathbb C^\times\). Write \(\zeta=e^{2\pi i/M}\), and set

\[
d_0=-r,\qquad d_j=r\zeta^j\quad(1\leq j<M),
\qquad a=2r.
\tag{1}
\]

Then \(\sum_jd_j=-2r=-a\). Define the finite local commutative Frobenius algebra

\[
B=\mathbb C[x_0,\ldots,x_{M-1}]/(x_0^2,\ldots,x_{M-1}^2),
\qquad D(x_j)=d_jx_j.
\tag{2}
\]

Its dimension is \(2^M\), its residue character takes every \(x_j\) to zero, and its socle is spanned by \(s=\prod_jx_j\). Let \(\lambda_B\) extract the coefficient of \(s\); the pairing \(\beta_B(f,g)=\lambda_B(fg)\) is nondegenerate. Since \(Ds=-as\),

\[
\lambda_B(Df)=-a\lambda_B(f),
\qquad D^*=-D-a\operatorname{id}.
\tag{3}
\]

Thus this ground algebra satisfies the same shifted-adjoint and socle-charge identities as an anomalous weight-one zero mode. The vector \(1\in B\) has \(D\)-charge zero.

For \(Q=D+a/2\), the centered charge of the monomial indexed by a subset \(S\subset\{0,\ldots,M-1\}\) is

\[
\sum_{j\in S}d_j-\frac12\sum_jd_j.
\tag{4}
\]

The centered ground trace consequently is

\[
P_M(z)=\operatorname{Tr}_B e^{2\pi izQ}
=\prod_{j=0}^{M-1}2\cos(\pi z d_j).
\tag{5}
\]

The sign change in \(d_0\) does not change this product. Hence it is also the product with \(d_j=r\zeta^j\) for every \(j\). Multiplication of \(z\) by \(\zeta\) permutes its factors:

\[
P_M(\zeta z)=P_M(z),
\qquad P_M(z)=2^M+O(z^M).
\tag{6}
\]

In particular all nonconstant centered moments of order less than \(M\) vanish exactly, even though the vacuum has centered charge \(a/2=r\ne0\). The charges are genuinely complex; after any common scalar rescaling they do not all lie on one real line.

For the graded multiplicities use the scalar modular function

\[
\chi(\tau)=\frac{E_4(\tau)^3}{\Delta(\tau)}
=q^{-1}\sum_{n\geq0}c_nq^n,
\quad
E_4=1+240\sum_{n\geq1}\sigma_3(n)q^n,
\quad
\Delta=q\prod_{n\geq1}(1-q^n)^{24}.
\tag{7}
\]

Every \(c_n\) is a positive integer and \(c_0=1\), directly from the product and series in (7). This is the usual modular invariant \(j\); its transformation is the standard Klein-invariant identity recorded in [DLMF, equation 23.18.4](https://dlmf.nist.gov/23.18.E4), up to the constant normalization of \(J\).

Take the finite grade \(A_n=B\otimes\mathbb C^{c_n}\) and extend \(D\) on its first factor. With the formal central-charge parameter \(c=24\), its centered trace is

\[
F_N(z,\tau)=\sum_{n\geq0}
\operatorname{Tr}_{A_n}e^{2\pi izQ}q^{n-1}
=P_M(z)\chi(\tau).
\tag{8}
\]

All individual charge multiplicities are positive integers. Each grade is finite, and the charge set is bounded independently of the grade, so in particular it satisfies an \(O(\sqrt{n+1})\) charge bound. The function is entire in \(z\), of exponential type rather than merely Gaussian growth, and holomorphic for \(\tau\in\mathbb H\). Radical multiplication on every \(A_n\) is nilpotent and is normalized by \(D\).

## Exact extent of modular agreement

Set the candidate Jacobi index parameter to \(\kappa=0\). For every \(\gamma=\left(\begin{smallmatrix}\alpha&\beta\\c_\gamma&d_\gamma\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)\), modular invariance of \(\chi\) and (6) give

\[
F_N\!\left(\frac z{c_\gamma\tau+d_\gamma},\gamma\tau\right)
-F_N(z,\tau)=O(z^M).
\tag{9}
\]

Thus every Taylor coefficient through order \(N\) satisfies the exact scalar Jacobi modular identity. The \(T\)-transformation holds for all \(z\). Since \(M\) is even, \(P_M(-z)=P_M(z)\), so the \(-I\) transformation also holds for all \(z\). Since \(M\) is divisible by four, \(P_M(-iz)=P_M(z)\), and the complete \(S\)-identity holds at its fixed point:

\[
F_N(-iz,i)=F_N(z,i).
\tag{10}
\]

In particular neither an arbitrarily prescribed finite list of holomorphic charge moments nor the full fixed-point identity at \(\tau=i\), even supplemented by all the stated positivity and growth properties, forces \(a=0\).

The full modular identity fails. The product \(P_M\) is nonconstant, and its first nonzero nonconstant Taylor coefficient occurs at order \(M\). One way to see the latter claim is to expand \(\log\cos x\): its coefficient at every positive even degree is nonzero, and the sum \(\sum_j(r\zeta^j)^k\) vanishes for \(0<k<M\) but equals \(Mr^M\) at \(k=M\). If \(p_M\ne0\) is that coefficient of \(P_M\), the order-\(M\) difference in the \(S\)-identity is

\[
p_M\chi(\tau)(\tau^{-M}-1)z^M.
\tag{11}
\]

It is nonzero for generic \(\tau\). Accordingly this construction does not establish consistency of a nonzero anomaly with full global centered Jacobi covariance. It establishes that a uniform argument using only finitely many moment identities cannot settle the complex-spectrum question when the dimension of the ground algebra is unrestricted. The VOA realization problem, and the function-theoretic problem with the entire modular identity imposed at once, remain open here.
