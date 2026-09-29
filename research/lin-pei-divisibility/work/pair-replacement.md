# Actual pair replacement

The [entry](../ENTRY.md), [problem](../input/problem.md), [local support theorem](local-support-reduction.md), [character stabilizer](character-stabilizer.md), and Markdown skill were read for this investigation. The primary input is [Lam–Shimakura, §5](https://arxiv.org/html/1010.5303). This note concerns actual subVOAs and their full branching, beyond pointwise character symmetries.

## Result

Write $U_8=V_{\sqrt2E_8}^+$ and $U_{16}=V_{\sqrt2D_{16}^+}^+$. Let $V=\mathfrak V(L)$ be a mixed holomorphic extension and choose one block of each kind. Put $A=A_8\perp A_{16}$ and let $B$ be the sum of the other module spaces.

* If $L$ has zero intersection with every individual block, the chosen pair cannot supply a holomorphic central-charge-24 factor with its original conformal vector and commuting with the remaining original tensor subVOA.
* If $L\cap A=0$, the chosen pair cannot be replaced by a conformal $U_8^{\otimes3}$ while retaining the other original tensor factors. In particular, even $U_8\otimes U_{16}$ itself contains no full subVOA isomorphic to $U_8^{\otimes3}$.
* There are actual mixed extensions at $(n,M,N)=(3,3,3)$ with $V_1=0$ and with zero intersection with every one- or two-block support. An explicit maximal singular label is given below.

These are obstructions to this local replacement mechanism, not to divisibility. Replacements involving three or more blocks, changing the external conformal decomposition, and replacements using a nonzero nonmaximal pair subspace remain open.

## Exact supported subVOA

Let $\dim L=d$, and set

\[
T=L\cap A,\qquad R=L\cap B,\qquad t=\dim T.
\]

The commutant in $V$ of the original tensor subVOA on $B$ is exactly

\[
W_T=\bigoplus_{a\in T}M_a,
\tag{1}
\]

with the original pair conformal vector. Indeed, all nonvacuum modules of every original block have strictly positive lowest weight. External conformal weight zero therefore occurs precisely in the external vacuum's one-dimensional lowest space. Formula (1) follows directly from the multiplicity-one decomposition of $V$.

Orthogonality and $L=L^\perp$ give

\[
\pi_A(L)=T^\perp_A,\qquad
\pi_B(L)=R^\perp_B,\qquad
\dim R=d-28+t.
\tag{2}
\]

The quotient $L/(T\oplus R)$ is the graph of an isometry

\[
\varphi:T^\perp/T\longrightarrow R^\perp/R,
\qquad \dim(T^\perp/T)=28-2t.
\tag{3}
\]

There is no unspecified branching multiplicity. The actual decomposition over the two supported extension VOAs is

\[
V=\bigoplus_{[a]\in T^\perp/T}
W_{T,[a]}\otimes W_{R,\varphi([a])},
\quad
W_{T,[a]}=\bigoplus_{u\in a+T}M_u,
\tag{4}
\]

and similarly for $R$. These are the induced irreducible modules in [van Ekeren–Möller–Scheithauer, Theorem 4.2 and its proof](https://arxiv.org/html/1507.08142). Each indicated tensor module and each original module occurs once.

In particular, $W_T$ is holomorphic exactly when $t=14$. If $L$ has no individual local intersection, both coordinate projections of $T$ are injective, so

\[
t\le\min(10,18)=10.
\tag{5}
\]

Thus $W_T$ is not holomorphic. Nor can it contain another holomorphic full subVOA $H$: rationality and holomorphicity of $H$ make $W_T$ a direct sum of ordinary copies of $H$, while the one-dimensional weight-zero space forces precisely one copy. That would give $W_T=H$, a contradiction.

The bound $\dim\rho_{16}(S\cap A_{16})\ge4$ in Lam–Shimakura Lemma 5.6 applies to a maximal singular $S$ inside the 28-dimensional pair. For global $L$, the generally nonmaximal $T$ has only the lower bound $t\ge28-d$, which can be zero. Extending $T$ abstractly to a pair Lagrangian constructs a different VOA. It does not add those modules to (1) or preserve the branching (4).

## No replacement for the empty pair

**Proposition.** The VOA $U_8\otimes U_{16}$ contains no full subVOA isomorphic to $U_8^{\otimes3}$.

Suppose such an embedding exists, and abbreviate $U=U_8^{\otimes3}$ and $W=U_8\otimes U_{16}$. Both are strongly rational and self-contragredient. Rationality of $U$ and the finite-dimensional graded pieces of $W$ give a finite decomposition $W=\bigoplus_a m_aM_a$ into ordinary irreducible $U$-modules. Its vacuum multiplicity is one, since $W_0=\mathbb C\mathbf1$.

The fusion groups of $U$ and $W$ have orders $2^{30}$ and $2^{28}$. All their nonvacuum modules have strictly positive lowest weight. Therefore their modular $S$-matrices satisfy $S^U_{a0}=2^{-15}$ and $S^W_{00}=2^{-14}$ by [van Ekeren–Möller–Scheithauer, Proposition 3.2](https://arxiv.org/html/1507.08142). Applying the modular transformation and retaining the unique lowest-weight vacuum term gives

\[
\lim_{y\downarrow0}\frac{\operatorname{ch}W(iy)}{\operatorname{ch}U(iy)}=2,
\qquad
\lim_{y\downarrow0}\frac{\operatorname{ch}M_a(iy)}{\operatorname{ch}U(iy)}=1.
\]

Consequently $\sum_a m_a=2$, so $W=U\oplus M_k$ with one nonvacuum label $k$. Every label of $A_8^3$ has order two, and integer grading makes $k$ singular. Thus the hypothesized inclusion is precisely an extension by the line $K=\langle k\rangle$, with no assumed multiplicity theorem or choice of extension phases.

The vacuum weight-two dimensions are

\[
\dim(U_8)_2=\binom92+240/2=156,
\qquad
\dim(U_{16})_2=\binom{17}2+480/2=376.
\tag{6}
\]

The oscillator contributions and paired norm-four lattice vectors give these counts. Both VOAs have zero weight-one space. Thus the one nonvacuum module indexed by the generator $k$ of $K$ must add exactly $532-468=64$ states at weight two and none at weight one. A nonzero singular $U_8$ label has lowest weight one and ground dimension eight; a nonsingular label has lowest weight one-half and ground dimension one. The only possibility is, after permuting the three coordinates,

\[
k=(s_1,s_2,0),\qquad s_1,s_2\ne0,
\quad q(s_1)=q(s_2)=0.
\tag{7}
\]

Indeed the other weight-two pattern is $(s,a,b)$ with two nonsingular labels, whose ground dimension is eight. A three-singular pattern starts at weight three, while every lower integral pattern would introduce weight-one states.

Now use a fusion-and-character invariant: take all irreducible modules of lowest weight one-half as vertices, and join two vertices when their fusion product also has lowest weight one-half.

For $U_8\otimes U_{16}$, this graph has exactly two connected components of sizes 496 and 480. The first is the nonsingular-vector graph of $A_8$; the second is the four-fold independent blowup of the triangular graph on the two-element subsets of a sixteen-element set. Their connectivity was proved in the [full character stabilizer note](character-stabilizer.md), using the actual module table. No edge connects different tensor factors.

For the extension by (7), irreducible modules are labeled by $K^\perp/K$, and a coset has lowest weight one-half exactly when it contains a label with one nonsingular coordinate and the other two zero. This partitions its vertices into three nonempty sets:

\[
\begin{aligned}
C_1&=\{[(a,0,0)]:q(a)=1,\ b(a,s_1)=0\},& |C_1|&=240,\\
C_2&=\{[(0,a,0)]:q(a)=1,\ b(a,s_2)=0\},& |C_2|&=240,\\
C_3&=\{[(0,0,a)]:q(a)=1\},& |C_3|&=496.
\end{aligned}
\tag{8}
\]

No two representatives in this list differ by $k$. There are no edges between distinct $C_i$: their sum, with or without adding $k$, has at least two nonzero coordinates, hence cannot have weight one-half. Thus this graph has at least three connected components. This contradicts the invariant graph of $U_8\otimes U_{16}$ and proves the proposition.

When $T=0$, equation (1) identifies the full external commutant with $U_8\otimes U_{16}$ itself. The proposition therefore rules out replacing the selected pair by $U_8^{\otimes3}$ even if the new copy is unrelated to the original module-label coordinates. This goes beyond the earlier classification of orthogonal maps preserving individual product characters.

## Actual extension with no supported pair

Choose hyperbolic coordinates for the six module spaces, with half-dimensions

\[
(r_1,\ldots,r_6)=(5,5,5,9,9,9),
\qquad q(x,y)=x\cdot y,\quad x,y\in\mathbb F_2^{42}.
\]

Partition the coordinate positions consecutively into blocks of these sizes. Let $A$ be the symmetric circulant matrix on $\mathbb Z/42\mathbb Z$ whose adjacency offsets are $\pm S$, where

\[
S=\{1,2,3,5,7,8,11,12,13,14,15,19,20\}.
\tag{9}
\]

Its diagonal is zero. Hence

\[
L_A=\{(x,Ax):x\in\mathbb F_2^{42}\}
\tag{10}
\]

is a 42-dimensional totally singular subspace of the 84-dimensional mixed module space, and therefore defines an actual strongly rational holomorphic VOA of central charge 72.

For a union $I$ of one or two coordinate blocks, a vector in (10) is supported on $I$ precisely when $x$ is supported on $I$ and

\[
A_{I^c,I}x_I=0.
\]

The exact script below verifies full column rank of all twenty-one such rectangular matrices: six single-block choices and fifteen two-block choices. It follows that $L_A$ has zero intersection with every one- or two-block support, and in particular has surjective projection onto every single local module space.

Every nonvacuum summand then has at least three nonvacuum tensor coordinates. Since each coordinate has lowest weight at least one-half and the total weight is integral, the total lowest weight is at least two. The vacuum tensor summand also has no weight-one states. Thus the actual extension in (10) satisfies $V_1=0$.

This is a consistent instance of the remaining support geometry, with no assertion about its critical dimension or about alternate global presentations. It prevents a universal pair-replacement induction from starting merely by a dimension count, even after imposing the absence of weight-one currents.

## Verification

Run

```sh
uv run research/lin-pei-divisibility/work/pair_replacement_check.py
```

The exact check verifies the module graph obstruction, the exhaustive lowest-weight patterns used in (7), and all one- and two-block ranks for the explicit circulant construction. The induced branching and the exclusion of a conformal embedding are proved above; the finite check does not replace those arguments.

The `integration_framed_check` agent independently passed the conformal nonembedding, exact commutant, induced branching, and holomorphic-factor obstruction, and ran the exact script successfully. It proposed the target-specific character-asymptotic argument now used to establish the two-term restriction, checked the primary modular and induced-module formulas, and passed the revised proof on final readback. No unitary embedding assumption is used.

The route lead independently audited the circulant construction using separate dense Gaussian elimination over $\mathbb F_2$, without importing this script's rank routine. All twenty-one complementary matrices had full column rank, with sizes five or nine for one block and ten, fourteen, or eighteen for a pair. The direct local projection ranks were also checked to be ten or eighteen. The symmetry, zero diagonal, actual maximality, and conclusion $V_1=0$ passed that review. The research lead read the assembled note and accepted its arguments.
