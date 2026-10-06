# Tensor and cyclic obstruction at the critical grade

Author: Lacia, `geometry/duality_scan/review_redistribution`. Date: 2026-10-06.

Status: independently reviewed, PASS, and frozen at the bounded scope below. See [the full review](duality-tensor-polynomial-review-2026-10-06.md).

## Result

This is a bounded negative result for three concrete universal constructions, not a counterexample to the VOA conjecture. Fix an actual VOA in the class of [the problem](../input/problem.md), put \(c=24n\), \(W=V_n\), and \(d=\dim W\). The target is \(12\mid nd\).

* Exterior and symmetric operations on the graded quadratic space do not themselves impose a congruence on \(d\). They exist for quadratic spaces of every rank. In particular, neither a parity shift nor an orthogonal fixed-point-free linear action supplies the missing regular group representation.
* The prime cyclic tensor construction has a precise integral obstruction: its critical Tate cohomology is \(d\) copies of \(\mathbb F_p\). The critical diagonal tensors survive the cyclic norm complex. A super parity shift moves this obstruction between degrees at \(p=2\); it does not remove it.
* Passing from the actual VOA to the associative algebra acting on its critical grade gives \(\operatorname{End}_{\mathbb C}(W)\), with transpose duality. Ordinary Hochschild and cyclic homology of this algebra are independent of \(d>0\). The marked identity remembers \(d\), but its homology class exists for every \(d\), without a divisibility restriction.

The new calculation here is the critical Tate statement and its interaction with parity. The higher-Zhu calculation tests an actual VOA structure rather than a formal modular series. No scalar modular or orbifold-character closure claim is reproved.

## Critical Tate calculation

Choose, solely for this calculation, a free abelian lattice \(L_m\subset V_m\) spanning each finite-dimensional complex graded piece, and set \(L=\bigoplus_{m\ge0}L_m\). This does **not** assert existence of a VOA integral form. The tensor permutation action preserves these chosen lattices automatically.

For a prime \(p\), let

\[
M=\left(L^{\otimes p}\right)_{pn}
=\bigoplus_{m_1+\cdots+m_p=pn}L_{m_1}\otimes\cdots\otimes L_{m_p}.
\]

This is the zero-energy part for the shifted energy \(\sum_i(L_0^{(i)}-n)\). Let \(g\) rotate the \(p\) tensor factors with the ordinary, unsigned permutation action. With a homogeneous basis of \(L\), every basis word in \(M\) has a cyclic orbit of length one or \(p\). An orbit has length one exactly when it is

\[
x\otimes\cdots\otimes x,
\qquad x\in\text{a basis of }L_n.
\]

Indeed, all letters must coincide, and the total grade then forces their grade to equal \(n\). Consequently there is an isomorphism of integral cyclic-group modules

\[
M\cong\mathbb Z[C_p]^{\oplus a}\oplus\mathbb Z^{\oplus d},
\qquad
a=\frac{\operatorname{rank}M-d}{p}.
\tag{1}
\]

The displayed splitting uses the basis. Its Tate-cohomology consequence does not. Write \(N=1+g+\cdots+g^{p-1}\), and use the convention

\[
\widehat H^0(C_p,M)=\ker(1-g)/NM,
\qquad
\widehat H^1(C_p,M)=\ker N/(1-g)M.
\]

Regular integral modules have zero Tate cohomology; a trivial integral line has even Tate cohomology \(\mathbb Z/p\) and odd Tate cohomology zero. Thus

\[
\boxed{
\widehat H^{2j}(C_p,M)\cong L_n/pL_n,
\qquad
\widehat H^{2j+1}(C_p,M)=0.
}
\tag{2}
\]

For degree zero the first isomorphism is the basis-independent Frobenius map

\[
L_n/pL_n\longrightarrow\widehat H^0(C_p,M),
\qquad x\longmapsto[x^{\otimes p}].
\tag{3}
\]

To check additivity, expand \((x+y)^{\otimes p}\). The nonconstant binary words form length-\(p\) cyclic orbits, whose orbit sums are norms. Scalar compatibility follows from \(a^p\equiv a\pmod p\). In a basis, (3) sends the basis to the \(d\) trivial-orbit generators in (1), so it is an isomorphism.

This supplies an exact obstruction to treating tensor rotation as a free integral action at the critical energy. Its norm complex retains precisely the original critical lattice modulo \(p\). Equation (2) is valid for every rank \(d\); it gives no condition \(p\mid d\).

After extension to \(\mathbb C\), all Tate groups vanish because \(p\) is invertible. That acyclicity also occurs for the single trivial line and therefore cannot be used as a rank-divisibility argument. The distinction between a regular group module and a complex with vanishing Tate cohomology over \(\mathbb C\) is essential here.

### Parity shift

Artificially put all of \(L\) in odd super parity and use the Koszul permutation action. A diagonal word then has cyclic sign \((-1)^{p-1}\). For odd \(p\), (2) is unchanged. For \(p=2\), every diagonal line becomes the sign lattice \(\mathbb Z_-\), for which

\[
\widehat H^{2j}(C_2,\mathbb Z_-)=0,
\qquad
\widehat H^{2j+1}(C_2,\mathbb Z_-)=\mathbb Z/2.
\]

The length-two orbit modules remain regular after a basis-sign change. Thus the parity shift moves the \(d\) residual classes to odd Tate degree. If parity is instead assigned by conformal grade modulo two, the critical diagonal lines have sign \((-1)^n\), giving the same shift exactly when \(n\) is odd. None of these choices removes the residual rank \(d\).

## Orthogonal and exterior operation

The actual invariant form \(B\) on \(W\) is nondegenerate and symmetric, as recorded in [the intrinsic VOA note](../work/voa-route.md). Its standard induced form on \(\Lambda^rW\) is

\[
B_{\Lambda^r}(u_1\wedge\cdots\wedge u_r,
v_1\wedge\cdots\wedge v_r)
=\det\bigl(B(u_i,v_j)\bigr).
\]

Exchanging the arguments transposes the matrix, leaving its determinant unchanged. The induced form is symmetric for every \(r\), including odd \(r\). A super parity convention changes the categorical symmetry convention; it does not turn this ordinary symmetric form into a nondegenerate alternating form on the same underlying \(W\).

More strongly, a linear endomorphism of \(W\) that is natural under all isometries must commute with \(O(W,B)\), so it is scalar. If it is also \(B\)-skew-adjoint, it is zero. Therefore a universally defined nondegenerate alternating form of the shape \(B(Au,v)\) cannot be manufactured from \(B\) alone. This statement concerns the quadratic-space data; an operation using VOA multiplication need only be natural under VOA isomorphisms and is not excluded by it.

The dimension maps for exterior and symmetric powers are

\[
\sum_{r\ge0}\dim\Lambda^rW\,t^r=(1+t)^d,
\qquad
\sum_{r\ge0}\dim\operatorname{Sym}^rW\,t^r=(1-t)^{-d}.
\]

Their integrality and the associated lambda-ring identities hold for every nonnegative integer \(d\). Likewise, every series \(1+q\mathbb Z[[q]]\) admits a unique integral Euler product \(\prod_{m\ge1}(1-q^m)^{-b_m}\), obtained recursively by removing its first nonzero coefficient. Merely exhibiting an integral virtual symmetric/exterior presentation of a character adds no arithmetic restriction. The missing information would have to concern actual generators, relations, or a compatible differential, not just their class in a Grothendieck group.

### Fixed vector versus free module

An orthogonal finite-order map with no fixed vectors is insufficient for rank divisibility. The map \(-1\) on a one-dimensional quadratic space has order two and no fixed vectors. On a two-dimensional hyperbolic quadratic space, the maps

\[
\operatorname{diag}(\zeta_3,\zeta_3^{-1}),
\qquad
\operatorname{diag}(i,-i)
\]

preserve the form and have orders three and four respectively, again with no fixed vectors. Their dimensions are not divisible by the corresponding group orders. A regular representation, a free action on a specified basis, or vanishing of every nonidentity character value is substantially stronger.

## Actual higher-Zhu algebra test

Assume \(d>0\); when \(d=0\) the target is automatic. The zero modes give an irreducible action of \(A_n(V)\) on \(W\). This follows from [Dong–Li–Mason, Theorem 3.2 and Proposition 3.4](https://arxiv.org/html/q-alg/9612010). Burnside's theorem then identifies the image algebra with

\[
\mathcal A_n:=\operatorname{im}\bigl(A_n(V)\to\operatorname{End}_{\mathbb C}W\bigr)
=\operatorname{End}_{\mathbb C}W.
\tag{4}
\]

This statement only uses the critical quotient, so no assertion about vanishing intermediate graded pieces is needed. The standard anti-involution \(a\mapsto e^{L_1}(-1)^{L_0}a\) of \(A_n(V)\) is given in the same paper, Theorem 2.3(ii). Invariance of \(B\) gives

\[
B(o(a)u,v)=B(u,o(e^{L_1}(-1)^{L_0}a)v).
\]

Therefore the involution on the image (4) is adjoint transpose for a symmetric form. The marked conformal element acts as \(nI_W\). The algebra with these marked data is the ordinary orthogonal matrix algebra \((M_d(\mathbb C),{}^t,nI)\), which exists for every \(d>0\).

Ordinary cyclic homology does not recover the matrix size: for \(j\ge0\),

\[
HC_{2j}(\mathcal A_n/\mathbb C)\cong\mathbb C,
\qquad
HC_{2j+1}(\mathcal A_n/\mathbb C)=0.
\tag{5}
\]

Here the slash denotes homology over the indicated ground ring, not a relative mapping cone. The same matrix-size independence holds for Hochschild homology: degree zero is \(\mathbb C\), and positive degrees vanish. For (5), see [Loday–Quillen, Corollary 1.7 and Example 1 after Proposition 1.11](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-quillen.pdf), which give Morita invariance and the calculation for the ground ring.

The identity has not disappeared unnoticed. Directly,

\[
HH_0(M_d(\mathbb C))=M_d(\mathbb C)/[M_d(\mathbb C),M_d(\mathbb C)],
\qquad
[I_d]=d[E_{11}].
\tag{6}
\]

Off-diagonal matrix units are commutators, and \([E_{ij},E_{ji}]=E_{ii}-E_{jj}\); ordinary trace identifies the remaining line with \(\mathbb C\). The coefficient \(d\) in (6) can be any positive integer. Even the standard integral model \(M_d(\mathbb Z)\), with transpose and marked \(nI_d\), has \(HH_0\cong\mathbb Z\) and \([I_d]=d[E_{11}]\) for every \(d\). Existence of that integral matrix model supplies no divisibility by two or three.

This rules out extracting the conjectured congruence from the ordinary Hochschild or cyclic homology of the critical zero-mode image, with only its identity, energy scalar, and orthogonal involution. It does not rule out chiral or factorization constructions retaining the full VOA operator product.

There is also a categorical obstruction to combining (4) naively with exterior powers. An associative algebra action on \(W\) does not canonically give an associative algebra action on \(W^{\otimes r}\) by summing its actions on the factors: the identity would act by \(rI\), and products acquire cross terms. That prescription gives a Lie algebra action. A coproduct or additional compatible VOA construction is required before treating these exterior powers as modules for the same higher-Zhu algebra.

## Universal energy complex

The simplest canonical complex using the critical energy is

\[
K^0=V\xrightarrow{\,L_0-n\,}K^1=V.
\]

It is grade-wise acyclic away from grade \(n\). At grade \(n\), however, it has \(H^0=W\) and \(H^1=W\), so its critical Euler characteristic is zero. A ghost parity or a hyperbolic pairing on these two copies does not prove parity of \(d\). Discarding one copy requires a further relative condition or a genuinely additional differential; that condition cannot be omitted from a claimed divisibility argument.

More generally, suppose a bounded construction from an arbitrary quadratic space \(W\) gave a complex whose terms were free \(\mathbb C[G]\)-modules and whose Euler characteristic were \(n\dim W\). Applying it to a one-dimensional quadratic space forces \(|G|\mid n\). Thus such a construction cannot follow from quadratic-space tensor identities alone in the cases where the conjecture imposes a nontrivial new divisor. This is a bounded scope obstruction, not a statement that such a complex using full VOA multiplication cannot exist.

## Remaining ingredient

A successful tensor or cyclic argument must add a VOA-specific condition that acts on the surviving classes (2), or an equivariant differential with a proved free-module Euler characteristic that isolates \(n[V_n]\). Ordinary self-duality, lambda-ring integrality, cyclic rotation, the energy Koszul complex, and the critical higher-Zhu matrix algebra do not provide that condition. The already-proved current-algebra index argument supplies an example of genuine additional structure, but its missing \(V_1=0\) cases remain untouched here.

No actual VOA counterexample, universal alternating form, or universal free cyclic complex was found. The full derivation and primary-source use passed [independent review](duality-tensor-polynomial-review-2026-10-06.md), including a read of the corrected whole file. No pre-existing research file was edited.
