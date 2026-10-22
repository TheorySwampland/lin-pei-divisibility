# Collision finite trace

Status: finite pushforward in the origin variable, a universal order-two bound for additive pushforward on the open four-point configuration, and an explicit finite collision-boundary module retaining order four. The OPE comparison with \(n\dim V_n\) remains open. Written 2026-10-22.

## Scope

The [specified target](../input/01-lin-pei-divisibility.md) remains \(12\mid n\dim V_n\) for all strongly rational holomorphic complex VOAs with central charge \(24n\). The accepted [coordinate hull](../../lin-pei-divisibility/work/genus-zero-coordinate-hull.md#statement) supplies the integral DVR models needed below at two and three. No perfect pairing or cofinite reduction is added.

The [previous collision construction](tate-ope-differential.md) supplies the integral \(C_r\)-equivariant OPE map, for \(r=3,4\), into \(\mathscr M_r\), its moving-origin extension \(\mathscr M_r[t]\), and the relative class

\[
[\overline{u_rm}]\in
\widehat H^{-1}(C_r,\mathscr M_r[t]/\mathscr M_r),
\quad
G_rm=m,\quad N_ru_r=1.
\tag{1}
\]

One may take \(m=\binom{\mathcal E}{r}\mu_r(a^{\otimes r})\), whose divided Euler factor is \(h\bmod r\) for \(a\in V_h\). The construction of (1) is retained without a new audit.

## Finite origin pushforward

Let \(S_r\) be the triangle or parallelogram collision ring, let
\(t_i=\sigma_r^i(t)\), and put

\[
F_r(t)=\prod_{i=0}^{r-1}t_i,
\qquad
D_r=(F_r=0)\subset\mathbb P^1_{S_r},
\qquad
B_r=S_r[t]/(F_r).
\tag{2}
\]

Thus the roots are \(0,-x,-y\) at \(r=3\), and \(0,-x,-x-y,-y\) at \(r=4\). Their differences are units in \(S_r\). The divisor is invariant and finite étale of degree \(r\), and \(B_r\simeq S_r^r\). The cyclic group permutes these \(r\) summands transitively, together with its prescribed action on the coefficient ring.

The divisor sequence on the projective line gives

\[
0\longrightarrow S_r\longrightarrow B_r
\longrightarrow H^1(\mathbb P^1_{S_r},\mathcal O(-D_r))
\longrightarrow0.
\tag{3}
\]

The last module is finite free of rank \(r-1\) over \(S_r\). This uses \(H^0(\mathcal O)=S_r\), \(H^1(\mathcal O)=0\), and \(H^0(\mathcal O(-D_r))=0\); these projective-line formulas hold over arbitrary rings, as in [Stacks Project, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS).

Let

\[
Q_r^{\mathrm{fin}}
=\mathscr M_r\otimes_{S_r}(B_r/S_r).
\]

Evaluation modulo \(F_r\) induces an equivariant map

\[
\mathscr M_r[t]/\mathscr M_r\longrightarrow Q_r^{\mathrm{fin}}.
\tag{4}
\]

It preserves (1) and induces an isomorphism on every Tate group. Indeed, the middle module \(\mathscr M_r\otimes B_r\) is a regular-orbit induced module, hence Tate-acyclic. Comparing its exact sequence with the accepted moving-origin exact sequence identifies both connecting maps with the identity on \(\widehat H^*(C_r,\mathscr M_r)\).

This removes the infinite polynomial origin variable without evaluating \(t=0\). The resulting object is finite over the shape ring \(S_r\); output VOA weights and the shape variables have not yet been pushed to a finite complex over the DVR. Full details, including its Serre-dual residue description, are in [the residue pushforward construction](collision-residue-pushforward.md).

## Exact normalization of the elementary residue

Let \(a_i\) be the roots of \(F_r\). The invariant differential \(dt/F_r(t)\) defines the functional

\[
\ell([b])=\sum_i\frac{b(a_i)}{F_r'(a_i)}
=[t^{r-1}]b(t),
\qquad \deg b<r.
\tag{5}
\]

It vanishes on constants and is compatible with the affine cyclic action. It is the perfect residue pairing of \(B_r/S_r\) with the appropriate zero-sum residue vector. In particular,

\[
\ell([\overline{u_rm}])=c_rm,
\qquad
c_3=\frac1{xy},\qquad
c_4=-\frac1{xy(x+y)}.
\tag{6}
\]

The coefficients \(c_r\) satisfy \(N_rc_r=0\), as follows from the Lagrange identity for a polynomial of degree zero. Thus (6) has the correct norm-cycle type; it is not the invariant vector \(m\). Multiplying by \(c_r^{-1}\) would change this because that multiplication is not equivariant.

There is a general finite obstruction to a direct scalar normalization. If \(L:Q_r^{\mathrm{fin}}\to R\) is any additive equivariant map to the torsion-free DVR with trivial group action, then

\[
rL([\overline{u_rm}])
=L(N_r[\overline{u_rm}])=0,
\]

and hence \(L([\overline{u_rm}])=0\). A direct degree-preserving integral residue cannot send this norm cycle to a nonzero integer \(h\dim V_h\). This does not exclude a secondary pairing, a shifted derived pushforward, or a value in \(R/rR\). The connecting map in (3) already exhibits why a cohomological shift can retain the class.

## Every open four-point additive Tate target is killed by two

The following restriction is independent of the parallelogram choice. For four distinct ordered points \(a_0,a_1,a_2,a_3\), with all pairwise differences inverted, define

\[
q=
\frac{(a_0-a_1)(a_2-a_3)}
{(a_0-a_2)(a_1-a_3)}.
\tag{7}
\]

If \(g\) cyclically rotates the labels, the elementary cross-ratio identities give

\[
q+gq=1,\qquad g^2q=q,\qquad N_4q=2.
\tag{8}
\]

For the accepted parallelogram, \(q=x^2/(x^2-y^2)\). Thus the trace-two element belongs to every ordinary four-point collision coefficient ring, not merely its vacuum scalar subspace.

Here is the chain-level consequence. For any semilinear module with cyclic action \(G\), let \(M_q\) mean scalar multiplication by \(q\), put

\[
S_i=\sum_{j=0}^{i-1}G^j,\qquad
H=\sum_{i=0}^3M_{g^i q}S_i.
\]

A direct telescoping calculation gives

\[
N_4M_q+H(1-G)=2I,\qquad
(1-G)H+M_qN_4=2I.
\tag{9}
\]

Therefore multiplication by two is null-homotopic on the entire periodic Tate complex. This applies to nonvacuum OPE output, to its relative origin quotient, and to complexes of such modules with equivariant linear differentials. The homotopy is natural for maps of these complexes. Consequently any additive derived pushforward of this same open-configuration Tate complex, including a finite residue or duality pushforward when defined, still has cohomology annihilated by two.

The cross ratio has degree zero, so this restriction also survives the total and divided Euler operators. Merely choosing a different generic four-point configuration does not repair it.

This is a concrete limitation on the requested order-four trace descent. An additive pushforward cannot recover an arbitrary order-four generator from these classes. It does not rule out detecting the even value \(2\bmod4\) after an independently established parity theorem. It also does not rule out a quadratic refinement: a quadratic function on an order-two group can take the value \(1/4\bmod\mathbb Z\), with polarization \(1/2\bmod\mathbb Z\). A proposed quadratic use of the invariant VOA pairing would be additional structure, not an additive residue covered by (9).

## A finite collision boundary retains order four

There is an explicit alternative to the generic configuration target. Let \(R\) be the supplied characteristic-zero DVR at two, and use the shape coordinate \(\lambda=y/x\). Retain the divisor

\[
D=(\lambda^2-1)=0
\quad\text{in }\mathbb P^1_R,
\qquad
g(\lambda)=-\lambda^{-1}.
\tag{10}
\]

The action on the shape line factors through \(C_2\), but it is regarded as an action of the original \(C_4\). The divisor is finite flat of rank two over \(R\). Its two generic points merge in characteristic two. It was removed from the ordinary parallelogram collision ring.

The residue module

\[
P=\Gamma\bigl(D,\omega_{\mathbb P^1_R/R}(D)|_D\bigr)
\]

is finite free of rank two, with basis

\[
\alpha=\left[\frac{d\lambda}{1-\lambda^2}\right],
\qquad
\beta=\left[\frac{\lambda\,d\lambda}{1-\lambda^2}\right].
\tag{11}
\]

These brackets denote principal parts along \(D\). The adjunction identification with the finite divisor's dualizing module is the Cartier-divisor duality construction; see [Stacks Project, Lemma 48.14.1](https://stacks.math.columbia.edu/tag/0B4A). All actions and traces needed here can also be checked directly from (11).

**Proposition.** The action and Tate groups are

\[
g\alpha=-\alpha,\qquad g\beta=\beta,
\qquad
\widehat H^0(C_4,P)\simeq R/4R,
\qquad
\widehat H^{-1}(C_4,P)\simeq R/2R.
\tag{12}
\]

The degree-zero generator is \([\beta]\). The integral residue trace is equivariant and satisfies

\[
\operatorname{Res}_D(\alpha)=0,\qquad
\operatorname{Res}_D(\beta)=-1.
\tag{13}
\]

**Proof.** Pullback gives \(g\alpha=-\alpha\) exactly. Moreover,

\[
g\beta-\beta
=\frac{(\lambda^{-1}-\lambda)d\lambda}{1-\lambda^2}
=\frac{d\lambda}{\lambda},
\]

which is regular along \(D\); hence \(g\beta=\beta\) in \(P\). Since \(R\) is torsion-free, the invariant submodule is \(R\beta\), and the norm image is \(4R\beta\). The norm kernel is \(R\alpha\), and the image of \(1-g\) on it is \(2R\alpha\), proving (12).

For a numerator \(a+b\lambda\), the sum of residues of \((a+b\lambda)d\lambda/(1-\lambda^2)\) is \(-b\), as seen from its Laurent coefficient at infinity. This defines the integral finite-divisor trace even when the two points fail to separate integrally. It proves (13). ∎

Thus (13) induces an isomorphism

\[
\widehat H^0(C_4,P)\longrightarrow
\widehat H^0(C_4,R)=R/4R.
\tag{14}
\]

This is a finite additive target with the full required two-primary order. It does not contradict (9): the cross ratio \(q=(1-\lambda^2)^{-1}\) has poles on \(D\), so the trace-two homotopy is not a morphism of a coherent extension retaining these boundary principal parts.

The lost factor can be tracked exactly. Set \(T=R[\lambda,\lambda^{-1}]\), and localize it by \(1-\lambda^2\). The constant class \(1\) has exact order four in \(\widehat H^0(C_4,T)\): the constant coefficient of every norm is a multiple of four. After localization, \(N_4q=2\), so the class of \(2\) dies. In the localization quotient, \([q]\) is a norm cycle whose connecting image is precisely that class of \(2\). The extra two-primary information lies on the collision boundary which the generic localization removed.

## Required OPE comparison

The origin variable now has a finite equivariant pushforward preserving the relative Tate class. The generic four-point open has a stronger obstruction than infinite rank: its additive Tate theory is killed by two under the explicit homotopy (9). Retaining the collision divisor supplies the concrete finite order-four target (11)–(14).

The remaining forward question is whether actual nondegenerate VOA sewing defines a boundary principal-part class in \(P\), or an appropriate extension of \(P\), whose invariant \(\beta\)-coefficient is the critical moment \(n\dim V_n\bmod4\), and whether holomorphicity cancels that class. No such equality is inferred from the residue formulas alone. At three the finite origin pushforward preserves the corresponding relative class, but the finite critical-rank comparison and its vanishing also remain unproved.

In particular, a four-state vacuum contraction with two independently closed pairs may give \((\dim V_h)^2\), rather than \(\dim V_h\). The finite coevaluation in \(M_h\otimes_R M_h^\vee\) is canonical and integral, but identifying the dual factor with \(M_h\) by the normalized invariant form is not an integral isomorphism in general. The available coordinate hull has integral, generically nondegenerate pairings; it does not provide the perfect pairing that would justify such an identification. The order-four target (14) is established independently of this missing OPE-to-rank map.

A nonlinear quadratic refinement of the order-two open theory remains a separate possible route. Either mechanism must use additional VOA data beyond the already constructed generic collision map. No statement in this note proves the universal divisibility or supplies a counterexample.

The continuation constructs the [local nondegenerate coefficient class](nondegenerate-collision-trace.md) with exact value \(n\dim V_n\) and a finite logarithmic extension separating parity from the norm condition. It also gives a [canonical finite four-leg quadratic refinement](quadratic-tate-refinement.md) and a [ring-valued refinement on horizontal open endomorphisms](open-quadratic-trace.md), both retaining the quarter-value of their marked identity. Their identification with the actual global OPE sewing class and its holomorphic cancellation remain unproved.
