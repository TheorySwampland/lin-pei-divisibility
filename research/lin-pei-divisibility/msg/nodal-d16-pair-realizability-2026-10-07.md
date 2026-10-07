# Realizability of an exchanged even pair

Every equivariant finite quadratic coupling in the actual exchanged-factor setup is realizable by a positive definite even unimodular lattice with an actual type-zero order-eight standard lift. Thus the final order-eight discriminant gluing imposes no additional restriction on that coupling. For $P_0=D_{16}^{+}$, every positive definite even unimodular fourvolution lattice $J$ of rank $24m$, with $m\ge3$ odd, admits such a coupling and an actual realization.

This new bounded proof is governed by the full [entry](../ENTRY.md). It uses the definitions and forward structure in the [ordinary even residue](../work/order-eight-even-fourth-residue.md), [finite coupling calculation](2026-10-06-even-fourth-finite-coupling.md), and [fixed-lattice calculation](../work/order-eight-fixed-lattice.md). It does not modify those sources or claim a new critical divisor. The [component theorem](../work/order-eight-even-component-degree.md) supplies the scope being tested. No frozen lattice computation was rerun.

## Converse statement

Let $P_0$ be positive definite even unimodular of rank $r>0$, put $P=P_0\perp P_0$, and let $\sigma$ interchange its factors. Let $m>0$ be odd and let $J$ be positive definite even unimodular of rank $24m$, with $\iota\in O(J)$ satisfying $\iota^2=-1$. Write

\[
U=P_0/2P_0,\qquad W=U\perp U,\qquad V=J/2J.
\]

The finite quadratic forms are $q(\bar x)=x^2/2\bmod2$, with polar forms $b(\bar x,\bar y)=(x,y)\bmod2$. Suppose a quadratic embedding

\[
f:W\longrightarrow V,\qquad
f\bar\sigma=\bar\iota f
\tag{1}
\]

is given. Put $E=f(W)$, $H=E^\perp$, and let $\pi:V\to W$ be $f^{-1}$ after orthogonal projection to $E$. Define

\[
Q=\{(x,y)\in P\perp J:\bar x=\pi\bar y\},
\qquad
A=\{y\in J:\bar y\in H\}.
\tag{2}
\]

Then there are a positive definite even unimodular $L$ of rank $24n$, $n=m+r/4$, and an isometry $\nu$ of order eight such that

\[
\begin{gathered}
L^{\nu^4}=Q,\qquad \nu|_Q=\sigma\perp\iota,\qquad
L^{\nu^2}=2P,\\
L^\nu\cong L\cap\ker(\nu+1)\cong\sqrt8P_0,\\
L\cap\ker(\nu^2+1)=A,\qquad A+2A^*=J.
\end{gathered}
\tag{3}
\]

Its standard lift $g=\widehat\nu$, with shift zero, has actual order eight and type zero. The full fixed and negative lattices have bilinear content eight, the second excess is $e=0$, and the scalar fourth defect is $D_4=1$. Thus all hypotheses of the ordinary even residue hold. The given $Q$, action, and finite embedding are retained exactly. Since $8\mid r$, $n$ is odd; the embedding gives $r\le12m$, and parity excludes equality.

## Discriminant of the prescribed fiber product

Put $M=P\perp J$. The congruence map $M\to W$, $(x,y)\mapsto\bar x+\pi\bar y$, is surjective with kernel $Q$, so

\[
[M:Q]=2^{2r},\qquad \det Q=2^{4r}.
\tag{4}
\]

Orthogonality modulo two gives the exact dual

\[
Q^*=\{(x/2,y/2):x\in P,\ y\in J,\ \bar y=f(\bar x)\}.
\tag{5}
\]

Indeed $Q/2M=H\perp\operatorname{graph}(f)$ in $M/2M$, whose orthogonal complement is $\operatorname{graph}(f)$. Formula (5) proves $2Q^*\subset Q$. Quadratic preservation in (1) also gives $x^2+y^2\equiv0\pmod4$, so every element of $Q^*$ has integral norm.

Consequently $\mathcal D=Q^*/Q$ is a nonsingular quadratic space of dimension $4r$ over $\mathbb F_2$, with

\[
q_{\mathcal D}([z])=z^2\bmod2,\qquad
b_{\mathcal D}([z],[z'])=2(z,z')\bmod2.
\tag{6}
\]

The subgroup $T=M/Q$ is a totally singular subspace of dimension $2r$. Identify it with $W$ by the congruence map above, and write $\tau_w$ for its element at $w\in W$. The quotient $\mathcal D/T$ is also $W$, via $[(x/2,y/2)]\mapsto\bar x$. If $z$ maps to $a\in W$, then

\[
b_{\mathcal D}(z,\tau_w)=b_W(a,w),\qquad
\nu\tau_w=\tau_{\sigma w},\qquad
\nu^2z=z+\tau_a.
\tag{7}
\]

The last equality follows because $(\sigma\perp\iota)^2(x/2,y/2)-(x/2,y/2)=(0,-y)$. These formulas retain all integral information relevant to the final glue; no reduction modulo four of $\iota$ is discarded by assumption.

## Equivariant quadratic normalization

Choose an $\mathbb F_2$-linear section $a\mapsto x_a\in\mathcal D$ over the first copy $U\perp0$ in $\mathcal D/T$. It can be chosen by taking lattice representatives with $P$-component $(p,0)/2$. Such representatives satisfy

\[
b_{\mathcal D}(x_a,\nu x_a)=0,
\tag{8}
\]

since $(p,0)$ is perpendicular to $\sigma(p,0)$ and $(y,\iota y)=0$ identically. Define $q_0(a)=q_{\mathcal D}(x_a)$ and $B_j(a,b)=b_{\mathcal D}(x_a,\nu^j x_b)$. The form $B_0$ polarizes $q_0$. Equation (8) makes $B_1$ alternating, and (7) gives

\[
B_2=B_0+b_U,\qquad B_3=B_1.
\tag{9}
\]

For the second identity, invariance first gives $B_3(a,b)=B_1(b,a)$; an alternating bilinear form over $\mathbb F_2$ is symmetric.

Modify the section by arbitrary linear maps $\alpha,\beta:U\to U$:

\[
x'_a=x_a+\tau_{(\alpha a,\beta a)}.
\]

Since $T$ is totally singular, the new forms satisfy

\[
\begin{aligned}
q'_0(a)&=q_0(a)+b_U(a,\alpha a),\\
B'_1(a,b)&=B_1(a,b)+b_U(a,\beta b)+b_U(\beta a,b).
\end{aligned}
\tag{10}
\]

Nondegeneracy of $b_U$ permits $\alpha$ to make $q'_0=q_U$: every quadratic function on $U$ is $a\mapsto b_U(a,\alpha a)$ for some linear $\alpha$. Explicitly, write it in coordinates as a quadratic polynomial with diagonal terms encoding its linear part, then multiply its matrix by the inverse Gram matrix of $b_U$. Independently, every alternating bilinear form is a symmetrization of a bilinear form, so $\beta$ can make $B'_1=0$. The two choices do not interfere in (10).

Then $B'_0=b_U$, and (9) gives $B'_2=B'_3=0$. The four subspaces $x'(U),\nu x'(U),\nu^2x'(U),\nu^3x'(U)$ are therefore mutually orthogonal, each carrying $q_U$.

They are a direct sum. A relation $\sum_{j=0}^3\nu^jx'_{a_j}=0$ projects to $a_0=a_2$ and $a_1=a_3$ in $\mathcal D/T$. Equation (7) then reduces it to $\tau_{(a_0,a_1)}=0$, so all four labels vanish. Their total dimension is $4r$. Thus

\[
\boxed{(\mathcal D,q_{\mathcal D},\nu)
\cong(U^{\perp4},q_U^{\oplus4},\text{cyclic four-permutation}).}
\tag{11}
\]

This normalization changes only the choice of discriminant coordinates. It changes neither $Q$ nor the prescribed embedding $f$.

## Full even unimodular glue

Set $C=P_0^{\perp4}$ and $B_0=\sqrt2C$, and let

\[
\kappa(c_0,c_1,c_2,c_3)=(-c_3,c_0,c_1,c_2).
\tag{12}
\]

Then $\kappa^4=-1$. Its action on $B_0^*/B_0=C/2C$ is the cyclic four-permutation, and its quadratic form in the normalization (6) is $q_U^{\oplus4}$. Equation (11) supplies an equivariant quadratic isomorphism $\Phi:\mathcal D\to B_0^*/B_0$. Since the usual discriminant forms have values in $\{0,1/2\}\subset\mathbb Q/\mathbb Z$, negation fixes them; this is also the required anti-isometry. Define

\[
L=\{(z,b)\in Q^*\oplus B_0^*:[b]=\Phi([z])\}.
\tag{13}
\]

The graph is maximal isotropic for the discriminant form of $Q\perp B_0$, so $L$ is integral, even, and unimodular. Equivalently its glue index is $2^{4r}$ and the product determinant is $2^{8r}$; the matching discriminant forms give even norms and integral pairings directly. The form is positive definite. Equivariance makes $\nu=(\sigma\perp\iota)\perp\kappa$ an isometry of $L$ of exact order eight, with rank $6r+24m=24(m+r/4)$.

Both $Q$ and $B_0$ are primitive orthogonal complements in $L$. Since $\nu^4$ is one on $Q$ and minus one on $B_0$, its fixed lattice is exactly $Q$. Within $Q$, the fixed lattice of $\nu^2$ is $2P$. Its $\nu$-fixed and negative lattices are respectively $(2p,2p)$ and $(2p,-2p)$, hence $\sqrt8P_0$ in each case. The $\nu^2=-1$ lattice is exactly the $A$ in (2). Finally duality gives

\[
2A^*=\{y\in J:\bar y\in E\},\qquad A+2A^*=J,
\tag{14}
\]

because $V=H\perp E$. This proves every lattice identity in (3). Also $|Q^*/Q|=2^{4r}$ and the moving fourth-power rank is $4r$, so $e=0$ and $D_4=2^{(4r-4r)/2}=1$.

## Actual standard lift and type

Let $K=L^\nu=\sqrt8P_0$. For $x\in L$, put $k=\sum_{j=0}^7\nu^jx\in K$. The exact norm expansion is

\[
\frac{k^2}{8}=x^2+2\sum_{j=1}^3(x,\nu^jx)+(x,\nu^4x).
\tag{15}
\]

The left side is even because $P_0$ is even, as is $x^2$. Thus $(x,\nu^4x)$ is even for every $x$. The standard-lift power formula, retained in the [full-content-eight proof](../work/lattice-order-eight-defect.md#full-content-eight-shift), makes the eighth power of $\widehat\nu$ trivial. Its action on the Heisenberg space has order eight, so its actual order is exactly eight. No compensating shift is needed.

The eigenvalue multiplicities are $r$ at $1,-1$, $12m$ at each of $i,-i$, and $r$ at each primitive eighth root. The standard lift has unshifted fixed momenta, including zero. Its twisted minimum is therefore exactly the moving oscillator energy

\[
\rho_g=\frac{r}{16}+\frac{3(12m)}{32}+\frac{11r}{64}
=\frac{15r+72m}{64},\qquad
8\rho_g=\frac{15r}{8}+9m\in\mathbb Z.
\tag{16}
\]

Hence its cyclic type $64\rho_g\bmod8$ is zero. Every nonidentity power has a nonzero moving Heisenberg space, so its twisted minimum is positive. These are actual lift and positivity statements, not merely conditions on the rational lattice action. They finish the converse with all ordinary-residue hypotheses.

## Availability of the finite pair

The following elementary lemma shows that the assumed pair exists in every sufficiently large $J$ of the stated kind. Let $d=\operatorname{rank}J$, $V=J/2J$, and $N=1+\bar\iota$. Because $(1+\iota)(1-\iota)=2$ and $|\det(1+\iota)|=2^{d/2}$,

\[
\operatorname{im}N=\ker N,\qquad \dim\operatorname{im}N=d/2.
\tag{17}
\]

The image is totally singular: for a lattice lift $y$, $(y+\iota y)^2/2=y^2\in2\mathbb Z$. Moreover $N$ is self-adjoint for $b$, and $b(x,Nx)=0$. Therefore

\[
c([x],[y])=b(x,Ny)
\tag{18}
\]

is a nonsingular alternating form on $V/\ker N$.

Choose lifts $a,b$ of a symplectic pair for (18), so $b(a,Nb)=1$. Put $A=q(a)$, $B=q(b)$, and $h=b(a,b)$, all in $\mathbb F_2$, and replace them by

\[
a'=a+A\,Nb,\qquad
b'=b+B\,Na+(1+h)Nb.
\tag{19}
\]

The totally singular image in (17) and alternation of (18) give $q(a')=q(b')=0$ and $b(a',b')=1$, while $b(a',Nb')=1$ is unchanged. Thus $E_0=\langle a',b'\rangle$ is a hyperbolic plane, and

\[
E_0\perp\bar\iota E_0,
\tag{20}
\]

since $b(x,\bar\iota y)=b(x,y)+b(x,Ny)$ on that plane. The four-dimensional sum is nondegenerate and $\bar\iota$-stable. Its orthogonal complement is stable and retains (17)–(18), so induction splits $V$ into such exchanged hyperbolic pairs.

For $P_0=D_{16}^+$, $U$ is the plus-type space of dimension sixteen. Taking eight of the exchanged hyperbolic pairs therefore supplies $E_1\perp E_2$, with $\dim E_i=16$, whenever $d\ge32$. Choose a quadratic isometry $U\to E_1$ and define its map to $E_2$ using $\bar\iota$; this gives (1). Thus every actual fourvolution lattice $J$ of rank $24m$, for odd $m\ge3$, occurs in the converse. More generally, the same reasoning works for every even unimodular $P_0$ whenever $2r\le d$, since its reduction modulo two is plus type.

## Indecomposable realization and scope

Take $J=D_{24m}^+$ for odd $m\ge3$ and define

\[
\iota(x_1,x_2,\ldots,x_{24m-1},x_{24m})
=(-x_2,x_1,\ldots,-x_{24m},x_{24m-1}).
\tag{21}
\]

It preserves the integer even-sum lattice. The spinor representative $(1/2)^{24m}$ changes by a vector with $12m$ entries equal to $-1$, an even sum, so it preserves the actual overlattice as well. Its square is $-1$.

The spinor coset has minimum norm $24m/4=6m>2$. Thus all roots are the usual connected full-rank $D_{24m}$ root system. Any nontrivial orthogonal decomposition into positive even lattices would partition that root system into mutually orthogonal subsets; connectedness puts all roots in one factor, whose full rank leaves no other factor. Consequently $J$ is indecomposable. By (17)–(20) and the converse it nevertheless occurs in the actual $D_{16}^+$ pair branch, with $n=m+4$.

This is a counterexample only to an inference that the component bound is automatic. It makes no negative divisibility assertion. The finite embedding still carries genuine theta information, but no additional admissibility restriction on it can be extracted merely from the last order-eight lattice glue or from actual order and type.

## Review

The author read the complete saved proof. The [independent whole-proof review](nodal-d16-pair-realizability-review-2026-10-07.md) and the geometry lead's [final complete review](geometry-d16-realizability-whole-review-2026-10-07.md) passed all twenty-one equations and all prose without a mathematical correction. The complete saved final review was freshly read before this status update. Only this review record changed after those gates; the bounded realization theorem is frozen. Final whole-proof review: **PASS**.
