# Integral current obstruction on sixteen coordinates

The indecomposable Type II restriction of length sixteen is the first local case left by the [supported-code radical theorem](code-supported-radical.md). A reference extension can contain its full-support module with the outside vacuum, giving one weight-one current. This note determines that current's normalization on the entire reference VOA: its primitive integral-charge multiple has norm eight. The intrinsic current criterion therefore supplies no new critical evenness from this component alone.

The derivation began in the [maximal-component reply](../msg/framed-maximal-component-reply-2026-10-06-sign-review.md). Its component and tensor-rank argument is recorded separately in the supported-code note and is not repeated here.

## Result

Let $V$ be an actual strongly rational holomorphic framed VOA of central charge $24n$, with structure codes $C=D^\perp$. Suppose $\beta\in D$ has support $I$ of size sixteen and

\[
D|_I=C_I=B=d_{16}^+,
\tag{1}
\]

where $B$ is the indecomposable doubly even self-dual binary code of length sixteen. This support has Ising multiplicity one.

There is an actual strongly rational holomorphic framed extension $W$ with the same codes, containing on $I$ the local subalgebra

\[
U=V_B\oplus M,
\tag{2}
\]

where $M$ is an irreducible full-spin $V_B$-module with a one-dimensional weight-one ground space. Its outside tensor factor is the vacuum. The [fixed-code relative-parity theorem](code-relative-parity.md) gives $\dim W_n\equiv\dim V_n\pmod6$. This construction chooses a reference extension; it does not assert that the original $V$ already contains $U$.

With an orthonormal basis $e_1,\ldots,e_8$, put

\[
j=e_1+\cdots+e_8,
\qquad
\lambda=j/2,
\qquad
K=2\mathbb Z^8+\mathbb Z\lambda.
\tag{3}
\]

Then $U\cong V_K^+$ and $U_1=\mathbb Cx$, where $x$ can be normalized by $B(x,x)=2$. Here $B(h,h')\mathbf1=h_1h'$ is the invariant current pairing. On every reference extension $W$ as above, the exact integral-charge lattice in this current line is

\[
\boxed{\{h\in U_1:h_0\text{ has integral spectrum on }W\}=2\mathbb Zx.}
\tag{4}
\]

All these zero modes are semisimple. Their pairing values form $8\mathbb Z$, so the [intrinsic integral-current criterion](voa-route.md#integral-charge-torus-criterion) yields only

\[
24\mid8\dim W_n,
\qquad\text{equivalently}\qquad3\mid\dim W_n.
\tag{5}
\]

Thus this local current does not provide the even reference dimension needed for a new relative-parity argument.

## Reference extension

The actual code-module construction supplies a $V_C$-module $\mathcal M$ whose tensor constituents have sixteen spin labels on $I$ and outside-label coset $\operatorname{proj}_{I^c}C$, containing zero. Its constituent multiplicity is

\[
2^{|I|/2-\dim(D|_I)}=2^{8-8}=1.
\]

Its lowest weight is one, with exactly one ground vector: the sixteen local spins contribute $16/16=1$ and the outside zero word contributes the vacuum. The outside projected code is even, because both $C$ and the restriction of its words to $I$ have even weight. Thus this module has integral conformal weights, and its label in the pointed module space of $V_C$ is singular.

The established [prescribed-sector extension argument](code-triangle-sector-counterexample.md#prescribing-one-actual-sector) places this nonzero-support singular label in a maximal singular section transverse to the ordinary-coset subgroup. The resulting actual holomorphic extension is $W$, with unchanged structure codes $(C,D)$.

Let $T_{I^c}$ denote the outside Ising tensor VOA. The part of $V_C\oplus\mathcal M$ with outside conformal weight zero is $V_{C_I}\oplus M=V_B\oplus M$. It is closed under vertex products and contains the local conformal vector. The order-two simple-current multiplication is nonzero, so this is the actual local extension (2). In particular $U$ commutes with $T_{I^c}$, and $U\otimes T_{I^c}$ is a full subVOA of $W$.

The local VOA $U$ is rational, as is $T_{I^c}$; equivalently, $U$ is the finite framed extension identified below. Hence the restriction of $W$ to the full tensor subVOA decomposes into ordinary modules. This justifies applying the irreducible $U$-module classification to its actual local constituents. Restriction further to a partial-conformal rank-one subalgebra will only be treated as a weak module until regularity is invoked.

## Lattice identification

Use the adjacent coordinate pairs of the standard presentation

\[
B=d(\operatorname{Even}_8)+\langle a_8\rangle,
\qquad
d(v_1,\ldots,v_8)=(v_1,v_1,\ldots,v_8,v_8),
\qquad a_8=(10)^8.
\]

Introduce the intermediate lattice

\[
L=2\mathbb Z^8+\mathbb Zj,
\qquad K=L+\mathbb Z\lambda.
\tag{6}
\]

The paired Ising identities in [Dong–Griess–Höhn, Lemma 3.1 and Corollary 3.3](https://arxiv.org/html/q-alg/9707008) identify $V_{2\mathbb Z}^{+}$ with the tensor product of two Ising vacuum modules and $V_{2\mathbb Z}^{-}$ with the two $1/2$ modules. The two eigenspaces at integral odd momentum have labels $(1/2,0)$ and $(0,1/2)$, while half-integral momentum gives $(1/16,1/16)$.

Taking eight tensor factors gives, after ordering the two positions in each pair,

\[
V_L^+
=V_{d(\operatorname{Even}_8)}
\oplus V_{a_8+d(\operatorname{Even}_8)}
\cong V_B.
\tag{7}
\]

This identifies the actual code subalgebra and its frame branching. It is not an inference from the scalar character alone.

The irreducible full-spin modules of (7) are

\[
V_{\lambda_s+L}^{\pm},
\qquad
\lambda_s=\tfrac12(s_1,\ldots,s_8),
\quad s_i\in\{1,-1\}.
\tag{8}
\]

There are 128 different cosets: $\lambda_s+L=\lambda_t+L$ exactly when $s=t$ or $s=-t$. Each coset has $2\lambda_s\in L$ and splits into two distinct irreducible eigenspaces. Thus (8) gives 256 modules. Each eigenspace is exactly one full-spin tensor module and has a one-dimensional weight-one ground space.

Completeness follows from [Abe–Dong, Theorem 7.7](https://arxiv.org/html/math/0210274), applied to $L$. All irreducibles have untwisted lattice type or twisted lattice type. Twisted type has one spin in each pair, whereas untwisted full-spin type requires half-integral momentum in every coordinate, giving exactly the cosets in (8). The theorem holds for every positive-definite even lattice; its later application to the root-containing lattice $K$ has the same scope.

Coordinate sign changes preserve $L$ and identify the choices of $s$. The lattice character automorphism $\exp(2\pi i(e_1/2)_0)$ preserves $V_L^+$ and interchanges the two eigenspaces on $V_{\lambda+L}$. Its character takes values in $\{1,-1\}$ on $L$ and in $\{i,-i\}$ on $\lambda+L$, so it commutes with the negation lift on the former and anticommutes on the latter. The order-two simple-current extension is unique up to isomorphism. Consequently every full-spin module choice in (2) gives

\[
\boxed{V_B\oplus M\cong V_K^+.}
\tag{9}
\]

These identifications preserve the paired frame, up to its coordinate ordering, so the global restriction (1) continues to describe the local spin patterns used below.

## Root current

The lattice $K$ is even: $\lambda^2=2$, $(\lambda,2e_i)=1$, and $(2e_i,2e_j)=4\delta_{ij}$. Its index over $2\mathbb Z^8$ is four, so

\[
\det K=4^8/4^2=2^{12}.
\]

Its only roots are $\lambda,-\lambda$. Indeed, the integral odd-coordinate coset has minimum norm eight, the nonzero even-coordinate coset has minimum norm four, and the two half-integral cosets have unique norm-two vectors $\lambda$ and $-\lambda$. The Heisenberg weight-one space is negated by the involution; the two root vectors contribute one fixed line. Hence $\dim U_1=1$.

Choose $x\in U_1$ with $B(x,x)=2$. The root subalgebra is

\[
V_{\mathbb Z\lambda}\cong L_{\mathfrak{sl}_2}(1,0).
\]

Its inner automorphism group contains an element sending $x$ to $H=\lambda(-1)\mathbf1$. This automorphism acts on $V_K$ as well. On the root subalgebra, it conjugates the negation lift to

\[
g=\exp(\pi iH_0/2).
\]

The latter fixes $H$ and negates the root vectors. Its fixed root subalgebra is therefore

\[
\boxed{V_{\mathbb Z\lambda}^{g}=V_{2\mathbb Z\lambda},
\qquad(2\lambda)^2=8.}
\tag{10}
\]

This conjugacy is carried out in the explicit lattice model. No lift of it to an automorphism of the entire global VOA $W$ is assumed or needed: it transports the local algebra and each local module for the charge computation.

## Universal charge bound

An ordinary $U$-module, transported through this conjugacy, restricts to a weak module for $V_{2\mathbb Z\lambda}$. Positive-definite even lattice VOAs are regular by [Dong–Li–Mason](https://arxiv.org/abs/q-alg/9508018), so even such a weak restriction decomposes into ordinary irreducible modules. Their momenta lie in

\[
(2\mathbb Z\lambda)^*=\tfrac14\mathbb Z\lambda,
\]

and their $H_0$-charges lie in $\tfrac12\mathbb Z$. Thus $x_0$ acts semisimply with half-integral charges on every ordinary $U$-module. In particular $2x$ has integral charges on all of $W$, and

\[
B(2x,2x)=8.
\tag{11}
\]

This uses the regularity of the partial-conformal lattice subalgebra. It does not assume that its own conformal grading agrees with the total grading of a local or global module.

## Forced denominator

The actual global restriction (1) contains $a_8=(10)^8$. Hence some global support sector has exactly one local Ising spin in each paired coordinate.

By the Abe–Dong classification, every local irreducible $V_K^+$-module is untwisted or twisted lattice type. Since $2\mathbb Z^8\subset K$, an untwisted module restricts to coordinate lattice modules with integer or half-integer momenta. The branching formulas used in (7) allow zero or two spins per pair, never one. Therefore an actual constituent carrying the $a_8$ pattern must be of twisted lattice type. The corresponding one-spin branching is directly given in Dong–Griess–Höhn, Lemma 3.4.

Place this constituent inside its ambient twisted $V_K$-module and restrict to the root subalgebra. After the inner conjugacy this is a weak $g$-twisted $V_{\mathbb Z\lambda}$-module. [Li, Proposition 2.1 and equation (2.4)](https://arxiv.org/html/1004.0864), applied with $h=H/4$, gives

\[
\Delta(H/4,z)H=H+\tfrac12z^{-1}\mathbf1.
\]

Thus twisting shifts the Cartan charge by $1/2$. The inverse operator $\Delta(-H/4,z)$ untwists the weak module; regularity of the root lattice VOA then supplies the complete list of possibilities. Its two ordinary charge spectra are $2\mathbb Z$ and $2\mathbb Z+1$, so the twisted spectra are

\[
2\mathbb Z+\tfrac12,
\qquad
2\mathbb Z+\tfrac32.
\tag{12}
\]

The conjugated orbifold operator commutes with $H_0$ because its involution fixes $H$. Consequently its selected nonzero eigenspace is $H_0$-stable and still has only odd half-integral charges. Returning to the original local model, the actual reference VOA $W$ therefore contains an $x_0$-charge $q=(2m+1)/2$ for some integer $m$.

Meanwhile (10) contains $e^{\pm2\lambda}$, whose Cartan charges are $\pm4$. If $ax\in U_1$ has integral charges throughout $W$, then

\[
4a\in\mathbb Z,
\qquad
a(2m+1)/2\in\mathbb Z.
\]

Write $a=b/4$. The second condition gives $8\mid b(2m+1)$, hence $8\mid b$ and $a\in2\mathbb Z$. Together with (11), this proves the exact equality (4), rather than just a sufficient normalization.

## Boundary and review

The hypothesis that the outside-vacuum full-support module has been included is an actual extension choice. The construction of $W$ makes that choice available while preserving the original global code and critical parity. The forced half-integral charge is then supplied by another actual global support through (1); it is not merely a module that might have occurred in a hypothetical extension.

The obstruction concerns pairings of integral-charge currents contained in this one local current line. It excludes the proposed one-component integral-current proof of critical evenness. It does not exclude pairings involving another global current, constructions using several local components, or frame changes in a larger ambient algebra. It does not claim that $\dim W_n$ is odd.

The [full saved-file specialist audit](../msg/framed-sixteen-current-audit-2026-10-06-local-specialist.md) passed on 2026-10-06 with no required correction. It checked the actual reference extension, all full-spin module choices, the root-containing lattice classification, the weak restriction and inverse Li shift, the forced denominator in an actual global constituent, and the exact pairing content. The proof requires no numerical computation. Final review status: **PASS**.
