# Review of the cubic lattice orbifold

**Verdict: PASS.** The saved [cubic lattice orbifold note](fusion-cubic-lattice-orbifold-2026-10-06.md) correctly constructs the selected even unimodular neighbor, identifies it with the actual type-zero cyclic orbifold, counts its weight-one space as $552$, and identifies its root system as $D_{12}^2$. No mathematical correction is required. The final statement that this example remains framed is also correct.

The separate conjugacy of the original fermion action to the inner lattice action is an explicitly declared input to this note; this review concerns the lattice and orbifold gate after that input. It proves no additional sigma Euler trace identity.

## Neighbor and selected sector

Keep the saved notation $L=D_{24}^+$, $a=(1/3,-1/3)^6\oplus0^{12}$, $L_0=\{x\in L:(a,x)\in\mathbb Z\}$, $b=e_1+e_{13}$, and $c=a+b$. Independently,

\[
3a\in L,\qquad (a,b)=1/3,\qquad [L:L_0]=3,
\]

so $\det L_0=9$. The two integrality conditions are exactly

\[
\frac{(x+ia)^2}{2}\in\mathbb Z
\iff (a,x)\equiv\frac{i}{3}\pmod1,
\qquad i=1,2.
\tag{1}
\]

Their momentum sets are $c+L_0$ and $2c+L_0$. Furthermore, $c^2=4$, $(c,L_0)\subset\mathbb Z$, and $(a,3c)=5$, giving $3c\in L_0$. Since $c\notin L$, its class modulo $L_0$ has exact order three. Hence

\[
L'=L_0+\mathbb Zc
\]

is an even integral lattice of determinant one. All these assertions hold in the full $D_{24}^+$ lattice, including its spinor coset.

An alternative generator is the first shifted root $\nu=a-e_1+e_2$, with $\nu^2=2$. It yields the same neighbor, since

\[
c-\nu=2e_1-e_2+e_{13}\in L_0.
\]

This agrees with the independent lattice certificate in [the shell review](walsh-review-c3-shift-count-2026-10-06.md).

## Twisting convention and actual extension

The saved generator $g=\exp(-2\pi i a(0))$ has exact order three. Its twisted momentum sets are $L+ia$ with integer oscillator increments. The sign agrees with [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/pdf/2104.03098#page=5): their $\exp(2\pi i\alpha(0))$ uses the $\Delta(-\alpha,z)$ twist. Applying that operator to the conformal vector gives the energy shift from $x^2/2$ to $(x-\alpha)^2/2$.

The first shifted integer coset has minimum squared norm $4/3$. Its half-integer coset has lower bound $10/3$, and $L+2a=L-a$ gives the same result in the second sector. Therefore both twisted conformal weights are $2/3$, and the cyclic type is $9(2/3)=0\pmod3$.

In the standard type-zero labeling, $W^{(i,j)}$ has weight $ij/3$ modulo one. For $i=1,2$, multiplication by $i$ is invertible modulo three, so the unique integral-weight eigenspace is $W^{(i,0)}$. Changing the generator to its inverse can exchange sector labels, but does not change either selected subspace. This uses the labeling in [van Ekeren–Möller–Scheithauer, Theorem 5.13 and the type-zero discussion following Theorem 5.16](https://arxiv.org/html/1507.08142#S5). It rules out an additional arbitrary projection on the shifted roots.

All nonvacuum eigenspaces satisfy positivity: twisted ones have weight at least $2/3$; untwisted ones have positive integral weight. Theorem 5.16 therefore constructs the holomorphic cyclic extension with precisely the three $V_{L_0}$-summands displayed in the saved note.

The uniqueness step is valid. Compare two extension structures using fixed nonzero bases of the one-dimensional simple-current intertwiner spaces. Associativity makes the quotient of their multiplication scalars a normalized two-cocycle on $C_3$. Its class vanishes in $H^2(C_3;\mathbb C^\times)$. Explicitly, in the corresponding scalar central extension, choose a lift $u$ of a generator. If $u^3=z\in\mathbb C^\times$, multiply $u$ by a cube root of $z^{-1}$; the resulting order-three lift splits the extension. Rescaling the three module summands therefore identifies the products. Since the even lattice $L'$ already supplies one such structure, the actual cyclic orbifold is $V_{L'}$ as an extension of $V_{L_0}$.

## Independent shell count

Write $a_i=\varepsilon_i/3$ for $i\le12$. The invariant roots are $132$ roots of the form $\pm(\varepsilon_i e_i-\varepsilon_j e_j)$ in the first twelve coordinates and all $264$ roots of $D_{12}$ in the last twelve. No mixed root has integral pairing with $a$. Together with the fixed Heisenberg space, this gives

\[
\dim(V_{L_0})_1=24+132+264=420.
\]

A norm-two vector in $a+D_{24}$ must increase the norm of $a$ by exactly $2/3$. Its complete shell is

\[
a-\varepsilon_i e_i-\varepsilon_j e_j,
\qquad 1\le i<j\le12.
\tag{2}
\]

Each of the two changes costs $1/3$ in squared norm; every other possible change costs too much. All integer shifts in (2) have even coordinate sum. Thus there are exactly $66$ roots, and (1) selects all of them. Negation gives precisely $66$ roots in the other sector. The shifted half-integer cosets contribute none. A positive oscillator increment is at least one, so the lower bound $2/3$ on twisted ground energy excludes additional weight-one states.

Consequently

\[
\dim(V_{L'})_1=420+66+66=552.
\]

The independent shell reviewer also verified these values by an exact dynamic-programming enumeration, tracking the lattice parity and the residue in (1); its finite check is recorded in [the shell review](walsh-review-c3-shift-count-2026-10-06.md). No frozen checker was rerun.

## Root system and frame

Put $f_i=\varepsilon_i e_i$ and $u=\sum_{i=1}^{12}f_i$. The reflection

\[
R(v)=v-\frac{(v,u)}6u
\]

fixes every difference root $f_i-f_j$ and takes $f_i+f_j$ to the negative of (2). The first twelve coordinates therefore contain a reflected $D_{12}$ root system, orthogonal to the unchanged $D_{12}$ on the last twelve coordinates. This identifies the root system directly, rather than inferring it from the dimension alone.

After this orthogonal identification, the root sublattice contains the twenty-four orthogonal norm-four vectors $2e_i$. Each norm-four rank-one factor supplies two Ising vectors, giving a length-forty-eight Ising frame. Thus the saved scope statement is correct: the example is an actual additional $C_3$ orbifold of the original parity extension, but remains within the framed class. The review and this finite lane are complete.
