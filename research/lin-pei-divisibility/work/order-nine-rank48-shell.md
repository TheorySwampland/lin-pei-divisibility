# Order-nine rank-48 shell

This note completes the rootless rank-48 shell criterion from [the order-nine residue theorem](lattice-order-nine-residue.md#rank-48-shell-criterion). It uses the separately proved [local projector lemma](order-nine-local-projector.md). The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied.

## Result

Let $L$ be a positive-definite even unimodular rootless lattice of rank 48. Suppose $\nu\in O(L)$ has characteristic polynomial $\Phi_3^6\Phi_9^6$. Then

\[
\boxed{27\mid N_4(L),}
\tag{1}
\]

where $N_4(L)$ counts vectors of norm four.

Consequently every fixed-point-free type-zero order-nine standard-lift orbifold of a rootless rank-48 lattice satisfies

\[
\boxed{24\mid\dim W_2.}
\tag{2}
\]

The proof does not require the earlier invariant subspace with Gram determinant prime to three. Its key ingredients are the second moments of two actual lattice shells and an integral three-adic projector commuting with $\nu$.

## Fixed lattice

Put $F=L^{\nu^3}$, which has rank 12 and is rootless, and write $\det F=3^a$. Primitivity and unimodularity identify the orthogonal projection of $L$ onto $F\otimes\mathbb Q$ with $F^*$. For $x$ in that projection,

\[
3x=(1+\nu^3+\nu^6)y\in F
\]

for a lift $y\in L$. Thus $3F^*\subseteq F$, so $F^*/F$ is three-elementary and $a\le12$.

The integer $a$ is even. One direct check uses $A=\nu-\nu^2$ on $F$: it is skew-adjoint, satisfies $A^2=-3$, and has determinant $3^6$. In an integral basis with Gram matrix $G$, the matrix $GA$ is skew-symmetric, so

\[
3^{a+6}=\det(GA)
\]

is the square of its integral Pfaffian.

The lattice $F$ has level three. Indeed, for $x\in F^*$, $3B(x,x)$ is an integer since $3x\in F$, and its triple is even since $F$ is even. Hence $3B(x,x)\in2\mathbb Z$. In particular

\[
F'=\sqrt3F^*
\]

is even integral.

The [reviewed cube-character calculation](lattice-order-nine-residue.md#rank-48-shell-criterion) gives

\[
N_F:=N_4(F)=27+D_h,
\qquad D_h=3^{(18-a)/2}.
\tag{3}
\]

For completeness, the standard lift is automatically type zero here: its primitive lowest weight is $20/9$, and nine times this number is integral. The cube lowest weight is two, and its zero-momentum multiplicity is $D_h$. With $z=(\eta(\tau)/\eta(3\tau))^{12}=q^{-1}-12+54q+O(q^2)$, the cube-twining function is a polynomial

\[
Q(z)=z^2+18z+N_F-27.
\]

Its value at the Fricke cusp is the cube ground multiplicity, so $N_F-27=D_h$. Since $a\le12$ and is even, (3) gives $27\mid N_F$.

## Second moment

For an even lattice $M$ and a degree-two homogeneous harmonic polynomial $h$ on its real span, write

\[
\Theta_{M,h}(\tau)=\sum_{x\in M}h(x)q^{B(x,x)/2}.
\]

The harmonic theta transformation law and its cuspidality are [Müller, Theorem 1.6.2, printed page 37](https://mkhmueller.de/thesis_mmueller.pdf#page=37). For the level-three scalar form, [Assing, Theorem 3.0.14, printed page 92](https://www.math.uni-bonn.de/people/assing/lectures/modular_forms.pdf#page=92) gives weight $\operatorname{rank}(M)/2+2$ and character $\bigl(\frac{(-1)^{\operatorname{rank}(M)/2}\det M}{\cdot}\bigr)$.

For $L$, the weighted theta is in $S_{26}(\mathrm{SL}_2(\mathbb Z))$. This space is spanned by $\Delta E_{14}$, whose leading coefficient is $q$. Rootlessness makes the $q$ coefficient of $\Theta_{L,h}$ zero, so the weighted theta vanishes.

For $F$, the weighted theta has weight eight on $\Gamma_0(3)$ and trivial character because $a$ is even. Its order at infinity is at least two. Let $W_3=\left(\begin{smallmatrix}0&-1\\3&0\end{smallmatrix}\right)$, with determinant-normalized weight-eight slash action. Poisson summation gives

\[
\Theta_{F,h}|_8W_3
=-3^{4-a/2}\Theta_{F^*,h}(3\tau)
=-3^{3-a/2}\Theta_{F',h}(\tau).
\tag{4}
\]

The second equality uses $h(\sqrt3x)=3h(x)$. Since $F'$ is even integral and $h(0)=0$, the right side has integer Fourier exponents and order at least one. These are the normalized orders at the two cusps of $\Gamma_0(3)$. A nonzero weight-eight modular form has total zero order $8[\mathrm{SL}_2(\mathbb Z):\Gamma_0(3)]/12=8/3$. The two cusp orders would already sum to at least three. Therefore $\Theta_{F,h}=0$.

Both norm-four shells are consequently spherical two-designs. With $x\otimes x$ denoting the operator $y\mapsto B(x,y)x$, their exact second moments are

\[
\sum_{x\in L,\,B(x,x)=4}x\otimes x
=\frac{N_4(L)}{12}I,
\qquad
\sum_{x\in F,\,B(x,x)=4}x\otimes x
=\frac{N_F}{3}p_F,
\tag{5}
\]

where $p_F$ is orthogonal projection onto $F\otimes\mathbb Q$. These identities have rational coefficients and may therefore be extended to $\mathbb Q_3$.

## Orbit contraction

Apply the [local projector lemma](order-nine-local-projector.md#result) to $L\otimes\mathbb Z_3$. It gives an integral commuting idempotent $P$ with

\[
\operatorname{Tr}P=r\in\{2,8\},
\qquad \operatorname{Tr}(P|_{F\otimes\mathbb Q_3})=2.
\tag{6}
\]

For every lattice vector $x$, the scalar $B(x,Px)$ belongs to $\mathbb Z_3$. Because $P$ commutes with the isometry $\nu$, this scalar is constant on a $\nu$ orbit. Every vector in the norm-four shell outside $F$ has an orbit of length nine: an orbit of proper nontrivial length would have length three and lie in $F$. Thus

\[
\sum_{x\in L,\,B(x,x)=4}B(x,Px)
-\sum_{x\in F,\,B(x,x)=4}B(x,Px)
\in9\mathbb Z_3.
\]

Contracting (5) with $P$ now gives

\[
\frac{rN_4(L)}{12}-\frac{2N_F}{3}\in9\mathbb Z_3.
\tag{7}
\]

Self-adjointness of $P$ is unnecessary: $\operatorname{Tr}(P(x\otimes x))=B(x,Px)$ for every linear $P$. Equation (3) makes the second term of (7) divisible by nine. Since $r$ is a three-adic unit, (7) implies $N_4(L)/12\in9\mathbb Z_3$, which is precisely (1).

## Orbifold consequence

For a rootless rank-48 lattice with a fixed-point-free type-zero order-nine isometry, write $\chi_\nu=\Phi_3^s\Phi_9^t$. Then $s+3t=24$, $t>0$, and type zero forces $3\mid t$. Hence $t=3$ or $6$.

The case $t=3$ lies in the [proved discriminant-gluing range](order-nine-discriminant-gluing.md). In the case $t=6$, one has $s=6$ and the residue theorem identifies the missing factor with

\[
24\mid\dim W_2\quad\Longleftrightarrow\quad27\mid N_4(L).
\]

Equation (1) completes this case. This proof concerns actual lattice isometries and canonical orbifolds; no formal character or local auxiliary lattice is used as an existence claim.

## Review

The second-moment argument and the fixed-lattice Fricke normalization were checked independently by `cutoff_scope_check` and `orbit_moment`. The local-projector proof received separate algebraic reviews. Both the author and the supervising literature agent independently checked the moment contraction. The complete saved note passed independent review by `cutoff_scope_check` and the supervising literature agent, including the level and Pfaffian arguments, both cusp orders and the exact Fricke factor, the non-self-adjoint contraction, and the two possible type-zero profiles. The primary harmonic-theta sources were reopened in that review. Final review status: **PASS**.
