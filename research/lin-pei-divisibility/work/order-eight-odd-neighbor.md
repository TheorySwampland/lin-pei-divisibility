# Shifted defect-one order-eight family

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) were read, and the Markdown skill is applied. This note constructs an actual family in the content-eight, fourth-defect-one branch, which is outside the [higher-defect criterion](order-eight-content-eight.md). It keeps the cancelling shift and the canonical fourth-sector projection. The resulting family satisfies Lin–Pei; no assertion about every defect-one lattice action follows.

## Result

Let \(P=D_{12}^{+}\) be the positive definite odd unimodular lattice of rank twelve. An explicit even neighbor \(L_{96}\) of \(P^8\) is constructed below. Let \(B\) be any positive definite even unimodular lattice of rank twenty-four with a fourvolution \(\iota\), meaning \(\iota^2=-1\). There is an actual order-eight type-zero automorphism \(g\) of

\[
V_L,\qquad L=L_{96}\perp B,\qquad \operatorname{rk}L=120,
\]

whose lattice isometry has multiplicities

\[
(r,t,s,u)=(12,12,24,12),\qquad
K=N=\sqrt8P,\qquad F=2P^2,\qquad Q=\sqrt2P^4\perp B.
\tag{1}
\]

Here \(K=L^\nu\), \(N=L\cap\ker(\nu+1)\), \(F=L^{\nu^2}\), and \(Q=L^{\nu^4}\). Both \(K\) and \(N\) have pairing content eight; their underlying unimodular form \(P\) is odd. The standard lift has order sixteen, and the specified rational shift cancels its doubling. The exact defect factors and lowest twisted weights are

\[
D=64,\qquad D_2=4096,\qquad D_4=1,
\]

\[
\rho_{g^j}=41/8\ (j\text{ odd}),\qquad
\rho_{g^2}=\rho_{g^6}=11/2,\qquad \rho_{g^4}=4.
\tag{2}
\]

Put \(U=V_L^{\operatorname{orb}(g^2)}\), \(W=V_L^{\operatorname{orb}(g)}\), and let \(R\) be the number of roots of \(B\). Then

\[
\boxed{
\dim U_5
=323081970281088+(R-720)189011466036
\in24\mathbb Z.
}
\tag{3}
\]

The final dimension is also exact:

\[
\boxed{
\dim W_5=\frac{\dim U_5}{2}
=161540985140544+(R-720)94505733018
\in24\mathbb Z.
}
\tag{3a}
\]

In particular, take \(B\) to be the Leech lattice. Fourvolutions on it exist by [Griess, Lemma 7.3 and its proof](https://arxiv.org/html/0910.2055#S7.L3). This gives

\[
\dim U_5=186993714735168,
\qquad \dim W_5=93496857367584,
\qquad W_1\cong D_{12}\text{ at affine level }8.
\tag{4}
\]

The affine-level criterion alone gives only divisibility by three for this \(W\). The exact canonical projection proves the stronger divisibility in (3a).

## Odd lattice and even neighbor

Use the coordinate description

\[
D_{12}=\{x\in\mathbb Z^{12}:\textstyle\sum_i x_i\in2\mathbb Z\},
\qquad s=(1/2)^{12},\qquad
P=D_{12}\cup(s+D_{12}).
\]

The spinor representative has norm three and pairs integrally with \(D_{12}\). This index-two extension of \(D_{12}\), whose determinant is four, is integral unimodular and odd. The vector

\[
w=2e_1\in P
\]

is characteristic: it pairs evenly with the integral part and oddly with the spinor part, matching their norm parity. Every characteristic vector is in \(w+2P\). In the component \(w+2D_{12}\), the minimum norm is four, attained by the twenty-four vectors \(\pm2e_i\); in the other component all twelve coordinates are odd, so its norm is at least twelve. Thus

\[
\min(w+2P)^2=4,
\qquad \min(P+w/2)^2=1,
\qquad \#\{x\in P+w/2:x^2=1\}=24.
\tag{5}
\]

Let \(I=P^8\), let \(I_0\) be its even-norm sublattice, and let \(I_1=I\setminus I_0\). Set

\[
\kappa=(w,w,\ldots,w),\qquad
L_{96}=I_0\ \cup\ (\kappa/2+I_1).
\tag{6}
\]

The vector \(\kappa\) is characteristic for \(I\) and has norm thirty-two. Its half pairs integrally with \(I_0\), and every vector in the added coset has even norm, since

\[
(x+\kappa/2)^2=x^2+(x,\kappa)+8\in2\mathbb Z.
\]

The union is a lattice: twice a vector in the added coset belongs to \(I_0\), and sums of two added vectors also do. Its index over \(I_0\) is two; since \(\det I_0=4\), it is even unimodular. It is positive definite and has rank ninety-six.

Let \(\nu_0\) cyclically permute the eight \(P\)-coordinates. It preserves \(I_0,I_1\) and \(\kappa\), and hence preserves \(L_{96}\).

## Fixed lattice and actual shift

For \(j=1,2,4\), every \(\nu_0^j\)-fixed vector of \(I\) has even norm: its coordinate values repeat in cycles of even length. Since \(\kappa\) is fixed, a fixed vector in the added coset of (6) would require a fixed vector of \(I_1\), which is impossible. Thus

\[
L_{96}^{\nu_0}=\sqrt8P,\qquad
L_{96}^{\nu_0^2}=2P^2,\qquad
L_{96}^{\nu_0^4}=\sqrt2P^4.
\tag{7}
\]

A minus-one vector in the added coset would have alternating coordinates \(y,-y\). Subtracting \(\kappa/2\) gives four copies each of \(p=y-w/2\) and \(-p-w\). Its norm parity is even, again contradicting membership in \(I_1\). The minus-one lattice is therefore also \(\sqrt8P\).

Now use \(\nu=\nu_0\perp\iota\) on \(L=L_{96}\perp B\), and set

\[
g=\widehat\nu e^{2\pi i h_0},\qquad h=\kappa/16,
\tag{8}
\]

with zero shift on \(B\). The [full-content-eight order condition](lattice-order-eight-defect.md#full-content-eight-shift) is precisely that \(h\) represent this characteristic coset. It proves \(g^8=1\); the underlying isometry has order eight, so the actual order is eight. Because \(P\) is odd, its characteristic sign is nontrivial. The same condition shows that the standard lift itself has order sixteen. Thus (8) genuinely cancels lift doubling.

The fourvolution on \(B\) has \(s=12\) and no fixed or minus-one directions. Equations (7) therefore give (1). In particular

\[
\det K=2^{36},\qquad \det F=\det Q=2^{48}.
\]

The exact defect formulas give \(D=2^6\), \(D_2=2^{12}\), and \(D_4=1\). The actual type numerator is

\[
r+4t+6s+11u=336\equiv0\pmod8,
\]

so \(g\) has type zero. Its powers have the canonical type-zero subgroup normalizations used below.

The moving oscillator energies for \(g,g^2,g^4\) are respectively \(81/16,21/4,3\). By (5), the shifted fixed-momentum minima add \(1/16,1/4,1\). This proves (2). All odd characters agree by the full-content-eight characteristic-shift formula, and inverse sectors give the same square weight. Every nonidentity twisted module is positive, so the actual canonical extensions exist in the specified strongly rational holomorphic class.

## Exact character

Use theta functions with the convention \(q=e^{2\pi i\tau}\):

\[
\vartheta_3=\sum_{m\in\mathbb Z}q^{m^2/2},\quad
\vartheta_4=\sum_{m\in\mathbb Z}(-1)^m q^{m^2/2},\quad
\vartheta_2=\sum_{m\in\mathbb Z}q^{(m+1/2)^2/2}.
\]

Put

\[
A=(\vartheta_3^{12}+\vartheta_4^{12})/2,\quad
C=\vartheta_2^{12}/2,\quad
D_0=(\vartheta_3^{12}-\vartheta_4^{12})/2,
\]

\[
\Theta_P=A+C,\quad \Theta_-=A-C,\quad
\Theta_S=D_0+C,\quad \Theta_{S,-}=D_0-C.
\]

Here \(\Theta_-\) inserts the parity of the original \(P\)-vector, and \(S=P+w/2\). The same parity insertion on this coset gives \(\Theta_{S,-}\). Thus (6) gives

\[
\boxed{
\Theta_{L_{96}}
=\frac{\Theta_P^8+\Theta_-^8+\Theta_S^8-\Theta_{S,-}^8}{2}.
}
\tag{9}
\]

If \(R\) is the number of roots of \(B\), its rank-twenty-four theta series is

\[
\Theta_B=E_4^3+(R-720)\Delta.
\tag{10}
\]

Write \(G_2=\operatorname{Tr}_{V_L}(g^2q^{L_0-5})\), \(G_4=\operatorname{Tr}_{V_L}(g^4q^{L_0-5})\), and let \(H_4\) be the full fourth-twisted character. The exact characteristic phases on \(F\) and \(Q\), including the shift in (8), give

\[
G_2=
\frac{\Theta_P(4\tau+1)^2\eta(\tau)^{24}}
{\eta(2\tau)^{24}\eta(4\tau)^{24}},
\tag{11}
\]

\[
G_4=
\frac{\Theta_P(2\tau+1)^4\Theta_B(\tau)}
{\eta(\tau)^{24}\eta(2\tau)^{48}},
\qquad
H_4=
\frac{\Theta_S(\tau/2)^4\Theta_B(\tau)}
{\eta(\tau)^{24}\eta(\tau/2)^{48}}.
\tag{12}
\]

The first formula is independent of \(B\): \(g^2\) acts as inversion on its lattice, so only zero momentum contributes. The last formula has scalar defect one, but its ground multiplicity is \(24^4=331776\). Scalar defect and ground multiplicity are different quantities.

## Canonical inserted fourth trace

This projection is essential because only one eigenspace of the integer fourth-twisted part belongs to \(U\). Use canonical order-four traces for \(h=g^2\), and put

\[
K_{21}=T_h(2,1)=T_g(4,2),\qquad
\gamma=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
\]

The exact type-zero modular law gives

\[
K_{21}(\tau)=G_2(\gamma\tau).
\tag{13}
\]

There is no undetermined sign in (13). In particular the insertion is \(g^2\) in the \(g^4\)-twisted module, with the phase inherited from the original order-eight canonical labeling.

Let

\[
t(\tau)=\left(\frac{\eta(\tau)}{\eta(4\tau)}\right)^8
=q^{-1}-8+20q+O(q^2).
\]

This is the Hauptmodul for \(\Gamma_0(4)\), with cusp values \(\infty,0,-16\) at \(\infty,0,1/2\). Its transformation is

\[
t(\gamma\tau)=-\frac{16t}{t+16}.
\tag{14}
\]

For example, \(t=16/\lambda(2\tau)-16\), where \(\lambda=\vartheta_2^4/\vartheta_3^4\). The elementary theta transformations send \(\lambda(z/(z+1))\) to \(1/\lambda(z)\), proving (14). These eta and theta normalizations agree with the [earlier square-sector calculation](lattice-order-four-shift.md#actual-example-without-an-odd-minus-one-pairing).

The exact rational function is

\[
\boxed{G_2=\mathcal R(t),\qquad
\mathcal R(t)=\frac{t^2(t^2+16t+24)^2}{t+16}.}
\tag{15}
\]

One rigorous verification uses cusp poles. The canonical trace \(G_2\) is invariant under \(\Gamma_0(4)\): the second label becomes one or three, and inverse twining traces agree by self-contragredience. Its pole order at infinity is five. At cusp zero, (2) gives positive exponent \(\rho_{g^2}-5=1/2\), so there is no pole. At cusp \(1/2\), (13) and \(\rho_{g^4}=4\) give pole order at most one. The space of rational functions with only these allowed poles has basis \(1,t,\ldots,t^5,(t+16)^{-1}\). The exact coefficients from \(q^{-5}\) through \(q^1\), computed directly from (11), agree with (15). A difference vanishing through \(q^1\) must be zero in this seven-dimensional space. The script checks additional coefficients as well.

Polynomial division gives

\[
\mathcal R(t)=t^5+16t^4+48t^3+576t-9216
+\frac{147456}{t+16}.
\]

Under (14), the polynomial terms have constant value obtained by putting \(t=-16\), while

\[
\frac1{t(\gamma\tau)+16}=\frac{t+16}{256}.
\]

Consequently

\[
\boxed{K_{21}=576q^{-1}-210432+O(q).}
\tag{16}
\]

An independent theta transformation also yields

\[
K_{21}=
\frac{\Delta(\tau)\Theta_S(\tau+1/2)^2}
{\Delta(2\tau)\Delta(\tau+1/2)},
\]

whose first two coefficients give the same result. This independently checks the cusp normalization and the canonical sign.

## Intermediate dimension

All primitive square-twisted critical spaces vanish by (2). At grade five, the canonical projection therefore gives the exact formula

\[
\boxed{
\dim U_5
=\frac{\operatorname{CT}Z_L+2\operatorname{CT}G_2+\operatorname{CT}G_4}{4}
+\frac{\operatorname{CT}H_4+\operatorname{CT}K_{21}}2.
}
\tag{17}
\]

The second numerator is the full integer fourth-twisted trace plus its specified inserted trace. Replacing it by half the full character would give a wrong answer.

For \(R=720\), direct integer-series calculation of (9)–(12) gives

| Character | Constant coefficient |
| --- | ---: |
| \(Z_L\) | 1292157823733568 |
| \(G_2\) | -62400 |
| \(G_4\) | 42728500800 |
| \(H_4\) | 63664717824 |
| \(K_{21}\) | -210432 |

Equation (17) gives the first term of (3). By (10), changing \(R-720\) changes the first, third and fourth entries with slopes

\[
756044698728,\qquad501864,\qquad331776,
\]

respectively; the other two are unchanged. Thus the slope in (3) is

\[
\frac{756044698728+501864}{4}+\frac{331776}{2}
=189011466036\equiv12\pmod{24}.
\]

The number \(R\) is even by pairing opposite roots. The constant in (3) is divisible by twenty-four, so the full expression is divisible by twenty-four for every permitted \(B\). This is an affine identity in \(R\), not a conclusion inferred from finitely many Niemeier samples.

## Final dimension

To compute the remaining projection, write

\[
G_1=\operatorname{Tr}_{V_L}(gq^{L_0-5})
=\frac{\Theta_P(8\tau+1)\eta(2\tau)^{12}}
{\eta(4\tau)^{12}\eta(8\tau)^{12}},
\qquad
s=t(2\tau),\quad
r=\left(\frac{\eta(2\tau)}{\eta(4\tau)}\right)^{12}.
\]

Then

\[
G_1=r(s^2+16s+24).
\tag{18}
\]

For example, (18) follows by squaring: \(G_1(\tau)^2=G_2(2\tau)\), while the eta identity \(t+16=\eta(2\tau)^{24}/(\eta(\tau)^8\eta(4\tau)^{16})\) gives \(r^2=s^2/(s+16)\). Equation (15) and the positive leading coefficient select (18). Both \(s\in q^{-2}\mathbb Z[[q^2]]\) and \(r\in q^{-1}\mathbb Z[[q^2]]\), so \(G_1\) has only odd integral powers and its constant coefficient is zero.

Let \(\gamma_4=\left(\begin{smallmatrix}1&0\\4&1\end{smallmatrix}\right)\). The canonical modular law gives \(T_g(4,1)=G_1|\gamma_4\). Equation (14) applied at \(2\tau\) gives \(s|\gamma_4=-16s/(s+16)\). The eta transformation gives \(r|\gamma_4=-r\): with \(z=2\tau\), the multipliers of \(\eta(z/(2z+1))\) and \(\eta(2z/(2z+1))\), after removing the common square-root factor, are \(e^{-\pi i/6}\) and \(e^{-\pi i/12}\). Therefore

\[
T_g(4,1)
=-r\frac{24s^2-3328s+6144}{(s+16)^2}
\in q^{-1}\mathbb Z[[q^2]],
\qquad \operatorname{CT}T_g(4,1)=0.
\tag{19}
\]

The constant terms of the other odd insertions vanish by Galois conjugacy of the finite-order action on each critical space. All critical rows except zero and four vanish by (2). In row four, the canonical action satisfies \(\phi_4(g)^4=1\) at integral weight five, so insertions differing by four have identical traces there. Consequently the complete constant-term row vectors, with columns indexed by the inserted power \(b=0,\ldots,7\), are

\[
\begin{array}{c|cccccccc}
 &0&1&2&3&4&5&6&7\\\hline
0&\dim(V_L)_5&0&\operatorname{CT}G_2&0&\operatorname{CT}G_4&0&\operatorname{CT}G_2&0\\
4&\operatorname{CT}H_4&0&\operatorname{CT}K_{21}&0&\operatorname{CT}H_4&0&\operatorname{CT}K_{21}&0.
\end{array}
\]

Averaging all eight columns, and comparing with (17), proves the exact identity

\[
\dim W_5
=\frac{\dim(V_L)_5+2\operatorname{CT}G_2+\operatorname{CT}G_4}{8}
+\frac{\operatorname{CT}H_4+\operatorname{CT}K_{21}}4
=\frac{\dim U_5}{2}.
\]

This proves the value in (3a). Its constant term at \(R=720\) is divisible by twenty-four, while its slope is \(94505733018\equiv18\pmod{24}\). The fourvolution acts freely in four-element orbits on the roots of \(B\), because \(\iota^2=-1\). Thus \(4\mid R\), which proves \(24\mid\dim W_5\) for every permitted \(B\).

## Leech weight-one algebra

For \(B=\Lambda\), the seed has root system exactly \(D_{12}^8\). The integral part of (6) has precisely these roots. In the chosen added coset, an odd number of coordinates must come from the spinor part of \(P\); such a coordinate has shifted norm at least three, while every other coordinate has shifted norm at least one. Hence that coset has minimum norm at least \(3+7=10\), and supplies no root.

All nonidentity twisted spaces start at weight at least four, so \(W_1=(V_L^g)_1\). The Leech factor has no roots, and its fourvolution has no fixed Heisenberg direction. On the eight \(D_{12}\) simple factors, the component automorphisms around the cycle have product the identity, because \(g^8=1\). Conjugation by component automorphisms therefore changes this cyclic action to the ordinary permutation. Its fixed algebra is diagonal \(D_{12}\), with level the sum of eight level-one forms. This proves (4), with \(\dim W_1=276\).

The displayed lattice presentation includes the fourvolution on \(\Lambda\); no claim that it is a chosen chamber-preserving normal form is needed. The actual order, cancelling shift and canonical extension have all been checked directly.

## Exact check and review

Run

    uv run python research/lin-pei-divisibility/work/order_eight_odd_neighbor_check.py

The program uses exact integer and rational series. It checks the odd-neighbor theta decomposition, the rational functions (15), (18) and (19), all displayed constant coefficients and affine slopes, and the intermediate and final constants for \(R=0,72,720\). The actual existence claims and canonical projection are proved above; the script does not infer a lattice or automorphism from formal character coefficients.

The order_four_extension agent independently passed the neighbor, fixed-lattice, shift and conformal-weight calculation. Its separate four_cusp reviewer independently reconstructed the modular transformation and character calculation. Both the main reviewer and the supervising arithmetic agent reproduced the exact coefficients and affine slope; the main reviewer also passed the script and the Leech weight-one argument. A fresh assembled review passed the complete final note and revised checker, including the exact final projection, its Galois and eta phases, and the root-orbit proof of twenty-four-divisibility. The checker was independently rerun successfully.
