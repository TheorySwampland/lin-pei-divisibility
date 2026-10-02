# Genus-three triangle arithmetic and its failure of integrality

Status: a universal current-correlation calculation determines the first coefficient of the triangle Taylor term. For the actual charge-72 construction, that coefficient divided by four is \(3455015/8\). Thus coefficientwise integrality of this Taylor term cannot replace full Fourier integrality in the odd-weight argument. The single critical constant term has different scope: its two-integrality is equivalent to the desired two-part of Lin–Pei. Independent focused and whole-note review passed.

The subsequent [Siegel descent lemma](genus-three-siegel-descent.md) supplies the unique normalized scalar representative for every strongly rational holomorphic VOA. Thus the existence qualification in the calculation below is now discharged, and both charge-72 coefficient obstructions are unconditional. This does not supply the critical constant-term arithmetic discussed below.

## Coefficient theorem

Let \(V\) be strongly rational and holomorphic, with central charge \(c\). Suppose its normalized genus-three partition function is represented by a scalar Siegel form \(F_V\), with the normalization
\[
\widehat F_V=Z_V^{(3)}\bigl(Z_{M(1)}^{(3)}\bigr)^{-c}.
\tag{1}
\]
This is the [Carpi–Codogni normalization](https://arxiv.org/html/2605.26972v1), which gives the genus-three theta series for a lattice VOA. The statement below applies to any such representative; it does not assume existence of a scalar Siegel representative for every VOA.

Write \(N=\dim V_1\), \(D=N-c\), and define on \(V_1\)
\[
\kappa(a,b)\mathbf1=a_1b,
\qquad
\kappa(Aa,b)=\operatorname{Tr}_{V_1}(a_0b_0),
\qquad
K_1=\operatorname{Tr}A,
\quad K_2=\operatorname{Tr}(A^2).
\tag{2}
\]
Thus \(A\) is the Killing form with one index raised by the nondegenerate current form. For \(V_1=\mathfrak z\oplus\bigoplus_i\mathfrak g_{i,k_i}\),
\[
K_1=\sum_i\frac{2h_i^\vee\dim\mathfrak g_i}{k_i},
\qquad
K_2=\sum_i\left(\frac{2h_i^\vee}{k_i}\right)^2\dim\mathfrak g_i.
\tag{3}
\]
The central summand contributes zero to these two traces.

Put \(x_{ij}=2\pi i\Omega_{ij}\), \(q_i=e^{2\pi i\Omega_{ii}}\), and
\[
\mathcal C_V=[x_{12}x_{13}x_{23}]F_V.
\]
Then
\[
\boxed{
[q_1q_2q_3]\frac{\mathcal C_V}{4}
=\frac{K_2}{2}-K_1+2D.
}
\tag{4}
\]

## Current dependence

First, the left side of (4) is a universal polynomial in \(c,N,K_1,K_2\). The point of the argument is to prove this finite dependence before calibrating its coefficients.

In Schottky sewing, a coefficient with handle grades \(h_1,h_2,h_3\) contracts a sphere correlation function of states in the corresponding spaces \(V_{h_i}\). This is the precise bilocal definition in [Carpi–Codogni, Definition 3.2](https://arxiv.org/html/2605.26972v1#S3). The general-genus period products in [Gaberdiel–Keller–Volpato, equations (A.22)–(A.23)](https://arxiv.org/html/1002.3371#A5.SS3) have
\[
q_i=p_i\,u_i,
\qquad u_i\big|_{p=0}=1,
\tag{5}
\]
where \(p_i\) are the Schottky multipliers. The off-diagonal multiplicative periods reduce at \(p=0\) to cross-ratios of the six fixed points.

For example, choose the pairs \((0,\infty),(1,x),(y,z)\). Up to inversion of coordinates according to the period convention, their leading cross-ratio map is
\[
\frac1x,\qquad\frac yz,\qquad
\frac{(1-y)(x-z)}{(1-z)(x-y)}.
\tag{6}
\]
The Jacobian determinant of (6) at \((x,y,z)=(2,3,5)\) is \(13/800\ne0\); coordinate inversions preserve its nonvanishing. Hence a generic formal inverse branch exists. Equation (5) makes \(p_i\) divisible by \(q_i\) in that inverse, so a coefficient with every diagonal exponent at most one uses only sewing grades at most one. Changing from multipliers to the bilocal sewing coordinates also preserves these individual filtrations, by [Carpi–Codogni, equation (25)](https://arxiv.org/html/2605.26972v1#S4.SS3). No higher-weight state can enter.

The relevant sphere correlators therefore contain at most six currents. The current Ward recursion uses only
\[
J_a(z)J_b(w)\sim
\frac{\kappa(a,b)}{(z-w)^2}
+\frac{J_{[a,b]}(w)}{z-w}.
\tag{7}
\]
Equivalently, its tensors are contractions of \(\kappa\) and
\(f(a,b,d)=\kappa([a,b],d)\). With at most six external currents, there are at most four copies of \(f\). After sewing the paired external legs, each tensor becomes a closed graph with metric edges and trivalent \(f\)-vertices. Odd numbers of trivalent vertices are impossible; a loop at one such vertex vanishes by antisymmetry.

After suppressing metric vertices, zero trivalent vertices give products of metric circles, hence powers of \(N\). Two vertices give the theta contraction, hence \(K_1\), possibly with metric circles. With four vertices, a disconnected graph gives a product of two theta contractions. A connected loopless cubic multigraph on four vertices has opposite edge multiplicities \((a,b,d)\), with \(a+b+d=3\); its two possibilities are \((1,1,1)\) and \((2,1,0)\), up to relabeling. The second is the double-edge contraction \(K_2\), while Jacobi expresses the tetrahedron contraction as one half of it, up to the chosen vertex orientations. Thus every closed tensor is a polynomial in \(N,K_1,K_2\).

Division by the Heisenberg partition function in (1), to this finite order, adds polynomial dependence on \(c\). The period-coordinate conversion is independent of the VOA. This first gives the generic \([q_1q_2q_3]\) Fourier coefficient as a polynomial of uniformly bounded degree in \(c,N,K_1,K_2\), with coordinate-dependent coefficients.

The generic coordinate inversion above need not be regular at the full diagonal. The required regularity follows by finite interpolation: the four actual lattice seeds used below and their tensor powers form a dense grid in the invariant variables. Choose finitely many grid points with an invertible evaluation matrix on the finite polynomial space just obtained. Each coordinate-dependent coefficient is then a linear combination, with constant coefficients, of the actual \([q_1q_2q_3]\) theta coefficients. Those are finite Laurent polynomials in the off-diagonal periods, hence regular at \((1,1,1)\). Taking the triangle Taylor coefficient therefore preserves polynomial dependence. Consequently the left side of (4) is a universal polynomial
\[
R(c,N,K_1,K_2).
\tag{8}
\]
All this is a bilinear current calculation; no Hermitian or positivity assumption is used.

## Additivity and calibration

The coefficient in (4) is additive under tensor product. To see this directly, write \(W_V\) for the full diagonal restriction. Coordinate-sign symmetry excludes every Taylor term of degree one. Hence
\[
\mathcal C_{V\otimes U}
=\mathcal C_VW_U+W_V\mathcal C_U.
\tag{9}
\]
In a positive-semidefinite Fourier index, a zero diagonal entry makes the corresponding row zero. Thus every term contributing to \(\mathcal C_V\) has all three diagonal exponents at least one. Since \(W_V\) has constant coefficient one, taking \([q_1q_2q_3]\) in (9) proves additivity.

Use the actual lattice VOAs of the Leech lattice and the Niemeier lattices with roots \(A_1^{24},A_2^{12},A_3^8\). Write \(h=0,2,3,4\), respectively. Their invariant vectors are
\[
(c,N,K_1,K_2)
=\bigl(24,24(h+1),48h(h+1),96h^2(h+1)\bigr).
\tag{10}
\]
These four vectors are linearly independent: their coordinates are polynomials in \(h\) of respective degrees zero through three with nonzero leading coefficients, so the relevant matrix is a Vandermonde matrix times an invertible triangular matrix.

Arbitrary tensor powers of the four actual seeds therefore give a Zariski-dense integer grid in the four invariant variables. Additivity says that \(R\) agrees on this grid with the linear function taking each seed vector to its coefficient. Since (8) is already known to be a polynomial, \(R\) is that linear function identically. The Leech seed makes its \(c\)- and \(N\)-coefficients opposite, so write
\[
R=\alpha D+\beta K_1+\gamma K_2.
\tag{11}
\]

For a root system with Coxeter number \(h\), its roots satisfy
\(\sum_{\alpha}\alpha\otimes\alpha=2hI\) on each component. In a rooted Niemeier lattice this gives
\[
\begin{aligned}
[q_1q_2q_3]\mathcal C_V
&=\sum_{\alpha,\beta,\gamma}
(\alpha,\beta)(\alpha,\gamma)(\beta,\gamma)\\
&=\operatorname{Tr}((2hI_{24})^3)
=192h^3.
\end{aligned}
\tag{12}
\]
Thus \(R=48h^3\). Substituting (10) into (11), for \(h=2,3,4\), yields
\[
\alpha+2\beta(h+1)+4\gamma h(h+1)=2h^2.
\]
The two sides are quadratic polynomials agreeing at three points, so
\(\alpha=2,\ \beta=-1,\ \gamma=1/2\). This proves (4).

## Actual charge-72 obstruction

The [actual charge-72 construction](genus-two-charge72-nonintegrality.md) has
\[
V_1=A_{1,8}\oplus E_{8,1},
\qquad D=179,
\qquad K_1=\frac32+14880,
\qquad K_2=\frac34+892800.
\]
Equation (4) therefore gives
\[
\boxed{
[q_1q_2q_3]\frac{\mathcal C_V}{4}
=\frac{3455015}{8}\notin\mathbb Z_{(2)}.
}
\tag{13}
\]
Every normalized genus-three Siegel representative for this VOA consequently fails coefficientwise two-integrality of \(\mathcal C_V/4\).

One can also extract a full-rank Fourier obstruction. Put
\[
T_{A_3}=\begin{pmatrix}
1&1/2&1/2\\1/2&1&1/2\\1/2&1/2&1
\end{pmatrix},
\qquad a_A=a(F_V;T_{A_2}\oplus0),\quad a_3=a(F_V;T_{A_3}).
\]
The coordinate-sign orbits with nonzero product \(r_{12}r_{13}r_{23}\), at diagonal \((1,1,1)\), give
\[
[q_1q_2q_3]\frac{\mathcal C_V}{4}=8D+5a_A+a_3.
\tag{14}
\]
Indeed, absolute off-diagonal triples \((2,2,2)\) contribute \(8D\); the three placements of \((2,1,1)\) contribute \(6a_A\); triples \((1,1,1)\) with negative product contribute \(-a_A\), and those with positive product contribute \(a_3\). The remaining products are zero or are excluded by positive semidefiniteness. Using \(a_A=K_1-6D\), already proved in the [genus-two calculation](genus-two-nonintegrality.md), equations (4) and (14) imply
\[
a_3=\frac{K_2}{2}-6K_1+24D
=\frac{2891259}{8}
\tag{15}
\]
for this example. Thus the obstruction also occurs at a positive-definite index, beyond the earlier genus-two boundary coefficient.

## Critical constant term

The coefficientwise obstruction (13) does not decide the one critical constant term used in the [odd-weight theorem](genus-three-odd-witt.md). Suppose \(c=24n\) and the full diagonal restriction is \(f^{\otimes3}\), where \(f=\Delta^nQ(j)\) and the actual character is \(Z_V=Q(j)\). That theorem's differential identity gives exactly
\[
\operatorname{CT}
\frac{\mathcal C_V}{4(\Delta_1\Delta_2\Delta_3)^n}
=\frac n{288}t^3,
\qquad
t=\operatorname{CT}(E_2Z_V).
\tag{16}
\]
With \(d_r=\dim V_r\),
\[
t=d_n-24\sum_{m=1}^{n}\sigma_1(m)d_{n-m}\in\mathbb Z.
\tag{17}
\]
For odd \(n\), two-integrality of the right side of (16) is equivalent to \(3v_2(t)\ge5\), hence to \(4\mid t\), and therefore to \(4\mid d_n\). This condition is exactly the desired two-part of Lin–Pei in odd parameter. Proving it directly from actual VOA structure would be useful; assuming it supplies an equivalent arithmetic premise.

In the charge-72 example, the level-one \(E_8\) factor already proves \(24\mid d_3\). Its critical constant term in (16) is consequently two-integral, despite (13). Neither failure of coefficientwise integrality nor the full-rank coefficient in (15) is a counterexample to Lin–Pei.

## Review

Independent focused audits checked the current Ward graph classification and Jacobi reduction, the period-map filtration and nonzero cross-ratio Jacobian, the polynomial argument on the four-seed tensor grid, the sign-orbit identity (14), and the arithmetic in (13), (15), and (16). The actual VOA construction and its affine levels were independently audited in the linked charge-72 note. Two separate complete-note reviews passed the saved proof, including the finite-interpolation continuation to the full diagonal and the distinction between coefficientwise arithmetic and the critical constant term.
