# Order-three shift shell review

**Verdict: PASS for total weight-one dimension $552$ and selected root system $D_{12}\oplus D_{12}$. The shifted shell count is $66$ in each nontrivial sector, not $144$.** Both twisted modules have lowest conformal weight $2/3$. All shifted norm-two vectors belong to the selected integral-weight component; the twisted ground vectors do not.

This is an independent finite count and grading review. The supervising lane retains the full actual-VOA existence and inner-orbifold identification gate. No frozen note or checker was changed.

## Lattice and minimum

Let

\[
D_{24}=\{z\in\mathbb Z^{24}:\textstyle\sum_i z_i\equiv0\pmod2\},
\quad h=(1/2)^{24},
\quad L=D_{24}\cup(h+D_{24}).
\]

Write $s_i=(-1)^{i+1}$ for $1\leq i\leq12$, and set $a_i=s_i/3$ there and $a_i=0$ for $i>12$. Then $3a\in D_{24}$, $a\notin L$, and $a^2=4/3$. The associated inner automorphism has exact order three: for example its pairing with $e_1+e_{13}\in L$ is $1/3$.

In $a+D_{24}$, the coordinatewise minimum is attained uniquely by $a$ itself, with norm $4/3$. Changing a first-block coordinate to its next closest value replaces $s_i/3$ by $-2s_i/3$ and increases squared norm by $1/3$. Any nonzero change in the last twelve integer coordinates adds at least one. Larger first-block changes also exceed the available increase $2/3$ for a norm-two vector.

In $a+h+D_{24}$, the first twelve coordinates have absolute value at least $1/6$, and the last twelve have absolute value at least $1/2$. Thus every vector has norm at least

\[
12(1/6)^2+12(1/2)^2=10/3>2.
\]

This bound is attained: use the nearest first-block coordinates and an even number of negative half-coordinates in the last block. There are $2^{11}=2048$ minima in this spinor component. In particular it contributes no norm-two vector and does not change the overall minimum.

Since $2a+L=-a+L$, negation proves the same minimum and shell counts in the second sector. The full twisted minimum has multiplicity one in each sector, so

\[
\rho_1=\rho_2=\frac12\cdot\frac43=\frac23.
\]

The cyclic type is $3^2\rho_1=6\equiv0\pmod3$.

## Shifted root count

A norm-two vector in $a+D_{24}$ must change exactly two of the first twelve coordinates. Hence the complete shell is

\[
r_{ij}=a-s_i e_i-s_j e_j,
\qquad 1\leq i<j\leq12.
\tag{1}
\]

The integral shift has two odd entries and therefore lies in $D_{24}$. All $\binom{12}{2}=66$ choices occur. There is one vector per unordered pair; its negative belongs to the other shifted coset, not to this one. The norm-two shell of $2a+L$ is exactly $\{-r_{ij}\}$ and also has size $66$.

Inner twisting leaves the Heisenberg oscillator increments integral. Since the minimum is $2/3$, no oscillator above a lower momentum state can create an additional weight-one vector. Each norm-two momentum gives exactly one such vector. Thus the entire weight-one contribution of each twisted module is $66$ before checking the selected component.

## Actual grading selection

For type zero, the cyclic labeling can be chosen with conformal weights $ij/3$ modulo one on $W^{(i,j)}$, and the orbifold uses $\bigoplus_iW^{(i,0)}$. Consequently, in either nonzero order-three sector, the selected component is exactly the integral-weight subspace. This is the grading convention of [van Ekeren–Möller–Scheithauer, Theorem 5.13 and the type-zero specialization following Theorem 5.16](https://arxiv.org/html/1507.08142#S5).

At the momentum level, label the nontrivial cosets by $ia+L$, $i=1,2$. Depending on the sign convention for twisted modules, this may interchange the names of the generator and its inverse; the following integral-weight selection is unchanged. For $x\in L$,

\[
\frac12\|ia+x\|^2
\equiv i(a,x)+\frac{2i^2}{3}\pmod1.
\]

Since $3(a,x)\in\mathbb Z$, the selected condition is precisely

\[
(a,x)\equiv\frac{i}{3}\pmod1.
\tag{2}
\]

For (1), $x=-s_i e_i-s_j e_j$ has $(a,x)=-2/3\equiv1/3$, so every one of the sixty-six first-sector roots is selected. In the second sector, write

\[
-r_{ij}=2a+x',\qquad x'=-3a+s_i e_i+s_j e_j.
\]

Then $(a,x')=-4+2/3=-10/3\equiv2/3$, so every second-sector root is selected as well.

The first ground vector has $x=0$ and the second has $x=-3a$. Both fail (2), in agreement with their nonintegral weight $2/3$. In the standard type-zero sector labeling their ground spaces lie in $W^{(1,2)}$ and $W^{(2,1)}$, while all the weight-one vectors lie in $W^{(1,0)}$ and $W^{(2,0)}$. There is no further projection reducing the sixty-six counts.

## Fixed contribution

All twenty-four Heisenberg generators are fixed. The roots of $L$ are the $D_{24}$ roots $\pm e_i\pm e_j$; the spinor coset has minimum norm six. The invariant roots are exactly

* The $4\binom{12}{2}=264$ roots supported on the last twelve coordinates.
* The $2\binom{12}{2}=132$ roots $s_i e_i-s_j e_j$ and their negatives, supported on the first twelve coordinates.

No root joining the two blocks is invariant, because its pairing with $a$ is $\pm1/3$. Thus

\[
\dim(V_L^g)_1=24+264+132=420,
\qquad
\dim(V_L^{\mathrm{orb}})_1=420+66+66=552.
\tag{3}
\]

The fixed root system is $A_{11}\oplus D_{12}$; its rank is twenty-three, with one extra Cartan direction before the twisted roots are added.

## Root system and selected lattice

Put $f_i=s_i e_i$ for $1\leq i\leq12$ and $J=\sum_i f_i$, so $a=J/3$. On their twelve-dimensional span consider the orthogonal reflection

\[
R(v)=v-\frac{(v,J)}6J.
\]

It fixes every $f_i-f_j$ and sends

\[
f_i+f_j\longmapsto f_i+f_j-J/3=-r_{ij}.
\]

Therefore the 132 fixed roots in the first block together with the 132 selected shifted roots form precisely $R(D_{12})$. They are orthogonal to the unchanged $D_{12}$ in the last block. This proves the claimed root system directly; dimension $552$ alone is not being used to identify it.

There is also a finite lattice certificate. Let $L_0=\{x\in L:(a,x)\in\mathbb Z\}$, an index-three sublattice, and take any $r=r_{ij}$ from (1). Then $r^2=2$, $(r,L_0)\subseteq\mathbb Z$, and $3r\in L_0$. The selected momentum set from (2) is exactly

\[
L'=L_0+\mathbb Zr.
\]

It is even, has index three over $L_0$, and has determinant $9/3^2=1$. Thus it is an even unimodular rank-twenty-four lattice with the root system just identified, i.e. the Niemeier lattice of type $D_{12}^2$. This supplies the finite target for the parent's inner-orbifold VOA identification.

## Exact check

A focused `uv run` dynamic-programming count used coordinates scaled by six, tracked the parity condition on $D_{24}$ and the residue $3(a,x)\bmod3$, and counted squared norms through $10/3$. For both shifts it returned: integer component minimum $4/3$ with multiplicity one; spinor component minimum $10/3$ with multiplicity 2048; sixty-six norm-two vectors, all satisfying (2). A separate enumeration of the 1104 original roots found 396 invariant roots. These values agree with the exact argument and with (3). No unrelated checker was rerun.
