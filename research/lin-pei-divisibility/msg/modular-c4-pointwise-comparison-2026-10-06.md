# Pointwise quartic sigma and fermion comparison

This strengthens the averaged calculation in [the quartic candidate](modular-c4-sigma-candidate-2026-10-06.md). It uses its independently reconstructed spectral formulas (6) and (7), and compares them with the actual centralizer system of [the physical construction](fusion-quartic-gso-orbifold-2026-10-06.md). This derivation passed the independent spectral and physical phase checks and is included in [the assembled comparison](../work/quartic-fermion-sigma-comparison.md).

Put $N=8m$, let $v=(1/4)^N$, and let $c=v+me_1$. The selected even unimodular lattice is $L_m=K+\mathbb Zc$, with $K=\{z\in\mathbb Z^N:\sum z_i=0\pmod4\}$. In sector $j$, with momenta $p=z+jv$, use

\[
\Phi_j(h)|_p=e^{2\pi i(c,p)}
 =i^{S+3mj},\qquad S=\sum_i z_i.
\tag{1}
\]

The difference $c-v=me_1$ pairs integrally with the original fermion momentum lattice. Thus this operator implements the original $h$ action. Its values have order four and are multiplicative on products. The invariant condition $S=-3mj=mj\pmod4$ selects precisely $jc+K$. Formula (1) agrees with the previously independently constructed physical action for $m=3$, because $3m=9=1\pmod4$ and $v+3e_1$ differs from $v-e_1$ by an element of $K$.

Let $a,b\in\{0,1,2,3\}$ denote the spectral pair $(h^a,h^b)$. Expand the displayed theta-one formula with the integer Fourier index $z\in\mathbb Z^N$. The exact single-pair normalized Euler expression is

\[
\eta^{2N}E_\delta(a,b)
 =\frac1{\eta^N}\sum_{z\in\mathbb Z^N}
 i^{(a+2)S+mab+2\delta(a+b+ab)}
 q^{\|z+(b+2)v\|^2/2}.
\tag{2}
\]

Here $(-i)^N=1$, the $N/2=4m$ contribution to the temporal Fourier factor is trivial, and the Gaussian term completes the square without a remaining constant. No sum over holonomies has been taken in (2).

Set

\[
j=b+2,\qquad k=a+2
\quad(\bmod4).
\]

Reduction of $j$ by four translates $z$ by the all-one vector. Its sum is $N=8m$, so both the residue and the displayed phase are unchanged. The actual physical trace with flux $j$ and insertion $h^k$ is

\[
\operatorname{Tr}_{\mathcal H_j}
 \left(\Phi_j(h)^k q^{L_0-N/24}\right)
 =\frac1{\eta^N}\sum_z
 i^{(a+2)S+3m(a+2)(b+2)}
 q^{\|z+(b+2)v\|^2/2}.
\tag{3}
\]

The constant exponent in (2) minus that in (3), modulo four, is

\[
2(\delta-m)(a+b+ab).
\tag{4}
\]

Consequently the type-zero choice $\delta=m\pmod2$ gives a **pointwise equality** between the normalized spectral Euler character and the actual fermion trace after the common parity shifts $j=b+2$, $k=a+2$. The inversion implicit in Li's $\Delta$ convention simply labels $\mathcal H_j$ as the $h^{-j}$-twisted sector. The four-by-four average is unaffected by this relabeling.

For the other Spin lift the pointwise multiplier identity is $E_1(a,b)=(-1)^{a+b+ab}E_0(a,b)$, exactly as in the spectral comparison. This is a numerical ratio only away from $(0,0)$; both Euler values vanish at that remaining pair. Thus no unspecified physical phase is absorbed by the average. The affine holonomy shifts explain the apparent theta-one/ordinary-fermion convention difference.

For comparison with the theta-characteristic convention

\[
\vartheta[\alpha;\beta]
=\sum_{r\in\mathbb Z}e^{\pi i(r+\alpha)^2\tau+2\pi i(r+\alpha)\beta},
\]

formula (3) is

\[
\frac{i^{mjk}}{\eta^N}
\vartheta[j/4;k/4]^N.
\]

Indeed the temporal shift in the theta characteristic contributes $(-1)^{mjk}$, and $i^{3mjk}(-1)^{mjk}=i^{mjk}$. At $m=3$ this agrees with the physical branch's independently stated $i^{3jk}$ multiplier.
