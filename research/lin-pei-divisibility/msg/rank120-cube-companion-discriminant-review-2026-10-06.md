# Equivariant cube-companion discriminant review

Lacia independently audited only the finite equivariant discriminant isometry in [the proposed cube companion](literature-balanced-cube-companion-2026-10-06.md). The frozen regular splitting and its cube-fixed consequence are reused as established inputs. The actual gluing construction and exact orbifold character comparison belong to the parent review. No old certificate was rerun. The Markdown style skill is applied.

## Verdict

The displayed equivariant isometry

\[
(A_F,-q_F,\tau)\cong
(A_{A_2^{3r}},q_{A_2^{3r}},\text{$r$ regular triples})
\]

is **PASS** under the stated hypotheses. The augmentation, nilpotent matrix argument, and quadratic sign all have the required normalization. The following gives a direct verification without a global regular orthogonal splitting assumption.

## Augmentation

Write $b$ for the integral bilinear form of the even unimodular lattice $B$, so the form of $F=B(3)$ is $3b$. On the fixed submodule the original fixed lattice is $K=J(9)$. Consequently

\[
b|_{B^\tau}=3b_J.
\]

Put $\mathcal R=\mathbb Z_3[C_3]$ and $N=1+\tau+\tau^2$. By the frozen splitting, $B\otimes\mathbb Z_3$ is free of rank $r$ over $\mathcal R$. For any free orbit basis $x_1,\ldots,x_r$, the vectors $k_i=Nx_i$ form a $\mathbb Z_3$-basis of its fixed submodule: the invariant submodule of one regular copy is exactly $\mathbb Z_3N$.

The augmentation of a Hermitian group-Gram entry is

\[
\sum_{a=0}^2b(x_i,\tau^ax_j)
=b(x_i,k_j)
=\frac{b(k_i,k_j)}3
=(b_J)_{ij}.
\]

Here the last matrix is the Gram matrix of $J\otimes\mathbb Z_3$ in the basis corresponding to $k_i$. In a local rather than a global basis its determinant need not be literally one, but its determinant square class is one, which is exactly what is needed. Thus the augmented form modulo three is a nonsingular symmetric form of square determinant.

Over $\mathbb F_3$, diagonalization makes every diagonal coefficient either $1$ or $2$. Square determinant means an even number of coefficients $2$. Each pair can be replaced by $1,1$, since

\[
P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\quad\Longrightarrow\quad
P^{\mathsf T}(2I_2)P=I_2
\quad\text{over }\mathbb F_3.
\]

Therefore the augmentation is isometric to $I_r$. A constant matrix over $\mathbb F_3$ implementing this isometry is invertible over the group ring as well. After that change, the reduced Hermitian group-Gram matrix satisfies $H\equiv I_r\pmod{\mathfrak m}$.

## Nilpotent Hermitian normalization

Let

\[
A=\mathbb F_3[C_3]=\mathbb F_3[\epsilon]/(\epsilon^3),
\qquad \epsilon=z-1,
\qquad\bar z=z^{-1}.
\]

The involution preserves $\mathfrak m=(\epsilon)$; explicitly $\bar\epsilon=-\epsilon+\epsilon^2$. Write $H=I_r+T$, with every entry of $T$ in $\mathfrak m$. Every entry of $T^3$ is a sum of products of three elements of $\mathfrak m$, so

\[
T^3=0.
\]

This assertion holds for arbitrary matrix size and does not require separate commutation assumptions on the entries of $T$. The binomial expansion with the identity matrix then gives

\[
H^3=(I_r+T)^3=I_r+3T+3T^2+T^3=I_r.
\]

In particular $H$ is invertible, with inverse $H^2$. Since $H$ is Hermitian, $H^*=H$. Under the usual congruence convention, the basis change with matrix $H$ therefore gives

\[
H^*HH=H^3=I_r.
\]

Equivalently, if group-Gram entries are defined with the convention linear in the first variable, use row basis changes and obtain $HHH^*=I_r$. These are the same argument; either convention supplies an $A$-linear isometry. It is not necessary to lift this isometry to characteristic zero.

The group-Gram matrix $I_r$ says exactly that the ordinary form $b\bmod3$ is the coefficient pairing on $A^r$. In the orbit basis $1,z,z^2$ of each summand, its ordinary Gram matrix is $I_3$, and multiplication by $z$ is a cyclic permutation. Thus

\[
(B/3B,b\bmod3,\tau)
\cong(\mathbb F_3^{3r},\text{dot product},\text{$r$ three-cycles}).
\]

The passage from the local lattice to $B/3B$ is canonical because $(B\otimes\mathbb Z_3)/3(B\otimes\mathbb Z_3)=B/3B$.

## Quadratic sign

Since $B$ is unimodular, $F^*=\tfrac13B$. The identification $A_F=B/3B$ sends $x\bmod3B$ to $x/3+F$. With $Q_B(x)=b(x,x)/2$,

\[
q_F(x/3+F)=\frac{Q_B(x)}3\pmod{\mathbb Z}.
\]

Because two is invertible modulo three, the reduced bilinear form uniquely determines $Q_B\bmod3$. In the normalized orbit coordinates,

\[
Q_B(x)\equiv\frac12\sum_{i=1}^{3r}x_i^2
\equiv2\sum_{i=1}^{3r}x_i^2\pmod3.
\]

Consequently

\[
-q_F(x)\equiv\frac{\sum_i x_i^2}{3}\pmod{\mathbb Z}.
\]

For $A_2$, the class of $\omega=(2e+f)/3$ has $Q(\omega)=1/3$ and generates its discriminant group. Hence the right side is precisely the discriminant quadratic form of $A_2^{3r}$. The Coxeter element of each $A_2$ acts trivially on this discriminant group, so the proposed order-nine action on an $A_2$ triple induces the same regular three-cycle. Reversing the cycle orientation, if needed for a convention, is achieved by permuting the three coordinates and preserves the dot product and quadratic form.

This establishes the required equivariant anti-isometry. When $r=0$ the statement is the vacuous isometry of zero discriminant groups and all preceding matrix assertions have their usual empty-matrix interpretation.

## Independent check

The focused reviewer `local_trace_integrality` independently passed the same augmentation, nilpotence, Hermitian congruence, and quadratic-sign argument. Its only precision concerned the matrix convention already distinguished above. No mathematical correction to the proposed equivariant isometry is required.
