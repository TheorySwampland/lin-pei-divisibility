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

## Actual example without an odd minus-one pairing

The odd-pair hypothesis cannot be deduced from odd \(n\), fixed-lattice content four and type zero. The following actual example has all three properties but every pairing on its minus-one eigenlattice is even. Its orbifold nevertheless satisfies Lin–Pei; the example refutes only that proposed auxiliary implication.

Put \(A=\sqrt2E_8\) and \(B=BW_{16}\). Their discriminant forms are the matching plus-type quadratic forms on \((\mathbb Z/2\mathbb Z)^8\). Glue \(A\oplus B\) along the graph of an anti-isometry between them. The resulting lattice \(L_0\) is positive definite, even, and unimodular of rank 24, with the two primitive intersections still exactly \(A\) and \(B\).

This construction can be performed inside the Leech lattice: [Höhn–Mason, Section 4, “Spherical Designs”](https://arxiv.org/html/1505.06420v3#S4.SS0.SSS0.Px8) identifies their lattice no. 14 and its orthogonal complement as \(E_8(2)=\sqrt2E_8\) and \(BW_{16}\); Section 2 records primitivity. There is also a direct minimum check. [Hu–Nebe, Section 1](https://arxiv.org/html/1805.01196#S1) gives minimum four for \(BW_{16}\) and its similarity of norm \(1/2\) to its dual, so the dual minimum is two. The minimum of \(A^*\) is one. A nontrivial graph-glue vector has nonzero components in both duals, hence norm at least three and, by evenness, at least four. The original summands also have minimum four. Thus \(L_0\) is rootless, so it is the Leech lattice and its VOA character is \(j-720\).

[Chen–Lam, Section 4.2.2](https://arxiv.org/html/2103.07035v1#S4.SS2.SSS2) supplies a fourvolution \(J\) of \(BW_{16}\), with \(J^2=-1\), acting trivially on its discriminant form. The isometry \(-1\) of \(A\) also acts trivially on its elementary two-group discriminant. Therefore

\[
\nu_0=(-1,J)
\]

preserves the graph glue and extends to \(L_0\). It is fixed-point-free, with multiplicities \((r,t,s)=(0,8,8)\), and its minus-one eigenlattice is exactly \(A\). Since \(1+\nu_0+\nu_0^2+\nu_0^3=0\), the norm identity in (6) makes \(B(\lambda,\nu_0^2\lambda)\) even for every \(\lambda\in L_0\). Its standard lift has actual order four. Its twisted weight is \(5/4\), so it has type zero.

Now put \(P=E_8^3\), and let \(\pi\) cyclically permute the four factors of \(P^4\). Take

\[
L=L_0\oplus P^4,\qquad \nu=\nu_0\oplus\pi.
\]

The standard lift is the product of the preceding lift and the ordinary factor permutation. It has order four and

\[
\begin{gathered}
\operatorname{rank}L=120,\quad n=5,\quad
(r,t,s)=(24,32,32),\quad a=48,\\
K=2E_8^3,\qquad
N_-=\sqrt2E_8\oplus2E_8^3,\\
\rho_g=\frac{2(32)+3(32)}{32}=5,
\qquad D=2^{(32+32-48)/2}=256.
\end{gathered}
\tag{15}
\]

Thus \(K\) has content four and \(N_-\) has content two, despite odd \(n\). All nontrivial twists are positive, and type zero gives the actual holomorphic canonical orbifold \(W\).

## Exact coefficient and square-sector projection

This example has a nonzero contribution from every nonidentity canonical twisted sector. Set

\[
t(\tau)=\left(\frac{\eta(\tau)}{\eta(4\tau)}\right)^8.
\]

The seed character and its two distinct twining functions are

\[
\begin{aligned}
Z&=(j-720)j^4,\\
G_1&=t(\tau)j(4\tau),\\
G_2&=j(2\tau)^2 E_4(2\tau)
\frac{\eta(\tau)^8}{\eta(2\tau)^{16}}.
\end{aligned}
\tag{16}
\]

The square of the product lift is standard for \(\nu^2\): the two-cycle permutations are ordinary, and \(\nu_0\) restricts to inversion on its square's fixed lattice \(A\), whose lift squares to the identity. The square twist has fixed lattice \(\sqrt2E_8^7\), moving rank 64, defect 16 and lowest weight four. Its full character is therefore

\[
H_2=16 E_4(\tau/2)^7
\frac{\eta(\tau)^8}{\eta(\tau/2)^{64}}.
\tag{17}
\]

To project its integer grade onto \(X_{20}\), one also needs the insertion \(T(2,1)\). Let \(\gamma=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)\). The exact type-zero modular covariance after [EMS, Theorem 5.16, items (iv)–(v)](https://arxiv.org/html/1507.08142v3#S5), has no multiplier because \(c=120\), and \((0,1)\gamma=(2,1)\). Hence

\[
T(2,1)=G_1|\gamma
=\frac{-16t}{t+16}\,j(\tau+1/2).
\tag{18}
\]

The sign is determined, not chosen. The identity \(t=16(1-\lambda(2\tau))/\lambda(2\tau)\), together with the theta transformations, gives \(t|\gamma=-16t/(t+16)\). Also \(4\gamma\tau=2-1/(\tau+1/2)\), giving the displayed transformation of \(j\). At infinity,

\[
\frac{-16t}{t+16}=-16+256q+O(q^2),\qquad
j(\tau+1/2)=-q^{-1}+744+O(q),
\]

so \(\operatorname{CT}T(2,1)=-12160\).

Exact integer Euler-product expansions give

| Function | Constant coefficient |
| --- | ---: |
| \(Z\) | 1699013430846144 |
| \(G_1\) | -5952 |
| \(G_2\) | -10675008 |
| \(H_2\) | 21350016 |
| \(T(2,1)\) | -12160 |

The untwisted invariant grade has dimension

\[
\dim(X_{00})_5
=\frac{\operatorname{CT}Z+2\operatorname{CT}G_1+\operatorname{CT}G_2}{4}
=424753355039808.
\]

The square-twisted integer grade has two canonical eigencomponents, and (18) resolves them:

\[
\dim(X_{20})_5=\frac{21350016-12160}{2}=10668928,
\qquad
\dim(X_{22})_5=10681088.
\tag{19}
\]

These dimensions are unequal; replacing the canonical square sector by half of the full integer-grade dimension would fail here. Each odd twist contributes its full top of dimension 256, since its lowest weight is exactly five and its first sector index is invertible modulo four. Consequently

\[
\boxed{\dim W_5=424753355039808+10668928+512
=424753365709248
=24\cdot17698056904552.}
\tag{20}
\]

The intermediate involution orbifold has \(\dim U_5=849506731435584=24\cdot35396113809816\). The total canonical twisted contribution is 10669440.

Run `uv run research/lin-pei-divisibility/work/lattice_order_four_check.py` to reproduce these integer-series calculations and the canonical projection. The script checks the character coefficients; actual lattice existence follows from the preceding gluing argument and primary sources. The root agent independently reproduced every coefficient. The projection agent and its focused reviewer checked the gluing, the Leech realization, the lift order, type, and exact phase in (18). This example is a verified obstruction to removing the odd-pair hypothesis, not a counterexample to Lin–Pei.
