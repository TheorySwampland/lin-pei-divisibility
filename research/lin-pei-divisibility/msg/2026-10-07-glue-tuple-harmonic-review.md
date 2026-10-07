# Tuple and harmonic theta review

This bounded calculation follows the full [entry](../ENTRY.md), the [cube companion](../work/order-nine-cube-companion.md), the [shell criterion](../work/order-nine-balanced-shell.md), and the frozen [stable-neighbor theorem](../work/order-nine-balanced-neighbor.md). It tests actual tuple orbits and degree-two harmonic theta series. The Markdown style skill is applied. No frozen file is edited.

## Input and tuple identity

Let \((L,\nu)\) and its actual cube companion \((L_{\mathrm a},\nu_{\mathrm a})\) have the common embedded cube-fixed lattice \(F\), the same action on \(F\), and the balanced data

\[
\operatorname{rank}L=24n,\qquad
\chi_\nu=\Phi_1^r\Phi_3^r\Phi_9^t,
\qquad r=8a,\quad t=r+4c,\quad n=3a+c.
\tag{1}
\]

Assume \(3\nmid n\). The established relations give \(c\equiv n\pmod3\), so both are units modulo three. Write

\[
\delta=\frac{\Theta_L-\Theta_{L_{\mathrm a}}}{9},
\qquad \frac{\delta}{\Delta^n}=h(j)\in\mathbb Z[j],
\qquad h_0=h(0).
\tag{2}
\]

For every genus \(g\ge1\), put

\[
\delta_g=\frac{\Theta_L^{(g)}-\Theta_{L_{\mathrm a}}^{(g)}}9.
\tag{3}
\]

Any ordered tuple having a vector outside \(F\) has an orbit of length nine under the simultaneous action. Tuples entirely in \(F\) agree on the two sides. Since the Gram matrix is constant on every orbit, (3) is coefficientwise integral. It is a Siegel modular form of weight \(12n\), and the Siegel operator gives \(\Phi\delta_g=\delta_{g-1}\) for \(g\ge2\).

Let \(W_{u,v}\) restrict to a block diagonal matrix of genera \(u,v\). Multiplication of actual theta series gives the exact divided-difference law

\[
W_{u,v}\delta_{u+v}
=\delta_u\Theta_{L_{\mathrm a}}^{(v)}
+\Theta_{L_{\mathrm a}}^{(u)}\delta_v
+9\delta_u\delta_v.
\tag{4}
\]

Modulo three, simultaneous tuple orbits also give \(\Theta_{L_{\mathrm a}}^{(g)}\equiv\Theta_K^{(g)}\), where \(K=J(9)\). Thus, writing \(E_g=\Theta_J^{(g)}(9Z)\),

\[
W_{u,v}\bar\delta_{u+v}
=\bar\delta_u E_v+E_u\bar\delta_v.
\tag{5}
\]

This is an actual higher-genus compatibility condition. Iterating it determines the fully diagonal restriction from \(\bar\delta_1\); it does not determine the coefficients involving mixed inner products. No claim that every compatible sequence is realized by lattices is made.

## Mixed derivative test

Write the genus-two theta exponential as
\(q_1^{(x,x)/2}q_2^{(y,y)/2}e^{2\pi iz(x,y)}\). The normalized second derivative in \(z\), evaluated at zero, has coefficients weighted by \((x,y)^2\). For two nine-element orbits \(O_x,O_y\), its exact orbit contribution is

\[
\sum_{u\in O_x}\sum_{v\in O_y}(u,v)^2
=9\sum_{k=0}^{8}(x,\nu^k y)^2.
\tag{6}
\]

The sum on the right need not be divisible by three. This failure occurs inside an actual balanced example: take \(E_8^9\perp N(E_6^4)\), cyclically permute the nine \(E_8\) factors, and use the established pure \(\Phi_9^4\) action on \(N(E_6^4)\). Its parameters are \(r=8,t=12,n=4\), its fixed lattice is \(E_8(9)\), and its primitive conformal minimum is \((3r+7t)/27=4\), so the standard lift has type zero. Choose a root \(x\) supported in one \(E_8\) factor and set \(y=x\). Then

\[
\sum_{k=0}^{8}(x,\nu^kx)^2=4,
\qquad \sum_{u,v\in O_x}(u,v)^2=36.
\tag{7}
\]

This rules out an extra factor three obtained separately from each pair of free orbits. It does not rule out cancellation over complete shells, and it is not a nonzero example for the companion difference (3).

## Harmonic identity

Put \(D=q\,d/dq\), \(Q(x)=(x,x)/2\), and, for \(s\in\{1,2,3,4\}\), define the actual integer-valued weights and divided series

\[
\beta_s(x)=(x,\nu^s x),\qquad
B_s(q)=\frac19\left(
\sum_{x\in L}\beta_s(x)q^{Q(x)}
-\sum_{x\in L_{\mathrm a}}\beta_s(x)q^{Q(x)}
\right).
\tag{8}
\]

In the second sum the weight uses \(\nu_{\mathrm a}\). Each weight is invariant under its actual action, and the weighted contributions from the common \(F\) agree. Therefore every \(B_s\) has integral coefficients.

The trace of \(\nu^s\) is zero for \(s=1,2,4\), while

\[
\operatorname{tr}(\nu^3)=3r-3t=-12c.
\tag{9}
\]

Since the Euclidean Laplacian of \((x,Ax)\) is \(2\operatorname{tr}A\), the first three quadratic polynomials \(\beta_1,\beta_2,\beta_4\) are harmonic. The additional polynomial

\[
P_3(x)=2n\beta_3(x)+c(x,x)
\tag{10}
\]

is harmonic as well: its Laplacian is \(4n(-12c)+2c(24n)=0\). The harmonic-theta transformation law consequently gives

\[
B_1,B_2,B_4\in S_{12n+2}(\mathrm{SL}_2(\mathbb Z)),
\qquad
2nB_3+2cD\delta\in S_{12n+2}(\mathrm{SL}_2(\mathbb Z)).
\tag{11}
\]

The modularity input is the usual harmonic-theta theorem, stated in [Gabriele Nebe, *Codes and invariant theory*, Section 2.3](https://www.math.rwth-aachen.de/~nebe/papers/waall.pdf). The even unimodular case is full level; degree two raises the weight by two. All orbit division and subsequent identities here are derived directly.

For a Fourier series \(A\), write \(\ell(A)=\operatorname{CT}(A/\Delta^n)\), where \(\operatorname{CT}\) means the constant coefficient in \(q\). Every cusp form of weight \(12n+2\) is a linear combination of

\[
E_4^{3n-1-3i}E_6\Delta^i,
\qquad 1\le i\le n-1.
\]

This follows from \(\mathbb C[E_4,E_6]\) and \(E_6^2=E_4^3-1728\Delta\). The distinct leading terms \(q^i\) make the expansion coefficients integral for the integral series in (11). After division by \(\Delta^n\), each term is \(-Dj\) times a polynomial in \(j\), since \(Dj=-E_4^2E_6/\Delta\). Such a series has zero Fourier constant: integrate the polynomial over \(\mathbb Q[j]\) and take the derivative. Thus (11) implies the exact identities

\[
\ell(B_1)=\ell(B_2)=\ell(B_4)=0,
\qquad n\ell(B_3)+c\ell(D\delta)=0.
\tag{12}
\]

Taking the constant term of \(D(\delta/\Delta^n)\) and using \(D\Delta=E_2\Delta\) gives

\[
\ell(D\delta)=n\ell(E_2\delta)\equiv n\ell(\delta)\equiv nh_0\pmod3.
\tag{13}
\]

Here \(E_2\equiv1\pmod3\), and the frozen balanced calculation proves \(\operatorname{CT}j^k\equiv0\pmod3\) for every positive \(k\). Since \(n\) is a unit modulo three, the new weighted form of the residual condition is

\[
\boxed{\ell(B_3)\equiv-c h_0\pmod3.}
\tag{14}
\]

It is a finite weighted count: if \(B_3=\sum_{m\ge1}b_mq^m\), then
\(\ell(B_3)=\sum_{m=1}^n b_m[q^{n-m}]\prod_{d\ge1}(1-q^d)^{-24n}\).
Because \(c\) is also a unit modulo three, its vanishing is equivalent to \(h_0=0\). No vanishing of this mixed-inner-product count has been proved.

## Fixed-projection check

The integral norm operator \(\mathcal N_9=1+\nu+\cdots+\nu^8\) satisfies \(\mathcal N_9L=K\). Indeed the fixed sublattice \(K\) is primitive in the unimodular \(L\), so \(\pi_KL=K^*\), and \(9K^*=K\) for \(K=J(9)\). Use the embedded unimodular \(J=K/3\), and put \(w(x)=\mathcal N_9x/3\in J\). Since \(\mathcal N_9^2=9\mathcal N_9\),

\[
Q_J(w(x))=Q(x)+\beta_1(x)+\beta_2(x)+\beta_3(x)+\beta_4(x).
\tag{15}
\]

The same identity holds on the companion. Let \(A_J\) be the difference of their theta series weighted by \(Q_J(w(x))\), divided by nine. The common fixed data and the same orbit argument prove integrality, and (15) gives

\[
A_J=D\delta+B_1+B_2+B_3+B_4.
\tag{16}
\]

Combining (12)–(14),

\[
\boxed{\ell(A_J)\equiv(n-c)h_0=3a h_0=0\pmod3.}
\tag{17}
\]

Thus this natural fixed-projection norm moment does vanish, but its coefficient of the desired residue is already zero modulo three by the balanced rank relation. Equations (12) and (17) therefore do not turn (14) into \(h_0=0\).

## Scope and review

The established output is the integral all-genus divided difference and its exact Witt law, an actual orbit-level failure of the proposed extra factor in a mixed derivative, and the harmonic reduction (14) together with the cancelling fixed-projection identity (17). These are constraints on actual lattice data. The tested quadratics come from powers of the isometry and the fixed projection; they do not exhaust all \(\nu\)-invariant harmonic quadratics. These particular identities do not force \(h_0=0\). They neither construct a counterexample nor prove that all higher-genus or higher-degree harmonic information is insufficient. The remaining task in this bounded route is control of the actual weighted count \(\ell(B_3)\) modulo three.

The author derived the orbit count, traces, harmonic polynomials, constant-term identities, and norm-operator normalization independently. The independent reviewer read the complete saved source and passed all seventeen equations, the harmonic-theta normalization, primitive and cube traces, cusp basis and \(Dj\) normalization, the fixed-norm identity, and the actual rank-96 orbit example with its type-zero check. The arithmetic supervisor separately read the complete source and passed all seventeen equations, including the orbit, harmonic, and fixed-norm constants. The author read back the complete final source after the scope clarification and review record. Final author, independent, and supervisory whole-file review: **PASS**. This note is frozen. No test script, frozen predecessor, status file, result file, or commit was changed.
