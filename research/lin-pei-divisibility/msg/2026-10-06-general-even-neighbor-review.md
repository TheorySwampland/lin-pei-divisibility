# General even-branch neighbor

This audits the proposed general-neighbor paragraph in [the higher-rank coefficient note](root-higher-rank-neighbor-coefficient-2026-10-06.md). The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern the task, and the Markdown style skill is applied. The actual full-content hypotheses force the required rank modulo two. The neighbor therefore exists throughout the stated even-defect-one branch. Its complement coefficient is not evaluated here.

## Actual hypothesis

Retain all hypotheses of the [ordinary even-defect-one residue theorem](../work/order-eight-even-fourth-residue.md): \(L\) is positive definite even unimodular of rank \(24n\), \(n\) is odd, \(\nu\) has order eight, and \(g=\widehat\nu e^{2\pi i h_0}\) is an actual type-zero order-eight automorphism with fixed shift. The fixed and negative lattices

\[
K=L^\nu\ne0,\qquad N=L\cap\ker(\nu+1)
\]

have full bilinear content eight. The second glue excess is zero, the fourth-twisted defect is one, and \(K/\sqrt8\) is even.

The reviewed structure supplies

\[
r=\operatorname{rk}K=\operatorname{rk}N,\qquad
F=L^{\nu^2}=2P,
\]

where \(P=P_F\) is even unimodular of rank \(2r\). It also supplies

\[
J=A+2A^*,\qquad A=L\cap\ker(\nu^2+1),
\qquad \operatorname{rk}J=24m,
\qquad m=n-r/4>0.
\]

Here \(J\) is even unimodular, \(8\mid r\), \(m\) is odd, and \(r\le12m\). Write \(\sigma=\nu|_P\) and \(\iota=\nu|_J\); then \(\sigma^2=1\) and \(\iota^2=-1\).

These are consequences of the actual lattice and lift hypotheses, not assumptions on an arbitrary even unimodular lattice involution. In particular no global decomposition of \(P\) into two exchanged lattices is asserted in higher rank.

## First glue and rank modulo two

Put

\[
U=P^\sigma=K/2,\qquad
V=P^{-\sigma}=N/2.
\]

Both have rank \(r\) and are primitive in \(P\). Their forms are twice integral unimodular forms: \(K\) and \(N\) have Gram forms eight times unimodular forms, and the vector scaling by one half divides their Gram forms by four. The [first discriminant graph](../work/order-eight-fixed-lattice.md#first-discriminant-glue) has order \(2^r\); scaling does not change the index, so

\[
\boxed{[P:U\perp V]=2^r.}
\tag{1}
\]

One can also check (1) from \(\det U=\det V=2^r\) and \(\det P=1\).

Consider the map

\[
\alpha:P/(U\perp V)\longrightarrow U/2U,
\qquad
[p]\longmapsto(1+\sigma)p\bmod2U.
\tag{2}
\]

It is well-defined. If \((1+\sigma)p=2u\) with \(u\in U\), then \(p-u\in P\) and

\[
\sigma(p-u)=\sigma p-u=u-p=-(p-u).
\]

Hence \(p-u\in V\), so (2) is injective. Its source and target both have order \(2^r\), making it an isomorphism. The image of \(1+\sigma\) contains \(2U\), since \((1+\sigma)u=2u\). Surjectivity in (2) therefore proves the exact integral equality

\[
\boxed{(1+\sigma)P=U.}
\tag{3}
\]

Primitivity gives \(U\cap2P=2U\). Explicitly, if \(u=2p\in U\), then \(2\sigma p=\sigma u=u=2p\), so \(p\in U\). Reducing (3) modulo \(2P\) consequently yields

\[
\boxed{\operatorname{rank}_{\mathbb F_2}(1+\bar\sigma)=r
\quad\text{on }P/2P.}
\tag{4}
\]

In fact \((1+\bar\sigma)^2=0\), so its image and kernel both have dimension \(r\), and \(P/2P\) is the direct sum of \(r\) regular two-dimensional \(\mathbb F_2[C_2]\)-modules. The proof uses the maximal graph index (1); rank \(2r\) and an involution alone would not suffice.

## Maximal singular subspace

The actual [finite quadratic coupling](2026-10-06-even-fourth-finite-coupling.md) is

\[
J/2J=H\perp E,
\qquad \dim E=2r,\qquad \dim H=24m-2r,
\]

with an equivariant quadratic isometry

\[
f:P/2P\xrightarrow{\sim}E.
\]

Both \(H\) and \(E\) are stable under \(\bar\iota\). Let \(D=1+\bar\iota\). The identity

\[
(1+\iota)(1-\iota)=2
\]

shows that every elementary divisor of \(1+\iota\) on \(J\) is one or two. Since \(\iota^2=-1\) on a real space of dimension \(24m\), its complex eigenvalues \(i,-i\) each have multiplicity \(12m\), giving

\[
\det(1+\iota)=2^{12m}.
\]

There are thus \(12m\) elementary divisors equal to two and \(12m\) equal to one. Hence \(D\) has rank \(12m\). Equation (4) and equivariance give rank \(r\) on \(E\), so

\[
\operatorname{rank}(D|_H)=12m-r=\tfrac12\dim H.
\tag{5}
\]

The fourvolution is skew-adjoint, so \(B(y,\iota y)=0\) for every real vector \(y\). On the finite quadratic space this implies

\[
q(Dv)=q(v)+q(\bar\iota v)+b(v,\bar\iota v)=0.
\]

Moreover \(D^2=0\). Therefore

\[
\boxed{\Lambda=DH\text{ is a maximal totally singular subspace of }H,
\qquad \dim\Lambda=12m-r.}
\tag{6}
\]

It is fixed pointwise by \(\bar\iota\). This also proves directly that \(H\) has plus type. Under the actual parity conditions, \(12m-r\equiv4\pmod8\), so it is positive; no unaddressed zero-dimensional boundary occurs in the stated odd-\(m\) branch.

## Actual higher-rank neighbor

Set \(M=P\perp J\) and define

\[
\boxed{
T=\frac1{\sqrt2}
\left\{(x,y)\in P\perp J:
\bar y=f(\bar x)+h,\ h\in\Lambda\right\}.
}
\tag{7}
\]

The defining code in \(M/2M\) is

\[
\mathcal D=\operatorname{graph}(f)\perp\Lambda.
\]

It is totally singular because \(f\) is a quadratic isometry and \(\Lambda\) is totally singular. Its dimension is

\[
2r+(12m-r)=12m+r=\tfrac12\operatorname{rk}M.
\]

The preimage of \(\mathcal D\) in \(M\) has index \(2^{12m+r}\). Its norms are divisible by four and its pairings are divisible by two. Scaling its vectors by \(1/\sqrt2\) makes its Gram form integral and even, and changes its determinant from \(2^{24m+2r}\) to one. Thus (7) is an actual positive definite even unimodular lattice with

\[
\boxed{\operatorname{rk}T=24m+2r.}
\tag{8}
\]

Equivariance of \(f\) and stability of \(\Lambda\) make \(\sigma\perp\iota\) an isometry of \(T\). No new VOA lift or orbifold is invoked for this lattice.

The dual fiber formula is

\[
Q^*=\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\in E\}.
\]

Consequently the sublattice in (7) with \(h=0\) is exactly

\[
\boxed{R=\sqrt2Q^*\subset T,\qquad [T:R]=2^{12m-r}.}
\tag{9}
\]

As a determinant check, \(\det Q=2^{4r}\) gives

\[
\det R=2^{24m+2r}/2^{4r}=2^{24m-2r}=[T:R]^2.
\]

## Scope of the conclusion

The general-neighbor paragraph is correct under the complete actual hypotheses. With \(s=r/4\), its rank is \(24m+8s\). Since \(s\) is even, \(m\) is odd and \(r\le12m\), one has \(s\le3m-1\), inside the proposed coefficient lemma's range.

This note verifies the rank statement and the actual neighbor construction only. It does not independently audit the separate coefficient lemma, compute the contribution of \(T\setminus R\), or establish the remaining higher-parameter divisibility. No higher-rank splitting of \(P\), theta inventory, or lattice sampling is assumed. Review of the proposed general-neighbor paragraph: **PASS**.
