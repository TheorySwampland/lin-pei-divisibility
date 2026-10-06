# Quaternion inserted-trace gate

Reviewer: `pfaffian_bridge`. Date: 2026-10-06. **Result: PASS for the physical vanishing statement.** The proof uses the actual twisted vertex operators and their Heisenberg zero modes. It is independent of the scalar chosen for the centralizer intertwiner. The parent audit separately checks the actual Spin/GSO quotient action and its anomaly.

Let $n>0$ be even, put $r=12n$ and $d=2r=24n$, and write

\[
D_d=\{x\in\mathbb Z^d:\textstyle\sum x_i\in2\mathbb Z\},
\qquad s=(1/2)^d,
\qquad L=D_d^+=D_d\cup(s+D_d).
\]

In the Cartan chart diagonalizing the quaternion generator $i$, put

\[
a=(1/4,-1/4)^r,
\qquad g=\exp(2\pi i a(0)).
\]

Let $h$ be the actual image of $j$ on $V_L$, for the parity-normalized Spin action under consideration. Thus $g,h$ commute as automorphisms of $V_L$. On the Cartan Heisenberg space $\mathfrak h=L\otimes\mathbb C$, $h$ acts by the pairwise swap

\[
w(x_1,x_2,\ldots,x_{d-1},x_d)
=(x_2,x_1,\ldots,x_d,x_{d-1}),
\qquad wa=-a.
\]

The signs in the defining $SU(2)$ matrix for $j$ affect lattice exponential phases but cancel in conjugation of diagonal Cartan matrices. They therefore do not change this action on Heisenberg currents.

## Actual twisted module

Use Li's $\Delta(-a,z)$ realization, recalled in [Chigira–Lam–Miyamoto, Proposition 3.1](https://arxiv.org/html/2104.03098v2#S3.SS1):

\[
M=V_L\quad\text{as a vector space},
\qquad
Y_M(v,z)=Y_{V_L}(\Delta(-a,z)v,z).
\]

It is the irreducible $g$-twisted module. Direct substitution for $u\in\mathfrak h$ gives

\[
Y_M(u(-1)\mathbf1,z)=Y_{V_L}(u(-1)\mathbf1,z)-\langle a,u\rangle z^{-1},
\qquad
u_M(0)=u(0)-\langle a,u\rangle.
\]

The underlying summand with lattice label $x\in L$ therefore has physical Heisenberg charge $p=x-a$. In particular,

\[
M=\bigoplus_{p\in L-a}\mathcal F_p,
\qquad
L_0^M\big|_{\mathcal F_p}=N+\tfrac12\lVert p\rVert^2,
\]

where $\mathcal F_p$ is the Heisenberg Fock module and $N\in\mathbb Z_{\ge0}$ is oscillator energy. This is a joint eigenspace decomposition for the actual twisted zero modes, not merely a labeling of an oscillator basis.

Since $hgh^{-1}=g$, transport by $h$ gives another irreducible $g$-twisted module. Uniqueness supplies an invertible intertwiner $J$, determined up to a nonzero scalar, satisfying

\[
JY_M(v,z)J^{-1}=Y_M(hv,z).
\]

Consequently

\[
Ju_M(m)J^{-1}=(wu)_M(m),
\qquad
JL_0^M=L_0^M J.
\]

The first identity forces

\[
J\mathcal F_p=\mathcal F_{wp}.
\]

Indeed, if $v\in\mathcal F_p$, then $u_M(0)Jv=J(w^{-1}u)_M(0)v=\langle u,wp\rangle Jv$. Neither this conclusion nor the commutation with $L_0^M$ requires a normalization of $J$.

## Affine lattice-label action

The old label $x$ must transform to $x'$ determined by

\[
x'-a=w(x-a)=wx+a,
\qquad\text{hence}\qquad x'=wx+2a.
\]

This is a valid permutation of $L$. The coordinate swap preserves $L$, while

\[
2a=s+(0,-1)^r\in s+D_d\subset L,
\]

because $r=12n$ is even. Its square is the identity, since $w(2a)=-2a$. Thus the actual momentum action is a linear swap, whereas its expression in the unshifted lattice labels is an affine swap. Omitting this translation would give the wrong fixed-point test.

A fixed physical charge would satisfy $x-a=w(x-a)$. For each pair this requires

\[
x_{2k-1}-x_{2k}=\tfrac12.
\]

For $x\in D_d$, the left side is an integer. It is also an integer for $x\in s+D_d$, since the two half-integral parts cancel. There is therefore **no fixed physical charge in either coset**.

In fact, $x\mapsto wx+2a$ exchanges $D_d$ and $s+D_d$. Neither individual unshifted coset is a $J$-invariant space on which to take an inserted trace. Their direct sum is the actual twisted module used above.

## Vanishing of the ordinary trace

Every conformal-weight eigenspace of $M$ is finite dimensional. Its decomposition into physical-charge spaces is permuted by $J$, with no fixed charge. Hence every diagonal block of $J$ in this decomposition vanishes, and

\[
\operatorname{Tr}_{M_E}(J)=0
\quad\text{for every conformal weight }E.
\]

With $c=d=24n$, the formal ordinary inserted character is therefore

\[
\boxed{\operatorname{Tr}_{M}\!\left(Jq^{L_0^M-c/24}\right)=0.}
\]

This is not a supertrace cancellation. Oscillator traces and lattice cocycle phases can change the maps between paired charge spaces, but cannot create a diagonal block. Replacing $J$ by any scalar multiple, including every allowed centralizer phase normalization, leaves the result zero.

## Selected cyclic sector

The same argument applies to either eigenspace of the normalized twisting involution, in particular the integral-weight sector used in the type-zero cyclic extension.

To see this directly, $2a\in L=L^*$ implies $\langle a,x\rangle\in\tfrac12\mathbb Z$ for $x\in L$, and

\[
\tfrac12\lVert a\rVert^2=\frac{3n}{4}\in\tfrac12\mathbb Z.
\]

Since $L$ is even, all weights of $M$ lie in $\tfrac12\mathbb Z$. Thus

\[
S=e^{2\pi iL_0^M},
\qquad S^2=1,
\qquad M^{\mathrm{int}}=\ker(S-1)
\]

defines the integral-weight sector. On each $\mathcal F_p$, $S$ is the scalar $e^{\pi i\lVert p\rVert^2}$, because oscillator energies are integers. Its eigenspaces are therefore direct sums of whole charge spaces. Moreover, $J$ commutes with $S$ and preserves their decomposition into nonfixed pairs. It follows that

\[
\boxed{\operatorname{Tr}_{M^{\mathrm{int}}}\!\left(Jq^{L_0^M-c/24}\right)=0,}
\qquad
\operatorname{Tr}_{\ker(S+1)}\!\left(Jq^{L_0^M-c/24}\right)=0.
\]

Any normalized intertwiner implementing $g$ differs from the conformal monodromy operator $S$ by a scalar, so this also covers either choice of cyclic eigenvalue label. It does not assert vanishing after projecting onto an eigenspace of $J$ itself.

## Other nonliftable pair

For fixed twist $\bar i$, insertion by $\bar k=\bar i\bar j$ has the same action $w$ on Heisenberg charges, so the proof is unchanged. Any ordered pair of distinct nontrivial elements of $Q_8/\{\pm1\}$ admits the corresponding Cartan chart: conjugation in the defining $SU(2)$ representation takes its two quaternion axes to those used above. Thus all six ordered nonliftable quotient pairs have zero ordinary inserted trace, on the full twisted module and on its selected cyclic sector.

This establishes the proposed physical treatment of the omitted holonomy pairs. It does not by itself construct a coherent full $C_2^2$ orbifold; that remains the separate group/anomaly and extension gate.
