# Sharp balanced neighbor review

**PASS for the actual neighbor, its fixed lattices, and the canonical critical-dimension calculation.** This review addresses the sharp candidate in the [prime-neighbor probe](literature-balanced-prime-neighbor-probe-2026-10-06.md) and the function `critical_dimension` in [the new certificate](../work/order_nine_prime_neighbor_check.py). The recorded shell coefficients are the input to the critical calculation; their separate exhaustive enumeration is not repeated here. No predecessor certificate was rerun.

The full [entry](../ENTRY.md), [resumption instruction](resume-2026-10-06.md), and [balanced seed assignment](order-nine-seed-assignment-2026-10-06.md) govern this review. The frozen [balanced quadratic proof](../work/order-nine-balanced-quadratic.md), including its canonical smallest-defect phases, is reused.

## Actual lattice

The seed is the actual even unimodular lattice

\[
L_0=E_8^9\perp N(E_6^4).
\]

The order-nine action is the cyclic permutation on the nine $E_8$ factors and the fixed-point-free order-nine Weyl element on each $E_6$. The Weyl elements are trivial on their discriminants, so they preserve the tetracode extension. Its profile is $(r,s,t)=(8,8,12)$.

For the displayed sharp vector, the three $E_6$ root-coordinate norms are $57,19,76$, with sum $152$. The regular coefficients have square sum $418$, and $Q(X)=2$. Thus

\[
Q(v)=2\cdot418+4\cdot152=1444=4\cdot19^2.
\]

The regular coefficients satisfy $a_i+a_{i+3}+a_{i+6}=0$, so their cube-fixed projection vanishes. Every $E_6$ component is already pure ninth-cyclotomic. Therefore $v\in V_9$ exactly. The displayed eigenvector relations give

\[
\nu v\equiv4v\pmod{19L_0},
\]

where $4$ has order nine modulo $19$ and $v$ is nonzero modulo $19L_0$.

Put $L_v=\{x\in L_0:B(v,x)\equiv0\pmod{19}\}$. Unimodularity and $v\notin19L_0$ give $[L_0:L_v]=19$. Also $Q(v/19)=4$ and $B(v/19,L_v)\subset\mathbb Z$. Hence

\[
L_1=L_v+\mathbb Z v/19
\]

is even integral, has index $19$ over $L_v$, and has determinant one.

The eigenline condition gives actual stability of this particular neighbor. Write $\nu v=4v+19y$ with $y\in L_0$. Equality of norms gives

\[
15Q(v)+76B(v,y)+19^2Q(y)=0.
\]

Since $19^2\mid Q(v)$, division by $19$ shows $B(v,y)\equiv0\pmod{19}$. Thus $y\in L_v$ and $\nu(v/19)=4v/19+y\in L_1$. The kernel $L_v$ is also stable. The rational profile is unchanged, so the isometry still has exact order nine.

## Fixed lattice and type

In the seed, the fixed and cube-fixed lattices are

\[
K=E_8(9),\qquad F=E_8(3)^3,
\qquad \det K=3^{16},\quad\det F=3^{24}.
\]

Since $v\perp F$, both lie in $L_v$. Let $F_1=L_1\cap F_{\mathbb Q}$. Then $F\subset F_1\subset F^*$ and $19F_1\subset F$, because $19L_1\subset L_0$. The discriminant group $F^*/F$ has no $19$-torsion, so $F_1=F$. The identical argument gives $L_1\cap K_{\mathbb Q}=K$. These are equalities of actual lattices in the common rational space.

An odd-order standard lift has exact order nine. Its primitive oscillator minimum is

\[
\rho=\frac{3r+7t}{27}=4.
\]

The unshifted momentum coset contains zero, so this is the actual minimum and the lift has type zero. The cube minimum is $t/3=4$. Every nonidentity power has positive moving oscillator energy, so the canonical holomorphic orbifold exists under the frozen cyclic-orbifold input.

The standard lift is trivial on $K$. Its cube and sixth power are trivial on $F$: their lattice-lift phases there are signs, while these powers have order three. Thus the ordinary twining formulas below introduce no additional phase on the fixed momenta.

The exact defects are

\[
D=\sqrt{3^{20}/3^{16}}=9,
\qquad D_3=\sqrt{3^{36}/3^{24}}=729.
\]

## Untwisted critical term

Write $T_{ij}$ for the canonical uninserted trace and $\varphi(q)=\prod_{m\ge1}(1-q^m)$. The character normalization is $q^{L_0-4}$, so the desired grade is the constant coefficient.

For every $j$ prime to nine, including $j=4$,

\[
T_{0j}=\Theta_{E_8}(q^9)\frac{\eta(3\tau)^4}{\eta(9\tau)^{12}}
=q^{-4}\Theta_{E_8}(q^9)\frac{\varphi(q^3)^4}{\varphi(q^9)^{12}}.
\]

The series after $q^{-4}$ is supported in degrees divisible by three. Consequently all six primitive untwisted twining traces have zero constant coefficient.

For $j=3,6$,

\[
T_{0j}=\Theta_F(q)\frac{\eta(\tau)^{12}}{\eta(3\tau)^{36}},
\qquad \Theta_F(q)=1+720q^3+O(q^6).
\]

Through degree four,

\[
\varphi(q)^{12}=1-12q+54q^2-88q^3-99q^4+O(q^5),
\qquad \varphi(q^3)^{-36}=1+36q^3+O(q^6).
\]

Therefore

\[
\operatorname{CT}T_{03}=\operatorname{CT}T_{06}
=-99-12(720+36)=-9171.
\]

For the recorded shell vector

\[
(N_0,N_1,N_2,N_3,N_4)
=(1,756,307836,134903088,71988422112),
\]

the coefficients of $\varphi^{-96}$ through degree four are

\[
(1,96,4752,161408,4225320).
\]

They were independently computed using

\[
m p_{96}(m)=96\sum_{j=1}^m\sigma_1(j)p_{96}(m-j),
\]

rather than the certificate's Euler-product multiplication. The seed critical dimension is $86528205000$, and the invariant untwisted contribution is exactly

\[
\frac{86528205000+2(-9171)}9=9614242962.
\]

## Selected twisted term

All six primitive twists have minimum four. At that grade there is only zero momentum and no oscillator excitation, with multiplicity $D=9$. Their entire integer-weight spaces are selected in the canonical primitive normalization. The primitive contribution is therefore $6\cdot9=54$.

Each cube twist likewise has minimum four and full ground dimension $729$. Its selected dimension is not $729/3$. The frozen [smallest-defect phase calculation](../work/order-nine-balanced-quadratic.md#smallest-defect-cancellation), specialized to $z=0$ and $J=E_8$, gives

\[
\operatorname{CT}T_{31}=9\zeta^{-1},
\qquad\operatorname{CT}T_{32}=9\zeta,
\qquad \zeta=e^{2\pi i/3}.
\]

The canonical action has order dividing three on integer-weight cube states. Thus the selected third-sector dimension is

\[
\frac{729+9\zeta+9\zeta^{-1}}3
=\frac{729-9}3=240.
\]

Contragredience gives the same dimension in the sixth sector. The two selected cube contributions total $480$.

Adding the three disjoint contributions gives

\[
\boxed{\dim W_4=9614242962+54+480
=9614243496=24\cdot400593479.}
\]

This integer is congruent to $3$ modulo nine. It therefore has exactly one factor of three, as claimed.

## Verification boundary

The new certificate's `critical_dimension` function passed a targeted execution on the stated shell vector, with all values matching the independent recurrence and phase calculation above. The certificate's full shell enumeration and root-system determination were not rerun in this review. In particular, the chamber-preserving claim requires the separate verification that the complete root system is $D_7^9$ and that no outside coset adds a root.

The construction and exact critical calculation do not prove the general balanced residual theorem. Once the separate shell and root checks establish the reported value $P_{L_1}(0)=27\cdot2^{19}$ and the chamber-preserving property, the calculation establishes the claimed sharpness against a proposed universal strengthening from $27$ to $81$ in this actual family.
