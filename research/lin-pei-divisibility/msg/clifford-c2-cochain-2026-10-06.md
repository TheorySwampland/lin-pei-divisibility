# An explicit integral second-Chern primitive

This records progress on the proposed complex overlap calculation. It supplies an integral cochain trivialization of the obstruction for every complex sign representation occurring in a rank-four restriction. It also gives a concrete failure of treating a bare cocycle commutator as the absolute Euler phase. Neither statement identifies the cubical sigma lift with the Clifford section. Independent review is requested.

## Cochain model

Let $K=(\mathbb Z/2)^k$ have basis coordinate functions $x_i:K\to\{0,1\}$. Use normalized inhomogeneous group cochains with trivial integral coefficients, and the cup convention

\[
(f\smile g)(a_1,\ldots,a_{r+s})
=f(a_1,\ldots,a_r)g(a_{r+1},\ldots,a_{r+s}).
\]

Put

\[
\alpha_i(g,h)=x_i(g)x_i(h),\qquad \delta x_i=2\alpha_i.
\]

Let $W=\bigoplus_{p\in P}L_p$ be the ordered list of complex sign lines, with multiplicity. A character $p$ has basis coefficients $p_i\in\{0,1\}$; also write $p(g)\in\{0,1\}$ for its binary value. Set

\[
\alpha_p(g,h)=p(g)p(h),\qquad
A_p=\sum_i p_i\alpha_i,\qquad
z_p(g)=\frac{\sum_i p_i x_i(g)-p(g)}2.
\]

Then $\alpha_p=A_p-\delta z_p$. The ordered Whitney representative

\[
C_W=\sum_{p<q}\alpha_p\smile\alpha_q
\tag{1}
\]

is an integral four-cocycle representing $c_2(W)$.

For the restrictions under consideration, the number $N_i$ of complex lines negative on basis element $i$ is divisible by four, and the number $N_{ij}$ negative on both $i,j$ is even. These are the real weight-eight and pair-intersection-four conditions after division by two.

## Primitive

Define the integer matrix

\[
M_{ij}=\sum_{p<q}p_iq_j.
\]

Then $M_{ii}=\binom{N_i}{2}$ is even, and for $i<j$,

\[
M_{ij}+M_{ji}=N_iN_j-N_{ij}
\]

is even. To handle the fact that cup products commute only up to cochain homotopy, define

\[
S_{ij}(g,h,k)
=\alpha_i(g+h,k)\alpha_j(g,h)
-\alpha_i(g,h+k)\alpha_j(h,k).
\]

A direct coboundary calculation gives

\[
\delta S_{ij}=\alpha_j\smile\alpha_i-\alpha_i\smile\alpha_j.
\tag{2}
\]

Consequently the integral three-cochain

\[
H_0=
\sum_i\frac{M_{ii}}2 x_i\smile\alpha_i
+\sum_{i<j}\left(
\frac{M_{ij}+M_{ji}}2 x_i\smile\alpha_j+M_{ji}S_{ij}
\right)
\tag{3}
\]

satisfies $\delta H_0=\sum_{p<q}A_p\smile A_q$. Next put

\[
P_0=\sum_{p<q}\left(
z_p\smile A_q+A_p\smile z_q-z_p\smile\delta z_q
\right).
\tag{4}
\]

The Leibniz rule gives

\[
\delta P_0
=\sum_{p<q}(A_p\smile A_q-\alpha_p\smile\alpha_q).
\]

Thus

\[
\boxed{H_W=H_0-P_0\in C^3(K;\mathbb Z),\qquad
\delta H_W=C_W.}
\tag{5}
\]

This formula is explicit and uses no division except by integers known to be even. Together with a specified comparison of characteristic-cocycle models, it gives a $c_2$-nullhomotopy. It does not automatically identify that nullhomotopy with the canonical lifts used in an augmentation-ideal or cubical presentation.

## A gauge diagnostic

For comparison with a flat categorical cocycle, there is a simple real primitive

\[
R_W=\frac12\sum_{p<q}p\smile\alpha_q,
\qquad \delta R_W=C_W.
\]

Therefore $D_W=H_W-R_W$ is a closed real three-cochain. Averaging gives a real two-cochain

\[
b_W(g,h)=\frac1{|K|}\sum_{a\in K}D_W(a,g,h),
\qquad \delta b_W=D_W.
\tag{6}
\]

The function $\exp(2\pi i b_W)$ trivializes the flat three-cocycle $\exp(-2\pi iR_W)$. Its torus commutator is

\[
Q_W(g,h)=\exp\bigl(2\pi i(b_W(g,h)-b_W(h,g))\bigr).
\tag{7}
\]

Changing $H_W$ by an integral closed three-cochain changes (7) by an alternating bicharacter. Nevertheless, (7) itself is not the desired absolute Euler phase.

Here is a small exact certificate. Take $K=(\mathbb Z/2)^4$ with $t=e_0$, and take the eight complex characters with masks

\[
1,3,5,7,9,11,13,15
\]

in that order, each once. The underlying real representation has rank sixteen, with each of the eight affine characters repeated twice. All required weights and intersections hold. Every pair $(t,h)$ has nonzero Euler magnitude. Equations (1)–(7) give

\[
Q_W(t,e_2)=Q_W(t,e_3)=Q_W(t,e_2+e_3)=-1.
\tag{8}
\]

Thus $h\mapsto Q_W(t,h)$ is not a character. No alternating discrete-torsion correction can turn its entire vacuum row into one. This shows that a flat three-cocycle presentation and its commutator trivialization must still be compared with the actual theta/Pfaffian section in that presentation. Equality of their obstruction classes alone leaves precisely this missing gauge identification.

The companion [exact diagnostic](clifford_c2_cochain_probe_2026_10_06.py) checks $\delta H_W=C_W$ on every four-tuple for this rank-four example and the two-octad rank-two example, then computes (7) with rational arithmetic. It finds only signs on nonzero Euler pairs in these examples; the rank-four vacuum row has the nonlinear values (8). This diagnostic is not a counterexample to a normalized sigma/Clifford comparison, because (7) has not been identified with the sigma Euler section.

## Remaining use

The primitive (5) is a candidate concrete reference with which to compare a cubical $BU\langle6\rangle$ presentation. The next calculation must identify that presentation's nullhomotopy, or compare its anomaly line with this cocycle model and include the resulting scalar on the theta section. Substituting (7) directly for the framed sign would discard that scalar and already fails the vacuum test in rank sixteen.
