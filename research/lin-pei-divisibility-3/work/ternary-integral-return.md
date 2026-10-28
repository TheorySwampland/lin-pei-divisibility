# Integral transport of the complete ternary return

Research date: 2026-10-28. The complete order-three return admits paired residue transport and a finite integral determinant-complex construction over the arithmetic coefficient field established below when \(P_V(0)\ne0\); the complementary case has zero selected scalar. These constructions retain the actual intertwining operators and expose a precise remaining saturation problem. They do not prove three-integrality of the selected return.

The full [task entry](../ENTRY.md) was reread for this batch. The source boundary is [input/README.md](../input/README.md). No unitarity, perfect integral state pairing, integral individual twisted module, or coefficientwise integral higher-genus partition function is assumed. The new derivations remain author work awaiting independent review.

## The selected object remains unchanged

Write \(f=Z_V=P_V(j)\), \(a=P_V(0)\), and \(W=V^{\otimes3}\). The [finite ternary source](ternary-jacobi-source.md) supplies the actual three-intertwiner returns

\[
U_j[w]\xrightarrow{\;R\;}P_j[h+k/3]
\xrightarrow{\;M\;}Q_j[h+\ell/3]
\xrightarrow{\;L\;}U_j[w],
\qquad h=\frac{8n}{3},
\]

with \(k\equiv j\), \(\ell\equiv-j\pmod3\). Its complete charged kernel uses only

\[
0\le w\le3n,\qquad |r|\le6n,\qquad k+\ell\le36n.
\tag{1}
\]

Every map in this finite source retains its geometric sheet marking, original cap normalization, and original graded pairings. In the ordered geometric cover convention, the [normalization theorem](ternary-cover-normalization.md) gives

\[
\kappa_V=3^{-6n}a,
\qquad
\widehat\Phi_{\mathrm e}=3^{6n}\Phi_{\mathrm e}.
\tag{2}
\]

The normalized complete return is

\[
\mathcal J_n
=3^{6n}\sum_{r=1}^{6n}r^2c_{\mathrm e}(0,r).
\tag{3}
\]

Its established Ward cancellation is

\[
\mathcal J_n
=\operatorname{Tr}_{W_{3n}}o(b)-16naS,
\qquad
b=3^{6n}v_2,
\qquad
S=\sum_{q=1}^{3n}\sigma_1(q)\dim W_{3n-q}.
\tag{4}
\]

The contact term is integral. The scalar evaluation of (3) is already known; the present task is to construct arithmetic control of the complete source, not to replace it by that character formula.

After arithmetic specialization, the ordinary VOA has a global conformal integral seed with full coordinate action. Localize it at a prime over three and allow a finite ramified extension when required for the explicit good cover. Write \(R\) for that DVR and normalize \(v_3(3)=1\).

## What paired residue transport cancels

At each of the three distinct two-torsion attachment sections of the good equianharmonic curve, the original coordinate is

\[
q=tY,\qquad t=2u^3,\qquad v_3(t)=\frac34.
\tag{5}
\]

This is a nonunit dilation, not a finite flat map of formal discs. An ordinary finite-extension codifferent must not be assigned to this coordinate substitution.

Nevertheless, the full finite residue pairing transports exactly. For every retained jet degree \(j\),

\[
q^j\longmapsto t^jY^j,
\qquad
q^{-j-1}dq\longmapsto t^{-j}Y^{-j-1}dY.
\]

Consequently

\[
\boxed{
\sum_{j=0}^{N}q^j\otimes q^{-j-1}dq
\longmapsto
\sum_{j=0}^{N}Y^j\otimes Y^{-j-1}dY.
}
\tag{6}
\]

The tangent valuation \(3/4\) has been included in both factors and cancels in the paired tensor. This is an exact statement for the completed node source, not a claim that either transported factor belongs to the unweighted good-coordinate lattice.

The genuine degree-three quotient near these attachment sections is instead

\[
B=R[[Y]][X]/(Q(X)-Y^2),
\qquad Q(X)=X^3+\beta X^2-X.
\]

Its discriminant is \((1+3\beta Y^2)^2\), a unit. The [local duality calculation](elliptic-local-duality.md) gives an integral residue functional

\[
\operatorname{Tr}_{B/R[[Y]]}\!\left(\frac{b}{Q'(X)}\right),
\]

which reads the coefficient of \(X^2\) for representatives of degree below three. In particular,

\[
\operatorname{Tr}(1/Q')=\operatorname{Tr}(X/Q')=0,
\qquad \operatorname{Tr}(X^2/Q')=1.
\tag{7}
\]

This supplies integral local residue transport at the actual marked sections. It does not identify the transported VOA amplitudes with integral elements of both residue-dual lattices. The original state coevaluations and the evaluation of the two amplitudes remain part of the problem.

For a closed triple return, the corresponding Rees changes also telescope. If the three transported state lattices have comparison maps \(A,B,C\), then

\[
R'=BRA^{-1},\qquad
M'=CMB^{-1},\qquad
L'=ALC^{-1},
\]

so

\[
L'M'R'=A(LMR)A^{-1}.
\tag{8}
\]

Thus a change of ramified-coordinate lattice cannot by itself improve the valuation of the closed trace. The positive cancellation in (6) removes a coordinate-transport obstruction while preserving the selected scalar.

## A finite integral return complex

The [child construction](ternary-ramified-complex.md) builds a finite integral two-term complex for the full bounded kernel, without imposing an integral conformal lattice on either individual twisted module.

Consider one retained term \(\alpha\operatorname{Tr}(LMR)\), where \(\alpha\) includes its complete charged-kernel coefficient and the factor \(3^{6n}\). Keep all three spaces and maps. On their direct sum use

\[
d(\lambda)=
\begin{pmatrix}
I&0&-\lambda\alpha L\\
-R&I&0\\
0&-M&I
\end{pmatrix}
=d_0+\lambda d_1.
\tag{9}
\]

Over the coefficient field, block elimination gives

\[
\det d(\lambda)=\det(I-\lambda\alpha LMR).
\tag{10}
\]

For a chosen full lattice \(\Lambda\) in the direct sum, let

\[
\mathcal C=d_0^{-1}\Lambda\cap d_1^{-1}\Lambda.
\tag{11}
\]

This is a finite full lattice and makes

\[
[\mathcal C[\lambda]\xrightarrow{\ d(\lambda)\ }\Lambda[\lambda]]
\tag{12}
\]

an integral complex. Its determinant, in lattice bases, is

\[
p_\alpha(\lambda)
=\delta_\alpha\det(I-\lambda\alpha LMR),
\qquad \delta_\alpha=p_\alpha(0)\ne0.
\tag{13}
\]

The factor \(\delta_\alpha\) is the actual constant determinant of the lattice comparison. It is not assumed to be a unit.

Taking the direct sum over every term in the finite kernel (1), and writing \(p(\lambda)\) for the product determinant, gives

\[
\boxed{
\mathcal J_n=-\frac{p'(0)}{p(0)},
\qquad p(\lambda)\in R[\lambda].
}
\tag{14}
\]

All three intertwiners and both intermediate spaces remain in this construction. The exact remaining determinant condition is

\[
\boxed{p'(0)\in p(0)R.}
\tag{15}
\]

Integrality of the matrix entries in (12) does not prove (15), because \(p(0)\) can be nonunit. Refining the comparison lattice multiplies the constant and first determinant coefficients by the same index, preserving the ratio in (14). This is a finite saturation problem for an actual determinant jet, rather than an estimate on every polar coefficient.

### Descent of the complete crossed line

The coefficient-field premise in (11) can be discharged for \(a\ne0\). The argument uses the full cover Ward presentation, not separate ordinary \(U\)-simple fusion lines.

Let \(K_0=K(\zeta_3)\), where \(K\) defines the arithmetic seed VOA. The complete BDM modules \(T_g(V)\) and \(T_{g^2}(V)\), their contragredient pairing, and the marked inverter are defined over \(K_0\). Their coordinate formulas use rational binomial coefficients and cube-root branch factors in \(K_0\).

[Gui, arXiv:2111.04662v3, Definition 4.1.1 and Theorem 4.1.10](https://arxiv.org/html/2111.04662v3#S4.SS1) identifies complete crossed intertwiners

\[
\mathcal I\binom{T_{g^2}(V)}{T_g(V)\ T_g(V)}
\]

with the full three-point twisted block at insertion coordinate one. Its analytic Jacobi condition uses every field of \(V^{\otimes3}\), rather than only the fixed-point subalgebra. [Theorem 2.2.6](https://arxiv.org/html/2111.04662v3#S2.SS2) identifies the same multilinear functional with an ordinary seed conformal block on the connected degree-three cover with monodromies \((g,g,g)\).

Choose that cover as

\[
E:\ y^3=x(x-1),
\]

with its marked points over \(0,1,\infty\) and the fixed algebraic cube-root local coordinates. All this data is defined over \(K_0\). The seed labels at the three points are \(V,V,V\). Holomorphy and Gui's Appendix A factorization formula give dimension one for the entire cover block space.

There is an algebraic linear presentation of this space. In [Gui, §1.2.1 and Theorem 1.2.2](https://arxiv.org/html/2111.04662v3#S1.SS2.SSS1), ordinary conformal blocks are the annihilator of residue Ward relations, and the theorem identifies this definition with the analytic propagation condition. Define over \(K_0\)

\[
Q_{K_0}=
V_{K_0}^{\otimes3}/\langle\text{residue Ward relations on }E\rangle.
\]

The full coordinate-action state sheaf is algebraic over \(K_0\). Its finite conformal-weight filtrations are finite-rank bundles; after a pole bound is fixed, their global meromorphic sections commute with field extension. Algebraic and analytic meromorphic sections agree on the proper complex curve. Each residue relation applied to fixed states has finite support by mode truncation. Taking the directed union over weight and pole bounds therefore gives

\[
Q_{K_0}\otimes_{K_0}\mathbb C\simeq Q_{\mathbb C},
\qquad \dim_{K_0}Q_{K_0}=1.
\]

The latter equality follows from the one-dimensional complex block space by faithful scalar extension. Thus a nonzero \(K_0\)-valued normalization of one vector class defines the entire block functional over \(K_0\).

For \(a\ne0\), the vacuum tensor has nonzero value

\[
\kappa_V=3^{-6n}a\in K_0^\times
\]

in the already fixed geometric cap convention. It therefore anchors the full cover functional over \(K_0\). Gui's correspondence preserves that functional, and homogeneous \(L_0\)-covariance recovers every intertwiner coefficient from its value at insertion coordinate one. The generic contragredient pairing is nondegenerate over \(K_0\), so these scalar matrix elements determine the actual coefficient maps over \(K_0\).

Consequently, all middle maps in the bounded kernel are restrictions of one descended complete crossed intertwiner. Their relative normalization is fixed at once; no independent normalization of the \(U_j\) charge components is needed. The other two maps are the algebraic BDM action and its cap/inverter adjoints. Construction (11) therefore applies over a finite extension of \(K_0\) containing the already specified good-cover coordinates. If \(a=0\), the selected scalar is zero and this nonzero-anchor argument is unnecessary for the target.

This proof does not claim that a naive formal twisted Jacobi identity implies analytic convergence. The primary definition includes analytic duality; the row-finite algebraic presentation is supplied by the ordinary cover Ward quotient and Gui's equivalence theorem. The [child note](ternary-ramified-complex.md) records the same precise scope. Arithmetic descent of the complete line removes the coefficient-field premise, but supplies no integral lattice for an individual twist and no proof of the determinant saturation (15).

## The actual stress comparison

An unconditional finite arithmetic comparison is already visible on the original stress orbit

\[
P_\omega=R\omega_1\oplus R\omega_2\oplus R\omega_3.
\]

Let \(\zeta=\zeta_3\), \(\pi=\zeta-1\), and introduce the character-lattice columns

\[
F_j=\sum_{i=0}^{2}\zeta^{ij}\omega_{i+1},
\qquad j=0,1,2.
\]

The inclusion \(E_\omega=\sum_j RF_j\to P_\omega\) has Fourier matrix \((\zeta^{ij})\). Its exact Smith factors are

\[
\boxed{1,\ \pi,\ \pi^2,\qquad \pi^2=-3\zeta.}
\tag{16}
\]

Indeed, an entry is a unit, the two-by-two minors generate \((\pi)\), and the determinant is a unit times \(\pi^3\). Thus

\[
\operatorname{coker}(E_\omega\to P_\omega)
\simeq R/\pi R\oplus R/3R.
\tag{17}
\]

The common stress-weight factor \(t^2\) from (5) can be absorbed by the paired Rees transport. The residual Fourier comparison (16) is unchanged.

The actual normalized fused state \(b=3^{6n}v_2\) has the three separate stress contacts

\[
B(b,\omega_i)=\frac{8na}{3},
\qquad
B(b,F_0)=8na,
\qquad B(b,F_1)=B(b,F_2)=0.
\tag{18}
\]

Its evaluation is integral on the character lattice. Extending it to the original sheet lattice has the exact residue

\[
\boxed{
[x_0,x_1,x_2]\longmapsto
\frac{8na}{3}(x_0+x_1+x_2)\pmod R.
}
\tag{19}
\]

The sum modulo three factors through (17) and detects its \(R/3R\) quotient. It kills the \(R/\pi R\) part. Consequently, an appeal to exact invariants for the diagonalizable root-stack character lattice cannot replace descent to the original constant-\(C_3\) sheet lattice. The completed three charges have not automatically removed this specific extension class.

This comparison concerns actual conformal vectors and the actual fused-state evaluation. It is not a model obtained by assigning an arbitrary scalar to an abstract root stack.

## The wild quotient and the remaining premise

The good cover reduces to

\[
Y^2=X^3-X,
\qquad g(X,Y)=(X+1,Y).
\]

The quotient is an Artin–Schreier cover with its unique branch at infinity, lower jump two, and different exponent six. The same curve appears explicitly in [Kobin, *Artin–Schreier root stacks*, Example 7.5](https://arxiv.org/abs/1910.03146). A tame Kummer root-stack replacement would omit the wild ramification data. In particular, the constant group \(C_3\) in characteristic three is not linearly reductive, even though the diagonalizable group scheme \(\mu_3\) has exact character invariants.

The integral local residue calculation (6)–(7), the determinant complex (12), and the exact Fourier comparison (16) supply concrete arithmetic structures for the completed source. None gives a norm primitive annihilating (19), or the determinant saturation (15), from holomorphicity alone.

The next proof must use the actual holomorphic fusion and sewing structure to make the complete marked determinant jet saturated, or identify its residue with a genuine integral trace on an appropriate total complex. It must preserve the finite kernel (1), all three intertwining operators, the original pairings, and the separate stress contacts (18). Three-integrality of the normalized complete return remains open.
