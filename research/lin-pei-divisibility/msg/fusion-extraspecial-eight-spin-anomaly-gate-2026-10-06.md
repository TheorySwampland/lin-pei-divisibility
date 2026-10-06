# Eight-dimensional extraspecial Spin and anomaly gate

This bounded calculation addresses only the actual Spin/GSO action and its full bosonic quotient anomaly in [the eight-dimensional extraspecial prospect](root-extraspecial-eight-next-2026-10-06.md). The exact integral order of $p_1(R)$ is a separate topological gate. No holomorphic extension, mixed trace, sigma comparison, or current-algebra calculation is claimed here.

Let $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $Z=\operatorname{diag}(1,-1)$ act in the three tensor positions of

\[
R=(\mathbb R^2)^{\otimes3}.
\]

They generate the extraspecial group $G=2_+^{1+6}$ of order $128$, with central parity $t=-I_8$. We use $6n$ copies of $R$, where $n\ge1$, so the total real rank is $48n$.

## Result

There is a canonical actual Spin lift, and exactly $64$ Spin lifts in total. All send $t$ to the positive volume element. They give faithful actual actions of

\[
A=G/\langle t\rangle\cong C_2^6
\]

on $V_{D_{24n}^+}$. Index these lifts by $\ell\in A^*$, with $\ell=0$ the canonical lift.

In coordinates $v=(x_1,z_1,x_2,z_2,x_3,z_3)$, put

\[
q(v)=x_1z_1+x_2z_2+x_3z_3.
\]

The full anomaly is determined by the cyclic-type function

\[
T_\ell(v)=\bigl(n+\ell(v)\bigr)q(v).
\tag{1}
\]

Restriction to all $63$ nontrivial cyclic subgroups is injective on $H^3(A,U(1))\cong H^4(BA;\mathbb Z)$. The quotient anomaly vanishes exactly when $n$ is even and $\ell=0$. In particular, for $n\equiv2\pmod4$, the canonical actual bosonic quotient passes this anomaly gate, independently of the still separate String obstruction.

## Finite action

Every group element has a unique expression $t^eX^xZ^z$, where $e\in\mathbb F_2$ and $x,z\in\mathbb F_2^3$. The tensor Pauli matrices with distinct labels are linearly independent, so these $128$ matrices are distinct. Their relations give

\[
(X^xZ^z)^2=t^{x\cdot z},
\qquad
[X^xZ^z,X^{x'}Z^{z'}]
=t^{x\cdot z'+z\cdot x'}.
\tag{2}
\]

The commutator form is nondegenerate, so the center and commutator subgroup are both $\langle t\rangle$. In particular, the only scalar matrices in the representation are $1,t$.

Each $X_i$ and $Z_i$ has four negative eigenvalues and determinant one. Hence this is a faithful orthogonal representation into $SO(8)$. Every noncentral element has real trace zero, because a nonidentity Pauli factor has trace zero. If $q(v)=0$ and $v\ne0$, either lift has four eigenvalues $+1$ and four eigenvalues $-1$. If $q(v)=1$, it squares to $-I_8$, and its complexification has four eigenvalues $i$ and four eigenvalues $-i$.

There are $28$ labels with $q=1$ and $35$ nonzero labels with $q=0$. Indeed, summing $(-1)^q$ over the six-space gives $2^3=8$, so the numbers of zeros and ones are $36$ and $28$ respectively.

## Canonical lift and parity

Pair the real copies as $3n$ copies of the complexification $R_{\mathbb C}$. Its complex determinant is one, since $R$ is oriented. Thus

\[
G\longrightarrow SU(24n)\longrightarrow\operatorname{Spin}(48n)
\tag{3}
\]

gives an actual homomorphic Spin lift of the required representation. The complex orientation agrees with the product real orientation: interleaving the two real eight-dimensional copies has sign $(-1)^{8\cdot7/2}=+1$.

Equivalently, repeating the vector representation an even number $6n$ of times gives a homomorphism $SO(8)\to\operatorname{Spin}(48n)$. The diagonal map from $\operatorname{Spin}(8)$ sends its covering kernel to $(-1)^{6n}=1$, so descends to $SO(8)$. Connectedness identifies this lift with (3), and fixes the canonical choice without a finite-group character ambiguity.

On the $24n$ complex coordinates, $t$ is $-I$. Its special-unitary Spin endpoint differs from the positive real volume by $(-1)^{12n}=1$. Thus the canonical lift sends $t$ to the positive volume $\omega_{48n}$.

Any other Spin lift of the fixed orthogonal representation differs by a homomorphism $G\to C_2$. By (2), these are exactly the $64$ characters of $A$. Every such character kills $t\in[G,G]$, so all $64$ lifts have the same positive parity normalization. Denote them by $s_\ell(g)=(-1)^{\ell(\bar g)}s_0(g)$.

## Actual GSO quotient

Put $N=24n$ and $L=D_N^+$. In the positive GSO extension

\[
V=F_{\mathrm{even}}\oplus S^+\cong V_L,
\]

the positive volume acts trivially, and the scalar Spin element $-1$ acts by the quantum involution $\tau$, equal to $+1$ on the even fermion summand and $-1$ on its spinor extension. The Spin-action kernel is $\{1,\omega_{48n}\}$. Consequently each $s_\ell$ gives an actual action

\[
q_\ell:A\longrightarrow\operatorname{Aut}(V),
\qquad
q_\ell(v)=\tau^{\ell(v)}q_0(v).
\tag{4}
\]

The automorphisms commute on the whole VOA because their Spin commutators lie in the killed parity subgroup. Their squares are one because every element upstairs squares to either $1$ or $t$. The quotient action is faithful: any noncentral orthogonal matrix acts nontrivially on the adjoint current algebra. Equivalently, an element in the Spin kernel of the VOA action projects to a scalar orthogonal matrix, whose preimage in $G$ is only $1,t$.

## Actual cyclic minimum

The following diagonal charts come from the actual special-unitary lift (3). An integer coordinate shift $e_j$ implements $\tau$ on $V_L$, independently of $j$. The Li module for a shift $u$ has physical momenta $L+u$ and conformal weights $\|p\|^2/2$ plus nonnegative integral oscillator energy. The positive-shift convention initially describes the inverse twist; all the quotient actions here are involutions and $2u\in L$, so it is the same actual twisted module, with $L+u=L-u$.

### Anisotropic label

For $q(v)=1$, the complex representation in (3) has $12n$ eigenvalues $i$ and $12n$ eigenvalues $-i$. Diagonalization inside $SU(N)$ therefore gives the exact canonical shift

\[
a=\tfrac14(1^{12n},-1^{12n}).
\]

The opposite-angle path is traceless and has no additional Spin sign. Reversing the $12n$ negative coordinates is an even signed Weyl transformation preserving $D_N^+$, and conjugates this action to the canonical all-positive quartic branch. In particular, this is the canonical branch for every anisotropic label, not a separately chosen cyclic lift.

Writing $\delta=\ell(v)$, its actual parameter is $a+\delta e_j$. The [frozen quartic minimum calculation](../work/quartic-fermion-sigma-comparison.md) with parameter $3n$ gives

\[
\rho_\ell(v)=\frac{3n+\delta}{4},
\qquad
\operatorname{type}_\ell(v)=n+\delta\pmod2.
\tag{5}
\]

Here $\delta$ is represented by $0$ or $1$. One may choose $j$ in the positive-quarter block; changing $j$ changes the shift by an element of $D_N$, so does not change the module or its minimum. Also $2a\in L$: it is the all-positive spinor vector plus an integer vector of even sum $-12n$.

### Nonzero singular label

For $q(v)=0$ and $v\ne0$, (3) has $12n$ positive and $12n$ negative complex eigenvalues. Its canonical shift is

\[
b=(0^{12n},(1/2)^{12n}).
\]

The displayed angle path has determinant winding $6n$. Correcting one coordinate to make it special unitary changes the Spin endpoint by $(-1)^{6n}=1$. Thus $b$ is the actual canonical lift on the full GSO extension. The character modification gives $b+\delta e_j$, with $\delta=\ell(v)$.

In either old lattice coset, a momentum of $L+b+\delta e_j$ has exactly $12n$ half-integral and $12n$ integral coordinates. Its squared norm is at least $3n$. The bound is attained for either old-label parity and either value of $\delta$: cancel the integer displacement and choose the signs of the half-integral coordinates to have the required even-sum label. Reversing one such sign repairs parity without increasing the norm. Therefore

\[
\rho_\ell(v)=\frac{3n}{2},
\qquad
\operatorname{type}_\ell(v)=4\rho_\ell(v)=6n\equiv0\pmod2.
\tag{6}
\]

This proves the candidate type function (1) for the actual action on all $63$ nonidentity quotient elements. It uses neither the String class nor its inflation.

## Complete cyclic detector

Write $A=C_2^6$ with degree-one mod-two coordinates $y_1,\ldots,y_6$, and let $u_i=\beta y_i\in H^2(BA;\mathbb Z)$. Split integral Künneth for products of $BC_2$ shows that positive-degree homology is a sum of copies of $C_2$. In degree three its rank is

\[
d_r=r+\binom r2+\binom r3,
\]

as follows from $d_{r+1}=d_r+1+r+\binom r2$ and $d_1=1$. The universal coefficient theorem therefore gives

\[
H^4(BA;\mathbb Z)\cong(C_2)^{41}.
\]

A basis consists of

\[
u_i^2\quad(6),\qquad
u_i u_j\quad(i<j;\ 15),\qquad
\beta(y_i y_j y_k)\quad(i<j<k;\ 20).
\tag{7}
\]

Indeed, reduction modulo two is injective because the integral group has exponent two. The reductions of (7) are $y_i^4$, $y_i^2y_j^2$, and $y_i^2y_jy_k+y_iy_j^2y_k+y_iy_jy_k^2$, whose one-, two-, and three-variable support patterns prove independence. The dimension count then proves that they form the complete basis.

On the cyclic line generated by $v\in\mathbb F_2^6$, the basis classes restrict to the respective coefficients

\[
v_i,\qquad v_iv_j,\qquad v_iv_jv_k
\]

times the generator of $H^4(BC_2;\mathbb Z)$. For the last equality, $\beta(z^3)=u^2$ on $BC_2$. These are distinct squarefree Boolean monomials of degrees one through three. They are independent as functions on the six-space: evaluating successively at vectors of Hamming weights one, two, and three determines all their coefficients. All vanish at zero, so evaluation on the $63$ nonzero lines is injective. Thus even the possible type-III classes are detected; no additional class can be invisible on all the cyclic subgroups used in (5)–(6).

## Full anomaly and all lift choices

The anomaly is the associator class of the actual twisted-module category; restriction to a cyclic subgroup gives its cyclic type. This is the same established anomaly framework used in the [frozen order-32 gate and its source review](fusion-review-extraspecial-full-anomaly-2026-10-06.md#full-anomaly-detector). Since the present seed is a holomorphic lattice VOA and $A$ is finite solvable, the fixed-point and twisted-category hypotheses of that framework apply here as well. Only the anomaly class is used; no extension is constructed in this gate.

In the original hyperbolic coordinates write

\[
\ell=\sum_{i=1}^3(a_i x_i+b_i z_i),
\qquad u_i=\beta x_i,\quad v_i=\beta z_i,
\qquad\bar n=n\bmod2.
\]

Expanding (1) with $x_i^2=x_i$ and $z_i^2=z_i$, then applying the injective detector, gives the complete integral anomaly class

\[
\begin{aligned}
\alpha_\ell={}&\sum_{i=1}^3(\bar n+a_i+b_i)u_iv_i\\
&+\sum_{i\ne j}
\left(a_j\,\beta(x_i z_i x_j)
+b_j\,\beta(x_i z_i z_j)\right).
\end{aligned}
\tag{8}
\]

All coefficients are modulo two. In particular the canonical action has

\[
\alpha_0=\bar n(u_1v_1+u_2v_2+u_3v_3).
\tag{9}
\]

Every nonzero character $\ell$ introduces a nonzero type-III coefficient in (8). For example, if $a_j=1$, choose $i\ne j$; the coefficient of $\beta(x_i z_i x_j)$ is exactly $a_j$. That triple contains the unique complete hyperbolic pair $\{x_i,z_i\}$, so no other term in (8) cancels it. The same argument applies to $b_j=1$. Hence $\alpha_\ell\ne0$ for every $\ell\ne0$, for either parity of $n$. When $\ell=0$, (9) vanishes exactly for even $n$ because its three pair products are independent basis classes.

This proves the stated classification of all $64$ actual quotient actions. The full anomaly cannot be repaired at odd $n$ by a Spin character, and only the canonical lift works at even $n$.

## Review and boundary

This note is an actual-action and full-anomaly gate only. The separate integral question whether $p_1(R)$ has order two or four decides whether the canonical even-parameter action can support the requested global String construction at $n\equiv2\pmod4$. The bosonic result above does not decide that topological question. No subsequent family construction is authorized by this gate alone.

The complete saved main proof has passed two independent whole-file reviews:

* [Clifford whole-file review](clifford-extraspecial-eight-combined-review-2026-10-06.md): **PASS**, no correction required.
* [Bosonic anomaly whole-file review](fusion-review-extraspecial-eight-bosonic-anomaly-2026-10-06.md#whole-file-review): **PASS**, no correction required.

The independent constituents are [the actual Spin and cyclic-action gate](clifford-extraspecial-eight-actual-action-gate-2026-10-06.md), with its [complete independent review](fermion-extraspecial-eight-spin-type-gate-2026-10-06.md#whole-file-review), and [the bosonic anomaly derivation](fusion-review-extraspecial-eight-bosonic-anomaly-2026-10-06.md), with [the independent rank-six detector and complete constituent review](walsh-review-extraspecial-eight-anomaly-detector-2026-10-06.md#whole-file-constituent-review). The author read the whole saved main note and every listed report and passed them. The parent likewise read and passed the entire main note.

This bounded Spin and anomaly gate and all descendant work are complete and frozen. No later construction is started by this result.
