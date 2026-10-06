# A sharp balanced order-nine neighbor

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read; the Markdown style skill is applied. This note constructs an actual rank-96 lattice in the balanced order-nine family whose seed constant coefficient has exactly three factors of three. It uses the frozen [balanced reduction](order-nine-balanced-quadratic.md) and [shell criterion](order-nine-balanced-shell.md) as established inputs. It proves neither the general balanced divisibility statement nor the universal conjecture.

## Result

There is a positive even unimodular lattice $L_1$ of rank 96 and a chamber-preserving isometry $\nu$ of order nine such that

\[
\chi_\nu=\Phi_1^8\Phi_3^8\Phi_9^{12},
\qquad L_1^\nu=E_8(9),
\qquad L_1^{\nu^3}=E_8(3)^3.
\tag{1}
\]

Its complete root system is $D_7^9$, cyclically permuted by $\nu$. In particular its image modulo the Weyl group has exact order nine. At three its integral module is

\[
L_1\otimes\mathbb Z_3
\cong\mathbb Z_3[C_9]^8\oplus\mathbb Z_3[\zeta_9]^4.
\tag{2}
\]

Writing $j=E_4^3/\Delta$, its lattice character is

\[
\boxed{P_{L_1}(j)
=j^4-2124j^3+1017180j^2-54756864j+14155776,}
\tag{3}
\]

and therefore

\[
\boxed{P_{L_1}(0)=27\cdot2^{19},\qquad81\nmid P_{L_1}(0).}
\tag{4}
\]

The standard lift $g$ is type zero. Its actual canonical holomorphic orbifold $W$ satisfies

\[
\boxed{\dim W_4=9614243496=24\cdot400593479.}
\tag{5}
\]

Thus both the remaining seed target 27 and the factor three in the critical dimension are sharp in this genuine balanced class. The nonzero constant in (4) also removes the automatic $j$ factor present in the earlier tensor seed.

## Root lattice model

Let $A=A_2$ have basis $e,f$, Gram matrix

\[
\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\qquad Q(xe+yf)=x^2-xy+y^2,
\qquad \omega=(2e+f)/3.
\]

Then $Q(\omega)=1/3$ and $A^*/A=\mathbb F_3\omega$. Let

\[
\mathcal T=\{(b,a,a+b,a-b):a,b\in\mathbb F_3\}.
\tag{6}
\]

This code has dimension two, every nonzero word has weight three, and it is self-dual for the ordinary dot product. Its words are isotropic for the discriminant form of $A^4$. The corresponding even unimodular overlattice is $E_8$; denote it by $E$. Put

\[
X=(e,e,0,0)\in A^4\subset E,
\qquad Q(X)=2.
\tag{7}
\]

Also use the frozen glue model

\[
R=E_6=A^3+\mathbb Z(\omega,\omega,\omega).
\]

Its dual cosets are labelled by $d\in\mathbb F_3$. In $A^*/A$ coordinates the coset labelled $d$ is the union of the three classes

\[
(a+d,a-d,a),\qquad a\in\mathbb F_3.
\tag{8}
\]

The discriminant generator has quadratic value $2/3$. Glue $R^4$ by the same code $\mathcal T$ to obtain an even unimodular lattice $N$ of rank 24. Each nonzero $R^*/R$ coset has minimum quadratic norm $2/3$; a nonzero codeword uses three such cosets. Hence this glue adds no roots and $N$ has root system $E_6^4$. These minimum and root counts are also checked directly by the finite enumeration below.

Let $c(x,y)=(-y,x-y)$ be the order-three Coxeter isometry of $A$. On $R$ use

\[
\alpha(x_0,x_1,x_2)=(cx_2,x_0,x_1).
\tag{9}
\]

The [root-companion proof](order-nine-root-companion.md#weyl-action) establishes that this is a Weyl isometry with characteristic polynomial $\Phi_9$. Directly, $\alpha^3=(c,c,c)$ and $\Phi_9(\alpha)=0$. It acts trivially on $R^*/R$: the class $(1,-1,0)$ moves to $(0,1,-1)$, whose difference is a diagonal glue word. Therefore its common action on the four factors preserves $N$.

Set

\[
L_0=E^9\perp N,
\]

and let $\nu$ shift the nine $E$ coordinates by one and act by $\alpha$ on every $R$ coordinate of $N$. Its profile is $(8,8,12)$; its fixed and cube-fixed lattices are $K=E(9)$ and $F=E(3)^3$. The integral three-adic module of its regular part is $\mathbb Z_3[C_9]^8$. The other summand is purely ninth-cyclotomic, hence free of rank four over the DVR $\mathbb Z_3[\zeta_9]$. This proves the analogue of (2) for $L_0$.

## Explicit nineteen-neighbor

Let

\[
(a_0,\ldots,a_8)=(1,5,-13,-8,-2,9,7,-3,4),
\]

and choose in each of the four $R$ factors the vector

\[
w=((1,-7),(5,3),(6,-4))\in A^3.
\]

Define the actual lattice vector

\[
v=(a_0X,\ldots,a_8X;w,w,w,w)\in L_0.
\tag{10}
\]

For $i=0,1,2$, the sums $a_i+a_{i+3}+a_{i+6}$ are zero. Thus $v$ belongs to the rational $\Phi_9$ space and is orthogonal to $F$. The exact norm is

\[
Q(w)=57+19+76=152,
\qquad\sum_i a_i^2=418,
\]

\[
\boxed{Q(v)=2\cdot418+4\cdot152=1444=4\cdot19^2.}
\tag{11}
\]

Modulo 19, the element $\xi=4$ has order nine, and

\[
a_{i-1}\equiv4a_i\pmod{19},
\qquad\alpha w\equiv4w\pmod{19A^3}.
\tag{12}
\]

The vector $v$ is nonzero modulo $19L_0$, so its pairing defines a nontrivial character. Form

\[
M=\{x\in L_0:B(v,x)\equiv0\pmod{19}\},
\qquad L_1=M+\mathbb Z v/19.
\tag{13}
\]

The kernel $M$ has index 19 in $L_0$. The added vector has integral quadratic norm four and pairs integrally with $M$. Its class has order 19 over $M$, so $L_1$ is even and has determinant $19^2/19^2=1$. Positive definiteness is inherited from the same rational quadratic space.

The neighbor is $\nu$-stable. The eigenline relation gives $\nu M=M$ and

\[
\nu v=4v+19u,\qquad u\in L_0.
\]

Since $Q(\nu v)=Q(v)$ and $19^2\mid Q(v)$, reduction of this norm equation modulo $19^2$ gives $B(v,u)\equiv0\pmod{19}$. Thus $u\in M$, and $\nu(v/19)=4v/19+u$ preserves (13).

Both fixed lattices remain exactly unchanged. First $F\subset M$ because $v\perp F$. If $x=\lambda+av/19\in L_1$ is fixed by $\nu^3$, then

\[
a(\nu^3-1)v\in19L_0.
\]

Modulo 19 its left side is $a(4^3-1)v$, where $4^3-1\equiv6$ is a unit. Hence $19\mid a$ and $x\in L_0$. This proves $L_1^{\nu^3}=F$, and consequently $L_1^\nu=K$. Finally the index 19 becomes invertible over $\mathbb Z_3$, so $L_1\otimes\mathbb Z_3=L_0\otimes\mathbb Z_3$, proving (1)–(2).

## Exact shell enumeration

The [new certificate](order_nine_prime_neighbor_check.py) uses only integer arithmetic and the displayed finite glue codes. It runs independently of every previous script.

For an $A$-coset label $d\in\{0,1,2\}$, it enumerates

\[
(x,y)+d(2/3,1/3)+(u_1,u_2)/19,
\qquad x,y\in\mathbb Z,
\tag{14}
\]

through quadratic norm four. Reduce each shift coordinate $u_i$ modulo 19 to the interval $[-9,9]$. The total coordinate shift in (14) has absolute value less than two. Since

\[
Q(z_1,z_2)\ge(z_1^2+z_2^2)/2,
\]

any contributing coordinate satisfies $|z_i|<3$, hence $|x|,|y|<5$. The script's inclusive range $[-5,5]$ is therefore exhaustive. It stores shifted norms as integers with denominator $(3\cdot19)^2=3249$. For unshifted cosets it stores $3Q$ and the integral charge $B(v,\lambda)\bmod19$. Multiplication of these finite series, truncated by nonnegative norm, and sums over (6) and (8) give the required rank-96 coefficients with all glue multiplicities retained.

Only one nonzero charge and one shifted coset need to be enumerated. Multiplication by $4$ and by $-1$ generates $\mathbb F_{19}^\times$. The actions of $\nu$ and negation consequently identify all 18 nonzero charge distributions and all 18 nonzero shifted-coset theta series. For a nonzero coset $L_0+av/19$, the condition of integral norm is exactly $B(v,\lambda)\equiv0\pmod{19}$, because (11) makes $Q(av/19)$ integral. Every integral-norm vector in that coset therefore lies in $L_1$. Writing $T_1$ for the original charge-one series and $T_{\mathrm{sh}}$ for the integral-norm part of one shifted coset gives the exact identity

\[
\Theta_{L_1}=\Theta_{L_0}+18(T_{\mathrm{sh}}-T_1).
\tag{15}
\]

The certificate obtains

\[
\begin{array}{c|rrrrr}
m&0&1&2&3&4\\\hline
[q^m]\Theta_{L_0}&1&2448&2904768&2227882176&1228597164864\\
[q^m]T_{\mathrm{sh}}&0&0&0&18474&362566020\\
[q^m]\Theta_{L_1}&1&756&307836&134903088&71988422112.
\end{array}
\tag{16}
\]

It also checks equality of every nonzero charge count individually, rather than only assuming the transitivity argument. The initial seed has $\Theta_{L_0}=E_4^{12}-432E_4^9\Delta$, independently consistent with the $E_6^4$ root count. The triangular weight-48 basis $E_4^{12-3i}\Delta^i$ for $0\le i\le4$ converts (16) into (3).

The root counts also certify the chamber statement. In each $E$ factor, the 84 roots of charge zero are precisely the roots orthogonal to the norm-four vector $X$. The certificate enumerates those roots, extracts the seven simple roots in a lexicographic positive system, and checks that their Gram graph has the three arms of lengths $1,1,4$, identifying $D_7$ directly. The modified $E_6$ factors retain no roots, and the shifted cosets in (16) add none. Thus all 756 roots form $D_7^9$. The action cyclically permutes the nine identical root subsystems, so choosing the same positive system in each factor gives a preserved chamber. There is no residual Weyl action on another root component that changes this balanced profile.

## Actual orbifold coefficient

Odd-order standard lifts have the same order as the lattice action and their powers are standard on the corresponding fixed lattices; the conventions and primary sources are already audited in [the balanced proof](order-nine-balanced-quadratic.md#local-splitting-and-shift). In the present profile the primitive and cube conformal minima are both four:

\[
\rho_g=(3\cdot8+7\cdot12)/27=4,
\qquad\rho_{g^3}=12/3=4.
\tag{17}
\]

Thus $g$ is type zero and all nonidentity twisted sectors are positive. [EMS, Theorems 5.13 and 5.16](https://arxiv.org/html/1507.08142v3) give the actual strongly rational holomorphic canonical orbifold.

Write $T_{ij}$ for its canonical twist–insertion functions. Because (1) retains both fixed lattices exactly, the nonidentity untwisted traces are

\[
T_{01}=E_4(9\tau)\frac{\eta(3\tau)^4}{\eta(9\tau)^{12}},
\qquad
T_{03}=E_4(3\tau)^3\frac{\eta(\tau)^{12}}{\eta(3\tau)^{36}}.
\tag{18}
\]

All six primitive powers have the first trace and both nonidentity cube powers have the second. Their critical coefficients, and that of the seed character, are

\[
\operatorname{CT}T_{01}=0,
\qquad\operatorname{CT}T_{03}=-9171,
\qquad\operatorname{CT}Z_{L_1}=86528205000.
\tag{19}
\]

The certificate obtains these by exact Euler products through degree four. Hence the untwisted invariant contribution is

\[
\frac{86528205000-2\cdot9171}{9}=9614242962.
\tag{20}
\]

Only twisted ground states occur at weight four. The primitive defect is nine, giving $6\cdot9=54$ selected states. The cube defect is 729. For its ground space, the already audited $z=0$ specialization of [the balanced modular transformation](order-nine-balanced-quadratic.md#smallest-defect-cancellation), equation (20), gives insertion traces $9\zeta^{-1}$ and $9\zeta$, where $\zeta=e^{2\pi i/3}$. Selection therefore gives

\[
\frac{729+9\zeta+9\zeta^{-1}}3=240
\tag{21}
\]

for each of the two cube sectors. Adding (20), 54 and 480 proves (5). This uses the actual canonical phases, not an unspecified choice of cube eigenspace.

## Scope and review

This example proves that the conjectural balanced seed divisor 27 cannot be strengthened to 81. It also provides a genuine chamber-preserving example with $P_L(0)\ne0$, so the observed divisibility is not explained by the earlier tensor factor $j^3$. It does not establish the missing general cancellation in the shell criterion.

Run the new exact certificate with

```sh
uv run research/lin-pei-divisibility/work/order_nine_prime_neighbor_check.py
```

The author read back the complete saved proof and certificate and passed the exact run, which takes about 0.04 seconds. The [independent whole-note review](../msg/normal-form-prime-neighbor-review-2026-10-06.md) passed equations (1)–(21), the actual construction, fixed lattices, precise local module, chamber preservation, polynomial and canonical sector calculation. Its [finite-certificate reviewer](../msg/rank120-prime-neighbor-certificate-review-2026-10-06.md) independently passed the exhaustive gluing enumeration and the added $D_7$ root routine. Its [sector reviewer](../msg/triple-leech-prime-neighbor-critical-review-2026-10-06.md) independently derived the critical coefficient, using a different partition recurrence and retaining the canonical cube correction. The [research lead's complete review](../msg/root-prime-neighbor-review-2026-10-06.md) also passed the actual construction, exact local module, chamber preservation, arithmetic, and canonical sector selection. No predecessor certificate was rerun. Final author, independent, and research lead review status: **PASS**. This note and its certificate are frozen; no earlier frozen proof or certificate was modified.
