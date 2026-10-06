# Quartic lattice shell review

**Verdict: PASS for the bounded involution shell, root count, and frame gate.** This review checks only the new involution based on the quarter shift in \(D_{24}^{+}\). The earlier \(C_3\) gate remains frozen. The result is an integral selected extension lattice with root system \(A_{24}\), weight-one dimension \(624\), and an explicit \(48\)-Ising frame.

## Setup

Write

\[
D_{24}=\{z\in\mathbb Z^{24}:\textstyle\sum_i z_i\equiv0\pmod2\},
\qquad h=\tfrac12(1,\ldots,1),
\qquad L=D_{24}\cup(h+D_{24}).
\]

Let \(a=\tfrac14(1,\ldots,1)\), \(\alpha=a+e_1\), and \(c=a-e_1\). Then \(a^2=3/2\), \(\alpha^2=3\), and \(c^2=2\). Since \(2\alpha=h+2e_1\in L\) and \(\alpha\notin L=L^*\), the inner automorphism \(q=\exp(2\pi i\alpha(0))\) has order exactly two.

## Shifted shell

The two parts of the shifted momentum lattice are

\[
\alpha+D_{24}=a+\{z\in\mathbb Z^{24}:\textstyle\sum z_i\text{ odd}\},
\]

\[
\alpha+h+D_{24}=3a+\{z\in\mathbb Z^{24}:\textstyle\sum z_i\text{ odd}\}.
\]

For the first part, the unconstrained coordinate minimum is \(a\), of norm \(3/2\), but the required odd parity excludes it. The smallest coordinate change replaces one \(1/4\) by \(-3/4\), increasing the squared norm by \(1/2\). Every other one-coordinate change costs more, and two or more changes cost at least \(1\). Thus its complete minimum shell consists of the \(24\) vectors \(a-e_i\), all of norm \(2\).

For the second part, the unconstrained minimum is \(-a\), obtained by taking \(z=(-1)^{24}\), again excluded by even parity. The least change replaces exactly one \(-1/4\) by \(3/4\). Hence its complete minimum shell consists of the \(24\) vectors \(-a+e_i\), also of norm \(2\).

Consequently the unique \(q\)-twisted module has lowest conformal weight \(\rho=1\) and ground-state multiplicity \(48\). Its weight-one space has no oscillator contribution. The involution has type zero, since \(4\rho\equiv0\pmod2\).

## Selected lattice

Set \(K=\{z\in\mathbb Z^{24}:\sum z_i\equiv0\pmod4\}\). On the integral part of \(L\),

\[
\alpha\cdot z=\tfrac14\sum z_i+z_1,
\]

so \(q\)-fixed momenta give \(K\). Since \(\alpha\cdot h=7/2\), the fixed spinor part is \(h+\{z:\sum z_i\equiv2\pmod4\}=2c+K\). Therefore

\[
L_0=K\cup(2c+K).
\]

The conformal weight of a shifted momentum \(\alpha+x\), modulo integers, is \(\alpha\cdot x+3/2\). For \(x\in D_{24}\), integrality requires \(\sum x_i\equiv2\pmod4\), giving \(c+K\). For \(x=h+z\in h+D_{24}\), it requires \(\sum z_i\equiv0\pmod4\), giving \(3c+K\). Thus the integral-weight part of the twisted module has exactly these two momentum cosets, including all \(48\) minimum vectors. Together with \(L_0\), the selected momentum lattice is

\[
L_G=K+\mathbb Zc.
\]

This is an even unimodular lattice: \(K\) is even of determinant \(16\), \(c^2=2\), and \(c\cdot z=\tfrac14\sum z_i-z_1\in\mathbb Z\) for \(z\in K\). The class of \(c\) has order four modulo \(K\), because \(4c=(1,\ldots,1)-4e_1\in K\), while its first three multiples have nonintegral coordinates. Hence \([L_G:K]=4\) and \(\det L_G=16/4^2=1\).

## Root count

The roots of \(K\) are precisely \(e_i-e_j\) for \(i\ne j\), giving \(24\cdot23=552\) roots of type \(A_{23}\). The coset \(2c+K\) has all coordinates half-integral and therefore minimum norm at least \(24/4=6\). The other two cosets contribute the \(24+24\) roots identified above. Thus \(L_G\) has exactly \(600\) roots.

The \(24\) vectors

\[
e_1-e_2,\ e_2-e_3,\ \ldots,\ e_{23}-e_{24},\ e_{24}-a
\]

have Gram matrix the Cartan matrix of \(A_{24}\). Their root subsystem already has \(24\cdot25=600\) roots, exhausting the count. Hence the root system is exactly \(A_{24}\), and

\[
\dim(V_L^q)_1=24+552=576,
\qquad \dim(V_{L_G})_1=24+600=624.
\]

## Frame

Partition the \(24\) coordinates into six blocks of four. In each block use the four rows of

\[
H_4=\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
\]

The resulting \(24\) vectors \(v_j\) have coordinate sums \(4\) or \(0\), so all lie in \(K\subset L_G\). Their Gram matrix is \(4I_{24}\). This is an explicit lattice \(4\)-frame already lying in the fixed lattice.

Each norm-four vector supplies the two standard Ising vectors

\[
\omega^{\pm}(v_j)=\tfrac1{16}v_j(-1)^2\mathbf1
\ \pm\ \tfrac14(e^{v_j}+e^{-v_j}).
\]

The \(48\) vectors are mutually orthogonal, and their sum is the rank-\(24\) conformal vector. The standard implication from a lattice \(4\)-frame to a Virasoro frame, including this formula, is stated directly after Definition 4.1 in [Lam–Shimakura, *Quadratic spaces and holomorphic framed vertex operator algebras of central charge 24*](https://arxiv.org/html/0905.4769#S4).

## Verification boundary

A fresh finite dynamic-programming check enumerated the odd-parity coordinate energy distribution through squared norm \(2\) for each quarter-shift coset. Both returned minimum norm \(2\) and multiplicity \(24\). A separate exact integer check constructed all \(24\) block-Hadamard vectors, verified their sums modulo four, and verified Gram matrix \(4I_{24}\). All assertions passed. These checks were confined to this new gate; no frozen family was rerun. This note does not repeat the parent review's general cyclic-orbifold existence theorem audit.
