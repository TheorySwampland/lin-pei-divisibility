# Order-nine pure ninth-cyclotomic construction

This note constructs an actual rootless rank-48 lattice with characteristic polynomial $\Phi_9^8$, then uses it to populate the balanced order-nine case with full fixed Gram matrix divisible by nine. The resulting rank-168 canonical orbifold satisfies the target. The construction does not settle that balanced case in general. The full [entry](../ENTRY.md) governs the investigation; the Markdown style skill is applied.

## Result

There is a positive-definite even unimodular rootless lattice $C$ of rank 48 with an isometry $\alpha$ satisfying

\[
\chi_\alpha=\Phi_9^8,
\qquad \min C=4,
\qquad N_4(C)=30240.
\tag{1}
\]

On

\[
L=E_8^9\perp C\perp C,
\tag{2}
\]

let $\nu$ cyclically permute the nine $E_8$ factors and act by $\alpha$ on each copy of $C$. Then

\[
\operatorname{rank}L=168=24\cdot7,
\quad
\chi_\nu=\Phi_1^8\Phi_3^8\Phi_9^{24},
\quad
L^\nu\cong E_8(9).
\tag{3}
\]

Here $E_8(9)$ means that the usual Gram matrix is multiplied by nine. Thus its fixed Gram matrix is $9C_0$ with $C_0$ even unimodular. This is a genuine order-nine action preserving a simple-root system. Its standard lift $g$ is type zero, and its canonical holomorphic orbifold $W$ satisfies

\[
\dim W_7
=30418115583100042944
=24\cdot1267421482629168456.
\tag{4}
\]

At three, every integral commuting endomorphism of $L$ has trace in $3\mathbb Z_3$, and that trace ideal is exactly $3\mathbb Z_3$. Thus the unit-trace criterion does not cover (2), even though $3\nmid7$.

## Pure action on the Coxeter–Todd lattice

Let $K=K_{12}$ have the Gram matrix $G$ in the [Nebe–Sloane catalogue](https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/K12.html). Let $A_1,A_2$ be the first two matrices in its `AUTO` list, in the catalogue's row convention. The [exact certificate](order_nine_pure_ninth_check.py) transcribes these two matrices and forms

\[
B=A_1^3A_2A_1A_2.
\tag{5}
\]

It verifies over the integers that

\[
BGB^{\mathsf T}=G,
\qquad B^6+B^3+I=0,
\qquad \chi_B=\Phi_9^2.
\tag{6}
\]

In column coordinates put $T=B^{\mathsf T}$. Then $T$ is an actual order-nine isometry of $K$ with no $\Phi_1$ or $\Phi_3$ constituent. Equation (6), rather than a numerical eigenvalue approximation or an identification of coordinate conventions, certifies the action.

Use the same underlying rank-48 lattice as in the [Coxeter–Todd construction](order-nine-coxeter-todd.md#glue-and-action). Namely, $A=K^*/K\cong\mathbb F_3^6$, and

\[
H=\{(b,a,a+b,a-b):a,b\in A\},
\qquad
C=\{x\in(K^*)^4:x\bmod K^4\in H\}.
\tag{7}
\]

The earlier complete proof and exact certificate establish that $C$ is even unimodular, rootless, and has the shell count in (1). Briefly, $H$ is maximal isotropic, every nonzero word has at least three nonzero coordinates, and $\min K^*=4/3$. A norm-four count gives $4\cdot756+4\cdot252\cdot27=30240$.

Every common automorphism of $A$ preserves $H$, since its equations are $\mathbb F_3$-linear. Consequently

\[
\alpha=\operatorname{diag}(T,T,T,T)
\tag{8}
\]

preserves $C$, whether or not $T$ acts trivially on $A$. Its rational characteristic polynomial is $\Phi_9^8$. The new certificate also uses the actual HNF basis of (7), checks that (8) becomes integral in that basis, and verifies its Gram-preservation identity and characteristic polynomial exactly. This proves (1).

## Genuine balanced action

The roots of (2) lie exactly in its nine $E_8$ factors. Choosing the same simple-root basis in each factor, the nine-cycle preserves their union. Its permutation of these nine irreducible root components already has order nine, so its image modulo inner automorphisms has exact order nine. The action on the rootless factors introduces no additional root condition.

The permutation representation on $E_8^9$ is eight copies of the regular representation of the cyclic group of order nine. It contributes $(r,s,t)=(8,8,8)$, while the two rootless factors contribute $(0,0,16)$. This gives (3). Its fixed lattice consists of the diagonal vectors $(x,\ldots,x)$ in $E_8^9$, with norm $9B(x,x)$.

For completeness, write $R=\mathbb Z_3$, $\mathcal A=R[C_9]$, and $\mathcal O_9=R[\zeta_9]$. The actual local module is

\[
L\otimes R\cong\mathcal A^8\oplus\mathcal O_9^{16}.
\tag{9}
\]

The second summand is free over the DVR $\mathcal O_9$, since it is torsion free and its rational action is purely $\Phi_9$. The trace of an endomorphism of $\mathcal A$ is nine times its identity coefficient; field traces of $\mathcal O_9$ form $3R$. The trace of a block endomorphism is the sum of its diagonal-block traces. Equation (9) therefore gives

\[
\operatorname{Tr}_R\operatorname{End}_{\mathcal A}(L\otimes R)=3R.
\tag{10}
\]

Requiring self-adjointness gives the same ideal by symmetrization, since two is a unit in $R$. This independently places the example in the balanced trace-divisible residual case of [the local classification](order-nine-fixed-trace.md).

## Actual orbifold and character

Odd-order standard lifts have the same order as the lattice action, and their powers are standard on the corresponding fixed lattices; see [Gemünden–Keller, Theorem 3.3, equation (11), and Corollary 3.4](https://arxiv.org/html/1802.10581v1). For an order-nine profile $(r,s,t)$, the primitive and cube oscillator minima are $(3s+7t)/27$ and $t/3$. In the present example the momentum shift is zero, and

\[
\rho_{g^j}=64/9>7\quad((j,9)=1),
\qquad
\rho_{g^3}=\rho_{g^6}=8>7.
\tag{11}
\]

Since $9\rho_g=64$ is integral, $g$ is type zero. All nonidentity twisted modules have positive lowest weight, so [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) supply its actual strongly rational holomorphic canonical orbifold. Equation (11) excludes every twisted contribution at the critical weight seven. Therefore

\[
W_7=(V_L^g)_7.
\tag{12}
\]

Use $q=e^{2\pi i\tau}$ and characters normalized by $q^{-7}$. The lattice $C$ has

\[
f=Z_{V_C}=j^2-1440j+155520,
\]

as established from its rootlessness and norm-four shell in the earlier construction. Thus the three untwisted trace types are

\[
\begin{aligned}
Z&=T_{00}=j^3f^2,\\
X&=T_{01}=\frac{E_4(9\tau)\eta(3\tau)^{16}}{\eta(9\tau)^{24}},\\
G&=T_{03}=\frac{E_4(3\tau)^3\eta(\tau)^{48}}{\eta(3\tau)^{72}}.
\end{aligned}
\tag{13}
\]

Indeed the nine-cycle gives the $E_8$ character at $9\tau$, and its cube gives three copies at $3\tau$. On each rootless factor, the primitive action gives $\eta(3\tau)^8/\eta(9\tau)^8$ and the cube gives $\eta(\tau)^{24}/\eta(3\tau)^{24}$. The six primitive powers all have trace $X$, and the two nonidentity cube powers have trace $G$.

The exponents of $X$ lie in $-7+3\mathbb Z$, so its constant coefficient is zero. Exact integer expansion of (13) gives

\[
\operatorname{CT}Z=273763040247727612416,
\qquad
\operatorname{CT}G=86387040.
\tag{14}
\]

Combining (12)–(14),

\[
\dim W_7
=\frac{\operatorname{CT}Z+6\operatorname{CT}X+2\operatorname{CT}G}{9}
=30418115583100042944,
\]

which proves (4). Both nonzero coefficients in (14) are divisible by 27.

## Certificate and scope

Run

```sh
uv run research/lin-pei-divisibility/work/order_nine_pure_ninth_check.py
```

The new script treats [the frozen Coxeter–Todd certificate](order_nine_coxeter_todd_check.py) as a read-only dependency for the lattice Gram matrix, exhaustive minimum calculation, and underlying glue construction. It rebuilds the HNF basis, adds the exact action (5) and its integral descent (8), and constructs the full rank-168 Gram matrix and isometry in (2). It checks both integral fixed lattices and independently computes (13)–(14) using truncated integer Euler products. It also checks

\[
\operatorname{CT}(E_2Z)
=261965431524896870400
=108\cdot2425605847452748800,
\tag{15}
\]

which supplies an actual example satisfying the remaining weighted congruence in [the balanced quadratic reduction](order-nine-balanced-quadratic.md). The coefficient calculation uses the classical integral series for $E_2,E_4$ and integer Euler products; no floating-point approximation is involved.

This construction establishes that the full fixed-Gram-nine balanced residual is nonempty even for genuine outer order nine and $3\nmid n$. It supplies a verified example satisfying the conjectured divisibility, not a proof for that residual class and not a counterexample.

The certificate author and the note author independently passed the complete saved proof and code. The supervising literature agent compared both catalogue matrices with the primary source, read the complete note and certificate, independently recomputed the critical coefficients, and reran every certificate successfully. The independent root-action reviewer passed the complete saved note and code, checked the genuine outer order, fixed lattice, local trace ideal, conformal minima, and weighted coefficient, and reran the script successfully. Its independent coefficient checks used both a logarithmic-derivative recurrence and integer Euler products. The final certificate runs took approximately 1.8 seconds. Final review status: **PASS**.
