# Characteristic shift in order four

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) have been read, and the Markdown skill is applied. This is a separate refinement of the reviewed [order-four note](lattice-order-four.md). It does not change the scope of that note's divisibility-by-six theorem.

## Result

Let \(L\) be positive definite, even, and unimodular of rank \(24n\). Let \(\nu\) have order four and fixed lattice \(K\ne0\). Suppose

\[
g=\widehat\nu e^{2\pi i h_0},\qquad
h\in K\otimes\mathbb Q,
\]

has actual order four and type zero, and suppose

\[
B(K,K)\subset4\mathbb Z.
\tag{1}
\]

The standard lift \(\widehat\nu\) is allowed to have order eight. If \(n\) is odd, then its twisted multiplicity \(D\) satisfies

\[
\boxed{16\mid D.}
\tag{2}
\]

Together with the projection theorem in the order-four note, this proves \(12\mid\dim V_L^{\operatorname{orb}(g)}{}_n\) in this branch whenever the minus-one eigenlattice contains an odd pairing. Hypothesis (1) concerns the full fixed lattice \(K\), not just the surviving kernel \(K_0\); the latter weaker assumption is not covered.

## Lift cancellation fixes the characteristic coset

Write \(r,t,s,s\) for the multiplicities of \(1,-1,i,-i\). The fixed discriminant exponent divides four. Hypothesis (1) therefore forces

\[
K^*=\tfrac14K,
\qquad \det K=4^r,
\qquad P=(K,C),\quad C=B/4
\text{ integral unimodular}.
\tag{3}
\]

The lattice \(P\) can be odd. Its norm parity is represented by a characteristic vector \(w\in K\):

\[
C(w,k)\equiv C(k,k)\pmod2\qquad(k\in K).
\tag{4}
\]

Unimodularity of \(P\) supplies \(w\) and makes its class modulo \(2K\) unique.

Let \(T=1+\nu+\nu^2+\nu^3\). Projection and (3) give

\[
T(L)=4K^*=K.
\tag{5}
\]

For \(k=T\lambda\), the same norm identity as in the unshifted proof gives

\[
C(k,k)=B(\lambda,\lambda)
+2B(\lambda,\nu\lambda)+B(\lambda,\nu^2\lambda)
\equiv B(\lambda,\nu^2\lambda)\pmod2.
\tag{6}
\]

By the exact standard-lift power formula in [Gemünden–Keller, Theorem 3.3, equation (11), with \(k=m=4\)](https://arxiv.org/html/1802.10581v1#S3.SS2), \(\widehat\nu^{\,4}\) acts on \(e^\lambda\) as \((-1)^{B(\lambda,\nu^2\lambda)}\). The fixed shift commutes with the lift, and \(B(h,\lambda)=B(h,k)/4\). Thus \(g^4=1\) is equivalent to

\[
e^{2\pi i B(h,k)}=(-1)^{C(k,k)}
\qquad(k\in K).
\tag{7}
\]

Equations (3), (4), and (7) identify the shift modulo the full dual lattice:

\[
\boxed{h\equiv\tfrac18w\pmod{K^*}.}
\tag{8}
\]

Indeed \(B(w/8,k)=C(w,k)/2\). This is the order-four cancellation condition itself; replacing it by \(4h\in L\) would wrongly discard the order-eight standard-lift case.

The actual twisted momentum coset is therefore

\[
K^*-h=\tfrac18(2K-w).
\tag{9}
\]

Every vector \(2k-w\) is characteristic for \(P\). Its momentum energy, measured in the original lattice form, is

\[
\frac12B\left(\frac{2k-w}{8},\frac{2k-w}{8}\right)
=\frac{C(2k-w,2k-w)}{32}.
\tag{10}
\]

## Type congruence

Characteristic vectors of a positive definite integral unimodular lattice of rank \(r\) have norm congruent to \(r\) modulo eight. A primary analytic proof is [Elkies, A characterization of the \(\mathbb Z^n\) lattice, equations (18)–(20), printed page 4](https://arxiv.org/pdf/math/9906019). Applying this to (10), every momentum energy satisfies

\[
\mu\equiv\frac r{32}\pmod{1/4}.
\tag{11}
\]

The moving oscillator anomaly is \((2t+3s)/32\); all oscillator increments lie in \((1/4)\mathbb Z\). In particular the actual lowest conformal weight obeys

\[
\rho_g\equiv\frac{2t+3s+r}{32}\pmod{1/4}.
\]

Consequently type zero is equivalent to

\[
\boxed{2t+3s+r\equiv0\pmod8.}
\tag{12}
\]

The minimum in the shifted momentum coset need not be zero and need not be unique. Neither fact affects this congruence.

The reviewed discriminant bound \(q\le\min(t,s)\), where \(q\) is the number of order-four cyclic factors of \(K^*/K\), now gives \(r\le t,s\), since (3) has \(q=r\). Write

\[
D=2^u,\qquad t=r+x,\qquad s=r+y,
\qquad x,y\ge0.
\]

The exact defect formula and total rank give

\[
x+y=2u,
\qquad24n=r+t+2s=4r+2u+y.
\tag{13}
\]

The rank equation makes \(y\) even; put \(y=2v\). Then

\[
0\le v\le u,\qquad u+v\equiv0\pmod2.
\]

Substituting (13) into (12) gives the particularly simple exact condition

\[
\boxed{4n+u-v\equiv0\pmod8.}
\tag{14}
\]

If \(n\) is odd, then \(u-v\equiv4\pmod8\). Since \(0\le u-v\le u\), one must have \(u\ge4\). Hence \(D=2^u\) is divisible by sixteen, proving (2).

## Boundary and review

For an unshifted standard lift of order four, (7) forces \(P\) to be even. The earlier stronger conclusion \(D=1\Rightarrow4\mid n\) and the exclusion of \(D=2\) remain valid. The present argument instead allows odd \(P\) and the cancelling shift, and shows that \(D=1,2,4,8\) all require even \(n\).

This still does not provide an odd pairing in the minus-one eigenlattice. If that projection is unavailable, the missing order-four eigenspace congruence remains the one recorded in the stable note. It also does not treat a fixed lattice with content one or two whose surviving shift kernel has content four.

The `order_four_projection` agent and its focused reviewer independently checked the characteristic-coset normalization, order-doubling cancellation, primary norm congruence and final arithmetic. Both reviews passed. The fourth-power formula was checked directly at Gemünden–Keller Theorem 3.3, equation (11), and the characteristic-vector congruence at Elkies equation (18).
