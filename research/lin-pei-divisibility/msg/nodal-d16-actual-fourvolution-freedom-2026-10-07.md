# Finite exchanged factor in every fourvolution lattice

Author: Lacia, nodal gluing. Date: 2026-10-07. The full [entry](../ENTRY.md) governs this bounded continuation of the [D16 cusp gate](geometry-d16-pair-cusp-gate-2026-10-06.md). The Markdown style skill is applied. Every even unimodular fourvolution lattice of rank \(24m\), odd \(m\ge3\), admits the exchanged finite D16 factors, and every such equivariant coupling occurs in an actual type-zero order-eight source. Thus the original gluing does not impose an additional admissibility restriction or force the old component bound. The singular parity has the exact vector formulation below; the separate [Boolean moment theorem](../work/order-eight-even-d16-pair.md) subsequently proves that this vector is zero.

## Finite normal form

Let \(J\) be an even unimodular lattice of rank \(d\), and let \(\iota\in O(J)\) satisfy \(\iota^2=-1\). Put

\[
V=J/2J,\qquad q(\bar x)=x^2/2\pmod2,\qquad
b(\bar x,\bar y)=(x,y)\pmod2,\qquad
N=1+\bar\iota.
\tag{1}
\]

Then \(V\) is an orthogonal sum of \(d/4\) four-dimensional spaces. On each summand, \(\bar\iota\) exchanges two orthogonal hyperbolic planes. In particular, whenever \(r\) is even and \(2r\le d\), there is a nondegenerate plus-type space \(E_1\) of dimension \(r\) such that

\[
E_2=\bar\iota E_1,\qquad E_1\perp E_2,\qquad
V=E_1\perp E_2\perp H,
\tag{2}
\]

and \(\bar\iota\) exchanges \(E_1,E_2\) and preserves \(H\).

Here is a direct proof retaining the quadratic refinement. The skew-adjointness of \(\iota\) gives \((x,\iota x)=0\). Since \((1+\iota)^2=2\iota\), the subgroup

\[
I=(1+\iota)J/2J\subset V
\]

is both the image and kernel of \(N\). Indeed, if \((1+\iota)x\in2J=(1+\iota)^2J\), cancellation over the rational space gives \(x\in(1+\iota)J\). The real determinant of \(1+\iota\) has absolute value \(2^{d/2}\), so \(\dim I=d/2\). Moreover

\[
q(\overline{(1+\iota)x})=x^2\equiv0\pmod2.
\tag{3}
\]

Thus \(I\) is a totally singular Lagrangian. The bilinear form

\[
\alpha([x],[y])=b(x,Ny)
\qquad\text{on }V/I
\tag{4}
\]

is well-defined, nonsingular and alternating. For well-definedness, \(I=\ker N\) removes a change of \(y\), and \(I=I^\perp\) removes a change of \(x\). Nonsingularity follows from \((\operatorname{im}N)^\perp=I\). Alternation is the integral identity \((x,x+\iota x)=x^2\equiv0\pmod2\). The reduction \(\bar\iota\) is a self-adjoint involution for \(b\), so \(N\) is self-adjoint as well.

Choose \(a,b_0\in V\) with \(b(a,Nb_0)=1\). Their classes are a symplectic pair for (4). The four vectors \(a,b_0,Na,Nb_0\) are independent. First replace

\[
a\longmapsto a+q(a)Nb_0,\qquad
b_0\longmapsto b_0+q(b_0)Na.
\tag{5}
\]

These changes make both quadratic values zero. They preserve \(Na,Nb_0\), preserve \(b(a,Nb_0)=1\), and leave \(b(a,b_0)\) unchanged: \(b(a,Na)=b(b_0,Nb_0)=0\) and \(b(Na,Nb_0)=0\). Write \(c=b(a,b_0)\) after (5), and make one more replacement \(a\mapsto a+(1+c)Na\). Its quadratic value remains zero, while now \(b(a,b_0)=1\).

Consequently \(E=\langle a,b_0\rangle\) is a hyperbolic plane. The identities

\[
b(a,\bar\iota a)=b(b_0,\bar\iota b_0)=0,
\qquad
b(a,\bar\iota b_0)=b(b_0,\bar\iota a)=1+1=0
\]

show that \(E\perp\bar\iota E\). These two nondegenerate planes have zero intersection. Their four-space is \(\bar\iota\)-stable, and so is its orthogonal complement. On that complement, \(N\) again has image equal to kernel, a totally singular Lagrangian, and satisfies the same alternating identity. Induction proves the normal form. Grouping any \(r/2\) of the first planes and their exchanged partners proves (2).

## D16 application

For the present problem \(d=24m\), \(m\ge3\), and \(r=16\). Therefore every even unimodular fourvolution lattice of rank \(24m\) has a finite decomposition (2) with \(E_1,E_2\) plus of dimension sixteen. Since \(D_{16}^{+}/2D_{16}^{+}\) is plus of dimension sixteen, choose any quadratic isometry

\[
\phi:D_{16}^{+}/2D_{16}^{+}\longrightarrow E_1.
\]

Then

\[
f(a,b)=\phi(a)+\bar\iota\phi(b)
\tag{6}
\]

is an equivariant quadratic isometry from the two exchanged copies onto \(E_1\perp E_2\). It obeys exactly the finite condition used in the frozen D16 cusp calculation.

## Full source realization

The accompanying [complete converse](nodal-d16-pair-realizability-2026-10-07.md) constructs the original source for every such embedding. More generally, it applies to any even unimodular paired factor \(P_0\) of rank \(r\), with \(2r\le24m\). With \(P=P_0^2\), the prescribed fiber product

\[
Q=\{(x,y)\in P\perp J:\bar y=f(\bar x)+h,\ h\in H\}
\]

has elementary quadratic discriminant of dimension \(4r\). Its exact induced action is equivariantly isometric to the cyclic permutation of four copies of \(P_0/2P_0\). The proof establishes this by normalizing a section of the maximal singular discriminant subgroup; it does not assume that the finite quadratic action is determined by its Jordan blocks. The signed four-cycle on \(\sqrt2P_0^4\) has precisely the matching discriminant form. Gluing their full anti-isometry graph gives an even unimodular \(L\) of rank \(24m+6r\), retaining exactly \(Q,A,J,f\).

The fixed and negative lattices are both \(\sqrt8P_0\); the second excess is zero and the scalar fourth defect is one. The norm trace proves that the standard lift has order eight, and its actual twisted minimum satisfies

\[
\rho_g=\frac{15r+72m}{64},\qquad
8\rho_g=\frac{15r}{8}+9m\in\mathbb Z.
\]

Thus the lift is type zero, with positive twisted minimum for every nonidentity power. For \(P_0=D_{16}^+\), this is the original branch with \(n=m+4\). The complete saved converse, including every discriminant and lift identity, passed Lacia's separate [whole-proof review](nodal-d16-pair-realizability-review-2026-10-07.md). No restriction on the given equivariant quadratic embedding was added.

## Indecomposable lattice family

Let \(d=24m\), with \(m\ge3\) odd, and set

\[
D_d=\{x\in\mathbb Z^d:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad
J=D_d^+=D_d\cup(s+D_d),\qquad s=(1/2)^d.
\tag{7}
\]

The standard determinant-four lattice \(D_d\) has the displayed integral index-two extension, of determinant one. It is even because \(s^2=d/4=6m\) is even and \((s,D_d)\subset\mathbb Z\). Thus \(J\) is positive definite even unimodular.

On each coordinate pair define

\[
\iota(x_{2j-1},x_{2j})=(-x_{2j},x_{2j-1}).
\tag{8}
\]

This preserves \(D_d\), and \(\iota s-s\) has \(d/2=12m\) coordinates equal to \(-1\), all others zero. Its coordinate sum is even, so it lies in \(D_d\). Hence (8) preserves the actual extension (7) and satisfies \(\iota^2=-1\). Equation (6) supplies the required exchanged finite D16 factors.

The lattice (7) has no nontrivial orthogonal decomposition into positive-rank even lattices. Its norm-two vectors are precisely the roots \(\pm e_i\pm e_j\): the half-integral coset has minimum squared norm \(d/4=6m>2\). These roots form the connected root system \(D_d\) and span the entire real space. In an orthogonal sum of even positive lattices, a norm-two vector belongs to a single summand, since two nonzero components would have total norm at least four. Roots with nonzero mutual inner product must belong to the same summand. Connectedness therefore puts all the roots, and their full real span, in one summand. Every other summand has rank zero.

In particular, the only decomposition of this \(J\) into positive-rank even unimodular components has \(d_{\max}=24m\). It does not satisfy the sufficient inequality \(16+d_{\max}<24m\) in the [component theorem](../work/order-eight-even-component-degree.md). The full converse makes these actual original sources, so that component hypothesis is not automatic. The independent [D-type coset theorem](../work/order-eight-even-d-type-coset.md) proves the divisor for this family directly; the [Boolean moment theorem](../work/order-eight-even-d16-pair.md) proves it for every allowed \(J\).

## Vector form of the remaining parity

There is a useful exact reformulation independent of any component decomposition. Fix one of the exchanged spaces \(E_1\). For \(a\ne0\) in \(E_1\), let \(\vartheta_a\) denote the full \(J\)-coset theta series, with every other finite projection zero. Define

\[
\ell_m(a)=
[C^{2m+2}B^{4m-2}]\bigl(\vartheta_a/2\bigr)\pmod2,
\qquad
t_{E_1}=\sum_{\substack{a\in E_1\setminus\{0\}\\q(a)=0}}
\ell_m(a)a\in E_1.
\tag{9}
\]

The bracket means the coefficient in the integral homogeneous \(C,B\) basis, not a monomial extraction from an unspecified formal expression. Antipodal pairing and the coset modularity lemma in the [component theorem](../work/order-eight-even-component-degree.md) make it well-defined.

For the distinguished nonzero singular \(v\in E_1\), the singular aggregate is

\[
\beta_{S(v)}=\sum_{\substack{a\in E_1\\q(a)=0,\ b(v,a)=1}}
\vartheta_a/2.
\]

On the singular set, its indicator modulo two is simply the linear function \(b(v,a)\). Hence its critical parity is exactly

\[
\boxed{b_{S(v),4m-2}=b(v,t_{E_1})\quad\text{in }\mathbb F_2.}
\tag{10}
\]

Every nonzero singular vector of \(E_1\) can be the image of the distinguished class \([2e_1]\) under a quadratic isometry from \(D_{16}^{+}/2D_{16}^{+}\): extend that vector to a hyperbolic pair and then to a hyperbolic basis. Such vectors span \(E_1\). Consequently the remaining parity vanishes for every such identification at this fixed \(E_1\) if and only if

\[
t_{E_1}=0.
\tag{11}
\]

This gives sixteen linear conditions on the critical theta data, rather than a separate condition for every marking. The reformulation itself does not prove those conditions; the independent [Boolean moment theorem](../work/order-eight-even-d16-pair.md) now proves (11). The root contribution is already zero by the frozen cusp theorem. Since every finite identification is realized by the converse construction, (11) is also equivalent to closure for all the resulting actual order-eight sources with this fixed \((J,\iota,E_1)\).

## Review

The author independently derived the finite normal form, including its quadratic lift adjustments, and the complete indecomposable family; the converse author independently passed both. The author also freshly read and passed the complete twenty-one-equation converse and recorded that review separately. The geometry lead's [final whole-proof review](geometry-d16-realizability-whole-review-2026-10-07.md) passed this entire eleven-equation assembled note, its prose, the full converse, and the independent review without a mathematical correction. The author freshly read that complete saved review before updating this paragraph. Only review status and scope links to the subsequent D-type and Boolean closures changed after the final gate; the bounded realization and moment formulas are frozen. Final whole-proof review: **PASS**. No canonical result or status file was changed.
