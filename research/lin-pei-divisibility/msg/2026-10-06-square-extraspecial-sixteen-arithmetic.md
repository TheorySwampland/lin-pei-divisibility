# Binary Pauli critical arithmetic review

This is an independent symbolic response to the [relative arithmetic task](root-extraspecial-sixteen-arithmetic-task-2026-10-06.md), under the full [entry](../ENTRY.md) and fixed problem. The Markdown style skill is applied. No frozen balanced result is reopened. The finite calculation was derived before the actual vacuum phase was supplied. The complete [eighteen-equation geometry candidate](geometry-extraspecial-sixteen-critical-character-2026-10-06.md) was then read for the finite, Fock-trace, and projection gate.

## Finite count

Let $(A,q)$ be the plus-type nonsingular quadratic space of dimension eight over $\mathbb F_2$, with polarization $B$. In hyperbolic coordinates $q(x,y)=x\cdot y$, with $x,y\in\mathbb F_2^4$, there are sixteen choices of $y$ for $x=0$ and eight orthogonal choices for each nonzero $x$. Thus

\[
\#q^{-1}(0)=136,\qquad \#q^{-1}(1)=120.
\tag{1}
\]

The first count includes zero. Translation gives the exact ambient Gauss formula

\[
\sum_{w\in A}(-1)^{q(w)+B(t,w)}=16(-1)^{q(t)}.
\tag{2}
\]

For a nonzero singular $u$, the hyperplane $u^\perp$ has $128$ elements and quadratic sign sum $(16+16)/2=16$, by (2). It has $72$ singular vectors, of which $70$ are independent of $u$. Dividing the ordered-basis count by $|\mathrm{GL}_2(\mathbb F_2)|=6$ gives

\[
\#\{U:\dim U=2,\ q|_U=0\}=135\cdot70/6=1575.
\tag{3}
\]

All polar-isotropic two-planes number $255\cdot126/6=5355$. On such a plane $q$ is linear. A nonzero restriction has one nonzero singular vector and two anisotropic vectors, giving

\[
\#\{U:\dim U=2,\ B|_U=0,\ q|_U\ne0\}=3780.
\tag{4}
\]

Independently, fix anisotropic $v$ and put $H=v^\perp$. Its polar radical is $\langle v\rangle$, and

\[
q(w+v)=q(w)+1\qquad(w\in H).
\tag{5}
\]

Thus $H$ has $64$ vectors of each quadratic value. Every nonzero class of $H/\langle v\rangle$ gives one polar-isotropic two-plane containing $v$. There are $63$ such planes, and each plane in (4) contains two anisotropic vectors, recovering $120\cdot63/2=3780$. The quotient is a nonsingular symplectic six-space; $q$ itself does not descend to it.

The separate [complete finite character calculation](2026-10-06-beta-binary-eight-character.md), including all linear-character cases and endpoint corrections, independently agrees.

## Relative sum with trace placeholders

For a fixed actual coherent reference, write

\[
t_{v,w}=[q^0]Z_{v,w},\qquad b_c(v,w)=(-1)^{\beta(v,w)},
\]

where $\beta$ is alternating bilinear. Retain the original normalization:

\[
d(\beta)=\frac1{256}\sum_{v,w\in A}(-1)^{\beta(v,w)}t_{v,w}.
\tag{6}
\]

No equality of critical coefficients under an $S$-transformation is used. For a two-plane $U$, the value $\beta(U):=\beta(v,w)$ is independent of its ordered basis, since every invertible two-by-two matrix over $\mathbb F_2$ has determinant one. Put

\[
\begin{aligned}
T_{\mathrm{dep}}
&=t_{0,0}+\sum_{v\ne0}(t_{0,v}+t_{v,0}+t_{v,v}),\\
T_U&=\sum_{\substack{v,w\in U\\(v,w)\text{ an ordered basis}}}t_{v,w}.
\end{aligned}
\]

Every dependent pair has relative sign one. Hence the exact placeholder identity is

\[
256d(\beta)=T_{\mathrm{dep}}+\sum_{\dim U=2}(-1)^{\beta(U)}T_U,
\qquad
d(\beta)-d(0)=-\frac1{128}\sum_{\beta(U)=1}T_U.
\tag{7}
\]

For actual integral critical dimensions, parity invariance is equivalent to the last sum lying in $256\mathbb Z$ for every allowed $\beta$. The denominator cannot be discarded. If actual anticommuting-lift traces vanish, only polar-isotropic planes remain. If singular fluxes have minimum greater than six, the planes in (3) contribute zero, leaving the $3780$ planes in (4). These reductions require actual traces; they do not follow from the counts alone.

## Corrected anisotropic Gauss sum

Fix $q(v)=1$. Let $\mu(w)=(-1)^{\ell(w)}$ be any linear character on $H=v^\perp$ satisfying $\mu(v)=-1$, so $\ell(v)=1$. The corrected quadratic function

\[
Q=q|_H+\ell
\tag{8}
\]

has $Q(v)=0$ and polarization $B|_H$. It descends to a quadratic form $\bar Q$ on $W=H/\langle v\rangle$, with nonsingular polarization and dimension six.

For a direct symbolic proof, let $g(\bar Q)=\sum_{x\in W}(-1)^{\bar Q(x)}$. Translating one summation variable gives

\[
g(\bar Q)^2
=\sum_{z\in W}(-1)^{\bar Q(z)}
\sum_{x\in W}(-1)^{B(x,z)}
=|W|=64.
\]

The sum is a real integer, hence $g(\bar Q)=\pm8$. Each quotient class has two lifts, so

\[
G(\ell):=\sum_{w\in H}(-1)^{q(w)+\ell(w)}=\pm16.
\tag{9}
\]

The sign is retained. More explicitly, write $\ell=B(t,-)|_H$, where $t$ is unique modulo $\langle v\rangle$. Since $B(t,v)=1$, one has $q(t+v)=q(t)$, and (2) gives

\[
G(\ell)=\frac{16(-1)^{q(t)}+16(-1)^{q(t+v)}}2
=16(-1)^{q(t)}.
\tag{10}
\]

A relative alternating bicharacter changes $\ell$ to $\ell+\beta(v,-)|_H$. Its additional term vanishes on $v$, so (8) still descends with the same nonsingular polarization. Thus (9) holds for every relative choice.

For a fixed $v$, every linear functional on $W$ can occur as such a relative row: extend it to a functional $a$ on $A$ with $a(v)=0$, choose $e(v)=1$, and use $\beta(x,y)=e(x)a(y)+a(x)e(y)$. This is a statement about one flux. It does not make independently prescribed signs at different fluxes coherent.

## Actual trace and normalization

The geometry candidate supplies an actual ordinary linear centralizer action with self-insertion convention $T_v(v)=e^{2\pi iL_0}$, and two one-dimensional ground lines of energy $9/2$. The subgroup $H$ preserves them, and an element outside $H$ exchanges them. Commutativity of the actual $A$-operators makes their characters equal to a common $\lambda_v\in\widehat H$, with $\lambda_v(v)=-1$. This retains the actual coherent reference phase.

The excess-$3/2$ representation in either branch is

\[
\mathcal F=\Lambda^6S\oplus(\Lambda^3S\otimes S^*)
\oplus\Lambda^2S^*\oplus(S\otimes S),\qquad\dim S=144.
\tag{11}
\]

These are exactly the quarter-energy partitions $1^6$, $3+1^3$, $3+3$, and $5+1$, all with even creation number. Therefore

\[
D=\binom{144}{6}+144\binom{144}{3}+\binom{144}{2}+144^2
=11213572800.
\tag{12}
\]

For $w\in H\setminus\{0,v\}$, the real Pauli traces associated with $w$ and $vw$ vanish. Thus its complex trace on $S$ is zero, and its spectrum splits equally between the two square roots of $\sigma=(-1)^{q(w)}$. It follows that

\[
\det(1+u\,w|_S)=(1-\sigma u^2)^{72}.
\]

The tensor terms in (11) have zero trace. The remaining two exterior traces sum to

\[
-\sigma\left(\binom{72}{3}+72\right)
=-\sigma M,\qquad M=59712.
\tag{13}
\]

The dual branch has the same real trace. At $w=v$, every summand of (11) has excitation eigenvalue minus one, which cancels the vacuum character $\lambda_v(v)=-1$. Thus the complete inserted critical trace is

\[
t_{v,w}=
\begin{cases}
2D,&w=0\text{ or }v,\\
-2M(-1)^{q(w)}\lambda_v(w),&w\in H\setminus\{0,v\},\\
0,&w\notin H.
\end{cases}
\tag{14}
\]

The last zero uses actual charge reversal: the two branches have charges in $[30,42]$ and $[-42,-30]$ at this weight. There is no zero-charge block for a reversing operator to fix. No commuting-insertion formula is extended to an anticommuting lift.

For a selected actual character $\chi$ with $\chi(v)=1$, put $\mu=\lambda_v\chi^{-1}$ on $H$. It satisfies (9). The ordinary projection, with denominator $256$, is

\[
\begin{aligned}
d_v(\chi)
&=\frac1{256}\sum_{w\in A}\chi(w)^{-1}t_{v,w}\\
&=\frac{4D-2M(G(\ell)-2)}{256}\\
&=\frac{D+M}{64}\mp\frac M8
=175213008\mp7464.
\end{aligned}
\tag{15}
\]

The subtraction of two removes the $0,v$ Gauss terms, both equal to one. The factor two from the two actual branches remains in (14). Thus

\[
d_v(\chi)\in\{175205544,\ 175220472\}
=\{24\cdot7300231,\ 24\cdot7300853\}.
\tag{16}
\]

Each contribution is $24$ times an odd integer, for every permitted coherent reference and relative selection.

As a check on (7), a polar-isotropic plane with anisotropic vectors $v,u$ and singular vector $v+u$ has

\[
T_U=4M\bigl(\lambda_v(u)+\lambda_u(v)\bigr)\in8M\mathbb Z.
\]

This follows from the actual characters and $q$, without comparing Fourier constants under $S$. The per-flux Gauss argument supplies the stronger all-choice conclusion without requiring independent signs across fluxes.

## Total coefficient and scope

The independently certified untwisted coefficient in the geometry candidate is

\[
d_6^{\mathrm{untw}}=2142418583452017984
=48\cdot44633720488583708.
\tag{17}
\]

The relative bicharacter is trivial in flux zero, so this term is unchanged. Singular fluxes have minimum nine and contribute nothing at weight six. If $N_+(c)$ counts anisotropic fluxes taking the larger value in (16) for an actual coherent choice $c$, then

\[
\begin{aligned}
d_6(c)
&=d_6^{\mathrm{untw}}+120\cdot175205544+14928N_+(c)\\
&=2142418604476683264+14928N_+(c)\\
&=48\bigl(44633720926597568+311N_+(c)\bigr),
\qquad 0\le N_+(c)\le120.
\end{aligned}
\tag{18}
\]

Every actual coherent extension satisfying the audited geometry and modular input therefore has critical dimension divisible by $48$ at $n=6$. No particular coherent vacuum character, realizable sign pattern, or value of $N_+(c)$ is asserted. This arithmetic review does not replace the actual anomaly, extension, or unframedness proofs and does not address other parameters.

## Review

The author independently derived the counts, exact relative placeholder sum, and corrected six-dimensional Gauss argument. A separate finite-form reviewer obtained the same counts and a complete character formula, then passed its saved source with one focused independent reader. The author read that complete source and the entire eighteen-equation geometry candidate. The low-energy traces, endpoints, two-branch factor, $1/256$ projection, Gauss sum, critical values, and total arithmetic pass this review. The author read back this complete saved note. No frozen predecessor file or numerical certificate was changed.
