# D16 pair cusp algebra review

Author: Lacia, `geometry/nodal_gluing/local_structure`. Date: 2026-10-06. Status: **PASS** for the symbolic cusp conversion below. This independently checks the [D16 prospect](root-d16-pair-cusp-prospect-2026-10-06.md) using the frozen transformations in [the rank-eight proof](../work/order-eight-even-rank-eight.md). It assumes the stated coset contraction and Fourier normalizations; it does not prove the final paired congruence.

## Basis and normalization

Write \(K=C^2-64B^2\). The odd and positive-even weight-\(12m\) expansions are

\[
\beta_R=\sum_{a=0}^{3m-1}c_{R,a}\,CB^{2a+1}K^{3m-1-a},
\qquad
\beta_S=\sum_{a=1}^{3m}c_{S,a}\,B^{2a}K^{3m-a},
\]

with integral coefficients. Expanding powers of \(K\) gives unit triangular changes from the \(C,B\) basis, with every off-diagonal entry divisible by \(64\). Therefore

\[
c_{R,a}\equiv b_{R,2a+1}\pmod{64},
\qquad
c_{S,a}\equiv b_{S,2a}\pmod{64}.
\tag{1}
\]

Set

\[
A'=C'+24B',\qquad W=C'-8B',\qquad
z=\frac{B'(C'+8B')}{W^2},\qquad U_R=A'W^{6m-1}.
\]

The given cusp substitutions are

\[
C|_2S=-A'/8,\qquad B|_2S=-W/64,
\qquad K|_4S=zW^2.
\tag{2}
\]

For \(f_R=\widehat R/16\) and \(f_S=\widehat S/128\), the assumed Fourier normalizations read

\[
\Theta_{f_R}=2^{24m-3}\beta_R|_{12m}S,
\qquad
\Theta_{f_S}=2^{24m-6}\beta_S|_{12m}S.
\tag{3}
\]

These powers also follow from the coset Poisson factor \(2^{-24m}\), the half in \(\beta=F/2\), and the factors \(16\) and \(128\) in the transforms.

## Coefficient conversion

Every transformed root monomial has positive sign, scalar factor \(2^{-12a-9}\), and remaining factor \(U_Rz^{3m-1-a}\). Every singular monomial has positive sign, scalar factor \(2^{-12a}\), and remaining factor \(W^{6m}z^{3m-a}\). Thus

\[
G_R:=\Theta_{f_R}/U_R=\sum_{k=0}^{3m-1}d_{R,k}z^k,
\qquad
G_S:=\Theta_{f_S}/W^{6m}=\sum_{k=0}^{3m-1}d_{S,k}z^k,
\]

where, initially as rational numbers,

\[
d_{R,k}=2^{12(k-m)}c_{R,3m-1-k},
\qquad
d_{S,k}=2^{12(k-m)-6}c_{S,3m-k}.
\tag{4}
\]

The critical indices are

\[
\begin{aligned}
b_{R,4m-1}&\longleftrightarrow c_{R,2m-1}=d_{R,m},\\
b_{S,4m-2}&\longleftrightarrow c_{S,2m-1}=d_{S,m+1}/64.
\end{aligned}
\tag{5}
\]

For every \(m\ge1\), \(2m-1\) lies in both relevant \(a\)-ranges, \(m\) and \(m+1\) lie in \([0,3m-1]\), and \(2m-2\in[0,3m-1]\). Equivalently, the root critical basis index \(4m-1\) lies between \(1\) and \(6m-1\), and the singular critical index \(4m-2\) lies between \(2\) and \(6m\). No endpoint is excluded at \(m=1\). The actual lattice hypotheses restrict to odd \(m\ge3\).

## Root parity

The integral root-transform weight \(f_R\) is invariant under \(y\mapsto-y\), and \(f_R(0)=240/16=15\). Antipodal pairing of nonzero vectors therefore gives, for \(q'=e^{2\pi i\tau/4}\),

\[
\Theta_{f_R}\in15+2q'\mathbb Z[[q']].
\]

The frozen series identities give \(C'\equiv1\pmod8\), so \(U_R\equiv1\pmod8\) and \(U_R^{-1}\in1+8q'\mathbb Z[[q']]\). Hence

\[
G_R\in15+2q'\mathbb Z[[q']].
\]

Also \(z=q'+O(q'^2)\) has integral coefficients and an integral compositional inverse. Substituting this inverse, or comparing coefficients successively, proves

\[
d_{R,0}=15,\qquad d_{R,k}\in2\mathbb Z\quad(k>0).
\tag{6}
\]

In particular, \(c_{R,2m-1}=d_{R,m}\) is even. The unit denominator and monic coordinate are essential parts of this deduction from antipodal parity.

## Combined coefficient

Put \(\Psi=CB\beta_R+B^2\beta_S\), of weight \(12m+4\). Equations (2)–(3) give

\[
\frac{2^{24m+6}(\Psi|_{12m+4}S)}{W^{6m+2}}
=G_S+\frac{(A')^2}{W^2}G_R
=G_S+(1+64z)G_R,
\tag{7}
\]

because \((A')^2-W^2=64B'(C'+8B')=64zW^2\). Therefore its \(z^{m+1}\)-coefficient is exactly

\[
d_{S,m+1}+d_{R,m+1}+64d_{R,m}
=64\bigl(c_{R,2m-1}+c_{S,2m-1}\bigr)+4096c_{R,2m-2}.
\tag{8}
\]

Modulo \(128\), this equals \(64(b_{R,4m-1}+b_{S,4m-2})\) by (1). Thus the proposed cusp-coefficient reformulation is correct. Establishing that this coefficient actually vanishes modulo \(128\) still requires additional information about the paired theta series; the symbolic conversion and root parity alone do not prove it.
