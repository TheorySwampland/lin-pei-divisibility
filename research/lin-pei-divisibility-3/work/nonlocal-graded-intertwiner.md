# A nonlocal completion of the graded intertwiner

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the eleventh batch. There are now actual nonlocal Möbius-linear constructions from the charged commutant intertwiners. The primary-projected completion is finite on each grade and retains the original inverse Gram factors. Its index is the existing commutant difference, and its failure to preserve multiplication is an explicit finite lower-primary return. A single-variable Pochhammer proposal reduces to an ordinary residue. The covariant two-field construction also has a fixed algebraic de Rham evaluator that is integral on its marked rational-function lattice; its realization on primal dressed VOA states still requires a nonunit Heisenberg ground projection before it becomes the selected commutant map.

No full Virasoro symmetry, integral completed scalar, acyclicity, or new VOA realizing formal characters is asserted. These are author derivations awaiting independent review. The original caps and quantum elliptic phase remain fixed.

## Actual charged source

Retain the actual positive strongly rational commutant \(C\) of the rank-one associated lattice \(\langle12\rangle\). Write \(M_x=C_x\), with

\[
c_C=24n-1,\qquad
M_x\boxtimes M_y=M_{x+y},
\qquad h(M_x)\equiv-\frac{x^2}{24}\pmod1.
\]

The original residue is

\[
D\equiv
\dim M_1[E]-\dim M_5[E]\pmod3,
\qquad E=n-\frac1{24}.
\tag{1}
\]

The [actual charge-embedding bound](graded-gluing-constraint.md#lattice-dressing-does-not-create-a-weight-one-screening) gives \(h(M_4)=h(M_8)\ge4/3\). The actual opposite cap pairs \(M_4\) with \(M_8\); the outer contragredients are \(M_1'=M_{11}\) and \(M_5'=M_7\). No pairing of \(M_1\) with \(M_5\) is introduced.

All contour constructions below use convergent matrix coefficients of these actual intertwiners. Their analytic continuation and regular singular expansions are supplied by [Huang, *Differential equations and intertwining operators*, arXiv:math/0206206](https://arxiv.org/abs/math/0206206). Since the relevant simple-current fusion spaces have dimension one, their scalar local monodromies are determined by the actual twists. Descendants change integer exponents, not these monodromies.

## A finite nonlocal primary completion

The child [completion theorem](virasoro-completed-intertwiner.md#completed-actual-map) constructs a map without assuming full Virasoro semisimplicity. Put \(T=L_{-1}\), and let

\[
P_i(p)=\ker L_1\cap M_i[p].
\]

Positive module weights give the exact Möbius decomposition

\[
M_i[g]=\bigoplus_{k\ge0}T^kP_i(g-k),
\]

with original descendant Gram factor

\[
s_{p,k}=k!(2p)_k.
\tag{2}
\]

On weight \(p\), the actual primary projector is

\[
\Pi_{i,p}
=\sum_{j\ge0}
\frac{(-1)^jT^jL_1^j}
{j!\prod_{a=2}^{j+1}(2p-a)}.
\tag{3}
\]

The sum is finite on every grade, and every retained denominator is nonzero. A fixed quasiprimary \(u\in M_4[d]\) gives the original local coefficient \(A_u=u_{d-1}\). Its completed map is

\[
\boxed{
\widehat A_u|_{M_1[g]}=
\sum_{k\ge0}
\frac{T_5^k\Pi_{5,g-k}A_u\Pi_{1,g-k}L_{1,1}^k}
{k!(2(g-k))_k}.
}
\tag{4}
\]

It commutes with \(L_{-1},L_0,L_1\), and on each primary string it extends the actual coupling

\[
\phi_{u,p}=\Pi_{5,p}A_u|_{P_1(p)}.
\]

Thus (4) genuinely escapes the previous finite-local-mode obstruction. It is not a finite linear combination of local charged zero modes on the whole module. The original primary Gram matrices and their inverses remain in its paired realization. At weight \(E\), all sums use only the outer grades at most \(E\) and terminate after at most \(n-1\) descendant steps.

There is no claim that (4) is nonzero for every \(u\), invertible, or linear for all Virasoro modes. These properties depend on the actual primary couplings.

## The complete correction to multiplication

Let \(v\in M_8[d]\) be paired with \(u\) by the original cap, put \(B_v=v_{d-1}\), and complete it by the same construction. Completion does not preserve the original product. On \(P_1(p)\), its exact defect is

\[
\boxed{
\mathcal R_{u,v;p}
=\sum_{k\ge1}
\frac{((d-1)_{\underline{k}})^2}
{k!(2(p-k))_k}
\Pi_{1,p}v_{d-1-k}\Pi_{5,p-k}
u_{d-1+k}\Pi_{1,p}.
}
\tag{5}
\]

Here the sum retains every possible lower primary space and both actual intertwiners. It is finite. It equals the primary block of
\(\widehat{B_vA_u}-\widehat B_v\widehat A_u\).

The first possible term is

\[
\boxed{
\frac{(d-1)^2}{2(p-1)}
\Pi_{1,p}v_{d-2}\Pi_{5,p-1}u_d\Pi_{1,p}.
}
\tag{6}
\]

For \(p\equiv23/24\) and \(d\equiv1/3\pmod1\), its scalar coefficient has three-adic valuation \(-1\). More generally, the \(k\)-th scalar in (5) has valuation

\[
-k-v_3(k!).
\tag{7}
\]

The coefficients of the projectors (3) and reciprocal factors (2) are themselves three-integral; (7) is the new cost produced by the actual charged Ward relations. It is not a valuation assertion about the full operator or its trace. Projected OPE factors can vanish or cancel in a particular \(C\).

For a full charged primary or ground space, summing (5) over its original dual bases retains the entire cap. Its original fusion-to-vacuum contact also remains

\[
a_2=\frac{2dt}{c_C}\omega_C+p_2,
\qquad
t=\dim P_4(d),
\]

with the weight-two primary term \(p_2\) retained. Neither categorical fusion nor cap normalization has proved the sum (5) zero or the opposite zero-mode product equal to the identity.

At a finite grade, the completed map has index

\[
\boxed{
\operatorname{ind}\widehat A_u
=\dim M_1[g]-\dim M_5[g].
}
\tag{8}
\]

Its opposite complete cap has equal rectangular traces on the two outer spaces. Hence its index and trace alone return the existing source (1), as reported during the batch. A new argument must control the explicit correction (5), beginning with (6).

## A single-variable contour returns a residue

Consider an actual paired four-point block with a \(M_4\) insertion moving at \(z\), a \(M_8\) insertion at \(1\), and outer \(M_1,M_{11}\) states. The monodromies of its matrix coefficient around \(0,1\) are

\[
a=\zeta_3^2,\qquad b=\zeta_3,\qquad ab=1.
\tag{9}
\]

They follow from the bilinear discriminant form \(b_C(x,y)=-xy/12\). Multiplication by a rational test kernel with poles only at \(0,1,\infty\) does not change (9).

Let \(R=\mathbb Z_3[\zeta_3]\). The two-generator cellular twisted-chain complex of \(\mathbb P^1\setminus\{0,1,\infty\}\) has

\[
C_1=R e_0\oplus R e_1,\qquad C_0=R,\qquad
\partial(x,y)=(a-1)x+(b-1)y.
\tag{10}
\]

Because \(ab=1\), its primitive first-homology generator is

\[
c_\infty=e_0+a e_1.
\]

It is the loaded loop enclosing both \(0\) and \(1\), equivalently the opposite infinity loop. For the Pochhammer commutator \(\gamma_0\gamma_1\gamma_0^{-1}\gamma_1^{-1}\), the actual chain is

\[
\boxed{
c_{\mathrm P}=(1-b)e_0+(a-1)e_1
=(1-b)c_\infty.
}
\tag{11}
\]

Thus its period is the ordinary local residue at the unramified infinity puncture, multiplied by \(1-\zeta_3\), up to the chosen orientation. On fixed outer grades and a rational kernel this is a finite original-mode coefficient, not a new graded reflection isomorphism.

The direct two-\(M_8\) reflection channel \(M_1\to M_9\to M_5\) has the same conclusion with \(a=\zeta_3\), \(b=\zeta_3^2\). If both inserted states have weight \(d\), the constant-kernel residue on outer weight \(E\) is explicitly

\[
u_0v_{2d-2}:
M_1[E]\longrightarrow M_9[E-d+1]\longrightarrow M_5[E].
\]

The intermediate space is the original fractional-grade module. It is not replaced by the nonexistent \(M_9[E]\), and the opposite fusion or cap remains a separate actual operation.

The usual open-segment regularization has the factor

\[
(1-a)(1-b)=3.
\tag{12}
\]

Equations (11)–(12) must be distinguished: the Pochhammer chain is not a primitive integral twisted cycle. Replacing it by the primitive infinity cycle removes one cyclotomic factor but simply returns the ordinary residue. No divisibility of the actual OPE coefficient follows from this chain calculation. In particular, no valuation is assigned to a complex conformal-block period merely from (10).

## A covariant two-field period

A different nonlocal construction avoids the resonant reduction (11). Choose primary ground states \(u,v\in M_8[d]\) and retain the actual ordered product

\[
\mathcal Y_{8,9}^{5}(u,z_1)
\mathcal Y_{8,1}^{9}(v,z_2):
M_1\longrightarrow M_5.
\]

For a compact loaded two-cycle away from all collisions, integrate its actual matrix coefficients against

\[
K(z_1,z_2)\,dz_1\,dz_2,
\qquad K=(z_1-z_2)^{2d-2}.
\tag{13}
\]

Take a circle in the common scale \(s=z_2\), and a twisted cycle in the ratio \(t=z_1/z_2\). On equal outer weights, homogeneity reduces the two-form to

\[
\frac{ds}{s}\,
(t-1)^{2d-2}F(t,1)\,dt.
\tag{14}
\]

On unequal outer weights, the scale integral vanishes. This defines a degree-preserving linear operation \(\mathscr S_{u,v}\) on the actual finite outer-grade spaces. It may be zero; no nonvanishing or invertibility is inferred from fusion.

The ratio form in (14) has monodromy \(\zeta_3\) at each of \(0,1,\infty\). Indeed, the original product has monodromies \(\zeta_3,\zeta_3^2\) at \(0,1\), while the kernel contributes \(\zeta_3^2\) at \(1\). This is the nonresonant cubic local system; its branched cover is an elliptic curve. Its primitive twisted cycle is proportional to \(e_0-e_1\), while the Pochhammer cycle is \((1-\zeta_3)(e_0-e_1)\). The open-period comparison carries

\[
(1-\zeta_3)^2=-3\zeta_3.
\tag{15}
\]

The operation is defined with the chosen loaded cycle and the original intertwiner branches. No division by an unspecified elliptic period, no unit cap replacement, and no arithmetic integrality of its period matrix are asserted.

Collecting all ordered ground states makes this a basis-independent multilinear map \(M_8[d]^{\otimes2}\otimes M_1\to M_5\). A reverse two-\(M_4\) map can be paired with it through the original coevaluation of \(M_8[d]^{\otimes2}\) and \(M_4[d]^{\otimes2}\). That retains the full ground cap; it does not make the reverse map an inverse or normalize either period to one.

### Möbius covariance and the full Virasoro defect

The kernel in (13) is precisely the two-field Möbius density. For a vector field \(f(z)\partial_z\), integrating the primary Ward relation by parts gives the complete defect integrand

\[
(d-1)K\left[
f'(z_1)+f'(z_2)
-2\frac{f(z_1)-f(z_2)}{z_1-z_2}
\right]\mathcal Y(u,z_1)\mathcal Y(v,z_2).
\tag{16}
\]

The cycle is closed with its local-system loading, so the total-derivative terms vanish. The bracket in (16) is zero for \(f=1,z,z^2\). Hence \(\mathscr S_{u,v}\) is Möbius linear. This is an analytic nonlocal construction from actual intertwiners, not a finite local zero-mode sum.

For the first higher vector field \(f=z^3\), the bracket is \((z_1-z_2)^2\). Thus the full next Ward requirement is the actual two-field period

\[
\boxed{
[L_2,\mathscr S_{u,v}]
=(d-1)
\int_{\Gamma}(z_1-z_2)^{2d}
\mathcal Y_{8,9}^{5}(u,z_1)
\mathcal Y_{8,1}^{9}(v,z_2)
\,dz_1\,dz_2,
}
\tag{17}
\]

with the same cycle and branch convention. No identity established here makes (17) vanish. An original-cap return would also require the reverse two-\(M_4\) construction and all its descendants; it is not declared an inverse. Its finite index, like that of any map between the spaces in (1), is the same dimension difference unless an additional acyclicity or rank statement is proved.

This supplies a second genuine nonlocal Möbius operation, but not a completed Virasoro defect or an integral scalar. Its additional unresolved data are explicit: the period normalization, the higher Ward term (17), and the full opposite-cap return.

## A fixed algebraic evaluator for the two-field operation

The elliptic period can be replaced by an algebraic cohomology class with an explicit marking. Use the actual cubic curve

\[
\mathcal E:\quad y^3=t(t-1),\qquad
\omega=\frac{dt}{y^2}.
\tag{18}
\]

The ratio differential (14) has the form \(R(t)\omega\), with \(R\) rational and poles only at \(0,1,\infty\). The deck action \(y\mapsto\zeta_3y\) multiplies this differential by \(\zeta_3\). Every possible pole lies over a fixed point of that deck action, so its residue is zero: a residue is invariant under a change of local coordinate, whereas the differential has nontrivial deck character.

The resulting second-kind class belongs to the one-dimensional \(\zeta_3\)-eigenspace of \(H^1_{\mathrm{dR}}(\mathcal E)\), generated by \([\omega]\). Define

\[
[R(t)\omega]=I(R)[\omega].
\]

This uses the specific algebraic differential in (18), not division by a chosen complex period. Exact differentiation gives

\[
d(f(t)y)=
\left(t(t-1)f'(t)+\frac{2t-1}{3}f(t)\right)\omega.
\tag{19}
\]

Let \(R_0\) be a DVR over three containing the fixed cyclotomic coefficients, and put

\[
\mathcal A=R_0[t,t^{-1},(1-t)^{-1}],
\qquad
\mathscr L f=3t(t-1)f'+(2t-1)f.
\]

There is an exact integral reduction

\[
\boxed{
0\longrightarrow\mathcal A
\xrightarrow{\mathscr L}\mathcal A
\xrightarrow{I}R_0
\longrightarrow0,\qquad I(1)=1.
}
\tag{20}
\]

Indeed,

\[
\mathscr L(t^m)=(3m+2)t^{m+1}-(3m+1)t^m
\qquad(m\in\mathbb Z).
\]

Both coefficients are units at three. The same relation holds with \(t\) replaced by \(1-t\), with the opposite overall sign. Partial fractions at \(0,1\), followed by polynomial reduction, therefore reduce every element of \(\mathcal A\) to a unique constant using only three-units. Explicitly,

\[
I(t^{m+1})=\frac{3m+1}{3m+2}I(t^m),
\qquad
I((1-t)^m)=I(t^m).
\tag{21}
\]

These recurrences define an \(R_0\)-valued functional annihilating \(\mathscr L\), with \(I(1)=1\), proving the quotient assertion. Injectivity follows because a nonzero rational solution of \(\mathscr Lf=0\) would have \(f^3\) proportional to \(1/[t(t-1)]\), impossible by its valuations at \(0,1\).

Thus this is a genuine integral evaluator on the stated marked rational-function lattice. It is not an assertion that every differential integral in a good Hodge frame has its coefficient in \(\mathcal A\).

### The retained Hodge scale

The curve (18) is the same algebraic equianharmonic model \(V^2-V=U^3\), with \(U=y,V=t\). Consequently

\[
\omega=3\omega_{\min}=3u^{-1}\omega_{\mathrm{good}},
\qquad v_3(u)=\frac14.
\tag{22}
\]

The scale from the good Hodge frame to the fixed evaluator is therefore of valuation \(3/4\), exactly the previously retained ramified tangent cost. Equation (20) does not erase it. This comparison uses the fixed [equianharmonic differential normalization](equianharmonic-differential.md), with no CM period rescaling.

### An actual primal dressing and its remaining projection

The evaluator has an interface with ordinary VOA products, rather than only a formal charged character. Let \(h\) generate the associated lattice, with \(\kappa(h,h)=12\), and set

\[
U=u\otimes e^{-h/3},\qquad
V_-=v\otimes e^{-h/3}.
\]

These are actual states of the original holomorphic VOA, of integer weight \(d+2/3\), in charge \(-4\). Dress an outer \(M_1[E]\) state by momentum \(h/12\), putting it in \(V_n\). Dress the target \(M_5[E]\) state by momentum \(-7h/12\), putting it in \(V_{n+2}\).

The exact lattice factor in the ordinary four-point function is

\[
F_V(t,1)=\varepsilon\,
t^{-1/3}(t-1)^{4/3}F_C(t,1),
\]

where \(\varepsilon\) is the fixed lattice cocycle unit. Thus the numerator for (18) is

\[
\boxed{
R(t)=\varepsilon^{-1}
t(t-1)^{\,2d-8/3}F_V(t,1).
}
\tag{23}
\]

The exponent \(2d-8/3\) is a nonnegative even integer by the actual bound \(d\ge4/3\). There is no new fractional binomial expansion in (23).

For an actual arithmetic realization carrying the accepted graded conformal seed, take primal dressed fields and primal input, and pair the full output with the ordinary graded linear dual of that seed. Ordinary VOA rationality then puts the matrix coefficient \(F_V(t,1)\) in \(\mathcal A\): it has only integral-order poles at \(0,1,\infty\), and its mode expansion is integral. Multiplying by an integral power of \(t(1-t)\) produces an integral polynomial numerator. Equation (20) therefore gives an integral map into the full charge-\(-7\) space in grade \(n+2\).

This proves primal integrality before extracting the Heisenberg ground component. It does not assert a new arithmetic descent theorem for every complex commutant, nor preservation of the physical-dual lattice.

The projection needed to recover \(M_5[E]\otimes e^{-7h/12}\) retains the original Heisenberg Gram factors. Its formal finite-on-each-grade projector is

\[
P_{\mathrm H}
=\prod_{m\ge1}
\sum_{k\ge0}
\frac{(-1)^k}{k!(12m)^k}
h_{-m}^kh_m^k.
\tag{24}
\]

The first oscillator correction is \(-h_{-1}h_1/12\). It already has a scalar denominator three. This projector is an actual characteristic-zero identity, not an integral splitting of the original seed. A full original-cap return also retains the charged ground inverse Gram matrices. Neither (20) nor the primal dressing removes these costs.

The new evaluator thus narrows the arithmetic task: compare the integral dressed operation with the complete Heisenberg ground resolution and original caps, while retaining (22), rather than dividing an unspecified elliptic period away.

## Quantum grading and remaining relation

The separate actual IIb inverse twining trace continues to obey

\[
\Phi_b(\tau,z+\tau)
=\zeta_3^{-b}q^{-R}y^{-2R}\Phi_b(\tau,z).
\tag{25}
\]

Neither a contour normalization nor a primary projection removes this phase or turns the inverse into an inner symmetry.

The finite completion (4) and the period operation (13) are actual nonlocal constructions. The first retains the exact index and finite lower-primary correction (5). The resonant single-variable contour returns the existing residue (11). The two-field construction has the integral marked algebraic evaluator (20) and the actual primal dressing (23), but still retains the higher Ward defect (17), Hodge scale (22), and Heisenberg projection (24).

No operation constructed here has proved the required ternary cancellation. The next bounded source is the projected OPE pairing (6), together with its complete lower-primary sum, or an integral comparison of the dressed nonlocal operation with the full original Heisenberg and cap resolution.
