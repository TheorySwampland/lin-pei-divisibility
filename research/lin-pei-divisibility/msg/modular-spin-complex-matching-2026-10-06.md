# Spin matching on the overlap subgroup

This supplements [the complex restriction observation](modular-rank-four-complex-restriction-2026-10-06.md). The following is a proposed complete argument for its Spin-matching point and is awaiting independent review.

Fix the ordered orientation of the real coordinate representation of rank $r\equiv0\pmod{16}$, and choose a global Spin splitting of the triply-even sign action such that $t$ lifts to the positive volume element $\omega$. This normalization is available because any splitting may be twisted by a character $\chi$ with $\chi(t)=1$.

On $K\ni t$ of rank at most four, every nonzero coordinate-character multiplicity is even. Pair equal real sign characters into real two-planes and choose their complex structures so that the resulting complex orientation agrees with the fixed real orientation. Let $p_1,\ldots,p_N$, $N=r/2$, be the resulting complex sign characters, including multiplicities. Every element $v\in K$ is negative on $|v|/2\equiv0\pmod4$ of these complex lines, so the complex representation has determinant one and is an $SU(N)$ representation.

Let $E_j=e_{2j-1}e_{2j}$ be the oriented Clifford volume of the $j$th two-plane; $E_j^2=-1$ and the $E_j$ commute. The Spin lift induced by the $SU(N)$ representation is

\[
s_J(v)=\prod_{p_j(v)=1}E_j.
\tag{1}
\]

For the formula, choose a path in the determinant-one diagonal torus to the relevant sign matrix. The correction from making the sum of its rotation angles zero contributes $(-1)^{(|v|/2)/2}=1$, because $|v|/2$ is divisible by four. Equation (1) is multiplicative: its product correction is $(-1)^{|v\cap w|/2}=1$, since the real intersection is divisible by four. It satisfies $s_J(t)=\prod_jE_j=\omega$.

Reversing the complex structure on the $j$th plane replaces $E_j$ by $-E_j$, and therefore twists (1) by $p_j$. Reversing an even number preserves the real orientation. The coordinate characters occurring in the representation span $K^*$ because the sign representation is faithful. As every $p_j(t)=1$, their even sums are exactly $\{\chi\in K^*: \chi(t)=0\}$. Consequently every Spin splitting whose value on $t$ is $\omega$ can be obtained from (1) by reversing an even number of plane complex structures.

Thus a fixed global normalized Spin splitting, after restriction to $K$, is induced by a compatible $SU$ complex structure. The complex representation has $c_2=0$ because realification gives $\lambda=-c_2$ and the underlying Spin bundle has $\lambda=0$. The map from $BU\langle6\rangle$ to $B\mathrm{String}$ has degree minus one on the $K(\mathbb Z,3)$ lifting fibres. Hence the torsor of complex $c_2$-trivializations maps bijectively to the torsor of String trivializations for this fixed underlying Spin bundle. Any single global String choice, restricted to $K$, can therefore be represented by a complex $BU\langle6\rangle$ choice.

This does not choose those complex structures compatibly on all subgroups; it shows that the restrictions of one previously fixed global String structure admit complex descriptions. Naturality of the sigma orientation should make that enough for a calculation performed separately on each overlap subgroup. The explicit complex transgression identity and its matching to the Clifford overlap law remain to be proved.
