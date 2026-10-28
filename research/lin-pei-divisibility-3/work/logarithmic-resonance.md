# Integral resonance in the truncated logarithmic operator algebra

Let \(R\) be a characteristic-zero DVR, \(K\) its fraction field, and

\[
A_N=R[q]/(q^{N+1}),\qquad
D_N=A_N\langle\delta\rangle/(\delta q-q\delta-q).
\tag{1}
\]

Thus \(D_N=A_N[\delta;\Theta]\), with \(\Theta=q\,d/dq\). Put

\[
F_N(t)=\prod_{m=0}^{N}(t-m),
\qquad
J_N=D_NF_N(\delta)D_N.
\tag{2}
\]

The quotient by the two-sided ideal is finite over \(R\), but usually has torsion. Its actual image on \(A_N\), with \(\delta=\Theta\), is a torsion-free order in the lower-triangular matrices. Both structures, and the exact denominator of a selected degree projector, can be computed.

These are elementary author derivations awaiting independent review.

## Exact finite quotient

For \(1\le j\le N\), define

\[
c_j=(N+1)N\cdots(N+2-j)
=\frac{(N+1)!}{(N+1-j)!}.
\tag{3}
\]

Then, as an \(R\)-module,

\[
\boxed{
D_N/J_N
\cong
R^{(N+1)(N+2)/2}
\oplus
\bigoplus_{j=1}^{N}
\left(R/c_jR\right)^{N-j+1}.
}
\tag{4}
\]

In particular, \((N+1)^2\) elements generate this quotient over \(R\). Formula (4) identifies all its \(R\)-torsion, including at two and three.

To prove this, use the Ore normal form

\[
D_N=\bigoplus_{i=0}^{N}q^iR[\delta].
\]

The multiplication rule is

\[
(q^af(\delta))(q^bg(\delta))
=q^{a+b}f(\delta+b)g(\delta)
\tag{5}
\]

when \(a+b\le N\), and zero otherwise. Hence the \(q^i\)-component of \(J_N\) is \(q^iI_i\), where

\[
I_i=(F_N(t),F_N(t+1),\ldots,F_N(t+i))
\subset R[t].
\tag{6}
\]

Write \(P_d(t)=t(t-1)\cdots(t-d+1)\), with \(P_0=1\), so \(F_N=P_{N+1}\). Finite differences give

\[
\Delta^jF_N(t)=c_jP_{N+1-j}(t),
\qquad c_0=1.
\tag{7}
\]

The finite-difference change of generators is an integer unimodular triangular transformation. Therefore

\[
I_i=(c_jP_{N+1-j}:0\le j\le i).
\tag{8}
\]

Modulo the monic polynomial \(P_{N+1}\), the polynomials
\(P_0,\ldots,P_N\) are an \(R\)-basis. The remaining relations in (8) are diagonal in this basis. They introduce no further relations under multiplication by \(t\), because

\[
tP_d=P_{d+1}+dP_d
\]

and \(c_{j-1}\) divides \(c_j\). Consequently

\[
R[t]/I_i
\cong R^{N-i+1}\oplus\bigoplus_{j=1}^{i}R/c_jR.
\tag{9}
\]

Summing (9) over \(i\) proves (4).

## Actual action on truncated series

Let

\[
\rho:D_N\longrightarrow\operatorname{End}_R(A_N)
\]

act by multiplication by \(q\) and by \(\delta=\Theta\). In the basis
\((1,q,\ldots,q^N)\),

\[
\rho(q^if(\delta))q^m
=
\begin{cases}
f(m)q^{m+i},&m+i\le N,\\
0,&m+i>N.
\end{cases}
\tag{10}
\]

Different \(i\) occupy different subdiagonals. Since \(R\) is a domain of characteristic zero, a polynomial vanishing at \(0,\ldots,N-i\) is divisible in \(R[t]\) by the corresponding monic product. Thus

\[
\boxed{
\ker\rho
=\bigoplus_{i=0}^{N}
q^iP_{N-i+1}(\delta)R[\delta].
}
\tag{11}
\]

This contains \(J_N\). Formulas (8)–(9) show that

\[
\boxed{
(\ker\rho)/J_N
=\operatorname{Tor}_R(D_N/J_N).
}
\tag{12}
\]

Therefore the actual operator image is exactly the quotient of \(D_N/J_N\) by its \(R\)-torsion. It is free of rank \((N+1)(N+2)/2\), but need not be every integral lower-triangular matrix.

For the \(i\)-th subdiagonal put \(d=N-i\). Its image is the evaluation lattice

\[
\mathcal L_d
=\{(f(0),f(1),\ldots,f(d)):f\in R[t]\}
\subset R^{d+1}.
\tag{13}
\]

In the Newton basis \(P_r\), the evaluation matrix is

\[
P_r(m)=r!\binom mr.
\]

The binomial matrix \((\binom mr)\) is integer unitriangular. Hence

\[
R^{d+1}/\mathcal L_d
\cong\bigoplus_{r=2}^{d}R/(r!)R.
\tag{14}
\]

Equivalently, a tuple \(v_0,\ldots,v_d\) is in \(\mathcal L_d\) precisely when

\[
\Delta^rv_0\in r!R
\qquad(0\le r\le d).
\tag{15}
\]

If \(\operatorname{LT}_{N+1}(R)\) denotes all lower-triangular matrices, summing (14) gives

\[
\boxed{
\operatorname{LT}_{N+1}(R)/\rho(D_N)
\cong
\bigoplus_{r=2}^{N}
\left(R/(r!)R\right)^{N-r+1}
}
\tag{16}
\]

as \(R\)-modules.

Thus there are two separate integral effects: torsion in the universal two-sided quotient (4), and a finite-index defect of the actual image inside the triangular matrix algebra (16).

## Exact selected projector cost

Let \(E_m\) denote the diagonal projector onto \(Rq^m\), for \(0\le m\le N\). Over \(K\), the unique degree-at-most-\(N\) polynomial representing it is

\[
e_m(t)
=\frac{\prod_{\substack{0\le j\le N\\j\ne m}}(t-j)}
{(-1)^{N-m}m!(N-m)!}.
\tag{17}
\]

Any operator in \(\rho(D_N)\) that is diagonal has its diagonal supplied by the \(i=0\) component. Reducing an integral polynomial modulo the monic \(F_N\) keeps its coefficients integral. Since the leading coefficient of (17) is the reciprocal of its displayed denominator, one obtains

\[
\boxed{
E_m\in\rho(D_N)
\quad\Longleftrightarrow\quad
m!(N-m)!\in R^\times.
}
\tag{18}
\]

More generally, the least uniformizer power clearing this particular projector is exactly

\[
v_\pi(m!)+v_\pi((N-m)!).
\tag{19}
\]

For residue characteristic \(p\), condition (18) is equivalent to

\[
m<p,\qquad N-m<p,
\]

or equivalently to \(m\) being the only integer in \([0,N]\) with its residue modulo \(p\). A polynomial in \(\Theta\) cannot integrally separate degrees whose eigenvalues coincide modulo \(p\). Formula (19) records the deeper valuation cost of all eigenvalue gaps, including ramification through \(v_\pi(p)\).

This is a statement about representing the projector by the integral logarithmic operator algebra. The coefficient functional \([q^m]:A_N\to R\) itself is an integral \(R\)-linear map; expressing it through a spectral polynomial in \(\Theta\) introduces the cost above.

## Reduction modulo the residue characteristic

Let \(k=R/\pi R\) have characteristic \(p\). In the actual action on \(A_N\otimes_Rk\), a polynomial in \(\Theta\) has equal values at all integers congruent modulo \(p\). The \(i\)-th subdiagonal therefore has dimension
\(\min(p,N-i+1)\). Consequently the image dimension is

\[
\dim_k\rho_k(D_N\otimes_Rk)
=\sum_{d=0}^{N}\min(p,d+1).
\tag{20}
\]

When \(N+1>p\), this equals

\[
p(N+1)-\frac{p(p-1)}2.
\tag{21}
\]

Thus the embedded operator image need not commute faithfully with reduction: the free order \(\rho(D_N)\) retains its characteristic-zero rank under tensor product, while its map into \(\operatorname{End}_k(A_N\otimes k)\) can acquire a kernel. The cokernel factors in (16) identify this resonance.

## Why one polynomial image is insufficient

For a left \(D_N\)-module \(M\), the subset \(F_N(\delta)M\) need not be an \(A_N\)-submodule. The relation is

\[
F_N(\delta)q=qF_N(\delta+1),
\tag{22}
\]

not commutation with \(q\).

For a universal explicit example, take the left regular module \(M=D_N\), with \(N\ge1\). Then \(F_N(\delta)M\) is the right ideal \(F_N(\delta)D_N\). Its \(q\)-degree-one component consists of

\[
qF_N(\delta+1)R[\delta].
\]

But \(qF_N(\delta)\) does not belong to that component: the two different monic polynomials \(F_N(t)\) and \(F_N(t+1)\) have the same degree, so one cannot divide the other. Thus left multiplication by \(q\) does not preserve \(F_N(\delta)M\).

There are finite free examples as well. On \(M=A_2\), let \(\delta=\Theta+3\), which still satisfies \([\delta,q]=q\). Then

\[
F_2(\delta)M
=6R\cdot1\oplus24R\cdot q\oplus60R\cdot q^2.
\tag{23}
\]

At two, \(q(6\cdot1)=6q\) is not in this image. At three one can already take \(M=A_1\), \(\delta=\Theta+2\), obtaining
\(F_1(\delta)M=2R\cdot1\oplus6R\cdot q\), again not stable under \(q\).

The valid module quotient is

\[
M/J_NM,
\tag{24}
\]

where \(J_NM\) is the left \(D_N\)-submodule generated by the whole image \(F_N(\delta)M\). If \(M\) is generated by \(r\) elements over \(D_N\), then (4) gives the concrete bound

\[
M/J_NM\text{ is generated by at most }r(N+1)^2
\text{ elements over }R.
\tag{25}
\]

If an actual trace map \(M\to A_N\) is \(D_N\)-linear with target \(\delta=\Theta\), it annihilates \(J_NM\), and also annihilates the action of the larger kernel (11). This scalar annihilation does not identify either submodule with the original Ward relation module.

## Small exact instance

The following are direct specializations of the general formulas.

| \(N\) | Free rank of \(D_N/J_N\) | Torsion kernel of its actual action | Cokernel of the image in all triangular matrices |
| --- | ---: | --- | --- |
| \(2\) | \(6\) | \((R/3R)^2\oplus R/6R\) | \(R/2R\) |
| \(3\) | \(10\) | \((R/4R)^3\oplus(R/12R)^2\oplus R/24R\) | \((R/2R)^2\oplus R/6R\) |

For \(N=2\), the projector denominators are \(2,1,2\). Thus at three all degree projectors are integral and the actual image is the entire triangular matrix algebra, even though the universal quotient has three nonzero ternary torsion summands. For \(N=3\), the projector denominators are \(6,2,2,6\): the endpoint projectors require a factor of three, and all four require a factor of two.

The monic annihilating polynomial therefore supplies finite integral presentation after taking its two-sided closure. It does not supply torsion-freeness or a denominator-free projector onto the critical coefficient.
