# Lefschetz boundary kernel

Status: the primitive threefold fixed-divisor class and the primitive fourfold collision class are genuine graph–diagonal Lefschetz kernel classes. Their scalar pushforward is the vacuum trace \(1\). This identifies an actual geometric trace map and also gives an explicit obstruction to inferring integral extension or norm cancellation from rank-one conformal blocks. The critical grade insertion does not descend to the ordinary vacuum coinvariant line. No Lin–Pei proof or counterexample is obtained. Written 2026-10-22.

## The actual trace map

The [nondegenerate collision trace](nondegenerate-collision-trace.md) constructs the critical coefficient \(m=n\dim V_n\), but its external product with a boundary generator was not identified with a global trace kernel. There is a genuine kernel for each generator. Its distinction from a selected VOA sewing trace is explicit below.

In each prime calculation, \(R\) is a characteristic-zero DVR above the stated prime. Put \(P_i=\Gamma(D_i,\omega(D_i)|_{D_i})\), and let \(L_i=H^0(\mathbb P^1_R,\omega(E_i+D_i))\), with the auxiliary divisor \(E_i\) specified below. These are exactly the finite principal-part and global logarithmic modules of the preceding note.

For an automorphism \(h\) of a smooth curve and a simple fixed point \(a\), the scalar holomorphic Lefschetz contribution for the structure sheaf with its canonical equivariance is

\[
\frac{1}{1-h'(a)}.
\tag{1}
\]

The graph–diagonal trace formula identifies the sum of these contributions with the alternating trace on \(H^\bullet(X,\mathcal O_X)\). The sheaf version and its categorical trace interpretation are stated in Kondyrev–Prikhodko, [*Categorical proof of Holomorphic Atiyah–Bott formula*, introduction and §3](https://arxiv.org/html/1607.06345v3#S3). Only its characteristic-zero transverse form is used here. The integral formulas below are direct calculations over the coefficient ring, including at the primes where the two fixed points merge.

In an affine coordinate, a differential with the residues (1) is

\[
K_h=\frac{d\lambda}{\lambda-h(\lambda)}.
\tag{2}
\]

Its principal part along the fixed divisor is the local kernel. A chosen rational representative need not be invariant under another automorphism commuting with \(h\); invariance of the principal part and invariance of its global lift are different assertions.

On \(X=\mathbb P^1_R\), the integral residue functional on a finite Cartier divisor \(D\) is the connecting map followed by Serre trace:

\[
\Gamma\bigl(D,\omega_X(D)|_D\bigr)
\longrightarrow H^1(X,\omega_X)
\cong R.
\tag{3}
\]

It comes from \(0\to\omega_X\to\omega_X(D)\to\omega_X(D)|_D\to0\). For a monic quadratic \(f\), this functional is

\[
\operatorname{Res}_D
\left[\frac{(a+b\lambda)\,d\lambda}{f(\lambda)}\right]=b.
\tag{4}
\]

This follows either from the coefficient of \(\lambda^{-1}d\lambda\) at infinity or by the elementary partial-fraction identity over the generic field. It remains integral when the quadratic becomes inseparable in the residue field. In particular, it does not require dividing by the difference of its roots.

## The threefold kernel is exactly the primitive generator

Retain

\[
g(\lambda)=\frac1{1-\lambda},\qquad
h=g^{-1},\qquad h(\lambda)=\frac{\lambda-1}{\lambda},
\qquad f=\lambda^2-\lambda+1.
\tag{5}
\]

The fixed divisor of \(h\) is \(D_3=(f)\), and

\[
\boxed{K_h=\frac{\lambda\,d\lambda}{f}=\beta_3.}
\tag{6}
\]

At a fixed point \(a\), differentiating \(\lambda-h(\lambda)=f/\lambda\) gives \(1-h'(a)=f'(a)/a\). Thus the residue of (6) is precisely (1). Its total residue is \(1\). On the cohomological side,

\[
H^0(\mathbb P^1_R,\mathcal O)=R,\qquad
H^1(\mathbb P^1_R,\mathcal O)=0,
\qquad \operatorname{Tr}(h|H^\bullet(\mathcal O))=1.
\tag{7}
\]

Consequently (6) is an actual fixed-point trace kernel with the desired primitive principal part. Its pole at \(D_3\) is supplied by the graph–diagonal denominator, not by an OPE collision. This resolves the geometric origin of the denominator \(f\) for this ordinary Lefschetz construction.

It does not resolve the required cancellation. Write

\[
e_0=\frac{d\lambda}{\lambda},\qquad
e_1=\frac{d\lambda}{\lambda-1},\qquad
\eta_3=e_0+e_1-3\beta_3.
\]

Direct pullback gives

\[
g^*K_h=K_h-e_1,
\qquad
(g^2)^*K_h=K_h-e_0,
\qquad
N_3K_h=3\beta_3-e_0-e_1=-\eta_3.
\tag{8}
\]

The correction \(e_1\) is regular near \(D_3\), so \([K_h]\in P_3\) is invariant. Since \(g\) acts trivially on \(P_3\), its Tate class is the primitive nonzero class

\[
[\beta_3]\in\widehat H^0(C_3,P_3)=P_3/3P_3,
\qquad
\operatorname{Res}_{D_3}[\beta_3]=1\pmod{3R}.
\tag{9}
\]

Over the generic field, the averaged logarithmic lift is

\[
\frac13N_3K_h
=\beta_3-\frac{e_0+e_1}{3}
=-\frac{\eta_3}{3}.
\tag{10}
\]

At a DVR above three, (10) is not integral. The exact extension in the preceding note gives the full criterion: \(m\beta_3\) has an invariant integral logarithmic lift if and only if \(m\in3R\). Once it exists, that lift is a norm.

There is a simple geometric account of the same obstruction. The kernel (6) has total fixed-divisor residue \(1\) and compensating residue \(-1\) at infinity. The auxiliary divisor \(E_3=\{0,1,\infty\}\) is a single threefold orbit. An invariant logarithmic lift must distribute the compensating residue equally over that orbit, producing the three residues \(-1/3\). For a scalar multiple \(mK_h\), the same calculation gives \(-m/3\).

Thus the existence of an equivariant bundle and its actual trace kernel does not force an invariant integral global representative. The structure sheaf itself is a counterexample to that implication. In this construction, the extension criterion is equivalent to divisibility of the Lefschetz trace; the trace theorem does not establish that divisibility.

## The fourfold class has a commuting fixed-point kernel

For the two-primary construction, use the same parameter curve and divisor as the preceding note:

\[
D_4=(\lambda^2-1),\qquad
g(\lambda)=-\lambda^{-1},\qquad
\beta_4=\frac{\lambda\,d\lambda}{1-\lambda^2},
\qquad e=\frac{d\lambda}{\lambda}.
\tag{11}
\]

Here \(E_4=\{0,\infty\}\).

The abstract \(C_4\)-action on this curve factors through its quotient of order two. Introduce the commuting involution

\[
h(\lambda)=\lambda^{-1},\qquad gh=hg.
\]

Its fixed divisor is precisely \(D_4\), and its Lefschetz kernel is

\[
\boxed{K_h=\frac{\lambda\,d\lambda}{\lambda^2-1}=-\beta_4.}
\tag{12}
\]

Each generic fixed point contributes \(1/2\), because \(h'(\pm1)=-1\). The total residue is \(1\), again agreeing with (7). The expression (12) remains integral as a principal part on the merged divisor at two. No separated-branch integral residue is being assumed.

This is a Lefschetz trace for \(h\) with a commuting \(C_4\)-action; it is not a claim that \(g\) has order four as a geometric automorphism or that \(D_4\) is its fixed divisor. That distinction is essential to the comparison.

The commuting symmetry preserves the kernel principal part, but its rational representative transforms by

\[
g^*K_h=K_h-e,\qquad g^*e=-e.
\tag{13}
\]

With \(\eta_4=e+2\beta_4=e-2K_h\), one obtains

\[
N_4K_h=4K_h-2e=-2\eta_4.
\tag{14}
\]

Therefore the actual kernel gives the primitive class

\[
[-\beta_4]\in\widehat H^0(C_4,P_4)
\cong R/4R,
\tag{15}
\]

whose residue is \(1\pmod{4R}\). It is not a norm.

For \(mK_h\), the invariant rational lift is

\[
m\left(K_h-\frac e2\right)
=-\frac m2\eta_4.
\tag{16}
\]

It is integral if and only if \(2\mid m\), and it is in \(N_4L_4\) if and only if \(4\mid m\). Geometrically, \(g\) exchanges the two auxiliary points \(0,\infty\); invariant compensation of total fixed-divisor residue \(m\) requires residue \(-m/2\) at each. The residual norm condition still remembers the abstract group order four. The canonical rank-one trace supplies neither condition for its own value \(m=1\).

## What the vacuum conformal block retains

Over the characteristic-zero field, the genus-zero vacuum block of a simple self-contragredient VOA is the trivial line, canonically normalized by evaluation with every state equal to the vacuum. The [accepted coordinate-hull argument](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#characteristic-zero-block-comparison) gives the needed two-point and propagation argument, using Nagatomo–Tsuchiya, [Theorem 5.6.1 and Proposition 5.9.1](https://arxiv.org/pdf/math/0206223). Vacuum propagation is also formulated in Damiolini–Gibney–Tarasca, [§4.3](https://arxiv.org/html/1909.04683v3#S4.SS3). Möbius transformations and permutations preserve this normalization. Hence its pullback to either parameter curve is the line used in (7), with canonical scalar \(1\).

The explicit line \(\mathcal O_{\mathbb P^1_R}\) and its kernels give an integral geometric model of that trivial line. This does not identify it with the integral coinvariant lattice of the coordinate hull. No integral factorization theorem, perfect invariant form, or lattice comparison is asserted.

A finite graded insertion cannot be passed through the ordinary two-point quotient in the manner needed for the critical trace. Here is an exact obstruction over the generic field. The two-point vacuum coinvariant space is

\[
\mathcal C_2\cong\mathbb C,
\qquad
q:V\otimes V\longrightarrow\mathcal C_2,
\qquad q(a\otimes b)=B(a,b),
\qquad B(\mathbf1,\mathbf1)=1.
\tag{17}
\]

Let \(P_n:V\to V_n\) be the grade projection, and put \(A_n=L_0P_n=nP_n\). Suppose \(V_n\ne0\). Choose \(u,v\in V_n\) with \(B(u,v)=1\). Then

\[
r=u\otimes v-\mathbf1\otimes\mathbf1\in\ker q,
\qquad
q\bigl((A_n\otimes1)r\bigr)=n\ne0.
\tag{18}
\]

Thus \(A_n\otimes1\) does not preserve the Ward relation space and induces no endomorphism of the ordinary rank-one vacuum coinvariant line. In particular, the finite-dimensional identity

\[
\operatorname{Tr}_{V_n}L_0=n\dim V_n
\tag{19}
\]

does not become a trace on that line by applying the grade insertion before taking coinvariants. For \(V_n=0\), the target coefficient is already zero and this obstruction is unnecessary.

Holomorphicity gives an additional precise loss in the ordinary Zhu quotient. Rationality and the unique simple module with vacuum top \(V_0=\mathbb C\) imply

\[
A(V)=\mathbb C,\qquad [\omega]=0.
\tag{20}
\]

For the accepted corrected Casimir \(\kappa_n=(\dim V_n/12)\omega\), one has

\[
[\kappa_n]=0\text{ in }A(V),
\qquad
B(\kappa_n,\omega)=n\dim V_n.
\tag{21}
\]

Therefore the desired moment functional is not a functional on the ordinary Zhu quotient either. A construction that first replaces the VOA by the ordinary holomorphic rank-one block or by \(A(V)\) discards the required grade information. Equation (18) identifies the failed map, rather than merely noting that the resulting space has small dimension.

## Consequence for the remaining sewing comparison

The denominators at both primes now have a justified geometric origin. The threefold generator is exactly the fixed-point kernel for \(g^{-1}\), and the fourfold generator is, up to sign, the kernel for the commuting reciprocal involution. Their residue pushforward is an actual Lefschetz trace.

What this supplies is the vacuum value \(1\), with nonzero primitive Tate class. It does not identify the critical local Casimir class with a global sewing cycle, and it does not make the critical scalar a norm. Multiplying the kernel by the already computed number \(n\dim V_n\) produces the desired principal part but simply restates its divisibility obstruction.

Any successful use of these kernels must therefore provide additional VOA data before the rank-one quotient: an actual relative or derived trace map that retains the grade insertion, compensates its failure (18) to preserve Ward relations, and proves the required integral extension or norm statement. Ordinary fixed-point duality and holomorphic rank one alone cannot supply that cancellation, as the explicit vacuum kernels (6) and (12) demonstrate.

The subsequent [smoothing-kernel construction](smoothing-kernel-descent.md) supplies integral invariant lifts after adjoining the smoothing logarithm with an explicit geometric cocycle. The horizontal extension criterion above is unchanged; the enlarged lift has vertical residue one and a norm class of exact order three or four. Its existence repairs invariant extension in that total space, but neither proves norm cancellation nor identifies the fourfold central plumbing character with the original global family.
