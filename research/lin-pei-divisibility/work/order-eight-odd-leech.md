# Rootless defect-one order-eight example

The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this continuation, and the Markdown skill is applied. This note tests the content-eight, fourth-defect-one boundary using an actual rootless seed. It is a single rank-216 construction, not a general defect-one theorem.

## Result

There is an actual order-eight type-zero shifted lattice automorphism \(g\) on a positive definite even unimodular lattice VOA of central charge \(216=24\cdot9\), with

\[
(r,t,s,u)=(24,24,36,24),\qquad D=64,\quad D_2=4096,\quad D_4=1.
\tag{1}
\]

For its canonical orbifold \(W\),

\[
\boxed{
\dim W_9=13170510262933238622524352\in24\mathbb Z,
\qquad W_1\cong\mathbb C^{24}\ \text{abelian}.
}
\tag{2}
\]

The intermediate orbifold \(U=V_L^{\operatorname{orb}(g^2)}\) has

\[
\dim U_9=26341020525866477245048704=2\dim W_9.
\tag{3}
\]

Thus the required divisor four at \(n=9\) holds, with the stronger divisor twenty-four. The weight-one algebra has no simple factor to which the affine-level criterion could be applied.

## Actual lattice and characteristic vector

Let \(P\) be the odd Leech lattice. The [Nebe–Sloane catalogue](https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/oddLeech.html) gives an explicit Gram matrix, determinant one and minimum norm three. In that displayed basis, its first vector \(w\) has norm eight. The first column of the Gram matrix is even except for its last entry, which is odd; the diagonal has exactly the same parity. Hence

\[
B(w,x)\equiv B(x,x)\pmod2\qquad(x\in P).
\]

Thus \(w\) is characteristic. Characteristic norms in a rank-24 unimodular lattice are congruent to zero modulo eight. The zero vector is not characteristic because \(P\) is odd. Therefore

\[
\min(w+2P)^2=8,\qquad
\min(P+w/2)^2=2.
\tag{4}
\]

Put \(I=P^8\), let \(I_0\) and \(I_1\) denote its even and odd norm classes, and put \(\kappa=(w,\ldots,w)\). Define

\[
L_{192}=I_0\ \cup\ (\kappa/2+I_1).
\tag{5}
\]

Here \(\kappa\) is characteristic and has norm sixty-four. Its half pairs integrally with \(I_0\), and

\[
(x+\kappa/2)^2=x^2+(x,\kappa)+16
\]

is even. The union is a lattice of index two over \(I_0\); since \(\det I_0=4\), it is even unimodular. The eight-cycle \(\nu_0\) of the coordinates preserves it.

Let \(\Lambda\) be an ordinary Leech lattice with a fourvolution \(\iota\), \(\iota^2=-1\). Such fourvolutions are supplied explicitly as an existence input in [Griess, Lemma 7.3 and its proof](https://arxiv.org/html/0910.2055#S7.L3). Set

\[
L=L_{192}\perp\Lambda,\qquad
\nu=\nu_0\perp\iota,\qquad
g=\widehat\nu e^{2\pi i(\kappa/16)_0}.
\tag{6}
\]

The fixed-lattice argument for the [earlier odd-neighbor construction](order-eight-odd-neighbor.md#fixed-lattice-and-actual-shift) applies verbatim: vectors fixed by the first, second or fourth power of the cycle cannot lie in the added coset, because subtracting \(\kappa/2\) would produce an even-norm vector of \(I_1\). The alternating-coordinate argument gives the same exclusion for minus-one vectors. Consequently

\[
K=N=\sqrt8P,\qquad F=2P^2,\qquad Q=\sqrt2P^4\perp\Lambda.
\tag{7}
\]

The full pairing contents of \(K\) and \(N\) are eight. Their odd underlying unimodular form makes the standard lift have order sixteen. The characteristic shift in (6) cancels its eighth-power sign, by the [full-content-eight order condition](lattice-order-eight-defect.md#full-content-eight-shift), so \(g\) has actual order eight.

The multiplicities are those in (1), and

\[
r+4t+6s+11u=600\equiv0\pmod8.
\]

This is the actual type-zero condition, including the shift. The determinants in (7) give the defects in (1).

For the odd, square and fourth powers, the moving oscillator energies are \(9,9,6\). Equation (4) adds shifted momentum energies \(1/8,1/2,2\), respectively. Hence

\[
\boxed{
\rho_{g^j}=73/8\ (j\text{ odd}),\qquad
\rho_{g^2}=\rho_{g^6}=19/2,\qquad
\rho_{g^4}=8.
}
\tag{8}
\]

All nonidentity twisted modules are positive. At the critical grade nine only the untwisted and fourth-twisted rows can contribute.

## Theta and shadow

Use \(q=e^{2\pi i\tau}\), the theta convention from the earlier odd-neighbor note, and

\[
\delta_8=\frac{\vartheta_2^4\vartheta_4^4}{16}
=\frac{\vartheta_3^8-E_4}{16}.
\]

The odd-Leech theta series is

\[
\Theta_P=\vartheta_3^{24}
-48\vartheta_3^{16}\delta_8
+48\vartheta_3^8\delta_8^2.
\tag{9}
\]

Equivalently,

\[
\Theta_P=
\frac{-29\vartheta_3^{24}
+42\vartheta_3^{16}E_4
+3\vartheta_3^8E_4^2}{16}.
\]

Here is a derivation rather than an assumption from a fitted series. The Hecke polynomial theorem and shadow transformation, recorded in [Elkies, equations (3) and (6)](https://arxiv.org/html/math/9906086), write a rank-24 theta series as a homogeneous polynomial in \(\vartheta_3\) and \(E_4\), with the shadow obtained by replacing \(\vartheta_3\) by \(\vartheta_2\). The constant shadow coefficient vanishes for an odd lattice, eliminating the \(E_4^3\) term. The constant coefficient one and the absence of norm-one and norm-two vectors then determine the remaining three coefficients, giving (9). In particular

\[
\Theta_P=1+4096q^{3/2}+98256q^2+\cdots,
\]

\[
\Theta_S
=\frac{-29\vartheta_2^{24}
+42\vartheta_2^{16}E_4
+3\vartheta_2^8E_4^2}{16}
=48q+195456q^2+\cdots,
\quad S=P+w/2.
\tag{10}
\]

Write \(\Theta_-=\Theta_P(\tau+1)\), and let \(\Theta_{S,-}\) insert \((-1)^{p^2}\) on \(p+w/2\). The two even neighbors of \(P\) are the ordinary Leech lattice and the Niemeier lattice with root system \(A_1^{24}\), as described in [Johnson-Freyd–Treumann, Section 1.2](https://arxiv.org/html/1707.07587#S1.SS2). Their theta difference is \(48\Delta\). The signed shadow is that difference up to orientation, so

\[
\Theta_{S,-}=\pm48\Delta.
\tag{11}
\]

The sign is immaterial to the eighth power below. Parity selection in (5) gives the exact theta series

\[
\boxed{
\Theta_{L_{192}}
=\frac{\Theta_P^8+\Theta_-^8+\Theta_S^8-\Theta_{S,-}^8}{2},
\qquad
\Theta_\Lambda=E_4^3-720\Delta.
}
\tag{12}
\]

These are theta series of the actual lattice already constructed.

## Canonical character and inserted trace

Write \(G_j=\operatorname{Tr}_{V_L}(g^j q^{L_0-9})\), and let \(H_4\) denote the full fourth-twisted character. The characteristic phases on the fixed lattices in (7), including the shift in (6), give

\[
G_2=
\frac{\Theta_P(4\tau+1)^2\eta(\tau)^{24}}
{\eta(2\tau)^{24}\eta(4\tau)^{48}},
\]

\[
G_4=
\frac{\Theta_P(2\tau+1)^4\Theta_\Lambda(\tau)}
{\eta(\tau)^{24}\eta(2\tau)^{96}},
\qquad
H_4=
\frac{\Theta_S(\tau/2)^4\Theta_\Lambda(\tau)}
{\eta(\tau)^{24}\eta(\tau/2)^{96}}.
\tag{13}
\]

The fourth scalar defect is one, whereas its ground multiplicity is \(48^4=5308416\).

Put

\[
t=\left(\frac{\eta(\tau)}{\eta(4\tau)}\right)^8
=q^{-1}-8+20q+\cdots,
\]

\[
F(t)=t^4+32t^3+304t^2+768t+48.
\]

Then

\[
\frac{\Theta_P(4\tau+1)}{\eta(4\tau)^{24}}=F(t),
\qquad
G_2=\frac{t^2F(t)^2}{t+16}.
\tag{14}
\]

For an algebraic check of the first identity, put \(x=\vartheta_2(4\tau)^4\), \(y=\vartheta_4(4\tau)^4\), and \(z=y^2/[x(x+y)]\). The theta product and duplication identities give \(16z=t(t+16)\). Substitution in (9), using \(E_4(4\tau)=x^2+xy+y^2\) and \(\eta(4\tau)^{24}=x^2y^2(x+y)^2/256\), gives

\[
\frac{\Theta_P(4\tau+1)}{\eta(4\tau)^{24}}
=256z^2+768z+48=F(t).
\]

The eta identity \(t^2/(t+16)=\eta(\tau)^{24}/\eta(2\tau)^{24}\) proves the second part of (14).

Use the canonical order-eight labels and define

\[
K_{21}=T_g(4,2).
\]

For \(\gamma=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)\), the exact type-zero modular law gives \(K_{21}=G_2|\gamma\), and

\[
t|\gamma=-\frac{16t}{t+16}.
\]

There is no undetermined sign. Put \(N(t)=t^2F(t)^2\). Division of \(N(t)/(t+16)\) leaves residue \(N(-16)=256\cdot48^2\), while the polynomial quotient at \(-16\) is \(N'(-16)\). Since

\[
F(-16)=48,\qquad F'(-16)=-768,
\]

the first two transformed coefficients are

\[
\boxed{K_{21}=2304q^{-1}-18929664+O(q).}
\tag{15}
\]

This is the insertion by \(g^2\) in the \(g^4\)-twisted space, with its phase inherited from the original order-eight action.

For the remaining odd insertions, put

\[
s=t(2\tau),\qquad
r_\eta=\left(\frac{\eta(2\tau)}{\eta(4\tau)}\right)^{12}.
\]

The first ordinary twining trace is

\[
G_1=
\frac{\Theta_P(8\tau+1)\eta(2\tau)^{12}}
{\eta(4\tau)^{12}\eta(8\tau)^{24}}
=r_\eta F(s).
\tag{16}
\]

Since \(r_\eta\in q^{-1}\mathbb Z[[q^2]]\) and \(s\in q^{-2}\mathbb Z[[q^2]]\), its constant coefficient is zero. Under \(\gamma_4=\left(\begin{smallmatrix}1&0\\4&1\end{smallmatrix}\right)\), the [reviewed eta transformation](order-eight-odd-neighbor.md#final-dimension) sends \(r_\eta\) to \(-r_\eta\) and \(s\) to \(-16s/(s+16)\). Therefore

\[
T_g(4,1)
=-r_\eta F\left(-\frac{16s}{s+16}\right)
\in q^{-1}\mathbb Z[[q^2]],
\qquad \operatorname{CT}T_g(4,1)=0.
\tag{17}
\]

The other odd insertion constants vanish by Galois conjugacy of the canonical finite-order actions on the critical spaces.

## Exact dimension

The complete critical trace rows are consequently

\[
\begin{array}{c|cccccccc}
 &0&1&2&3&4&5&6&7\\\hline
0&d_L&0&\operatorname{CT}G_2&0&\operatorname{CT}G_4&0&\operatorname{CT}G_2&0\\
4&\operatorname{CT}H_4&0&\operatorname{CT}K_{21}&0&\operatorname{CT}H_4&0&\operatorname{CT}K_{21}&0,
\end{array}
\]

where \(d_L=\dim(V_L)_9\). Rows other than zero and four vanish by (8). In row four, the canonical action has fourth power one at integer weight nine; thus columns differing by four agree.

The exact coefficients from (12)–(17) are

| Character | Constant coefficient |
| --- | ---: |
| \(Z_L\) | 105364082101630340494342080 |
| \(G_2\) | 4298304 |
| \(G_4\) | 747824842926528 |
| \(H_4\) | 543871836094464 |
| \(K_{21}\) | -18929664 |

Averaging the canonical rows gives

\[
\dim U_9
=\frac{d_L+2\operatorname{CT}G_2+\operatorname{CT}G_4}{4}
+\frac{\operatorname{CT}H_4+\operatorname{CT}K_{21}}2,
\]

\[
\dim W_9=\frac{\dim U_9}{2}.
\tag{18}
\]

The inserted fourth trace in (15) is essential to (18). Substitution gives (2)–(3), with \(\dim U_9\) divisible by forty-eight and \(\dim W_9\) divisible by twenty-four.

## Weight-one algebra

The lattice \(P\) has minimum three, so \(I_0\) has no vector of norm two. Every vector in the added coset of (5) has all eight coordinates in \(S\), each of norm at least two; hence its norm is at least sixteen. Thus \(L_{192}\) is rootless. The additional factor \(\Lambda\) is rootless as well.

All nonidentity twisted modules start at weight at least eight. Therefore \(W_1=(V_L^g)_1\), and the rootless seed contributes only its fixed Heisenberg space. Its dimension is \(\operatorname{rk}K=24\), and its bracket is zero, proving the second assertion of (2).

## Exact check and review

Run

    uv run python research/lin-pei-divisibility/work/order_eight_odd_leech_check.py

The [checker](order_eight_odd_leech_check.py) uses bounded integer and rational power series. It checks the theta and shadow coefficients, the exact Hauptmodul identities, both inserted constants, and the complete critical averaging. It does not enumerate rank-216 lattice vectors or infer an automorphism from a formal character.

The order_four_extension reviewer and its separate four_cusp reviewer freshly read the complete saved note and checker, independently reopened all four primary sources, and passed the actual construction, characteristic vector, lift cancellation, type and twisted minima. Both independently reproduced the theta and signed-shadow derivations, the Hauptmodul algebra, both canonical inserted phases, all five constant coefficients and the exact projection. The updated checker was independently rerun successfully. The supervising arithmetic agent also passed a full read and rerun. Final review status: **PASS**.
