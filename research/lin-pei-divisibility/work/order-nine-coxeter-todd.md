# Order-nine Coxeter–Todd construction

This note constructs an actual rootless rank-48 lattice with a fixed-point-free type-zero order-nine action, computes its canonical orbifold at the critical weight, and proves the target throughout its diagonal tensor family. It supplies a concrete example for [the rank-48 shell theorem](order-nine-rank48-shell.md), with a different lattice and cube-fixed discriminant from the preceding Leech construction. The full [entry](../ENTRY.md) governs this continuation; the Markdown style skill is applied.

## Result

There is a positive-definite even unimodular rootless lattice $L$ of rank 48 with an isometry $\nu$ satisfying

\[
\chi_\nu=\Phi_3^6\Phi_9^6,
\qquad L^{\nu^3}\cong K_{12},
\qquad N_4(L)=30240.
\tag{1}
\]

Here $K_{12}$ is the Coxeter–Todd lattice, of determinant $3^6$. The standard lift $g$ has exact order nine and type zero. Its actual canonical orbifold $W$ has

\[
W_1=0,\qquad \dim W_2=4176=24\cdot174,
\qquad Z_W=j^2-1488j+163944.
\tag{2}
\]

For every $m\ge1$, the diagonal action on $L^m$ gives an actual canonical orbifold $W_m$ with

\[
(W_m)_1=0,\qquad
24\mid\dim(W_m)_{2m},
\qquad v_3(P_{W_m}(0))\ge4m-2.
\tag{3}
\]

None of these examples has the invariant Gram-unit subspace required by the earlier conformal-projection criterion. No new isomorphism type for $W$ or $W_m$ is asserted.

## Coxeter–Todd input

Put $K=K_{12}$. The [Nebe–Sloane catalogue](https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/K12.html) supplies its rank-12 Gram matrix and a similarity matrix. The accompanying [exact certificate](order_nine_coxeter_todd_check.py) transcribes that Gram matrix and checks

\[
\det K=3^6,\qquad K^*/K\cong\mathbb F_3^6,
\qquad \min K=4,\qquad N_4(K)=756.
\tag{4}
\]

It also constructs an integral isometry $\omega$ with $\omega^2+\omega+1=0$ that acts trivially on $A=K^*/K$. Concretely, in the catalogue's row convention the similarity $S$ has blocks $\left(\begin{smallmatrix}-1&-2\\2&1\end{smallmatrix}\right)$ on coordinate pairs $(1,4),(2,5),(3,6),(7,10),(8,11),(9,12)$, and $\omega=(S-I)/2$. The script uses its transpose for column coordinates and checks the Gram-preservation identity exactly.

Since $\omega$ acts trivially on the discriminant quotient,

\[
(1-\omega)K^*\subseteq K.
\]

Its real determinant is $3^6$, equal to $\det K$, so this inclusion is equality. Moreover $1-\omega$ multiplies squared norms by three. Consequently

\[
\min K^*=4/3,
\qquad \#\{x\in K^*:B(x,x)=4/3\}=756.
\tag{5}
\]

Each discriminant class containing such vectors contains exactly three. The orbit under $\omega$ gives at least three in the same class. For distinct vectors $x,y$ of norm $4/3$ in that class, $x-y\in K$ implies $B(x,y)\le-2/3$. Four such vectors would have a sum of squared norm at most $4(4/3)+12(-2/3)<0$, impossible. Thus the minimal dual vectors occupy exactly 252 classes, three in each. The certificate independently enumerates these classes.

## Glue and action

In the discriminant form $A^4$, take

\[
H=\{(b,a,a+b,a-b):a,b\in A\}.
\tag{6}
\]

Its discriminant norm is zero: the sum of the four quadratic values is $3q(a)+3q(b)=0$ in $\mathbb Q/\mathbb Z$. It has order $|A|^2=3^{12}$, the square root of $|A^4|$, and therefore defines the even unimodular overlattice

\[
L=\{x\in(K^*)^4:x\bmod K^4\in H\}.
\tag{7}
\]

Every nonzero word in (6) has at least three nonzero coordinates, since any two zero coordinates force $a=b=0$. Equations (4)–(5) show that $L$ has minimum four. Its norm-four vectors have either one norm-four coordinate in $K^4$, or three norm-$4/3$ coordinates above a weight-three word of $H$.

The four possible zero-coordinate positions correspond to $a=0$, $b=0$, $a=b$, or $a=-b$. Each choice has 252 suitable nonzero discriminant parameters and $3^3$ shortest lifts. Therefore

\[
N_4(L)=4\cdot756+4\cdot252\cdot3^3
=30240=27\cdot1120.
\tag{8}
\]

Define

\[
\nu(x_1,x_2,x_3,x_4)
=(\omega x_1,\omega x_4,x_2,x_3).
\tag{9}
\]

Since $\omega$ is trivial on $A$, this sends the word in (6) to the word with parameters $(a-b,b)$. Thus it preserves $L$. Its cube is $(1,\omega,\omega,\omega)$, so it has exact order nine and its cube-fixed lattice consists precisely of the first copy of $K$. On that copy its characteristic polynomial is $\Phi_3^6$; on the last three factors the relation $X^3=\omega$ gives $\Phi_9^6$. This proves (1).

The certificate also constructs an actual integral basis for (7) by Hermite normal form, computes its even unimodular Gram matrix, and verifies that (9) becomes an integral Gram-preserving order-nine matrix with the asserted characteristic polynomial. Thus the construction is certified at the level of actual lattices and integral isometries.

## Actual orbifold

Odd-order standard lifts preserve the isometry order, and their powers are standard on their own fixed lattices; the relevant source and exact power convention are [Gemünden–Keller, Theorem 3.3, equation (11), and Corollary 3.4](https://arxiv.org/html/1802.10581v1). Their oscillator formula gives

\[
\rho_{g^j}=20/9\quad((j,9)=1),
\qquad \rho_{g^3}=\rho_{g^6}=2.
\tag{10}
\]

Thus $g$ is type zero and all nonidentity twisted modules are positive. The canonical strongly rational holomorphic orbifold and compatible phase-free traces $T_{ab}$ follow from [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3). We use the normalization

\[
T_{ab}(-1/\tau)=T_{b,-a}(\tau),\quad
T_{ab}(\tau+1)=T_{a,a+b}(\tau),\quad
9Z_W=\sum_{a,b\bmod9}T_{ab}.
\tag{11}
\]

The untwisted invariant weight-one space vanishes because $L$ is rootless and $\nu$ is fixed-point-free. Equation (10) excludes twisted weight-one states. Hence $W_1=0$. The same reasoning applies to every diagonal tensor power. Since $L$ is rootless, its Weyl group is trivial, so this order-nine action also has genuine outer order nine.

## Character

Put

\[
x=(\eta(\tau)/\eta(9\tau))^3,
\qquad z=(\eta(\tau)/\eta(3\tau))^{12}.
\]

The three modular label orbits in (11) have representatives $(0,0),(0,1),(0,3)$. Their functions are

\[
f=T_{00}=j^2-1440j+155520,
\quad X=T_{01}=x^2,
\quad G=T_{03}=z^2+18z+729.
\tag{12}
\]

The first follows from rootlessness and (8); the constant Fourier coefficient is $30240+48+48\cdot49/2=31464$. The second is the fixed-point-free eta-quotient formula. For the third, the lattice trace is $\theta_K\eta(\tau)^6/\eta(3\tau)^{18}$. It is a modular function on $\Gamma_0(3)$ with no finite poles, a pole of order two at infinity, and a finite value at the other cusp. Thus it is a polynomial of degree two in $z$. Its principal part is $q^{-2}-6q^{-1}$; using $z=q^{-1}-12+54q+O(q^2)$ fixes its first two terms as $z^2+18z$. At the other cusp its value is the cube-twisted ground multiplicity

\[
D_h=3^{(18-6)/2}=729,
\]

fixing the constant in (12). The Hauptmodul and cusp normalization are detailed in [the residue note](lattice-order-nine-residue.md#cube-laurent-polynomial).

The untwisted invariant weight-two dimension is therefore

\[
\frac{31464+6\cdot9+2\cdot765}{9}=3672.
\tag{13}
\]

To compute the selected cube ground, let $R$ be the trace of the canonical $g$ action on the complete $g^3$-twisted ground. At its integer weight the cube of that canonical action is one. Its invariant multiplicity is consequently $(729+R+\bar R)/3$.

The primitive function $X=x^2$ equals the primitive twining function of the diagonal Leech-square example. Since $(3,1)$ and $(3,2)$ lie in the primitive modular label orbit, exact covariance (11) identifies their entire trace functions in the two examples. In particular their constant terms give the same $R+\bar R$. The [reviewed Leech-square calculation](lattice-order-nine-leech.md#concrete-central-charge-48-case) has complete cube ground 81 and selected ground 36; therefore

\[
R+\bar R=3\cdot36-81=27.
\]

Each of the two selected cube grounds in the present example has dimension $(729+27)/3=252$. The primitive sectors have no weight-two state by (10). Thus

\[
\dim W_2=3672+2\cdot252=4176.
\]

Together with $W_1=0$, this gives (2). This calculation projects the canonical cube action with its actual phases; it does not divide the complete ground multiplicity by three without computing its traces.

## Tensor family

For the diagonal action on $L^m$, the three orbit representatives are $f^m,X^m,G^m$ by ordinary tensor traces. Exact covariance (11) therefore makes every trace $T_{ab}^m$. The primitive and cube lowest weights become $20m/9$ and $2m$, so this is an actual type-zero positive cyclic orbifold for all $m\ge1$.

At every modular translate of $\rho=(-1+\sqrt{-3})/2$, the [primary-source eta identities and exact certificate](lattice-order-nine-leech.md#elliptic-valuation-and-divisibility) give

\[
x=-9,\ z=-27,
\quad\text{or}\quad
x^3+243x^2+2187x+6561=0,\ z=-243.
\]

The cubic's roots all have three-adic valuation $8/3$. Thus every primitive trace value $X$ has valuation at least four. The other orbit representatives satisfy

\[
f(\rho)=155520,\quad
G(-27)=972,\quad G(-243)=55404,
\]

with valuations five, five, and six. Every one of the 81 seed trace values at $\rho$ therefore has valuation at least four, at every place over three. Averaging their $m$-th powers in (11) proves

\[
v_3(P_{W_m}(0))\ge4m-2.
\]

The character congruence $\dim(W_m)_{2m}\equiv P_{W_m}(0)\pmod{24}$ supplies the factor three, and the [proved factor eight for every actual order-nine lattice orbifold](lattice-order-nine-projection.md#primitive-inserted-trace) completes (3).

## Earlier projection criterion

On $K$, the operator $A_0=\omega-\omega^2$ satisfies $A_0^2=-3$. The equality $(1-\omega)K^*=K$ gives $A_0K^*=K$ and hence

\[
A_0K=3K^*,\qquad B(K,A_0K)\subset3\mathbb Z.
\tag{14}
\]

These identities persist on $K^m$, the primitive $\Phi_3$ lattice of the diagonal action. If a nonzero invariant rational subspace had an integral basis with Gram determinant prime to three, its intersection $N$ with $K^m\otimes\mathbb Z_3$ would be unimodular. Equation (14) would then imply $A_0N\subset3N$, and squaring would give $3N\subset9N$, impossible. Thus no earlier Gram-unit projection witness exists in this family. The new local projector has no such Gram or orthogonality requirement.

## Certificate and review

Run

```sh
uv run research/lin-pei-divisibility/work/order_nine_coxeter_todd_check.py
```

The script pins SymPy 1.14.0 and uses exact rational arithmetic throughout. Its exhaustive rank-12 LDL enumeration visits 5163 recursion nodes and finds precisely zero and 756 norm-four vectors. It checks the dual minimal class distribution, the actual rank-48 HNF construction and isometry, the support-three shell count, the character arithmetic, and the elliptic valuation bounds. The author reran the complete certificate successfully in under one second. The finite computation supplements the modular and phase arguments; it does not replace them.

The independent `borcherds_refinement` reviewer checked the construction, all character and canonical-phase formulas, and the tensor valuation argument before implementing the certificate. The author independently reviewed and reran the script. The reviewer then passed the complete saved note, reopened the primary lift, oscillator, cyclic-extension, and Hauptmodul sources, and checked the selected-ground phase transfer and all internal links. The supervising literature agent independently passed the complete saved note and script, reopened the primary lattice catalogue, and reran the exact certificate successfully. The research lead separately passed the complete note and reran the certificate. Final review status: **PASS**.
