# Coherent-choice character variation

This is a new corollary to the [critical arithmetic review](2026-10-06-square-extraspecial-sixteen-arithmetic.md), under the full research entry. The Markdown style skill is applied. It concerns the actual canonical $n=6$ Pauli family and does not modify an earlier review.

## Actual parameter and restriction map

The [actual magnetic extension proof](fusion-extraspecial-sixteen-anomaly-and-extension-2026-10-06.md#actual-magnetic-extension), read in full, identifies all coherent-trivialization classes relative to one reference with

\[
\mathcal B=H^2(A,U(1))
\cong\operatorname{Alt}^2(A,\mathbb F_2)
\cong\mathbb F_2^{28}.
\tag{1}
\]

This is an actual parameter space: every alternating $\beta$ is the commutator bicharacter of the cocycle $(-1)^{\sum_{i<j}c_{ij}v_iw_j}$, and its magnetic graph gives an actual holomorphic extension. It is not a count of pairwise nonisomorphic VOAs.

Fix an anisotropic $v$, put $H=v^\perp$, and write $W=H/\langle v\rangle$. Define the linear map

\[
r_v:\mathcal B\longrightarrow W^*,
\qquad r_v(\beta)(\bar w)=\beta(v,w).
\tag{2}
\]

It is well-defined because $\beta(v,v)=0$. It is surjective: given $a\in W^*$, regard it as a functional on $H$ vanishing on $v$, extend it linearly to $A$, choose $e\in A^*$ with $e(v)=1$, and put

\[
\beta(x,y)=e(x)a(y)+a(x)e(y).
\]

This is alternating and has $\beta(v,w)=a(w)$. Since $\dim W^*=6$, every fiber of (2) has size $2^{28-6}=2^{22}$.

## Uniform quadratic refinement

For the fixed actual coherent reference, the critical calculation gives a character $\mu_v=(-1)^{\ell_v}$ on $H$ with $\ell_v(v)=1$. Thus $q+\ell_v$ descends to a nonsingular quadratic refinement $Q_v$ of the six-dimensional symplectic space $W$. A relative choice $\beta$ changes it to

\[
Q_v+r_v(\beta).
\tag{3}
\]

Consequently all $64$ quadratic refinements of the fixed polarization occur uniformly as the actual coherent class varies over (1), regardless of the reference vacuum character.

For any such refinement $Q$, the Gauss sum $g(Q)$ equals $\pm8$. Let $n_+,n_-$ count the refinements with these signs. Character orthogonality gives

\[
\sum_{a\in W^*}g(Q_v+a)
=\sum_{x\in W}(-1)^{Q_v(x)}
\sum_{a\in W^*}(-1)^{a(x)}
=64.
\]

Therefore $n_++n_-=64$ and $8(n_+-n_-)=64$, whence

\[
n_+=36,\qquad n_-=28.
\tag{4}
\]

No assumption about independence across different fluxes enters this count.

## Direction and nonconstant character

The actual sector projection is

\[
d_v=\frac{D+M}{64}-\frac{M}{128}G_v,
\qquad G_v=2g(Q_v+r_v(\beta)),
\qquad M=59712>0.
\]

Hence the larger value $175220472$ corresponds to $g=-8$, not $+8$. At each fixed anisotropic flux it therefore occurs for exactly $28\cdot2^{22}$ coherent classes, a fraction $28/64=7/16$.

Let $N_+(\beta)$ count the fluxes with that larger value. There are $120$ anisotropic fluxes. Linearity of expectation, which does not require independence, gives

\[
\frac1{2^{28}}\sum_{\beta\in\mathcal B}N_+(\beta)
=120\cdot\frac7{16}
=\frac{105}{2}.
\tag{5}
\]

Since every $N_+(\beta)$ is an integer, (5) proves that it is not constant. The already established exact formula

\[
d_6(\beta)=2142418604476683264+14928N_+(\beta)
\tag{6}
\]

has nonzero coefficient $14928$, so the actual critical dimensions vary with coherent choice. In particular at least two of these actual extensions have different characters, hence are not isomorphic as graded VOAs. This is weaker than asserting that all $2^{28}$ choices are nonisomorphic.

Every value in (6) remains divisible by $48$. No particular sign pattern, value of $N_+$, pair of explicit representatives, or number of distinct characters is asserted. The exact average of (6) is

\[
2142418604477466984;
\]

its value need not have the divisibility shared by each individual term.

## Review

The author independently checked the actual $H^2$ realization, the surjective restriction map and its fiber size, the uniform Gauss-sign count, the direction of the larger critical multiplicity, and the nonconstant-character inference. The full actual extension constituent and the full critical arithmetic source were read. The author read back this complete saved corollary. No earlier file was changed.
