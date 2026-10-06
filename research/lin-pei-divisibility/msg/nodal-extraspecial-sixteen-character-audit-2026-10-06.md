# Sixteen-dimensional Pauli critical trace audit

This bounded independent audit reads the full [entry](../ENTRY.md), the [character task](root-extraspecial-sixteen-character-gate-2026-10-06.md), and the complete [eight-dimensional actual trace proof](fusion-extraspecial-eight-extension-and-anticommuting-trace-2026-10-06.md). It also checks the canonical quarter chart in the [sixteen-dimensional Spin constituent](clifford-extraspecial-sixteen-spin-current-gate-2026-10-06.md). Its verdict is **conditional PASS** for the anisotropic-flux contribution at $n=6$. The hypothesis is an actual coherent linear $A$-action on each twisted module, with self-insertion $e^{2\pi iL_0}$, as supplied by an independently established zero-anomaly trivialization. This note does not prove the anomaly or construct an extension.

## Actual branch

Put $G=2_+^{1+8}$, $A=G/\langle t\rangle$, and fix an anisotropic $v\in A$. The canonical Spin constituent supplies the actual positive quarter chart on $L=D_{144}^+$, with $a=(1/4)^{144}$. The Li realization has charge set

\[
L+a=(D_{144}+a)\sqcup(D_{144}-a).
\tag{1}
\]

Indeed, $2a=s=(1/2)^{144}$ and $2s=(1)^{144}\in D_{144}$. Both components have a unique minimal charge, respectively $a$ and $-a$, with conformal weight $144/32=9/2$. In the complex-fermion realization, the condition defining $D_{144}$ keeps even fermion number in each branch. The two branches exchange the lower-energy space $S$ and its dual $S^*$, where $\dim S=144$.

The available creation energies through excess $3/2$ are $1/4$, $3/4$, and $5/4$. Even fermion number leaves exactly the partitions $6=1+1+1+1+1+1=1+1+1+3=3+3=1+5$ in quarter units. Thus one branch contributes

\[
F=\Lambda^6S\oplus(\Lambda^3S\otimes S^*)
\oplus\Lambda^2S^*\oplus(S\otimes S),
\qquad
D=\dim F=11\,213\,572\,800.
\tag{2}
\]

The two factors in the last term are different modes, at $1/4$ and $5/4$, so no symmetric or exterior quotient is taken. Independently, direct charge counting in (1), including the integer Heisenberg oscillators, gives the same dimension

\[
\binom{144}{6}+\binom{144}{3}(144-3)+\binom{144}{2}
+144+144\binom{144}{2}
=\binom{144}{6}+144\binom{144}{3}+\binom{144}{2}+144^2.
\tag{3}
\]

## Actual insertion and ground character

Let $q$ be the Pauli quadratic form and $B$ its polarization. Put $H=v^\perp\subset A$, so $|H|=128$. A lift of $w\in H$ commutes with the complex structure defined by the lift of $v$. Its complex-linear action preserves the two even Fock branches. For $w\notin H$, the lift anticommutes with that complex structure and exchanges the branches.

This exchange is an actual charge permutation, not a discarded cocycle sign. At $n=6$, pair the eighteen real Pauli copies into nine complex copies. The canonical Spin lift agrees with this special-unitary lift by the Spin constituent. In a pair chart an anticommuting insertion has the matrices of the eight-dimensional proof, now with seventy-two coordinate pairs and source parameter $(1/4,-1/4)^{72}$. Its Cartan action swaps each pair. The physical difference in each pair is an integer plus $1/2$ in either old lattice coset. Hence no charge is fixed. The same Li intertwiner and cocycle covariance from the cited actual trace proof apply at this rank, and the old-label displacement is spinorial. Consequently the insertion exchanges the two $D_{144}$ charge branches and has zero trace on every conformal-weight space, for every scalar normalization.

Write $\rho_v$ for the assumed actual linear $A$-action on the $v$-twisted module. Each ground line gives a character $\lambda_\pm:H\to\{\pm1\}$. Choose $u\notin H$. The invertible map $\rho_v(u)$ exchanges the two ground lines. Since $A$ is abelian and $\rho_v$ is linear, it commutes with every $\rho_v(w)$, $w\in H$. Therefore

\[
\lambda_+=\lambda_-=: \lambda,
\qquad \lambda(v)=e^{2\pi i(9/2)}=-1.
\tag{4}
\]

This equality uses coherent linear operators. It must not be inferred from separately normalized projective insertions. On either branch the action relative to its ground line is the exterior Fock action of the actual Pauli matrix. Central parity acts trivially at even fermion number, so this relative action descends to $H$.

## Noncentral trace

For $w\in H\setminus\{0,v\}$, the complex trace on $S$ vanishes. Its real and imaginary parts vanish because the real traces of both the matrix at $w$ and its product with the complex structure vanish: their labels $w$ and $v+w$ are noncentral Pauli words. Thus its eigenvalues are $+\zeta,-\zeta$, each with multiplicity $72$, where $\zeta^2=(-1)^{q(w)}$. The generating polynomial is

\[
\sum_j\operatorname{Tr}_{\Lambda^jS}(w)t^j
=(1-\zeta^2t^2)^{72}.
\tag{5}
\]

The odd exterior trace and the linear trace vanish. Equation (2) therefore gives, equally on the dual branch,

\[
\operatorname{Tr}_{F}(w)
=-(-1)^{q(w)}M,
\qquad M=\binom{72}{3}+72=59\,712.
\tag{6}
\]

The relative action of $v$ is $-1$ on all four summands of (2). With (4), its full action at weight six is $+1$, as also follows directly from the self-insertion. Hence the traces of $0$ and $v$ at this weight are both $2D$, and every other $w\in H$ has trace $-2\lambda(w)(-1)^{q(w)}M$.

## Character projection

Let $\chi$ be any selected magnetic character with $\chi(v)=1$. Define the linear functional $\ell:H\to\mathbb F_2$ by $(-1)^{\ell(w)}=\chi(w)^{-1}\lambda(w)$. Because $\ell(v)=q(v)=1$ and $v$ is the radical of $B|_H$, the quadratic form $q+\ell$ descends to a nondegenerate form on the six-dimensional quotient $H/\langle v\rangle$. Its Gauss sum is $\varepsilon8$, $\varepsilon\in\{\pm1\}$, so

\[
\sum_{w\in H}(-1)^{q(w)+\ell(w)}=\varepsilon16.
\tag{7}
\]

Both terms $w=0,v$ in this sum equal one. The $128$ insertions outside $H$ vanish by the actual charge permutation. Projection over all $256$ elements of $A$ thus gives the weight-six multiplicity in the selected flux sector as

\[
\begin{aligned}
d_{v,\chi}
&=\frac{4D-2M(\varepsilon16-2)}{256}\\
&=\frac{D+M}{64}-\varepsilon\frac M8\\
&=175\,213\,008-\varepsilon7\,464
\in\{175\,205\,544,175\,220\,472\}\subset24\mathbb Z.
\end{aligned}
\tag{8}
\]

This conclusion holds for each actual coherent magnetic choice covered by the stated hypothesis; it does not require the Gauss sign to be the same for different fluxes. Exact integer arithmetic independently checks (2), (3), (6), and both alternatives in (8). The untwisted contribution and the existence and classification of magnetic extensions remain outside this bounded audit. The complete saved note was read back by its author, with all eight equations checked against the derivation.
